from __future__ import annotations

from collections import Counter
from datetime import date, datetime, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand
from django.db import connection, transaction
from django.utils import timezone

from apps.billing.models import Invoice, InvoiceLine, Payment, PaymentAdjustment, PriceItem
from apps.facilities.models import Branch, Cabinet
from apps.inventory.models import Batch, InventoryItem, StockMovement
from apps.labs.models import (
    ContainerLabel,
    LabOrder,
    LabResultValue,
    LabTest,
    Specimen,
    SpecimenEvent,
    SpecimenTube,
    Tube,
)
from apps.owners.models import ConsentDocument, Owner
from apps.pets.models import Pet
from apps.tasks.models import Notification, Task
from apps.visits.models import (
    Appointment,
    Diagnosis,
    Observation,
    Prescription,
    ProcedureOrder,
    Visit,
)

DEMO_MARKER = "[DEMO]"
DEMO_BULK_MARKER = "[DEMO-BULK]"
DEMO_OWNER_PHONE = "+79990000001"
DEMO_MICROCHIP = "900000000000001"
DEMO_USER_PASSWORD = "pettrace123"
DEMO_DATETIME = timezone.make_aware(datetime(2026, 2, 1, 10, 0))
DEMO_BULK_TUBE_CODE = "DEMO-BULK-EDTA-2ML"
DEMO_BULK_BATCH_LOT = "LOT-DEMO-BULK-EDTA-2026"
DEMO_BULK_ITEM_SKU = "DEMO-BULK-EDTA-2ML"


