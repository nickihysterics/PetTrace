from __future__ import annotations

import json
from decimal import Decimal, InvalidOperation
from urllib.parse import urlencode

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import Prefetch, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from apps.billing.models import (
    DiscountRule,
    Invoice,
    InvoiceLine,
    Payment,
    PaymentAdjustment,
    PriceItem,
)
from apps.common.services import get_setting_bool
from apps.documents.models import (
    ClinicalDocument,
    DocumentStoragePolicy,
    DocumentTemplate,
    GeneratedDocument,
)
from apps.documents.services import generate_document_from_template
from apps.facilities.models import HospitalBed
from apps.inventory.models import InventoryItem
from apps.inventory.services import write_off_inventory_item
from apps.labs.models import LabOrder
from apps.pets.models import Pet
from apps.users.access import (
    get_user_role_names,
    is_unrestricted_user,
    restrict_queryset_for_user_scope,
)
from apps.visits.models import (
    HospitalBedStay,
    Hospitalization,
    HospitalProcedurePlan,
    HospitalVitalRecord,
    MedicationAdministration,
    Prescription,
    Visit,
    VisitEvent,
)

MODULE_CATALOG = {
    "dashboard": {
        "title": "Операционный дашборд",
        "description": "KPI, очередь, активные визиты, открытые задачи.",
        "url_name": "frontend:dashboard",
        "perms": [],
    },
    "appointments": {
        "title": "Приемы и очередь",
        "description": "Запись на прием, check-in, запуск и завершение визитов.",
        "url_name": "frontend:appointments-board",
        "perms": ["visits.view_appointment"],
    },
    "labs": {
        "title": "Лаборатория",
        "description": "Статусы заказов и образцов, контроль результатов.",
        "url_name": "frontend:labs-board",
        "perms": ["labs.view_laborder"],
    },
    "documents": {
        "title": "Документы и медиа",
        "description": "Вложения по пациенту/визиту, версии файлов, генерация PDF по шаблонам.",
        "url_name": "frontend:documents-board",
        "perms": [
            "documents.view_clinicaldocument",
            "documents.view_generateddocument",
            "documents.view_documenttemplate",
        ],
    },
    "hospitalization": {
        "title": "Стационар",
        "description": "Госпитализация, койко-места, vitals, план процедур.",
        "url_name": "frontend:hospitalization-board",
        "perms": ["visits.view_hospitalization"],
    },
    "mar": {
        "title": "MAR",
        "description": (
            "Medication Administration Record: факт введения, пропуски, "
            "отмены, списания."
        ),
        "url_name": "frontend:mar-board",
        "perms": ["visits.view_medicationadministration"],
    },
    "finance": {
        "title": "Финансы",
        "description": "Счета, скидки, оплаты, возвраты/корректировки.",
        "url_name": "frontend:finance-board",
        "perms": ["billing.view_invoice"],
    },
}


