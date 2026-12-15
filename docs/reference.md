# Справочник приложения

## Маршруты

Пути относительно корня. Параметры в угловых скобках заменяются значениями. Стандартные страницы администрирования и отладочные маршруты опущены. Имена нужны для Django reverse().

Путь | Имя
---|---
`/` | `root`
`/login/` | `login`
`/logout/` | `logout`
`/home/` | `role-home`
`/home/<slug:role_key>/` | `role-home-detail`
`/dashboard/` | `dashboard`
`/owners/` | `owners-list`
`/owners/new/` | `owner-create`
`/pets/` | `pets-list`
`/pets/new/` | `pet-create`
`/appointments/` | `appointments-board`
`/appointments/new/` | `appointment-create`
`/visits/<int:visit_id>/` | `visit-detail`
`/labs/` | `labs-board`
`/cabinets/` | `role-cabinets`
`/cabinets/<slug:role_key>/` | `role-cabinet-detail`
`/documents/` | `documents-board`
`/hospitalization/` | `hospitalization-board`
`/mar/` | `mar-board`
`/finance/` | `finance-board`
`/health/` | `health-check`
`/health/metrics/` | `metrics`
`/api/schema/` | `schema`
`/api/docs/swagger/` | `swagger-ui`
`/api/docs/redoc/` | `redoc`
`/api/^common/settings/$` | `system-setting-list`
`/api/^common/settings\.(?P<format>[a-z0-9]+)/?$` | `system-setting-list`
`/api/^common/settings/(?P<pk>[^/.]+)/$` | `system-setting-detail`
`/api/^common/settings/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `system-setting-detail`
`/api/^common/feature-flags/$` | `feature-flag-list`
`/api/^common/feature-flags\.(?P<format>[a-z0-9]+)/?$` | `feature-flag-list`
`/api/^common/feature-flags/(?P<pk>[^/.]+)/$` | `feature-flag-detail`
`/api/^common/feature-flags/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `feature-flag-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/auth/login/` | `session-login`
`/api/auth/logout/` | `session-logout`
`/api/auth/me/` | `session-me`
`/api/auth/mfa/setup/` | `auth-mfa-setup`
`/api/auth/mfa/verify/` | `auth-mfa-verify`
`/api/auth/mfa/disable/` | `auth-mfa-disable`
`/api/^users/$` | `user-list`
`/api/^users\.(?P<format>[a-z0-9]+)/?$` | `user-list`
`/api/^users/(?P<pk>[^/.]+)/$` | `user-detail`
`/api/^users/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `user-detail`
`/api/^groups/$` | `group-list`
`/api/^groups\.(?P<format>[a-z0-9]+)/?$` | `group-list`
`/api/^groups/(?P<pk>[^/.]+)/$` | `group-detail`
`/api/^groups/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `group-detail`
`/api/^user-access-profiles/$` | `user-access-profile-list`
`/api/^user-access-profiles\.(?P<format>[a-z0-9]+)/?$` | `user-access-profile-list`
`/api/^user-access-profiles/(?P<pk>[^/.]+)/$` | `user-access-profile-detail`
`/api/^user-access-profiles/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `user-access-profile-detail`
`/api/^user-mfa-profiles/$` | `user-mfa-profile-list`
`/api/^user-mfa-profiles\.(?P<format>[a-z0-9]+)/?$` | `user-mfa-profile-list`
`/api/^user-mfa-profiles/(?P<pk>[^/.]+)/$` | `user-mfa-profile-detail`
`/api/^user-mfa-profiles/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `user-mfa-profile-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^organizations/$` | `organization-list`
`/api/^organizations\.(?P<format>[a-z0-9]+)/?$` | `organization-list`
`/api/^organizations/(?P<pk>[^/.]+)/$` | `organization-detail`
`/api/^organizations/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `organization-detail`
`/api/^branches/$` | `branch-list`
`/api/^branches\.(?P<format>[a-z0-9]+)/?$` | `branch-list`
`/api/^branches/(?P<pk>[^/.]+)/$` | `branch-detail`
`/api/^branches/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `branch-detail`
`/api/^cabinets/$` | `cabinet-list`
`/api/^cabinets\.(?P<format>[a-z0-9]+)/?$` | `cabinet-list`
`/api/^cabinets/(?P<pk>[^/.]+)/$` | `cabinet-detail`
`/api/^cabinets/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `cabinet-detail`
`/api/^equipment-types/$` | `equipment-type-list`
`/api/^equipment-types\.(?P<format>[a-z0-9]+)/?$` | `equipment-type-list`
`/api/^equipment-types/(?P<pk>[^/.]+)/$` | `equipment-type-detail`
`/api/^equipment-types/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `equipment-type-detail`
`/api/^equipment/$` | `equipment-list`
`/api/^equipment\.(?P<format>[a-z0-9]+)/?$` | `equipment-list`
`/api/^equipment/(?P<pk>[^/.]+)/$` | `equipment-detail`
`/api/^equipment/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `equipment-detail`
`/api/^services/$` | `service-list`
`/api/^services\.(?P<format>[a-z0-9]+)/?$` | `service-list`
`/api/^services/(?P<pk>[^/.]+)/$` | `service-detail`
`/api/^services/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `service-detail`
`/api/^service-requirements/$` | `service-requirement-list`
`/api/^service-requirements\.(?P<format>[a-z0-9]+)/?$` | `service-requirement-list`
`/api/^service-requirements/(?P<pk>[^/.]+)/$` | `service-requirement-detail`
`/api/^service-requirements/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `service-requirement-detail`
`/api/^service-requirement-equipment/$` | `service-requirement-equipment-list`
`/api/^service-requirement-equipment\.(?P<format>[a-z0-9]+)/?$` | `service-requirement-equipment-list`
`/api/^service-requirement-equipment/(?P<pk>[^/.]+)/$` | `service-requirement-equipment-detail`
`/api/^service-requirement-equipment/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `service-requirement-equipment-detail`
`/api/^hospital-wards/$` | `hospital-ward-list`
`/api/^hospital-wards\.(?P<format>[a-z0-9]+)/?$` | `hospital-ward-list`
`/api/^hospital-wards/(?P<pk>[^/.]+)/$` | `hospital-ward-detail`
`/api/^hospital-wards/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `hospital-ward-detail`
`/api/^hospital-beds/$` | `hospital-bed-list`
`/api/^hospital-beds\.(?P<format>[a-z0-9]+)/?$` | `hospital-bed-list`
`/api/^hospital-beds/(?P<pk>[^/.]+)/$` | `hospital-bed-detail`
`/api/^hospital-beds/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `hospital-bed-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^owners/$` | `owner-list`
`/api/^owners\.(?P<format>[a-z0-9]+)/?$` | `owner-list`
`/api/^owners/(?P<pk>[^/.]+)/$` | `owner-detail`
`/api/^owners/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `owner-detail`
`/api/^consents/$` | `consent-list`
`/api/^consents\.(?P<format>[a-z0-9]+)/?$` | `consent-list`
`/api/^consents/(?P<pk>[^/.]+)/$` | `consent-detail`
`/api/^consents/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `consent-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^pets/$` | `pet-list`
`/api/^pets\.(?P<format>[a-z0-9]+)/?$` | `pet-list`
`/api/^pets/resolve-qr/$` | `pet-resolve-qr`
`/api/^pets/resolve-qr\.(?P<format>[a-z0-9]+)/?$` | `pet-resolve-qr`
`/api/^pets/(?P<pk>[^/.]+)/$` | `pet-detail`
`/api/^pets/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `pet-detail`
`/api/^attachments/$` | `pet-attachment-list`
`/api/^attachments\.(?P<format>[a-z0-9]+)/?$` | `pet-attachment-list`
`/api/^attachments/(?P<pk>[^/.]+)/$` | `pet-attachment-detail`
`/api/^attachments/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `pet-attachment-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^crm/tags/$` | `crm-tag-list`
`/api/^crm/tags\.(?P<format>[a-z0-9]+)/?$` | `crm-tag-list`
`/api/^crm/tags/(?P<pk>[^/.]+)/$` | `crm-tag-detail`
`/api/^crm/tags/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `crm-tag-detail`
`/api/^crm/tag-assignments/$` | `crm-tag-assignment-list`
`/api/^crm/tag-assignments\.(?P<format>[a-z0-9]+)/?$` | `crm-tag-assignment-list`
`/api/^crm/tag-assignments/(?P<pk>[^/.]+)/$` | `crm-tag-assignment-detail`
`/api/^crm/tag-assignments/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `crm-tag-assignment-detail`
`/api/^crm/communications/$` | `crm-communication-list`
`/api/^crm/communications\.(?P<format>[a-z0-9]+)/?$` | `crm-communication-list`
`/api/^crm/communications/dispatch-due/$` | `crm-communication-dispatch-due`
`/api/^crm/communications/dispatch-due\.(?P<format>[a-z0-9]+)/?$` | `crm-communication-dispatch-due`
`/api/^crm/communications/(?P<pk>[^/.]+)/$` | `crm-communication-detail`
`/api/^crm/communications/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `crm-communication-detail`
`/api/^crm/communications/(?P<pk>[^/.]+)/dispatch/$` | `crm-communication-dispatch-single`
`/api/^crm/communications/(?P<pk>[^/.]+)/dispatch\.(?P<format>[a-z0-9]+)/?$` | `crm-communication-dispatch-single`
`/api/^crm/reminders/$` | `crm-reminder-list`
`/api/^crm/reminders\.(?P<format>[a-z0-9]+)/?$` | `crm-reminder-list`
`/api/^crm/reminders/(?P<pk>[^/.]+)/$` | `crm-reminder-detail`
`/api/^crm/reminders/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `crm-reminder-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^appointments/$` | `appointment-list`
`/api/^appointments\.(?P<format>[a-z0-9]+)/?$` | `appointment-list`
`/api/^appointments/(?P<pk>[^/.]+)/$` | `appointment-detail`
`/api/^appointments/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `appointment-detail`
`/api/^appointments/(?P<pk>[^/.]+)/check-in/$` | `appointment-check-in`
`/api/^appointments/(?P<pk>[^/.]+)/check-in\.(?P<format>[a-z0-9]+)/?$` | `appointment-check-in`
`/api/^appointments/(?P<pk>[^/.]+)/complete/$` | `appointment-complete`
`/api/^appointments/(?P<pk>[^/.]+)/complete\.(?P<format>[a-z0-9]+)/?$` | `appointment-complete`
`/api/^appointments/(?P<pk>[^/.]+)/start-visit/$` | `appointment-start-visit`
`/api/^appointments/(?P<pk>[^/.]+)/start-visit\.(?P<format>[a-z0-9]+)/?$` | `appointment-start-visit`
`/api/^appointments/(?P<pk>[^/.]+)/transition/$` | `appointment-transition`
`/api/^appointments/(?P<pk>[^/.]+)/transition\.(?P<format>[a-z0-9]+)/?$` | `appointment-transition`
`/api/^encounters/$` | `visit-list`
`/api/^encounters\.(?P<format>[a-z0-9]+)/?$` | `visit-list`
`/api/^encounters/(?P<pk>[^/.]+)/$` | `visit-detail`
`/api/^encounters/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `visit-detail`
`/api/^encounters/(?P<pk>[^/.]+)/transition/$` | `visit-transition`
`/api/^encounters/(?P<pk>[^/.]+)/transition\.(?P<format>[a-z0-9]+)/?$` | `visit-transition`
`/api/^visit-events/$` | `visit-event-list`
`/api/^visit-events\.(?P<format>[a-z0-9]+)/?$` | `visit-event-list`
`/api/^visit-events/(?P<pk>[^/.]+)/$` | `visit-event-detail`
`/api/^visit-events/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `visit-event-detail`
`/api/^hospitalizations/$` | `hospitalization-list`
`/api/^hospitalizations\.(?P<format>[a-z0-9]+)/?$` | `hospitalization-list`
`/api/^hospitalizations/(?P<pk>[^/.]+)/$` | `hospitalization-detail`
`/api/^hospitalizations/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `hospitalization-detail`
`/api/^hospitalizations/(?P<pk>[^/.]+)/assign-bed/$` | `hospitalization-assign-bed`
`/api/^hospitalizations/(?P<pk>[^/.]+)/assign-bed\.(?P<format>[a-z0-9]+)/?$` | `hospitalization-assign-bed`
`/api/^hospitalizations/(?P<pk>[^/.]+)/transition/$` | `hospitalization-transition`
`/api/^hospitalizations/(?P<pk>[^/.]+)/transition\.(?P<format>[a-z0-9]+)/?$` | `hospitalization-transition`
`/api/^diagnoses/$` | `diagnosis-list`
`/api/^diagnoses\.(?P<format>[a-z0-9]+)/?$` | `diagnosis-list`
`/api/^diagnoses/(?P<pk>[^/.]+)/$` | `diagnosis-detail`
`/api/^diagnoses/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `diagnosis-detail`
`/api/^observations/$` | `observation-list`
`/api/^observations\.(?P<format>[a-z0-9]+)/?$` | `observation-list`
`/api/^observations/(?P<pk>[^/.]+)/$` | `observation-detail`
`/api/^observations/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `observation-detail`
`/api/^prescriptions/$` | `prescription-list`
`/api/^prescriptions\.(?P<format>[a-z0-9]+)/?$` | `prescription-list`
`/api/^prescriptions/(?P<pk>[^/.]+)/$` | `prescription-detail`
`/api/^prescriptions/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `prescription-detail`
`/api/^medication-administrations/$` | `medication-administration-list`
`/api/^medication-administrations\.(?P<format>[a-z0-9]+)/?$` | `medication-administration-list`
`/api/^medication-administrations/(?P<pk>[^/.]+)/$` | `medication-administration-detail`
`/api/^medication-administrations/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `medication-administration-detail`
`/api/^medication-administrations/(?P<pk>[^/.]+)/mark-canceled/$` | `medication-administration-mark-canceled`
`/api/^medication-administrations/(?P<pk>[^/.]+)/mark-canceled\.(?P<format>[a-z0-9]+)/?$` | `medication-administration-mark-canceled`
`/api/^medication-administrations/(?P<pk>[^/.]+)/mark-given/$` | `medication-administration-mark-given`
`/api/^medication-administrations/(?P<pk>[^/.]+)/mark-given\.(?P<format>[a-z0-9]+)/?$` | `medication-administration-mark-given`
`/api/^medication-administrations/(?P<pk>[^/.]+)/mark-skipped/$` | `medication-administration-mark-skipped`
`/api/^medication-administrations/(?P<pk>[^/.]+)/mark-skipped\.(?P<format>[a-z0-9]+)/?$` | `medication-administration-mark-skipped`
`/api/^procedures/$` | `procedure-order-list`
`/api/^procedures\.(?P<format>[a-z0-9]+)/?$` | `procedure-order-list`
`/api/^procedures/(?P<pk>[^/.]+)/$` | `procedure-order-detail`
`/api/^procedures/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `procedure-order-detail`
`/api/^hospital-bed-stays/$` | `hospital-bed-stay-list`
`/api/^hospital-bed-stays\.(?P<format>[a-z0-9]+)/?$` | `hospital-bed-stay-list`
`/api/^hospital-bed-stays/(?P<pk>[^/.]+)/$` | `hospital-bed-stay-detail`
`/api/^hospital-bed-stays/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `hospital-bed-stay-detail`
`/api/^hospital-vitals/$` | `hospital-vital-list`
`/api/^hospital-vitals\.(?P<format>[a-z0-9]+)/?$` | `hospital-vital-list`
`/api/^hospital-vitals/(?P<pk>[^/.]+)/$` | `hospital-vital-detail`
`/api/^hospital-vitals/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `hospital-vital-detail`
`/api/^hospital-procedure-plans/$` | `hospital-procedure-plan-list`
`/api/^hospital-procedure-plans\.(?P<format>[a-z0-9]+)/?$` | `hospital-procedure-plan-list`
`/api/^hospital-procedure-plans/(?P<pk>[^/.]+)/$` | `hospital-procedure-plan-detail`
`/api/^hospital-procedure-plans/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `hospital-procedure-plan-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^clinical/protocols/$` | `clinical-protocol-list`
`/api/^clinical/protocols\.(?P<format>[a-z0-9]+)/?$` | `clinical-protocol-list`
`/api/^clinical/protocols/(?P<pk>[^/.]+)/$` | `clinical-protocol-detail`
`/api/^clinical/protocols/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `clinical-protocol-detail`
`/api/^clinical/protocols/(?P<pk>[^/.]+)/apply/$` | `clinical-protocol-apply`
`/api/^clinical/protocols/(?P<pk>[^/.]+)/apply\.(?P<format>[a-z0-9]+)/?$` | `clinical-protocol-apply`
`/api/^clinical/diagnosis-catalog/$` | `diagnosis-catalog-list`
`/api/^clinical/diagnosis-catalog\.(?P<format>[a-z0-9]+)/?$` | `diagnosis-catalog-list`
`/api/^clinical/diagnosis-catalog/(?P<pk>[^/.]+)/$` | `diagnosis-catalog-detail`
`/api/^clinical/diagnosis-catalog/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `diagnosis-catalog-detail`
`/api/^clinical/symptom-catalog/$` | `symptom-catalog-list`
`/api/^clinical/symptom-catalog\.(?P<format>[a-z0-9]+)/?$` | `symptom-catalog-list`
`/api/^clinical/symptom-catalog/(?P<pk>[^/.]+)/$` | `symptom-catalog-detail`
`/api/^clinical/symptom-catalog/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `symptom-catalog-detail`
`/api/^clinical/protocol-medications/$` | `protocol-medication-list`
`/api/^clinical/protocol-medications\.(?P<format>[a-z0-9]+)/?$` | `protocol-medication-list`
`/api/^clinical/protocol-medications/(?P<pk>[^/.]+)/$` | `protocol-medication-detail`
`/api/^clinical/protocol-medications/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `protocol-medication-detail`
`/api/^clinical/protocol-procedures/$` | `protocol-procedure-list`
`/api/^clinical/protocol-procedures\.(?P<format>[a-z0-9]+)/?$` | `protocol-procedure-list`
`/api/^clinical/protocol-procedures/(?P<pk>[^/.]+)/$` | `protocol-procedure-detail`
`/api/^clinical/protocol-procedures/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `protocol-procedure-detail`
`/api/^clinical/contraindications/$` | `contraindication-rule-list`
`/api/^clinical/contraindications\.(?P<format>[a-z0-9]+)/?$` | `contraindication-rule-list`
`/api/^clinical/contraindications/(?P<pk>[^/.]+)/$` | `contraindication-rule-detail`
`/api/^clinical/contraindications/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `contraindication-rule-detail`
`/api/^clinical/alerts/$` | `clinical-alert-list`
`/api/^clinical/alerts\.(?P<format>[a-z0-9]+)/?$` | `clinical-alert-list`
`/api/^clinical/alerts/(?P<pk>[^/.]+)/$` | `clinical-alert-detail`
`/api/^clinical/alerts/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `clinical-alert-detail`
`/api/^clinical/alerts/(?P<pk>[^/.]+)/resolve/$` | `clinical-alert-resolve`
`/api/^clinical/alerts/(?P<pk>[^/.]+)/resolve\.(?P<format>[a-z0-9]+)/?$` | `clinical-alert-resolve`
`/api/^clinical/checklist-templates/$` | `checklist-template-list`
`/api/^clinical/checklist-templates\.(?P<format>[a-z0-9]+)/?$` | `checklist-template-list`
`/api/^clinical/checklist-templates/(?P<pk>[^/.]+)/$` | `checklist-template-detail`
`/api/^clinical/checklist-templates/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `checklist-template-detail`
`/api/^clinical/checklist-template-items/$` | `checklist-template-item-list`
`/api/^clinical/checklist-template-items\.(?P<format>[a-z0-9]+)/?$` | `checklist-template-item-list`
`/api/^clinical/checklist-template-items/(?P<pk>[^/.]+)/$` | `checklist-template-item-detail`
`/api/^clinical/checklist-template-items/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `checklist-template-item-detail`
`/api/^clinical/checklists/$` | `procedure-checklist-list`
`/api/^clinical/checklists\.(?P<format>[a-z0-9]+)/?$` | `procedure-checklist-list`
`/api/^clinical/checklists/create-from-template/$` | `procedure-checklist-create-from-template`
`/api/^clinical/checklists/create-from-template\.(?P<format>[a-z0-9]+)/?$` | `procedure-checklist-create-from-template`
`/api/^clinical/checklists/(?P<pk>[^/.]+)/$` | `procedure-checklist-detail`
`/api/^clinical/checklists/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `procedure-checklist-detail`
`/api/^clinical/checklists/(?P<pk>[^/.]+)/complete-item/$` | `procedure-checklist-complete-item`
`/api/^clinical/checklists/(?P<pk>[^/.]+)/complete-item\.(?P<format>[a-z0-9]+)/?$` | `procedure-checklist-complete-item`
`/api/^clinical/checklist-items/$` | `procedure-checklist-item-list`
`/api/^clinical/checklist-items\.(?P<format>[a-z0-9]+)/?$` | `procedure-checklist-item-list`
`/api/^clinical/checklist-items/(?P<pk>[^/.]+)/$` | `procedure-checklist-item-detail`
`/api/^clinical/checklist-items/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `procedure-checklist-item-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/clinical/dose-calc/` | `clinical-dose-calc`
`/api/^orders/$` | `lab-order-list`
`/api/^orders\.(?P<format>[a-z0-9]+)/?$` | `lab-order-list`
`/api/^orders/(?P<pk>[^/.]+)/$` | `lab-order-detail`
`/api/^orders/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `lab-order-detail`
`/api/^orders/(?P<pk>[^/.]+)/import-results-csv/$` | `lab-order-import-results-csv`
`/api/^orders/(?P<pk>[^/.]+)/import-results-csv\.(?P<format>[a-z0-9]+)/?$` | `lab-order-import-results-csv`
`/api/^orders/(?P<pk>[^/.]+)/transition/$` | `lab-order-transition`
`/api/^orders/(?P<pk>[^/.]+)/transition\.(?P<format>[a-z0-9]+)/?$` | `lab-order-transition`
`/api/^tests/$` | `lab-test-list`
`/api/^tests\.(?P<format>[a-z0-9]+)/?$` | `lab-test-list`
`/api/^tests/(?P<pk>[^/.]+)/$` | `lab-test-detail`
`/api/^tests/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `lab-test-detail`
`/api/^specimens/$` | `specimen-list`
`/api/^specimens\.(?P<format>[a-z0-9]+)/?$` | `specimen-list`
`/api/^specimens/(?P<pk>[^/.]+)/$` | `specimen-detail`
`/api/^specimens/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `specimen-detail`
`/api/^specimens/(?P<pk>[^/.]+)/mark-collected/$` | `specimen-mark-collected`
`/api/^specimens/(?P<pk>[^/.]+)/mark-collected\.(?P<format>[a-z0-9]+)/?$` | `specimen-mark-collected`
`/api/^specimens/(?P<pk>[^/.]+)/request-recollection/$` | `specimen-request-recollection`
`/api/^specimens/(?P<pk>[^/.]+)/request-recollection\.(?P<format>[a-z0-9]+)/?$` | `specimen-request-recollection`
`/api/^specimens/(?P<pk>[^/.]+)/transition/$` | `specimen-transition`
`/api/^specimens/(?P<pk>[^/.]+)/transition\.(?P<format>[a-z0-9]+)/?$` | `specimen-transition`
`/api/^tubes/$` | `tube-list`
`/api/^tubes\.(?P<format>[a-z0-9]+)/?$` | `tube-list`
`/api/^tubes/(?P<pk>[^/.]+)/$` | `tube-detail`
`/api/^tubes/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `tube-detail`
`/api/^specimen-tubes/$` | `specimen-tube-list`
`/api/^specimen-tubes\.(?P<format>[a-z0-9]+)/?$` | `specimen-tube-list`
`/api/^specimen-tubes/(?P<pk>[^/.]+)/$` | `specimen-tube-detail`
`/api/^specimen-tubes/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `specimen-tube-detail`
`/api/^labels/$` | `container-label-list`
`/api/^labels\.(?P<format>[a-z0-9]+)/?$` | `container-label-list`
`/api/^labels/(?P<pk>[^/.]+)/$` | `container-label-detail`
`/api/^labels/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `container-label-detail`
`/api/^events/$` | `specimen-event-list`
`/api/^events\.(?P<format>[a-z0-9]+)/?$` | `specimen-event-list`
`/api/^events/(?P<pk>[^/.]+)/$` | `specimen-event-detail`
`/api/^events/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `specimen-event-detail`
`/api/^recollections/$` | `specimen-recollection-list`
`/api/^recollections\.(?P<format>[a-z0-9]+)/?$` | `specimen-recollection-list`
`/api/^recollections/(?P<pk>[^/.]+)/$` | `specimen-recollection-detail`
`/api/^recollections/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `specimen-recollection-detail`
`/api/^parameter-references/$` | `lab-parameter-reference-list`
`/api/^parameter-references\.(?P<format>[a-z0-9]+)/?$` | `lab-parameter-reference-list`
`/api/^parameter-references/(?P<pk>[^/.]+)/$` | `lab-parameter-reference-detail`
`/api/^parameter-references/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `lab-parameter-reference-detail`
`/api/^results/$` | `lab-result-list`
`/api/^results\.(?P<format>[a-z0-9]+)/?$` | `lab-result-list`
`/api/^results/(?P<pk>[^/.]+)/$` | `lab-result-detail`
`/api/^results/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `lab-result-detail`
`/api/^results/(?P<pk>[^/.]+)/approve/$` | `lab-result-approve`
`/api/^results/(?P<pk>[^/.]+)/approve\.(?P<format>[a-z0-9]+)/?$` | `lab-result-approve`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^items/$` | `inventory-item-list`
`/api/^items\.(?P<format>[a-z0-9]+)/?$` | `inventory-item-list`
`/api/^items/(?P<pk>[^/.]+)/$` | `inventory-item-detail`
`/api/^items/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `inventory-item-detail`
`/api/^items/(?P<pk>[^/.]+)/write-off/$` | `inventory-item-write-off`
`/api/^items/(?P<pk>[^/.]+)/write-off\.(?P<format>[a-z0-9]+)/?$` | `inventory-item-write-off`
`/api/^batches/$` | `inventory-batch-list`
`/api/^batches\.(?P<format>[a-z0-9]+)/?$` | `inventory-batch-list`
`/api/^batches/(?P<pk>[^/.]+)/$` | `inventory-batch-detail`
`/api/^batches/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `inventory-batch-detail`
`/api/^movements/$` | `stock-movement-list`
`/api/^movements\.(?P<format>[a-z0-9]+)/?$` | `stock-movement-list`
`/api/^movements/(?P<pk>[^/.]+)/$` | `stock-movement-detail`
`/api/^movements/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `stock-movement-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^price-items/$` | `price-item-list`
`/api/^price-items\.(?P<format>[a-z0-9]+)/?$` | `price-item-list`
`/api/^price-items/(?P<pk>[^/.]+)/$` | `price-item-detail`
`/api/^price-items/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `price-item-detail`
`/api/^discount-rules/$` | `discount-rule-list`
`/api/^discount-rules\.(?P<format>[a-z0-9]+)/?$` | `discount-rule-list`
`/api/^discount-rules/(?P<pk>[^/.]+)/$` | `discount-rule-detail`
`/api/^discount-rules/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `discount-rule-detail`
`/api/^invoices/$` | `invoice-list`
`/api/^invoices\.(?P<format>[a-z0-9]+)/?$` | `invoice-list`
`/api/^invoices/(?P<pk>[^/.]+)/$` | `invoice-detail`
`/api/^invoices/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `invoice-detail`
`/api/^invoices/(?P<pk>[^/.]+)/apply-discount/$` | `invoice-apply-discount`
`/api/^invoices/(?P<pk>[^/.]+)/apply-discount\.(?P<format>[a-z0-9]+)/?$` | `invoice-apply-discount`
`/api/^invoices/(?P<pk>[^/.]+)/form/$` | `invoice-form`
`/api/^invoices/(?P<pk>[^/.]+)/form\.(?P<format>[a-z0-9]+)/?$` | `invoice-form`
`/api/^invoices/(?P<pk>[^/.]+)/issue/$` | `invoice-issue`
`/api/^invoices/(?P<pk>[^/.]+)/issue\.(?P<format>[a-z0-9]+)/?$` | `invoice-issue`
`/api/^invoices/(?P<pk>[^/.]+)/pay/$` | `invoice-pay`
`/api/^invoices/(?P<pk>[^/.]+)/pay\.(?P<format>[a-z0-9]+)/?$` | `invoice-pay`
`/api/^invoices/(?P<pk>[^/.]+)/post/$` | `invoice-post-invoice`
`/api/^invoices/(?P<pk>[^/.]+)/post\.(?P<format>[a-z0-9]+)/?$` | `invoice-post-invoice`
`/api/^invoices/(?P<pk>[^/.]+)/recalculate/$` | `invoice-recalculate`
`/api/^invoices/(?P<pk>[^/.]+)/recalculate\.(?P<format>[a-z0-9]+)/?$` | `invoice-recalculate`
`/api/^invoice-lines/$` | `invoice-line-list`
`/api/^invoice-lines\.(?P<format>[a-z0-9]+)/?$` | `invoice-line-list`
`/api/^invoice-lines/(?P<pk>[^/.]+)/$` | `invoice-line-detail`
`/api/^invoice-lines/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `invoice-line-detail`
`/api/^invoice-lines/(?P<pk>[^/.]+)/void/$` | `invoice-line-void`
`/api/^invoice-lines/(?P<pk>[^/.]+)/void\.(?P<format>[a-z0-9]+)/?$` | `invoice-line-void`
`/api/^payments/$` | `payment-list`
`/api/^payments\.(?P<format>[a-z0-9]+)/?$` | `payment-list`
`/api/^payments/(?P<pk>[^/.]+)/$` | `payment-detail`
`/api/^payments/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `payment-detail`
`/api/^payments/(?P<pk>[^/.]+)/adjust/$` | `payment-adjust`
`/api/^payments/(?P<pk>[^/.]+)/adjust\.(?P<format>[a-z0-9]+)/?$` | `payment-adjust`
`/api/^payment-adjustments/$` | `payment-adjustment-list`
`/api/^payment-adjustments\.(?P<format>[a-z0-9]+)/?$` | `payment-adjustment-list`
`/api/^payment-adjustments/(?P<pk>[^/.]+)/$` | `payment-adjustment-detail`
`/api/^payment-adjustments/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `payment-adjustment-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^documents/storage-policies/$` | `document-storage-policy-list`
`/api/^documents/storage-policies\.(?P<format>[a-z0-9]+)/?$` | `document-storage-policy-list`
`/api/^documents/storage-policies/(?P<pk>[^/.]+)/$` | `document-storage-policy-detail`
`/api/^documents/storage-policies/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `document-storage-policy-detail`
`/api/^documents/clinical/$` | `clinical-document-list`
`/api/^documents/clinical\.(?P<format>[a-z0-9]+)/?$` | `clinical-document-list`
`/api/^documents/clinical/(?P<pk>[^/.]+)/$` | `clinical-document-detail`
`/api/^documents/clinical/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `clinical-document-detail`
`/api/^documents/clinical/(?P<pk>[^/.]+)/replace/$` | `clinical-document-replace`
`/api/^documents/clinical/(?P<pk>[^/.]+)/replace\.(?P<format>[a-z0-9]+)/?$` | `clinical-document-replace`
`/api/^documents/templates/$` | `document-template-list`
`/api/^documents/templates\.(?P<format>[a-z0-9]+)/?$` | `document-template-list`
`/api/^documents/templates/(?P<pk>[^/.]+)/$` | `document-template-detail`
`/api/^documents/templates/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `document-template-detail`
`/api/^documents/templates/(?P<pk>[^/.]+)/generate/$` | `document-template-generate`
`/api/^documents/templates/(?P<pk>[^/.]+)/generate\.(?P<format>[a-z0-9]+)/?$` | `document-template-generate`
`/api/^documents/generated/$` | `generated-document-list`
`/api/^documents/generated\.(?P<format>[a-z0-9]+)/?$` | `generated-document-list`
`/api/^documents/generated/(?P<pk>[^/.]+)/$` | `generated-document-detail`
`/api/^documents/generated/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `generated-document-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^tasks/$` | `task-list`
`/api/^tasks\.(?P<format>[a-z0-9]+)/?$` | `task-list`
`/api/^tasks/(?P<pk>[^/.]+)/$` | `task-detail`
`/api/^tasks/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `task-detail`
`/api/^tasks/(?P<pk>[^/.]+)/complete/$` | `task-complete`
`/api/^tasks/(?P<pk>[^/.]+)/complete\.(?P<format>[a-z0-9]+)/?$` | `task-complete`
`/api/^notifications/$` | `notification-list`
`/api/^notifications\.(?P<format>[a-z0-9]+)/?$` | `notification-list`
`/api/^notifications/(?P<pk>[^/.]+)/$` | `notification-detail`
`/api/^notifications/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `notification-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/^logs/$` | `audit-log-list`
`/api/^logs\.(?P<format>[a-z0-9]+)/?$` | `audit-log-list`
`/api/^logs/(?P<pk>[^/.]+)/$` | `audit-log-detail`
`/api/^logs/(?P<pk>[^/.]+)\.(?P<format>[a-z0-9]+)/?$` | `audit-log-detail`
`/api/` | `api-root`
`/api/<drf_format_suffix:format>` | `api-root`
`/api/reports/labs/turnaround/` | `report-lab-turnaround`
`/api/reports/inventory/tube-usage/` | `report-inventory-tube-usage`
`/api/reports/appointments/operations/` | `report-appointments-operations`
`/api/reports/finance/summary/` | `report-finance-summary`

## Модель данных

Указаны поля ORM. Стрелка обозначает связанную модель, знак вопроса допускает NULL.

### common.SystemSetting

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`key` | CharField
`value_type` | CharField
`value_text` | TextField
`value_json` | JSONField
`description` | CharField
`is_active` | BooleanField

### common.FeatureFlag

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`description` | CharField
`enabled` | BooleanField

### users.User

Поле | Тип и связь
---|---
`id` | BigAutoField
`password` | CharField
`last_login` | DateTimeField?
`is_superuser` | BooleanField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`email` | CharField
`first_name` | CharField
`last_name` | CharField
`phone` | CharField
`job_title` | CharField
`is_staff` | BooleanField
`is_active` | BooleanField
`date_joined` | DateTimeField
`groups` | ManyToManyField → auth.Group
`user_permissions` | ManyToManyField → auth.Permission

### users.UserAccessProfile

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`user` | OneToOneField → users.User
`home_branch` | ForeignKey? → facilities.Branch
`limit_to_assigned_cabinets` | BooleanField
`notes` | TextField
`allowed_branches` | ManyToManyField → facilities.Branch
`allowed_cabinets` | ManyToManyField → facilities.Cabinet

### users.UserMFAProfile

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`user` | OneToOneField → users.User
`secret_key` | CharField
`is_enabled` | BooleanField
`backup_codes` | JSONField

### facilities.Organization

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`is_active` | BooleanField

### facilities.Branch

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`organization` | ForeignKey? → facilities.Organization
`code` | CharField
`name` | CharField
`address` | CharField
`phone` | CharField
`is_active` | BooleanField

### facilities.Cabinet

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`branch` | ForeignKey → facilities.Branch
`code` | CharField
`name` | CharField
`cabinet_type` | CharField
`capacity` | PositiveIntegerField
`is_active` | BooleanField

### facilities.EquipmentType

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`description` | TextField
`is_active` | BooleanField

### facilities.Equipment

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`branch` | ForeignKey → facilities.Branch
`cabinet` | ForeignKey? → facilities.Cabinet
`equipment_type` | ForeignKey → facilities.EquipmentType
`code` | CharField
`name` | CharField
`status` | CharField
`is_active` | BooleanField
`last_maintenance_at` | DateTimeField?
`next_maintenance_due_at` | DateTimeField?

### facilities.ServiceRequirement

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`service` | OneToOneField? → facilities.Service
`service_type` | CharField
`description` | CharField
`required_cabinet_type` | CharField
`default_duration_minutes` | PositiveIntegerField
`is_active` | BooleanField

### facilities.Service

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`category` | CharField
`description` | TextField
`default_duration_minutes` | PositiveIntegerField
`price_item` | ForeignKey? → billing.PriceItem
`is_active` | BooleanField

### facilities.ServiceRequirementEquipment

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`requirement` | ForeignKey → facilities.ServiceRequirement
`equipment_type` | ForeignKey → facilities.EquipmentType
`quantity` | PositiveIntegerField

### facilities.HospitalWard

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`branch` | ForeignKey → facilities.Branch
`code` | CharField
`name` | CharField
`is_active` | BooleanField

### facilities.HospitalBed

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`ward` | ForeignKey → facilities.HospitalWard
`cabinet` | ForeignKey? → facilities.Cabinet
`code` | CharField
`status` | CharField
`is_isolation` | BooleanField
`is_active` | BooleanField

### owners.Owner

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`first_name` | CharField
`last_name` | CharField
`phone` | CharField
`email` | CharField
`address` | CharField
`notes` | TextField
`discount_percent` | DecimalField
`is_blacklisted` | BooleanField
`preferred_branch` | ForeignKey? → facilities.Branch

### owners.ConsentDocument

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`owner` | ForeignKey → owners.Owner
`consent_type` | CharField
`accepted_at` | DateTimeField
`document_file` | FileField
`revoked_at` | DateTimeField?

### pets.Pet

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`owner` | ForeignKey → owners.Owner
`name` | CharField
`species` | CharField
`breed` | CharField
`sex` | CharField
`birth_date` | DateField?
`weight_kg` | DecimalField?
`allergies` | TextField
`vaccination_notes` | TextField
`insurance_number` | CharField
`microchip_id` | CharField?
`qr_token` | UUIDField
`status` | CharField

### pets.PetAttachment

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`pet` | ForeignKey → pets.Pet
`file` | FileField
`title` | CharField
`description` | TextField

### crm.OwnerTag

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`name` | CharField
`color` | CharField

### crm.OwnerTagAssignment

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`owner` | ForeignKey → owners.Owner
`tag` | ForeignKey → crm.OwnerTag

### crm.CommunicationLog

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`owner` | ForeignKey → owners.Owner
`pet` | ForeignKey? → pets.Pet
`visit` | ForeignKey? → visits.Visit
`channel` | CharField
`direction` | CharField
`status` | CharField
`subject` | CharField
`body` | TextField
`scheduled_at` | DateTimeField
`sent_at` | DateTimeField?
`sent_by` | ForeignKey? → users.User
`error_message` | TextField

### crm.Reminder

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`owner` | ForeignKey → owners.Owner
`pet` | ForeignKey? → pets.Pet
`visit` | ForeignKey? → visits.Visit
`reminder_type` | CharField
`status` | CharField
`due_at` | DateTimeField
`message` | CharField
`sent_at` | DateTimeField?

### visits.Visit

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`pet` | ForeignKey → pets.Pet
`owner` | ForeignKey → owners.Owner
`veterinarian` | ForeignKey? → users.User
`assistant` | ForeignKey? → users.User
`status` | CharField
`branch` | ForeignKey? → facilities.Branch
`cabinet` | ForeignKey? → facilities.Cabinet
`room` | CharField
`scheduled_at` | DateTimeField?
`started_at` | DateTimeField?
`ended_at` | DateTimeField?
`chief_complaint` | TextField
`anamnesis` | TextField
`physical_exam` | TextField
`diagnosis_summary` | TextField
`recommendations` | TextField

### visits.Appointment

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`owner` | ForeignKey → owners.Owner
`pet` | ForeignKey → pets.Pet
`veterinarian` | ForeignKey? → users.User
`created_by` | ForeignKey? → users.User
`service_type` | CharField
`service` | ForeignKey? → facilities.Service
`branch` | ForeignKey? → facilities.Branch
`cabinet` | ForeignKey? → facilities.Cabinet
`room` | CharField
`notes` | TextField
`start_at` | DateTimeField
`end_at` | DateTimeField?
`duration_minutes` | PositiveIntegerField
`queue_number` | PositiveIntegerField?
`checked_in_at` | DateTimeField?
`completed_at` | DateTimeField?
`status` | CharField
`visit` | OneToOneField? → visits.Visit

### visits.AppointmentQueueCounter

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`veterinarian` | ForeignKey? → users.User
`queue_date` | DateField
`last_number` | PositiveIntegerField

### visits.VisitEvent

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | ForeignKey → visits.Visit
`from_status` | CharField
`to_status` | CharField
`actor` | ForeignKey? → users.User
`notes` | TextField
`event_at` | DateTimeField

### visits.Hospitalization

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | OneToOneField → visits.Visit
`branch` | ForeignKey → facilities.Branch
`cabinet` | ForeignKey? → facilities.Cabinet
`current_bed` | ForeignKey? → facilities.HospitalBed
`status` | CharField
`admitted_at` | DateTimeField
`discharged_at` | DateTimeField?
`cage_number` | CharField
`care_plan` | TextField
`feeding_instructions` | TextField

### visits.HospitalBedStay

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`hospitalization` | ForeignKey → visits.Hospitalization
`bed` | ForeignKey → facilities.HospitalBed
`moved_in_at` | DateTimeField
`moved_out_at` | DateTimeField?
`moved_by` | ForeignKey? → users.User
`notes` | TextField
`is_current` | BooleanField

### visits.HospitalVitalRecord

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`hospitalization` | ForeignKey → visits.Hospitalization
`measured_at` | DateTimeField
`temperature_c` | DecimalField?
`pulse_bpm` | PositiveIntegerField?
`respiratory_rate` | PositiveIntegerField?
`appetite_status` | CharField
`water_intake_ml` | DecimalField?
`urine_output_ml` | DecimalField?
`notes` | TextField
`recorded_by` | ForeignKey? → users.User

### visits.HospitalProcedurePlan

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`hospitalization` | ForeignKey → visits.Hospitalization
`title` | CharField
`instructions` | TextField
`scheduled_at` | DateTimeField
`status` | CharField
`completed_at` | DateTimeField?
`completed_by` | ForeignKey? → users.User
`notes` | TextField

### visits.Diagnosis

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | ForeignKey → visits.Visit
`catalog_item` | ForeignKey? → clinical.DiagnosisCatalog
`code` | CharField
`title` | CharField
`description` | TextField
`is_primary` | BooleanField

### visits.Observation

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | ForeignKey → visits.Visit
`symptom` | ForeignKey? → clinical.SymptomCatalog
`name` | CharField
`value` | CharField
`unit` | CharField
`notes` | TextField

### visits.Prescription

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | ForeignKey → visits.Visit
`medication_name` | CharField
`dosage` | CharField
`frequency` | CharField
`duration_days` | PositiveIntegerField
`route` | CharField
`warnings` | TextField

### visits.MedicationAdministration

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`prescription` | ForeignKey → visits.Prescription
`scheduled_at` | DateTimeField
`status` | CharField
`dose_amount` | DecimalField?
`dose_unit` | CharField
`route` | CharField
`given_at` | DateTimeField?
`given_by` | ForeignKey? → users.User
`deviation_note` | TextField
`inventory_item` | ForeignKey? → inventory.InventoryItem
`batch` | ForeignKey? → inventory.Batch
`quantity_written_off` | DecimalField
`write_off_note` | CharField

### visits.ProcedureOrder

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | ForeignKey → visits.Visit
`name` | CharField
`instructions` | TextField
`status` | CharField
`performed_by` | ForeignKey? → users.User
`performed_at` | DateTimeField?

### clinical.DiagnosisCatalog

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`title` | CharField
`description` | TextField
`is_active` | BooleanField

### clinical.SymptomCatalog

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`description` | TextField
`is_active` | BooleanField

### clinical.ClinicalProtocol

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`name` | CharField
`diagnosis_code` | CharField
`diagnosis_title` | CharField
`species` | CharField
`description` | TextField
`is_active` | BooleanField

### clinical.ProtocolMedicationTemplate

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`protocol` | ForeignKey → clinical.ClinicalProtocol
`medication_name` | CharField
`dose_mg_per_kg` | DecimalField?
`fixed_dose_mg` | DecimalField?
`min_dose_mg` | DecimalField?
`max_dose_mg` | DecimalField?
`frequency` | CharField
`duration_days` | PositiveIntegerField
`route` | CharField
`warnings` | TextField

### clinical.ProtocolProcedureTemplate

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`protocol` | ForeignKey → clinical.ClinicalProtocol
`name` | CharField
`instructions` | TextField

### clinical.ContraindicationRule

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`medication_name` | CharField
`allergy_keyword` | CharField
`species` | CharField
`severity` | CharField
`message` | CharField
`is_active` | BooleanField

### clinical.ClinicalAlert

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | ForeignKey → visits.Visit
`prescription` | ForeignKey? → visits.Prescription
`rule` | ForeignKey? → clinical.ContraindicationRule
`severity` | CharField
`message` | TextField
`resolved_at` | DateTimeField?
`resolved_by` | ForeignKey? → users.User

### clinical.ProcedureChecklistTemplate

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`name` | CharField
`procedure_name` | CharField
`is_active` | BooleanField

### clinical.ProcedureChecklistTemplateItem

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`template` | ForeignKey → clinical.ProcedureChecklistTemplate
`title` | CharField
`is_required` | BooleanField
`sort_order` | PositiveIntegerField

### clinical.ProcedureChecklist

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`procedure_order` | ForeignKey → visits.ProcedureOrder
`template` | ForeignKey? → clinical.ProcedureChecklistTemplate
`status` | CharField
`started_at` | DateTimeField?
`completed_at` | DateTimeField?

### clinical.ProcedureChecklistItem

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`checklist` | ForeignKey → clinical.ProcedureChecklist
`title` | CharField
`is_required` | BooleanField
`is_completed` | BooleanField
`completed_at` | DateTimeField?
`completed_by` | ForeignKey? → users.User

### labs.LabOrder

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | ForeignKey → visits.Visit
`ordered_by` | ForeignKey? → users.User
`status` | CharField
`notes` | TextField
`ordered_at` | DateTimeField
`completed_at` | DateTimeField?
`sla_minutes` | PositiveIntegerField

### labs.LabTest

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`lab_order` | ForeignKey → labs.LabOrder
`code` | CharField
`name` | CharField
`status` | CharField
`specimen_type` | CharField
`turnaround_minutes` | PositiveIntegerField

### labs.Specimen

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`lab_order` | ForeignKey → labs.LabOrder
`specimen_type` | CharField
`status` | CharField
`collected_by` | ForeignKey? → users.User
`collected_at` | DateTimeField?
`received_at` | DateTimeField?
`in_process_at` | DateTimeField?
`done_at` | DateTimeField?
`collection_room` | CharField
`rejection_reason` | CharField
`rejection_note` | TextField

### labs.Tube

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`tube_type` | CharField
`lot_number` | CharField
`expires_at` | DateField?
`inventory_item` | ForeignKey? → inventory.InventoryItem

### labs.SpecimenTube

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`specimen` | ForeignKey → labs.Specimen
`tube` | ForeignKey → labs.Tube
`quantity` | PositiveIntegerField

### labs.ContainerLabel

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`specimen` | OneToOneField → labs.Specimen
`label_value` | CharField
`printed_at` | DateTimeField?

### labs.SpecimenEvent

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`specimen` | ForeignKey → labs.Specimen
`from_status` | CharField
`to_status` | CharField
`actor` | ForeignKey? → users.User
`location` | CharField
`notes` | TextField
`event_at` | DateTimeField

### labs.SpecimenRecollection

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`original_specimen` | ForeignKey → labs.Specimen
`recollected_specimen` | OneToOneField? → labs.Specimen
`reason` | CharField
`status` | CharField
`requested_by` | ForeignKey? → users.User
`requested_at` | DateTimeField
`note` | TextField

### labs.LabParameterReference

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`parameter_name` | CharField
`species` | CharField
`min_age_months` | PositiveIntegerField?
`max_age_months` | PositiveIntegerField?
`unit` | CharField
`reference_low` | DecimalField?
`reference_high` | DecimalField?
`critical_low` | DecimalField?
`critical_high` | DecimalField?
`note` | CharField
`is_active` | BooleanField

### labs.LabResultValue

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`lab_test` | ForeignKey → labs.LabTest
`parameter_name` | CharField
`value` | CharField
`unit` | CharField
`reference_range` | CharField
`flag` | CharField
`parameter_reference` | ForeignKey? → labs.LabParameterReference
`source` | CharField
`comment` | TextField
`approved_by` | ForeignKey? → users.User
`approved_at` | DateTimeField?
`approval_note` | TextField

### inventory.InventoryItem

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`name` | CharField
`sku` | CharField
`category` | CharField
`unit` | CharField
`min_stock` | DecimalField
`is_active` | BooleanField

### inventory.Batch

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`item` | ForeignKey → inventory.InventoryItem
`lot_number` | CharField
`expires_at` | DateField?
`quantity_received` | DecimalField
`quantity_available` | DecimalField
`supplier` | CharField

### inventory.StockMovement

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`item` | ForeignKey → inventory.InventoryItem
`batch` | ForeignKey? → inventory.Batch
`movement_type` | CharField
`quantity` | DecimalField
`reason` | CharField
`reference_type` | CharField
`reference_id` | CharField
`moved_by` | ForeignKey? → users.User

### billing.PriceItem

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`amount` | DecimalField
`currency` | CharField
`is_active` | BooleanField

### billing.DiscountRule

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`scope` | CharField
`discount_type` | CharField
`value` | DecimalField
`owner` | ForeignKey? → owners.Owner
`owner_tag` | ForeignKey? → crm.OwnerTag
`promo_code` | CharField
`min_subtotal` | DecimalField
`auto_apply` | BooleanField
`is_active` | BooleanField

### billing.Invoice

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`visit` | OneToOneField → visits.Visit
`status` | CharField
`discount_percent` | DecimalField
`discount_amount` | DecimalField
`applied_discount_rule` | ForeignKey? → billing.DiscountRule
`discount_code` | CharField
`subtotal_amount` | DecimalField
`total_amount` | DecimalField
`formed_at` | DateTimeField?
`posted_at` | DateTimeField?

### billing.InvoiceLine

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`invoice` | ForeignKey → billing.Invoice
`price_item` | ForeignKey? → billing.PriceItem
`description` | CharField
`quantity` | DecimalField
`unit_price` | DecimalField
`line_total` | DecimalField
`is_void` | BooleanField
`void_reason` | CharField

### billing.Payment

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`invoice` | ForeignKey → billing.Invoice
`method` | CharField
`amount` | DecimalField
`paid_at` | DateTimeField
`external_id` | CharField

### billing.PaymentAdjustment

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`payment` | ForeignKey → billing.Payment
`adjustment_type` | CharField
`amount` | DecimalField
`reason` | CharField
`adjusted_by` | ForeignKey? → users.User
`adjusted_at` | DateTimeField
`external_reference` | CharField

### documents.DocumentStoragePolicy

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`name` | CharField
`storage_backend` | CharField
`max_file_size_mb` | PositiveIntegerField
`allowed_mime_types` | JSONField
`is_default` | BooleanField
`is_active` | BooleanField

### documents.ClinicalDocument

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`document_uid` | UUIDField
`version` | PositiveIntegerField
`is_current` | BooleanField
`previous_version` | ForeignKey? → documents.ClinicalDocument
`document_type` | CharField
`title` | CharField
`description` | TextField
`file` | FileField
`mime_type` | CharField
`file_size_bytes` | PositiveBigIntegerField
`storage_policy` | ForeignKey? → documents.DocumentStoragePolicy
`pet` | ForeignKey? → pets.Pet
`visit` | ForeignKey? → visits.Visit
`lab_order` | ForeignKey? → labs.LabOrder
`uploaded_by` | ForeignKey? → users.User
`replaced_at` | DateTimeField?
`replaced_by` | ForeignKey? → users.User

### documents.DocumentTemplate

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`code` | CharField
`name` | CharField
`template_type` | CharField
`body_template` | TextField
`is_active` | BooleanField

### documents.GeneratedDocument

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`template` | ForeignKey? → documents.DocumentTemplate
`visit` | ForeignKey? → visits.Visit
`owner` | ForeignKey? → owners.Owner
`pet` | ForeignKey? → pets.Pet
`lab_order` | ForeignKey? → labs.LabOrder
`payload` | JSONField
`file` | FileField
`generated_by` | ForeignKey? → users.User
`generated_at` | DateTimeField

### tasks.Task

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`title` | CharField
`description` | TextField
`task_type` | CharField
`status` | CharField
`priority` | CharField
`visit` | ForeignKey? → visits.Visit
`lab_order` | ForeignKey? → labs.LabOrder
`assigned_to` | ForeignKey? → users.User
`due_at` | DateTimeField?
`completed_at` | DateTimeField?

### tasks.Notification

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`recipient` | ForeignKey → users.User
`channel` | CharField
`title` | CharField
`body` | TextField
`payload` | JSONField
`status` | CharField
`sent_at` | DateTimeField?
`error_message` | TextField

### audit.AuditLog

Поле | Тип и связь
---|---
`id` | BigAutoField
`created_at` | DateTimeField
`updated_at` | DateTimeField
`public_id` | UUIDField
`actor` | ForeignKey? → users.User
`action` | CharField
`model_label` | CharField
`object_pk` | CharField
`reason` | CharField
`changes` | JSONField
`ip_address` | GenericIPAddressField?
`user_agent` | TextField