class Command(BaseCommand):
    help = "Заполняет базу согласованными демо-данными для PetTrace."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Удалить ранее созданные демо-данные перед заполнением.",
        )
        parser.add_argument(
            "--bulk-cases",
            type=int,
            default=0,
            help="Создать дополнительный крупный набор демо-данных (число кейсов).",
        )
        parser.add_argument(
            "--days",
            type=int,
            default=90,
            help="Распределить bulk-данные на указанное количество дней.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options["reset"]:
            self._reset_demo_data()

        created = Counter()
        bulk_cases = max(int(options.get("bulk_cases") or 0), 0)
        days = max(int(options.get("days") or 90), 1)

        users = self._seed_users(created)
        facilities = self._seed_facilities(created)
        owner = self._seed_owner(created)
        self._seed_consent(owner, created)
        pet = self._seed_pet(owner, created)

        visit = self._seed_visit(owner, pet, users, facilities, created)
        self._seed_appointment(owner, pet, visit, users, facilities, created)
        self._seed_medical_data(visit, users, created)

        lab_order = self._seed_labs(visit, users, created)
        self._seed_inventory(lab_order, users, created)

        invoice = self._seed_billing(visit, owner, created)
        self._seed_tasks_and_notifications(visit, lab_order, users, created)

        if bulk_cases:
            self._seed_bulk_demo_data(
                users=users,
                facilities=facilities,
                created=created,
                bulk_cases=bulk_cases,
                days=days,
            )

        self.stdout.write(self.style.SUCCESS("Демо-данные готовы."))
        self.stdout.write(
            (
                f"Owner #{owner.id}, Pet #{pet.id}, Visit #{visit.id}, "
                f"LabOrder #{lab_order.id}, Invoice #{invoice.id}"
            )
        )
        for entity, count in sorted(created.items()):
            self.stdout.write(f"  {entity}: +{count}")

    def _seed_users(self, created: Counter):
        User = get_user_model()
        specs = [
            {
                "email": "registrar@pettrace.local",
                "first_name": "Regina",
                "last_name": "Desk",
                "job_title": "Registrar",
                "group": "registrar",
            },
            {
                "email": "vet@pettrace.local",
                "first_name": "Victor",
                "last_name": "Doctor",
                "job_title": "Veterinarian",
                "group": "veterinarian",
            },
            {
                "email": "assistant@pettrace.local",
                "first_name": "Alice",
                "last_name": "Nurse",
                "job_title": "Assistant",
                "group": "assistant",
            },
            {
                "email": "lab@pettrace.local",
                "first_name": "Leo",
                "last_name": "Lab",
                "job_title": "Lab Technician",
                "group": "lab_technician",
            },
            {
                "email": "inventory@pettrace.local",
                "first_name": "Ira",
                "last_name": "Stock",
                "job_title": "Inventory Manager",
                "group": "inventory_manager",
            },
            {
                "email": "cashier@pettrace.local",
                "first_name": "Cas",
                "last_name": "Hanna",
                "job_title": "Cashier",
                "group": "cashier",
            },
        ]

        users = {}
        for spec in specs:
            user, is_new = User.objects.get_or_create(
                email=spec["email"],
                defaults={
                    "first_name": spec["first_name"],
                    "last_name": spec["last_name"],
                    "job_title": spec["job_title"],
                    "is_active": True,
                },
            )
            if is_new:
                user.set_password(DEMO_USER_PASSWORD)
                user.save(update_fields=["password"])
                created["users"] += 1
            elif not user.check_password(DEMO_USER_PASSWORD):
                user.set_password(DEMO_USER_PASSWORD)
                user.save(update_fields=["password"])

            dirty_fields = []
            for field in ["first_name", "last_name", "job_title", "is_active"]:
                value = spec[field] if field in spec else True
                if field == "is_active":
                    value = True
                if getattr(user, field) != value:
                    setattr(user, field, value)
                    dirty_fields.append(field)
            if dirty_fields:
                user.save(update_fields=dirty_fields + ["updated_at"])

            group = Group.objects.filter(name=spec["group"]).first()
            if group and not user.groups.filter(id=group.id).exists():
                user.groups.add(group)

            users[spec["group"]] = user

        return users

    def _seed_owner(self, created: Counter):
        owner = Owner.objects.filter(phone=DEMO_OWNER_PHONE).first()
        defaults = {
            "first_name": "Nikolay",
            "last_name": "Petrov",
            "email": "owner.demo@pettrace.local",
            "address": "Moscow, Demo Street 1",
            "notes": f"{DEMO_MARKER} Regular gastro follow-up patient.",
            "discount_percent": Decimal("5.00"),
            "is_blacklisted": False,
        }
        if owner is None:
            owner = Owner.objects.create(phone=DEMO_OWNER_PHONE, **defaults)
            created["owners"] += 1
        else:
            for field, value in defaults.items():
                setattr(owner, field, value)
            owner.save(update_fields=list(defaults.keys()) + ["updated_at"])
        return owner

    def _seed_facilities(self, created: Counter):
        branch, branch_created = Branch.objects.get_or_create(
            code="MAIN",
            defaults={
                "name": "Main branch",
                "is_active": True,
            },
        )
        if branch_created:
            created["branches"] += 1

        consult_cabinet, consult_created = Cabinet.objects.get_or_create(
            branch=branch,
            code="C101",
            defaults={
                "name": "Consult room",
                "cabinet_type": Cabinet.CabinetType.CONSULTATION,
                "capacity": 1,
                "is_active": True,
            },
        )
        if consult_created:
            created["cabinets"] += 1

        lab_cabinet, lab_created = Cabinet.objects.get_or_create(
            branch=branch,
            code="L201",
            defaults={
                "name": "Lab room",
                "cabinet_type": Cabinet.CabinetType.LAB,
                "capacity": 2,
                "is_active": True,
            },
        )
        if lab_created:
            created["cabinets"] += 1

        return {
            "branch": branch,
            "consult_cabinet": consult_cabinet,
            "lab_cabinet": lab_cabinet,
        }

    def _seed_consent(self, owner: Owner, created: Counter):
        consent, is_new = ConsentDocument.objects.get_or_create(
            owner=owner,
            consent_type=ConsentDocument.ConsentType.PERSONAL_DATA,
            defaults={
                "accepted_at": DEMO_DATETIME,
            },
        )
        if is_new:
            created["consents"] += 1
        elif consent.accepted_at != DEMO_DATETIME:
            consent.accepted_at = DEMO_DATETIME
            consent.revoked_at = None
            consent.save(update_fields=["accepted_at", "revoked_at", "updated_at"])

    def _seed_pet(self, owner: Owner, created: Counter):
        pet = Pet.objects.filter(microchip_id=DEMO_MICROCHIP).first()
        defaults = {
            "owner": owner,
            "name": "Milo",
            "species": Pet.Species.CAT,
            "breed": "British Shorthair",
            "sex": Pet.Sex.MALE,
            "birth_date": date(2021, 5, 20),
            "weight_kg": Decimal("4.80"),
            "allergies": "No known allergies",
            "vaccination_notes": "Core vaccines up to date",
            "insurance_number": "INS-DEMO-001",
            "status": Pet.PetStatus.ACTIVE,
        }
        if pet is None:
            pet = Pet.objects.create(microchip_id=DEMO_MICROCHIP, **defaults)
            created["pets"] += 1
        else:
            for field, value in defaults.items():
                setattr(pet, field, value)
            pet.save(update_fields=list(defaults.keys()) + ["updated_at"])
        return pet

    def _seed_visit(self, owner: Owner, pet: Pet, users: dict, facilities: dict, created: Counter):
        visit = Visit.objects.filter(
            pet=pet,
            owner=owner,
            chief_complaint=f"{DEMO_MARKER} Vomiting and low appetite",
        ).first()
        defaults = {
            "veterinarian": users["veterinarian"],
            "assistant": users["assistant"],
            "status": Visit.VisitStatus.IN_PROGRESS,
            "branch": facilities["branch"],
            "cabinet": facilities["consult_cabinet"],
            "room": "101",
            "scheduled_at": DEMO_DATETIME,
            "started_at": DEMO_DATETIME + timedelta(minutes=15),
            "chief_complaint": f"{DEMO_MARKER} Vomiting and low appetite",
            "anamnesis": "Symptoms started two days ago after diet change.",
            "physical_exam": "Mild dehydration, abdominal sensitivity.",
            "diagnosis_summary": "Acute gastroenteritis, moderate severity.",
            "recommendations": "Hydration, diet correction, follow-up in 24 hours.",
        }
        if visit is None:
            visit = Visit.objects.create(pet=pet, owner=owner, **defaults)
            created["visits"] += 1
        else:
            for field, value in defaults.items():
                setattr(visit, field, value)
            visit.save(update_fields=list(defaults.keys()) + ["updated_at"])
        return visit

    def _seed_medical_data(self, visit: Visit, users: dict, created: Counter):
        _, is_new = Diagnosis.objects.get_or_create(
            visit=visit,
            title="Acute gastroenteritis",
            defaults={
                "code": "K52",
                "description": "Likely diet-related gastrointestinal inflammation.",
                "is_primary": True,
            },
        )
        if is_new:
            created["diagnoses"] += 1

        _, is_new = Observation.objects.get_or_create(
            visit=visit,
            name="Body temperature",
            defaults={"value": "39.2", "unit": "C", "notes": "Slightly elevated"},
        )
        if is_new:
            created["observations"] += 1

        _, is_new = Prescription.objects.get_or_create(
            visit=visit,
            medication_name="Enterosorbent",
            defaults={
                "dosage": "1 sachet",
                "frequency": "BID",
                "duration_days": 3,
                "route": "oral",
                "warnings": "Give between meals",
            },
        )
        if is_new:
            created["prescriptions"] += 1

        _, is_new = ProcedureOrder.objects.get_or_create(
            visit=visit,
            name="IV fluid therapy",
            defaults={
                "instructions": "250 ml balanced solution over 90 minutes",
                "status": ProcedureOrder.ProcedureStatus.IN_PROGRESS,
                "performed_by": users["assistant"],
            },
        )
        if is_new:
            created["procedures"] += 1

    def _seed_appointment(
        self,
        owner: Owner,
        pet: Pet,
        visit: Visit,
        users: dict,
        facilities: dict,
        created: Counter,
    ):
        appointment, is_new = Appointment.objects.get_or_create(
            owner=owner,
            pet=pet,
            start_at=DEMO_DATETIME,
            defaults={
                "veterinarian": users["veterinarian"],
                "created_by": users["registrar"],
                "service_type": "Primary consultation",
                "branch": facilities["branch"],
                "cabinet": facilities["consult_cabinet"],
                "room": "101",
                "status": Appointment.AppointmentStatus.IN_ROOM,
                "duration_minutes": 30,
                "end_at": DEMO_DATETIME + timedelta(minutes=30),
                "queue_number": 1,
                "checked_in_at": DEMO_DATETIME + timedelta(minutes=5),
                "visit": visit,
                "notes": f"{DEMO_MARKER} Appointment linked to active visit",
            },
        )
        if is_new:
            created["appointments"] += 1
        else:
            appointment.veterinarian = users["veterinarian"]
            appointment.created_by = users["registrar"]
            appointment.service_type = "Primary consultation"
            appointment.branch = facilities["branch"]
            appointment.cabinet = facilities["consult_cabinet"]
            appointment.room = "101"
            appointment.status = Appointment.AppointmentStatus.IN_ROOM
            appointment.duration_minutes = 30
            appointment.end_at = DEMO_DATETIME + timedelta(minutes=30)
            appointment.queue_number = 1
            appointment.checked_in_at = DEMO_DATETIME + timedelta(minutes=5)
            appointment.visit = visit
            appointment.notes = f"{DEMO_MARKER} Appointment linked to active visit"
            appointment.save(
                update_fields=[
                    "veterinarian",
                    "created_by",
                    "service_type",
                    "branch",
                    "cabinet",
                    "room",
                    "status",
                    "duration_minutes",
                    "end_at",
                    "queue_number",
                    "checked_in_at",
                    "visit",
                    "notes",
                    "updated_at",
                ]
            )