ROLE_CABINET_CONFIG = {
    "administrator": {
        "title": "Администратор",
        "summary": "Полный доступ ко всем модулям и настройкам.",
        "modules": [
            "dashboard",
            "appointments",
            "labs",
            "documents",
            "hospitalization",
            "mar",
            "finance",
        ],
        "capabilities": [
            "Управляет пользователями, ролями, правами и системными настройками.",
            "Контролирует весь поток: регистратура, медицина, лаборатория, склад и финансы.",
            "Видит полный аудит изменений и эксплуатационные метрики.",
        ],
    },
    "registrar": {
        "title": "Регистратор",
        "summary": "Фронт-офис: CRM, запись, документы, координация стационара.",
        "modules": ["dashboard", "appointments", "documents", "hospitalization", "finance"],
        "capabilities": [
            "Создает владельцев/пациентов, ведет запись и очередь.",
            "Оформляет документы и вложения по пациенту/визиту.",
            "Видит счета для координации закрытия визита.",
        ],
    },
    "veterinarian": {
        "title": "Врач",
        "summary": "Клиническое ведение визита, стационар, назначения и контроль исполнения.",
        "modules": [
            "dashboard",
            "appointments",
            "labs",
            "documents",
            "hospitalization",
            "mar",
            "finance",
        ],
        "capabilities": [
            "Ведет прием, формирует назначения и клинические решения.",
            "Работает со стационаром: статусы, bed-management, vitals, план процедур.",
            "Контролирует MAR и итоговые финансовые документы визита.",
        ],
    },
    "assistant": {
        "title": "Ассистент/процедурная",
        "summary": "Исполнение процедур, заборов, госпитальных задач и MAR.",
        "modules": ["dashboard", "appointments", "labs", "documents", "hospitalization", "mar"],
        "capabilities": [
            "Отмечает выполнение процедур и этапов лабораторного контура.",
            "Ведет vitals и план процедур в стационаре.",
            "Фиксирует введения/пропуски/отмены лекарств в MAR.",
        ],
    },
    "lab_technician": {
        "title": "Лаборант",
        "summary": "Поток лаборатории и документы по результатам.",
        "modules": ["dashboard", "labs", "documents"],
        "capabilities": [
            "Переводит статусы заказов/образцов и ведет контроль SLA.",
            "Вносит и утверждает результаты анализов.",
            "Прикрепляет лабораторные файлы и генерируемые документы.",
        ],
    },
    "inventory_manager": {
        "title": "Склад/закупки",
        "summary": "Учет остатков и списаний, контроль расхода материалов.",
        "modules": ["dashboard", "mar"],
        "capabilities": [
            "Контролирует списания со склада по факту выполнения назначений.",
            "Анализирует расход препаратов и материалов.",
            "Следит за корректностью движения остатков.",
        ],
    },
    "cashier": {
        "title": "Кассир/бухгалтер",
        "summary": "Закрытие финансового контура визита.",
        "modules": ["dashboard", "documents", "finance"],
        "capabilities": [
            "Формирует и проводит счета, регистрирует оплаты.",
            "Применяет скидки и обрабатывает корректировки платежей.",
            "Готовит закрывающие документы по визиту.",
        ],
    },
}


def _has_any_perm(user, perms: list[str]) -> bool:
    if not perms:
        return True
    return any(user.has_perm(code) for code in perms)


def _ensure_perm(user, perm_code: str):
    if not user.has_perm(perm_code):
        raise PermissionDenied


def _ensure_any_perm(user, perms: list[str]):
    if not _has_any_perm(user, perms):
        raise PermissionDenied


def _redirect_with_query(view_name: str, **params):
    base_url = reverse(view_name)
    filtered = {key: value for key, value in params.items() if value not in ("", None)}
    if not filtered:
        return redirect(base_url)
    return redirect(f"{base_url}?{urlencode(filtered)}")


def _parse_decimal(
    raw_value: str | None, field_name: str, *, allow_blank: bool = True
) -> Decimal | None:
    if raw_value in (None, ""):
        if allow_blank:
            return None
        raise ValidationError(f"Поле '{field_name}' обязательно")
    try:
        return Decimal(str(raw_value).replace(",", "."))
    except (InvalidOperation, TypeError):
        raise ValidationError(f"Поле '{field_name}' должно быть числом")


def _parse_int(raw_value: str | None, field_name: str, *, allow_blank: bool = True) -> int | None:
    if raw_value in (None, ""):
        if allow_blank:
            return None
        raise ValidationError(f"Поле '{field_name}' обязательно")
    try:
        return int(str(raw_value))
    except (TypeError, ValueError):
        raise ValidationError(f"Поле '{field_name}' должно быть целым числом")


def _parse_datetime(raw_value: str | None, field_name: str, *, allow_blank: bool = True):
    if raw_value in (None, ""):
        if allow_blank:
            return None
        raise ValidationError(f"Поле '{field_name}' обязательно")
    parsed = parse_datetime(str(raw_value))
    if parsed is None:
        raise ValidationError(f"Поле '{field_name}' имеет неверный формат даты/времени")
    if timezone.is_naive(parsed):
        parsed = timezone.make_aware(parsed, timezone.get_current_timezone())
    return parsed


def _module_payload(module_key: str) -> dict | None:
    module = MODULE_CATALOG.get(module_key)
    if not module:
        return None
    return {
        "key": module_key,
        "title": module["title"],
        "description": module["description"],
        "url": reverse(module["url_name"]),
    }


