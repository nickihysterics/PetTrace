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