def _role_modules_for_user(user, role_key: str) -> list[dict]:
    role_cfg = ROLE_CABINET_CONFIG.get(role_key, {})
    module_items: list[dict] = []
    for module_key in role_cfg.get("modules", []):
        module = MODULE_CATALOG.get(module_key)
        if not module:
            continue
        if _has_any_perm(user, module["perms"]):
            payload = _module_payload(module_key)
            if payload:
                module_items.append(payload)
    return module_items


@login_required
def role_cabinets_index(request):
    user = request.user
    user_roles = set(get_user_role_names(user))
    available_roles: list[str]

    if is_unrestricted_user(user):
        available_roles = list(ROLE_CABINET_CONFIG.keys())
    else:
        available_roles = [role for role in ROLE_CABINET_CONFIG if role in user_roles]

    role_cards = []
    for role in available_roles:
        cfg = ROLE_CABINET_CONFIG[role]
        modules = _role_modules_for_user(user, role)
        if not modules and not is_unrestricted_user(user):
            continue
        role_cards.append(
            {
                "key": role,
                "title": cfg["title"],
                "summary": cfg["summary"],
                "capabilities": cfg["capabilities"],
                "modules": modules,
                "detail_url": reverse("frontend:role-cabinet-detail", kwargs={"role_key": role}),
            }
        )

    return render(
        request,
        "frontend/role_cabinets.html",
        {
            "role_cards": role_cards,
        },
    )


@login_required
def role_cabinet_detail(request, role_key: str):
    cfg = ROLE_CABINET_CONFIG.get(role_key)
    if not cfg:
        raise PermissionDenied

    if not is_unrestricted_user(request.user):
        user_roles = set(get_user_role_names(request.user))
        if role_key not in user_roles:
            raise PermissionDenied

    return render(
        request,
        "frontend/role_cabinet_detail.html",
        {
            "role_key": role_key,
            "role_title": cfg["title"],
            "role_summary": cfg["summary"],
            "role_capabilities": cfg["capabilities"],
            "modules": _role_modules_for_user(request.user, role_key),
        },
    )


def _scoped_clinical_documents(user):
    queryset = ClinicalDocument.objects.select_related(
        "pet",
        "visit",
        "visit__pet",
        "visit__owner",
        "lab_order",
        "lab_order__visit",
        "lab_order__visit__pet",
        "uploaded_by",
        "replaced_by",
        "storage_policy",
    )
    if is_unrestricted_user(user):
        return queryset

    visit_docs = restrict_queryset_for_user_scope(
        queryset=queryset.filter(visit__isnull=False),
        user=user,
        branch_field="visit__branch",
        cabinet_field="visit__cabinet",
        allow_unassigned=True,
    )
    lab_docs = restrict_queryset_for_user_scope(
        queryset=queryset.filter(lab_order__isnull=False),
        user=user,
        branch_field="lab_order__visit__branch",
        cabinet_field="lab_order__visit__cabinet",
        allow_unassigned=True,
    )
    pet_docs = queryset.filter(visit__isnull=True, lab_order__isnull=True)
    return queryset.filter(
        Q(id__in=visit_docs.values("id"))
        | Q(id__in=lab_docs.values("id"))
        | Q(id__in=pet_docs.values("id"))
    ).distinct()


def _scoped_generated_documents(user):
    queryset = GeneratedDocument.objects.select_related(
        "template",
        "visit",
        "visit__pet",
        "visit__owner",
        "owner",
        "pet",
        "lab_order",
        "lab_order__visit",
        "generated_by",
    )
    if is_unrestricted_user(user):
        return queryset

    visit_docs = restrict_queryset_for_user_scope(
        queryset=queryset.filter(visit__isnull=False),
        user=user,
        branch_field="visit__branch",
        cabinet_field="visit__cabinet",
        allow_unassigned=True,
    )
    lab_docs = restrict_queryset_for_user_scope(
        queryset=queryset.filter(lab_order__isnull=False),
        user=user,
        branch_field="lab_order__visit__branch",
        cabinet_field="lab_order__visit__cabinet",
        allow_unassigned=True,
    )
    detached_docs = queryset.filter(visit__isnull=True, lab_order__isnull=True)
    return queryset.filter(
        Q(id__in=visit_docs.values("id"))
        | Q(id__in=lab_docs.values("id"))
        | Q(id__in=detached_docs.values("id"))
    ).distinct()


@login_required
def documents_board(request):
    _ensure_any_perm(
        request.user,
        [
            "documents.view_clinicaldocument",
            "documents.view_generateddocument",
            "documents.view_documenttemplate",
        ],
    )

    scoped_visits_qs = restrict_queryset_for_user_scope(
        queryset=Visit.objects.select_related("pet", "owner", "branch", "cabinet"),
        user=request.user,
        branch_field="branch",
        cabinet_field="cabinet",
    )
    scoped_orders_qs = restrict_queryset_for_user_scope(
        queryset=LabOrder.objects.select_related("visit", "visit__pet", "visit__owner"),
        user=request.user,
        branch_field="visit__branch",
        cabinet_field="visit__cabinet",
    )
    scoped_docs_qs = _scoped_clinical_documents(request.user)
    scoped_generated_qs = _scoped_generated_documents(request.user)

    query = (request.GET.get("q") or request.POST.get("q") or "").strip()

    if request.method == "POST":
        action = request.POST.get("action")
        try:
            if action == "upload_document":
                _ensure_perm(request.user, "documents.add_clinicaldocument")
                uploaded_file = request.FILES.get("file")
                if uploaded_file is None:
                    raise ValidationError("Файл не выбран")

                target_kind = (request.POST.get("target_kind") or "").strip()
                target_visit = None
                target_pet = None
                target_lab_order = None
                if target_kind == "visit":
                    target_visit = get_object_or_404(
                        scoped_visits_qs, pk=request.POST.get("visit_id")
                    )
                elif target_kind == "pet":
                    _ensure_perm(request.user, "pets.view_pet")
                    target_pet = get_object_or_404(
                        Pet.objects.select_related("owner"), pk=request.POST.get("pet_id")
                    )
                elif target_kind == "lab_order":
                    target_lab_order = get_object_or_404(
                        scoped_orders_qs, pk=request.POST.get("lab_order_id")
                    )
                else:
                    raise ValidationError("Укажите сущность для привязки документа")

                storage_policy = None
                storage_policy_id = request.POST.get("storage_policy_id")
                if storage_policy_id:
                    storage_policy = get_object_or_404(
                        DocumentStoragePolicy.objects.filter(is_active=True),
                        pk=storage_policy_id,
                    )
                    max_size_bytes = storage_policy.max_file_size_mb * 1024 * 1024
                    if getattr(uploaded_file, "size", 0) > max_size_bytes:
                        limit_mb = storage_policy.max_file_size_mb
                        raise ValidationError(
                            f"Файл превышает лимит политики хранения: {limit_mb} MB"
                        )

                document = ClinicalDocument(
                    document_type=request.POST.get("document_type")
                    or ClinicalDocument.DocumentType.OTHER,
                    title=(request.POST.get("title") or "").strip(),
                    description=(request.POST.get("description") or "").strip(),
                    file=uploaded_file,
                    mime_type=(
                        request.POST.get("mime_type") or getattr(uploaded_file, "content_type", "")
                    ).strip(),
                    file_size_bytes=getattr(uploaded_file, "size", 0),
                    storage_policy=storage_policy,
                    pet=target_pet,
                    visit=target_visit,
                    lab_order=target_lab_order,
                    uploaded_by=request.user if request.user.is_authenticated else None,
                )
                document.full_clean()
                document.save()
                messages.success(request, f"Документ #{document.id} загружен.")

            elif action == "replace_document":
                _ensure_perm(request.user, "documents.change_clinicaldocument")
                current_doc = get_object_or_404(
                    scoped_docs_qs.filter(is_current=True),
                    pk=request.POST.get("document_id"),
                )
                replacement_file = request.FILES.get("file")
                if replacement_file is None:
                    raise ValidationError("Для версии документа нужен новый файл")

                replacement = ClinicalDocument(
                    document_type=current_doc.document_type,
                    title=(request.POST.get("title") or current_doc.title).strip(),
                    description=(
                        request.POST.get("description") or current_doc.description
                    ).strip(),
                    file=replacement_file,
                    mime_type=(
                        request.POST.get("mime_type")
                        or getattr(replacement_file, "content_type", "")
                        or current_doc.mime_type
                    ).strip(),
                    file_size_bytes=getattr(replacement_file, "size", 0),
                    storage_policy=current_doc.storage_policy,
                    pet=current_doc.pet,
                    visit=current_doc.visit,
                    lab_order=current_doc.lab_order,
                    uploaded_by=request.user if request.user.is_authenticated else None,
                )
                current_doc.replace_with(
                    new_document=replacement,
                    actor=request.user if request.user.is_authenticated else None,
                )
                replacement.full_clean()
                replacement.save()
                messages.success(request, f"Создана новая версия документа #{replacement.id}.")

            elif action == "generate_document":
                _ensure_perm(request.user, "documents.view_documenttemplate")
                template = get_object_or_404(
                    DocumentTemplate.objects.filter(is_active=True),
                    pk=request.POST.get("template_id"),
                )
                visit = None
                owner = None
                pet = None
                lab_order = None

                if request.POST.get("visit_id"):
                    visit = get_object_or_404(scoped_visits_qs, pk=request.POST.get("visit_id"))
                    owner = visit.owner
                    pet = visit.pet

                if request.POST.get("lab_order_id"):
                    lab_order = get_object_or_404(
                        scoped_orders_qs, pk=request.POST.get("lab_order_id")
                    )
                    if visit is None:
                        visit = lab_order.visit
                        owner = visit.owner
                        pet = visit.pet

                payload_raw = (request.POST.get("payload_json") or "").strip()
                payload_data = json.loads(payload_raw) if payload_raw else {}
                if not isinstance(payload_data, dict):
                    raise ValidationError("payload_json должен быть JSON-объектом")

                generated = generate_document_from_template(
                    template=template,
                    payload=payload_data,
                    filename_prefix=template.code.lower(),
                    generated_by=request.user if request.user.is_authenticated else None,
                    visit=visit,
                    owner=owner,
                    pet=pet,
                    lab_order=lab_order,
                )
                messages.success(request, f"Документ #{generated.id} сформирован.")
            else:
                messages.error(request, "Неизвестное действие")
        except (ValidationError, json.JSONDecodeError) as exc:
            detail = exc.messages[0] if hasattr(exc, "messages") else str(exc)
            messages.error(request, detail)
        return _redirect_with_query("frontend:documents-board", q=query)

    if query:
        scoped_docs_qs = scoped_docs_qs.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(document_type__icontains=query)
            | Q(pet__name__icontains=query)
            | Q(visit__pet__name__icontains=query)
            | Q(lab_order__visit__pet__name__icontains=query)
        )
        scoped_generated_qs = scoped_generated_qs.filter(
            Q(template__name__icontains=query)
            | Q(template__code__icontains=query)
            | Q(pet__name__icontains=query)
            | Q(visit__pet__name__icontains=query)
            | Q(lab_order__visit__pet__name__icontains=query)
        )

    return render(
        request,
        "frontend/documents_board.html",
        {
            "query": query,
            "documents": list(scoped_docs_qs.order_by("-created_at")[:80]),
            "generated_documents": list(scoped_generated_qs.order_by("-generated_at")[:80]),
            "can_upload_document": request.user.has_perm("documents.add_clinicaldocument"),
            "can_replace_document": request.user.has_perm("documents.change_clinicaldocument"),
            "can_generate_document": request.user.has_perm("documents.view_documenttemplate"),
            "document_types": list(ClinicalDocument.DocumentType.choices),
            "templates": list(
                DocumentTemplate.objects.filter(is_active=True).order_by("name")[:80]
            ),
            "storage_policies": list(
                DocumentStoragePolicy.objects.filter(is_active=True).order_by("name")
            ),
            "recent_visits": list(scoped_visits_qs.order_by("-created_at")[:60]),
            "recent_lab_orders": list(scoped_orders_qs.order_by("-ordered_at")[:60]),
            "pets_for_docs": list(Pet.objects.select_related("owner").order_by("-created_at")[:60])
            if request.user.has_perm("pets.view_pet")
            else [],
        },
    )
