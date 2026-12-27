---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 215
  human_in_the_loop: 1
  name: AlayaCare Agentic Access
  operation_count: 439
  slug: alayacare-agentic-access
  summary_line: 439 operations · 215 acting · 1 human-in-the-loop
api_count: 15
apis:
- description: 'REST API for managing employee records including staff information, designations, departments, and employee-level attributes. Enables HR and workforce management integrations. Supports pagination and '
  name: AlayaCare Employee API
  slug: alayacare-employee-api
- description: REST API for accessing and managing visit scheduling data, including visit details, facility information, and service delivery records. Supports filtering by date range and pagination. Critical for bu
  name: AlayaCare Scheduler API
  slug: alayacare-scheduler-api
- description: REST API for accessing clinical documentation including progress notes, medications, vital signs, and clinical observations recorded during care visits. Supports integration with EMR/EHR systems and c
  name: AlayaCare Clinical API
  slug: alayacare-clinical-api
- description: REST API (v1 and v2) for managing care tasks assigned to clients and employees within AlayaCare. Supports creating, retrieving, and updating task records. Tasks v2 adds expanded capabilities. Used for
  name: AlayaCare Tasks API
  slug: alayacare-tasks-api-2
- description: 'REST API for accessing digital form submissions captured during care delivery, including assessment forms, intake forms, and clinical documentation forms. Updated November 2024 with Forms v2 support. '
  name: AlayaCare Forms API
  slug: alayacare-forms-api-2
- description: REST API for financial operations within AlayaCare, including billing records, invoices, and accounting data. Supports integration with payroll systems, financial reporting tools, and ERP platforms. A
  name: AlayaCare Accounting API
  slug: alayacare-accounting-api
- description: REST API for managing medication records associated with client care plans in AlayaCare. Supports retrieval of medication lists, dosage information, and administration records for integration with pha
  name: AlayaCare Medication API
  slug: alayacare-medication-api-2
- description: REST API for the AlayaMarket staffing marketplace enabling supply and demand organizations to exchange shift offers and staffing requests. Demand organizations use Outbox APIs to publish staffing need
  name: AlayaMarket Marketplace API
  slug: alayamarket-marketplace-api
- description: REST API for AlayaCare's residential aged care product, supporting client extensions, resident management, and care documentation specific to residential facility settings. Separate from the home care
  name: AlayaCare Residential (Resi) API
  slug: alayacare-residential-resi-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Accounts API from AlayaCare — 2 operation(s) for accounts.
  name: AlayaCare Accounts API
  slug: alayacare-accounts-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Activities of Daily Living (ADL) API from AlayaCare — 2 operation(s) for activities of daily living (adl).
  name: AlayaCare Activities of Daily Living (ADL) API
  slug: alayacare-activities-of-daily-living-adl-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Activity Codes API from AlayaCare — 1 operation(s) for activity codes.
  name: AlayaCare Activity Codes API
  slug: alayacare-activity-codes-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Attachment Directory API from AlayaCare — 2 operation(s) for attachment directory.
  name: AlayaCare Attachment Directory API
  slug: alayacare-attachment-directory-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Attachment File API from AlayaCare — 2 operation(s) for attachment file.
  name: AlayaCare Attachment File API
  slug: alayacare-attachment-file-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Bill Code Rate RRules API from AlayaCare — 2 operation(s) for bill code rate rrules.
  name: AlayaCare Bill Code Rate RRules API
  slug: alayacare-bill-code-rate-rrules-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Bill Code Rates API from AlayaCare — 2 operation(s) for bill code rates.
  name: AlayaCare Bill Code Rates API
  slug: alayacare-bill-code-rates-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Bill Codes API from AlayaCare — 4 operation(s) for bill codes.
  name: AlayaCare Bill Codes API
  slug: alayacare-bill-codes-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Billing Cycles API from AlayaCare — 5 operation(s) for billing cycles.
  name: AlayaCare Billing Cycles API
  slug: alayacare-billing-cycles-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Billing Periods API from AlayaCare — 4 operation(s) for billing periods.
  name: AlayaCare Billing Periods API
  slug: alayacare-billing-periods-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Bulk Actions API from AlayaCare — 2 operation(s) for bulk actions.
  name: AlayaCare Bulk Actions API
  slug: alayacare-bulk-actions-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Care plan API from AlayaCare — 10 operation(s) for care plan.
  name: AlayaCare Care plan API
  slug: alayacare-care-plan-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Care Plan Interventions API from AlayaCare — 2 operation(s) for care plan interventions.
  name: AlayaCare Care Plan Interventions API
  slug: alayacare-care-plan-interventions-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: Care provider note related endpoints.
  name: AlayaCare Care Provider Notes API
  slug: alayacare-care-provider-notes-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: Client contact related endpoints.
  name: AlayaCare Client Contacts API
  slug: alayacare-client-contacts-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Client Cost Centres API from AlayaCare — 3 operation(s) for client cost centres.
  name: AlayaCare Client Cost Centres API
  slug: alayacare-client-cost-centres-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Client Risks API from AlayaCare — 4 operation(s) for client risks.
  name: AlayaCare Client Risks API
  slug: alayacare-client-risks-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: Client status related endpoints.
  name: AlayaCare Client Status API
  slug: alayacare-client-status-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: Client related endpoints.
  name: AlayaCare Clients API
  slug: alayacare-clients-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Comments API from AlayaCare — 2 operation(s) for comments.
  name: AlayaCare Comments API
  slug: alayacare-comments-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Configured Vitals API from AlayaCare — 1 operation(s) for configured vitals.
  name: AlayaCare Configured Vitals API
  slug: alayacare-configured-vitals-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Cost Centres API from AlayaCare — 1 operation(s) for cost centres.
  name: AlayaCare Cost Centres API
  slug: alayacare-cost-centres-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Departments API from AlayaCare — 1 operation(s) for departments.
  name: AlayaCare Departments API
  slug: alayacare-departments-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Designations API from AlayaCare — 1 operation(s) for designations.
  name: AlayaCare Designations API
  slug: alayacare-designations-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Diagnoses API from AlayaCare — 4 operation(s) for diagnoses.
  name: AlayaCare Diagnoses API
  slug: alayacare-diagnoses-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Directory API from AlayaCare — 1 operation(s) for directory.
  name: AlayaCare Directory API
  slug: alayacare-directory-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Employee Contacts API from AlayaCare — 3 operation(s) for employee contacts.
  name: AlayaCare Employee Contacts API
  slug: alayacare-employee-contacts-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Employee Cost Centres API from AlayaCare — 3 operation(s) for employee cost centres.
  name: AlayaCare Employee Cost Centres API
  slug: alayacare-employee-cost-centres-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Employee Notes API from AlayaCare — 2 operation(s) for employee notes.
  name: AlayaCare Employee Notes API
  slug: alayacare-employee-notes-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Employee Skills API from AlayaCare — 4 operation(s) for employee skills.
  name: AlayaCare Employee Skills API
  slug: alayacare-employee-skills-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Employee Unavailabilities API from AlayaCare — 2 operation(s) for employee unavailabilities.
  name: AlayaCare Employee Unavailabilities API
  slug: alayacare-employee-unavailabilities-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Employees API from AlayaCare — 7 operation(s) for employees.
  name: AlayaCare Employees API
  slug: alayacare-employees-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Employment Types API from AlayaCare — 1 operation(s) for employment types.
  name: AlayaCare Employment Types API
  slug: alayacare-employment-types-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The EVV API from AlayaCare — 1 operation(s) for evv.
  name: AlayaCare EVV API
  slug: alayacare-evv-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The EVV Export API from AlayaCare — 4 operation(s) for evv export.
  name: AlayaCare EVV Export API
  slug: alayacare-evv-export-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Facilities API from AlayaCare — 4 operation(s) for facilities.
  name: AlayaCare Facilities API
  slug: alayacare-facilities-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The File API from AlayaCare — 1 operation(s) for file.
  name: AlayaCare File API
  slug: alayacare-file-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The form submission inbox API from AlayaCare — 1 operation(s) for form submission inbox.
  name: AlayaCare form submission inbox API
  slug: alayacare-form-submission-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The form submission outbox API from AlayaCare — 2 operation(s) for form submission outbox.
  name: AlayaCare form submission outbox API
  slug: alayacare-form-submission-outbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Form Submissions API from AlayaCare — 4 operation(s) for form submissions.
  name: AlayaCare Form Submissions API
  slug: alayacare-form-submissions-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The form template inbox API from AlayaCare — 1 operation(s) for form template inbox.
  name: AlayaCare form template inbox API
  slug: alayacare-form-template-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Funders API from AlayaCare — 2 operation(s) for funders.
  name: AlayaCare Funders API
  slug: alayacare-funders-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Goals API from AlayaCare — 5 operation(s) for goals.
  name: AlayaCare Goals API
  slug: alayacare-goals-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Interventions API from AlayaCare — 5 operation(s) for interventions.
  name: AlayaCare Interventions API
  slug: alayacare-interventions-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Invoice Items API from AlayaCare — 2 operation(s) for invoice items.
  name: AlayaCare Invoice Items API
  slug: alayacare-invoice-items-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Invoices API from AlayaCare — 5 operation(s) for invoices.
  name: AlayaCare Invoices API
  slug: alayacare-invoices-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Latest Vitals API from AlayaCare — 2 operation(s) for latest vitals.
  name: AlayaCare Latest Vitals API
  slug: alayacare-latest-vitals-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Medication Administration API from AlayaCare — 2 operation(s) for medication administration.
  name: AlayaCare Medication Administration API
  slug: alayacare-medication-administration-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Medication settings API from AlayaCare — 3 operation(s) for medication settings.
  name: AlayaCare Medication settings API
  slug: alayacare-medication-settings-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The message inbox API from AlayaCare — 4 operation(s) for message inbox.
  name: AlayaCare message inbox API
  slug: alayacare-message-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The message outbox API from AlayaCare — 4 operation(s) for message outbox.
  name: AlayaCare message outbox API
  slug: alayacare-message-outbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The message sys_admin API from AlayaCare — 2 operation(s) for message sys_admin.
  name: AlayaCare message sys_admin API
  slug: alayacare-message-sys-admin-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The offer inbox API from AlayaCare — 4 operation(s) for offer inbox.
  name: AlayaCare offer inbox API
  slug: alayacare-offer-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The offer outbox API from AlayaCare — 5 operation(s) for offer outbox.
  name: AlayaCare offer outbox API
  slug: alayacare-offer-outbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The offer outbox bundle API from AlayaCare — 2 operation(s) for offer outbox bundle.
  name: AlayaCare offer outbox bundle API
  slug: alayacare-offer-outbox-bundle-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  conformant_ops: 0
  description: The offer status API from AlayaCare — 1 operation(s) for offer status.
  name: AlayaCare offer status API
  slug: alayacare-offer-status-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The offer sys_admin API from AlayaCare — 3 operation(s) for offer sys_admin.
  name: AlayaCare offer sys_admin API
  slug: alayacare-offer-sys-admin-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The organization settings API from AlayaCare — 1 operation(s) for organization settings.
  name: AlayaCare organization settings API
  slug: alayacare-organization-settings-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The organization settings sys_admin API from AlayaCare — 1 operation(s) for organization settings sys_admin.
  name: AlayaCare organization settings sys_admin API
  slug: alayacare-organization-settings-sys-admin-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Premium Bill Codes API from AlayaCare — 1 operation(s) for premium bill codes.
  name: AlayaCare Premium Bill Codes API
  slug: alayacare-premium-bill-codes-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Premiums API from AlayaCare — 2 operation(s) for premiums.
  name: AlayaCare Premiums API
  slug: alayacare-premiums-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Progress Notes API from AlayaCare — 3 operation(s) for progress notes.
  name: AlayaCare Progress Notes API
  slug: alayacare-progress-notes-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The referral inbox API from AlayaCare — 5 operation(s) for referral inbox.
  name: AlayaCare referral inbox API
  slug: alayacare-referral-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The referral outbox API from AlayaCare — 4 operation(s) for referral outbox.
  name: AlayaCare referral outbox API
  slug: alayacare-referral-outbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The referral sys_admin API from AlayaCare — 2 operation(s) for referral sys_admin.
  name: AlayaCare referral sys_admin API
  slug: alayacare-referral-sys-admin-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Roles API from AlayaCare — 1 operation(s) for roles.
  name: AlayaCare Roles API
  slug: alayacare-roles-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The sequence inbox API from AlayaCare — 1 operation(s) for sequence inbox.
  name: AlayaCare sequence inbox API
  slug: alayacare-sequence-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The sequence outbox API from AlayaCare — 1 operation(s) for sequence outbox.
  name: AlayaCare sequence outbox API
  slug: alayacare-sequence-outbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The sequence sys_admin API from AlayaCare — 1 operation(s) for sequence sys_admin.
  name: AlayaCare sequence sys_admin API
  slug: alayacare-sequence-sys-admin-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Service Forms API from AlayaCare — 1 operation(s) for service forms.
  name: AlayaCare Service Forms API
  slug: alayacare-service-forms-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: Service status related endpoints.
  name: AlayaCare Service Status API
  slug: alayacare-service-status-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Service Tags API from AlayaCare — 1 operation(s) for service tags.
  name: AlayaCare Service Tags API
  slug: alayacare-service-tags-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Services API from AlayaCare — 3 operation(s) for services.
  name: AlayaCare Services API
  slug: alayacare-services-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Skill Categories API from AlayaCare — 1 operation(s) for skill categories.
  name: AlayaCare Skill Categories API
  slug: alayacare-skill-categories-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Skills API from AlayaCare — 2 operation(s) for skills.
  name: AlayaCare Skills API
  slug: alayacare-skills-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Status Reasons API from AlayaCare — 1 operation(s) for status reasons.
  name: AlayaCare Status Reasons API
  slug: alayacare-status-reasons-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Subtasks API from AlayaCare — 3 operation(s) for subtasks.
  name: AlayaCare Subtasks API
  slug: alayacare-subtasks-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Tags API from AlayaCare — 1 operation(s) for tags.
  name: AlayaCare Tags API
  slug: alayacare-tags-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The take rates API from AlayaCare — 3 operation(s) for take rates.
  name: AlayaCare take rates API
  slug: alayacare-take-rates-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Tasks API from AlayaCare — 10 operation(s) for tasks.
  name: AlayaCare Tasks API
  slug: alayacare-tasks-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Time Off Types API from AlayaCare — 1 operation(s) for time off types.
  name: AlayaCare Time Off Types API
  slug: alayacare-time-off-types-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Transactions API from AlayaCare — 2 operation(s) for transactions.
  name: AlayaCare Transactions API
  slug: alayacare-transactions-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Unavailabilities API from AlayaCare — 1 operation(s) for unavailabilities.
  name: AlayaCare Unavailabilities API
  slug: alayacare-unavailabilities-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Visit accounting API from AlayaCare — 4 operation(s) for visit accounting.
  name: AlayaCare Visit accounting API
  slug: alayacare-visit-accounting-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The visit inbox API from AlayaCare — 14 operation(s) for visit inbox.
  name: AlayaCare visit inbox API
  slug: alayacare-visit-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Visit interventions API from AlayaCare — 3 operation(s) for visit interventions.
  name: AlayaCare Visit interventions API
  slug: alayacare-visit-interventions-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Visit notes API from AlayaCare — 2 operation(s) for visit notes.
  name: AlayaCare Visit notes API
  slug: alayacare-visit-notes-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The visit outbox API from AlayaCare — 2 operation(s) for visit outbox.
  name: AlayaCare visit outbox API
  slug: alayacare-visit-outbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Visit Premiums API from AlayaCare — 2 operation(s) for visit premiums.
  name: AlayaCare Visit Premiums API
  slug: alayacare-visit-premiums-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The visit sys_admin API from AlayaCare — 2 operation(s) for visit sys_admin.
  name: AlayaCare visit sys_admin API
  slug: alayacare-visit-sys-admin-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Visit tags API from AlayaCare — 5 operation(s) for visit tags.
  name: AlayaCare Visit tags API
  slug: alayacare-visit-tags-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Visit Verification API from AlayaCare — 1 operation(s) for visit verification.
  name: AlayaCare Visit Verification API
  slug: alayacare-visit-verification-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Vital Metadata API from AlayaCare — 2 operation(s) for vital metadata.
  name: AlayaCare Vital Metadata API
  slug: alayacare-vital-metadata-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The Vitals API from AlayaCare — 3 operation(s) for vitals.
  name: AlayaCare Vitals API
  slug: alayacare-vitals-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The work session inbox API from AlayaCare — 2 operation(s) for work session inbox.
  name: AlayaCare work session inbox API
  slug: alayacare-work-session-inbox-api
- baseURL: https://[tenant].[environment].alayacare.[domain]/ext/api/v2/patients/
  baseurl_source: declared
  description: The work session outbox API from AlayaCare — 1 operation(s) for work session outbox.
  name: AlayaCare work session outbox API
  slug: alayacare-work-session-outbox-api
- baseURL: https://homecare.alayacare.ca/ext/api/v2/employees
  baseurl_source: declared
  description: Branch related endpoints.
  name: AlayaCare Branches API
  slug: alayacare-branches-api
- baseURL: https://homecare.alayacare.ca/ext/api/v2/clinical
  baseurl_source: declared
  description: The Forms API from AlayaCare, for forms.
  name: AlayaCare Forms API
  slug: alayacare-forms-api
- baseURL: https://homecare.alayacare.ca/ext/api/v2/employees
  baseurl_source: declared
  description: Client group related endpoints.
  name: AlayaCare Groups API
  slug: alayacare-groups-api
- baseURL: https://homecare.alayacare.ca/ext/api/v2/clinical
  baseurl_source: declared
  description: The Medication API from AlayaCare, for medication.
  name: AlayaCare Medication API
  slug: alayacare-medication-api
- baseURL: https://homecare.alayacare.ca/ext/api/v2/clinical
  baseurl_source: declared
  description: The Note Types API from AlayaCare, for note types.
  name: AlayaCare Note Types API
  slug: alayacare-note-types-api
- baseURL: https://homecare.alayacare.ca/ext/api/v2/employees
  baseurl_source: declared
  description: Profile attribute related endpoints.
  name: AlayaCare Profile API
  slug: alayacare-profile-api
- baseURL: https://example.alayacare.com/ext/api/v2/accounting
  baseurl_source: declared
  description: The Service Codes API from AlayaCare, for service codes.
  name: AlayaCare Service Codes API
  slug: alayacare-service-codes-api
- baseURL: https://homecare.alayacare.ca/ext/api/v2/tasks/forms20
  baseurl_source: declared
  description: The Visits API from AlayaCare, for visits.
  name: AlayaCare Visits API
  slug: alayacare-visits-api
artifact_total: 473
collections:
- collection_type: open
  name: AlayaCare Accounting Accounts API
  slug: open-alayacare-accounts-api
- collection_type: open
  name: AlayaCare Accounting Accounts Activities of Daily Living (ADL) API
  slug: open-alayacare-activities-of-daily-living-adl-api
- collection_type: open
  name: AlayaCare Accounting Accounts Activity Codes API
  slug: open-alayacare-activity-codes-api
- collection_type: open
  name: AlayaCare Accounting Accounts Attachment Directory API
  slug: open-alayacare-attachment-directory-api
- collection_type: open
  name: AlayaCare Accounting Accounts Attachment File API
  slug: open-alayacare-attachment-file-api
- collection_type: open
  name: AlayaCare Accounting Accounts Bill Code Rate RRules API
  slug: open-alayacare-bill-code-rate-rrules-api
- collection_type: open
  name: AlayaCare Accounting Accounts Bill Code Rates API
  slug: open-alayacare-bill-code-rates-api
- collection_type: open
  name: AlayaCare Accounting Accounts Bill Codes API
  slug: open-alayacare-bill-codes-api
- collection_type: open
  name: AlayaCare Accounting Accounts Billing Cycles API
  slug: open-alayacare-billing-cycles-api
- collection_type: open
  name: AlayaCare Accounting Accounts Billing Periods API
  slug: open-alayacare-billing-periods-api
- collection_type: open
  name: AlayaCare Accounting Accounts Branches API
  slug: open-alayacare-branches-api
- collection_type: open
  name: AlayaCare Accounting Accounts Bulk Actions API
  slug: open-alayacare-bulk-actions-api
- collection_type: open
  name: AlayaCare Accounting Accounts Care plan API
  slug: open-alayacare-care-plan-api
- collection_type: open
  name: AlayaCare Accounting Accounts Care Plan Interventions API
  slug: open-alayacare-care-plan-interventions-api
- collection_type: open
  name: AlayaCare Accounting Accounts Care Provider Notes API
  slug: open-alayacare-care-provider-notes-api
- collection_type: open
  name: AlayaCare Accounting Accounts Client Contacts API
  slug: open-alayacare-client-contacts-api
- collection_type: open
  name: AlayaCare Accounting Accounts Client Cost Centres API
  slug: open-alayacare-client-cost-centres-api
- collection_type: open
  name: AlayaCare Accounting Accounts Client Risks API
  slug: open-alayacare-client-risks-api
- collection_type: open
  name: AlayaCare Accounting Accounts Client Status API
  slug: open-alayacare-client-status-api
- collection_type: open
  name: AlayaCare Accounting Accounts Clients API
  slug: open-alayacare-clients-api
- collection_type: open
  name: AlayaCare Accounting Accounts Comments API
  slug: open-alayacare-comments-api
- collection_type: open
  name: AlayaCare Accounting Accounts Configured Vitals API
  slug: open-alayacare-configured-vitals-api
- collection_type: open
  name: AlayaCare Accounting Accounts Cost Centres API
  slug: open-alayacare-cost-centres-api
- collection_type: open
  name: AlayaCare Accounting Accounts Departments API
  slug: open-alayacare-departments-api
- collection_type: open
  name: AlayaCare Accounting Accounts Designations API
  slug: open-alayacare-designations-api
- collection_type: open
  name: AlayaCare Accounting Accounts Diagnoses API
  slug: open-alayacare-diagnoses-api
- collection_type: open
  name: AlayaCare Accounting Accounts Directory API
  slug: open-alayacare-directory-api
- collection_type: open
  name: AlayaCare Accounting Accounts Employee Contacts API
  slug: open-alayacare-employee-contacts-api
- collection_type: open
  name: AlayaCare Accounting Accounts Employee Cost Centres API
  slug: open-alayacare-employee-cost-centres-api
- collection_type: open
  name: AlayaCare Accounting Accounts Employee Notes API
  slug: open-alayacare-employee-notes-api
- collection_type: open
  name: AlayaCare Accounting Accounts Employee Skills API
  slug: open-alayacare-employee-skills-api
- collection_type: open
  name: AlayaCare Accounting Accounts Employee Unavailabilities API
  slug: open-alayacare-employee-unavailabilities-api
- collection_type: open
  name: AlayaCare Accounting Accounts Employees API
  slug: open-alayacare-employees-api
- collection_type: open
  name: AlayaCare Accounting Accounts Employment Types API
  slug: open-alayacare-employment-types-api
- collection_type: open
  name: AlayaCare Accounting Accounts EVV API
  slug: open-alayacare-evv-api
- collection_type: open
  name: AlayaCare Accounting Accounts EVV Export API
  slug: open-alayacare-evv-export-api
- collection_type: open
  name: AlayaCare Accounting Accounts Facilities API
  slug: open-alayacare-facilities-api
- collection_type: open
  name: AlayaCare Accounting Accounts File API
  slug: open-alayacare-file-api
- collection_type: open
  name: AlayaCare Accounting Accounts form submission inbox API
  slug: open-alayacare-form-submission-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts form submission outbox API
  slug: open-alayacare-form-submission-outbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts Form Submissions API
  slug: open-alayacare-form-submissions-api
- collection_type: open
  name: AlayaCare Accounting Accounts form template inbox API
  slug: open-alayacare-form-template-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts Forms API
  slug: open-alayacare-forms-api
- collection_type: open
  name: AlayaCare Accounting Accounts Funders API
  slug: open-alayacare-funders-api
- collection_type: open
  name: AlayaCare Accounting Accounts Goals API
  slug: open-alayacare-goals-api
- collection_type: open
  name: AlayaCare Accounting Accounts Groups API
  slug: open-alayacare-groups-api
- collection_type: open
  name: AlayaCare Accounting Accounts Interventions API
  slug: open-alayacare-interventions-api
- collection_type: open
  name: AlayaCare Accounting Accounts Invoice Items API
  slug: open-alayacare-invoice-items-api
- collection_type: open
  name: AlayaCare Accounting Accounts Invoices API
  slug: open-alayacare-invoices-api
- collection_type: open
  name: AlayaCare Accounting Accounts Latest Vitals API
  slug: open-alayacare-latest-vitals-api
- collection_type: open
  name: AlayaCare Accounting Accounts Medication Administration API
  slug: open-alayacare-medication-administration-api
- collection_type: open
  name: AlayaCare Accounting Accounts Medication API
  slug: open-alayacare-medication-api
- collection_type: open
  name: AlayaCare Accounting Accounts Medication settings API
  slug: open-alayacare-medication-settings-api
- collection_type: open
  name: AlayaCare Accounting Accounts message inbox API
  slug: open-alayacare-message-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts message outbox API
  slug: open-alayacare-message-outbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts message sys_admin API
  slug: open-alayacare-message-sys-admin-api
- collection_type: open
  name: AlayaCare Accounting Accounts Note Types API
  slug: open-alayacare-note-types-api
- collection_type: open
  name: AlayaCare Accounting Accounts offer inbox API
  slug: open-alayacare-offer-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts offer outbox API
  slug: open-alayacare-offer-outbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts offer outbox bundle API
  slug: open-alayacare-offer-outbox-bundle-api
- collection_type: open
  name: AlayaCare Accounting Accounts offer status API
  slug: open-alayacare-offer-status-api
- collection_type: open
  name: AlayaCare Accounting Accounts offer sys_admin API
  slug: open-alayacare-offer-sys-admin-api
- collection_type: open
  name: AlayaCare Accounting Accounts organization settings API
  slug: open-alayacare-organization-settings-api
- collection_type: open
  name: AlayaCare Accounting Accounts organization settings sys_admin API
  slug: open-alayacare-organization-settings-sys-admin-api
- collection_type: open
  name: AlayaCare Accounting Accounts Premium Bill Codes API
  slug: open-alayacare-premium-bill-codes-api
- collection_type: open
  name: AlayaCare Accounting Accounts Premiums API
  slug: open-alayacare-premiums-api
- collection_type: open
  name: AlayaCare Accounting Accounts Profile API
  slug: open-alayacare-profile-api
- collection_type: open
  name: AlayaCare Accounting Accounts Progress Notes API
  slug: open-alayacare-progress-notes-api
- collection_type: open
  name: AlayaCare Accounting Accounts referral inbox API
  slug: open-alayacare-referral-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts referral outbox API
  slug: open-alayacare-referral-outbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts referral sys_admin API
  slug: open-alayacare-referral-sys-admin-api
- collection_type: open
  name: AlayaCare Accounting Accounts Roles API
  slug: open-alayacare-roles-api
- collection_type: open
  name: AlayaCare Accounting Accounts sequence inbox API
  slug: open-alayacare-sequence-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts sequence outbox API
  slug: open-alayacare-sequence-outbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts sequence sys_admin API
  slug: open-alayacare-sequence-sys-admin-api
- collection_type: open
  name: AlayaCare Accounting Accounts Service Codes API
  slug: open-alayacare-service-codes-api
- collection_type: open
  name: AlayaCare Accounting Accounts Service Forms API
  slug: open-alayacare-service-forms-api
- collection_type: open
  name: AlayaCare Accounting Accounts Service Status API
  slug: open-alayacare-service-status-api
- collection_type: open
  name: AlayaCare Accounting Accounts Service Tags API
  slug: open-alayacare-service-tags-api
- collection_type: open
  name: AlayaCare Accounting Accounts Services API
  slug: open-alayacare-services-api
- collection_type: open
  name: AlayaCare Accounting Accounts Skill Categories API
  slug: open-alayacare-skill-categories-api
- collection_type: open
  name: AlayaCare Accounting Accounts Skills API
  slug: open-alayacare-skills-api
- collection_type: open
  name: AlayaCare Accounting Accounts Status Reasons API
  slug: open-alayacare-status-reasons-api
- collection_type: open
  name: AlayaCare Accounting Accounts Subtasks API
  slug: open-alayacare-subtasks-api
- collection_type: open
  name: AlayaCare Accounting Accounts Tags API
  slug: open-alayacare-tags-api
- collection_type: open
  name: AlayaCare Accounting Accounts take rates API
  slug: open-alayacare-take-rates-api
- collection_type: open
  name: AlayaCare Accounting Accounts Tasks API
  slug: open-alayacare-tasks-api
- collection_type: open
  name: AlayaCare Accounting Accounts Time Off Types API
  slug: open-alayacare-time-off-types-api
- collection_type: open
  name: AlayaCare Accounting Accounts Transactions API
  slug: open-alayacare-transactions-api
- collection_type: open
  name: AlayaCare Accounting Accounts Unavailabilities API
  slug: open-alayacare-unavailabilities-api
- collection_type: open
  name: AlayaCare Accounting Accounts Visit accounting API
  slug: open-alayacare-visit-accounting-api
- collection_type: open
  name: AlayaCare Accounting Accounts visit inbox API
  slug: open-alayacare-visit-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts Visit interventions API
  slug: open-alayacare-visit-interventions-api
- collection_type: open
  name: AlayaCare Accounting Accounts Visit notes API
  slug: open-alayacare-visit-notes-api
- collection_type: open
  name: AlayaCare Accounting Accounts visit outbox API
  slug: open-alayacare-visit-outbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts Visit Premiums API
  slug: open-alayacare-visit-premiums-api
- collection_type: open
  name: AlayaCare Accounting Accounts visit sys_admin API
  slug: open-alayacare-visit-sys-admin-api
- collection_type: open
  name: AlayaCare Accounting Accounts Visit tags API
  slug: open-alayacare-visit-tags-api
- collection_type: open
  name: AlayaCare Accounting Accounts Visit Verification API
  slug: open-alayacare-visit-verification-api
- collection_type: open
  name: AlayaCare Accounting Accounts Visits API
  slug: open-alayacare-visits-api
- collection_type: open
  name: AlayaCare Accounting Accounts Vital Metadata API
  slug: open-alayacare-vital-metadata-api
- collection_type: open
  name: AlayaCare Accounting Accounts Vitals API
  slug: open-alayacare-vitals-api
- collection_type: open
  name: AlayaCare Accounting Accounts work session inbox API
  slug: open-alayacare-work-session-inbox-api
- collection_type: open
  name: AlayaCare Accounting Accounts work session outbox API
  slug: open-alayacare-work-session-outbox-api
common:
- group: agent
  href: https://artifacts.apis.io/alayacare/well-known/alayacare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alayacare-well-known.yml
- group: design
  href: https://artifacts.apis.io/alayacare/rules/alayacare-rules.yml
  title: ''
  type: Spectral
  url: rules/alayacare-rules.yml
- group: design
  href: https://artifacts.apis.io/alayacare/rules/alayacare-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alayacare-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alayacare/json-ld/alayacare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alayacare-context.jsonld
- group: design
  href: https://artifacts.apis.io/alayacare/vocabulary/alayacare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alayacare-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alayacare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alayacare/data-model/alayacare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alayacare-data-model.yml
- group: design
  href: https://artifacts.apis.io/alayacare/errors/alayacare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alayacare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alayacare/conformance/alayacare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alayacare-conformance.yml
- group: other
  href: https://artifacts.apis.io/alayacare/overlays/alayacare-branches-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alayacare-branches-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alayacare/llms/alayacare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alayacare-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alayacare.com/terms-and-conditions-2/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alayacare.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://alayacare.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://alayacare.com/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.alayacare.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://alayacare.com/platform/overview/whats-new/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.alayacare.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.alayacare.com/docs/getting-started
- group: other
  href: https://artifacts.apis.io/alayacare/capabilities/alayacare-capability-edges.yml
  title: AlayaCare Business Capability Map
  type: CapabilityMap
  url: capabilities/alayacare-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/alayacare/agentic-access/alayacare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alayacare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alayacare/security/alayacare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alayacare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alayacare/authentication/alayacare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alayacare-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://alayacare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://alayacare.github.io/external-integration-docs/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alayacare
- group: company
  title: ''
  type: Blog
  url: https://alayacare.com/blog/
- group: build
  title: ''
  type: IntegrationsBrochure
  url: https://alayacare.com/brochures/alayacare-integrations-and-apis/
- group: commercial
  title: ''
  type: APITerms
  url: https://alayacare.com/wp-content/uploads/2022/12/AlayaCare-API-Developer-Access-Terms-.pdf
- group: commercial
  href: https://artifacts.apis.io/alayacare/plans/alayacare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alayacare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alayacare/rate-limits/alayacare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alayacare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alayacare/finops/alayacare-finops.yml
  title: ''
  type: FinOps
  url: finops/alayacare-finops.yml
- group: commercial
  href: https://artifacts.apis.io/alayacare/terms/alayacare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alayacare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alayacare/eligibility/alayacare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alayacare-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alayacare/data-license/alayacare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alayacare-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: Developer docs require login and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.alayacare.com/docs/getting-started
  reason: partner-login
  state: gated
created: '2026-06-13'
description: AlayaCare is a cloud-based home and community care management platform providing REST APIs for managing client profiles, scheduling visits, documenting clinical care, processing billing and accounting, and tracking patient outcomes. The platform serves home care agencies, nursing registries, and government-funded community care programs globally. APIs cover clients, employees, scheduling, clinical records, tasks, forms, medications, accounting, and file management, with integration via REST and AWS SQS event streaming. AlayaCare also offers AlayaMarket, a staffing marketplace API for matching supply and demand organizations, and AlayaCare Residential for residential aged care settings.
examples:
- key_count: 9
  name: AlayaCare Medication Examples
  slug: alayacare-medication-examples
- key_count: 3
  name: AlayaCare Services Examples
  slug: alayacare-services-examples
finops:
- has_sources: false
  method: generated
  name: AlayaCare Finops
  primary_unit: ''
  service_category: ''
  slug: alayacare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alayacare.png
json_schemas:
- name: AccountList
  property_count: 4
  slug: alayacare-account-list
- name: Account
  property_count: 8
  slug: alayacare-account
- name: AlayaCare Accounting API Schemas
  property_count: 0
  slug: alayacare-accounting
- name: ActivityCodeList
  property_count: 4
  slug: alayacare-activity-code-list
- name: AttachmentAction
  property_count: 2
  slug: alayacare-attachment-action
- name: BillCodeCollectionQuerySchema
  property_count: 25
  slug: alayacare-bill-code-collection-query-schema
- name: BillCodeCreateSchema
  property_count: 25
  slug: alayacare-bill-code-create-schema
- name: BillCodeRateCreateSchema
  property_count: 7
  slug: alayacare-bill-code-rate-create-schema
- name: BillCodeRateQuerySchema
  property_count: 8
  slug: alayacare-bill-code-rate-query-schema
- name: BillCodeRateRRuleCreateSchema
  property_count: 6
  slug: alayacare-bill-code-rate-rrule-create-schema
- name: BillCodeRateRRuleQuerySchema
  property_count: 7
  slug: alayacare-bill-code-rate-rrule-query-schema
- name: BillCodeRateRRuleUpdateSchema
  property_count: 6
  slug: alayacare-bill-code-rate-rrule-update-schema
- name: BillCodeRateUpdateSchema
  property_count: 7
  slug: alayacare-bill-code-rate-update-schema
- name: BillCodeScalarQuerySchema
  property_count: 29
  slug: alayacare-bill-code-scalar-query-schema
- name: BillCodeStub
  property_count: 2
  slug: alayacare-bill-code-stub
- name: BillCodeUpdateSchema
  property_count: 24
  slug: alayacare-bill-code-update-schema
- name: BillingCycleCollection
  property_count: 5
  slug: alayacare-billing-cycle-collection
- name: BillingCycle
  property_count: 24
  slug: alayacare-billing-cycle
- name: BlockedEmployeeList
  property_count: 4
  slug: alayacare-blocked-employee-list
- name: BranchList
  property_count: 4
  slug: alayacare-branch-list
- name: BulkDeleteActionRequest
  property_count: 1
  slug: alayacare-bulk-delete-action-request
- name: BulkUpdateActionRequest
  property_count: 5
  slug: alayacare-bulk-update-action-request
- name: BulkUpdateActionResponse
  property_count: 1
  slug: alayacare-bulk-update-action-response
- name: BulkUpdatePatchActionRequest
  property_count: 1
  slug: alayacare-bulk-update-patch-action-request
- name: BulkUpdateStatusActionRequest
  property_count: 1
  slug: alayacare-bulk-update-status-action-request
- name: CarePlanCreate
  property_count: 3
  slug: alayacare-care-plan-create
- name: CarePlanDetails
  property_count: 15
  slug: alayacare-care-plan-details
- name: CarePlanDiagnosisList
  property_count: 1
  slug: alayacare-care-plan-diagnosis-list
- name: CarePlanDiagnosis
  property_count: 20
  slug: alayacare-care-plan-diagnosis
- name: CarePlanGoalList
  property_count: 1
  slug: alayacare-care-plan-goal-list
- name: CarePlanGoal
  property_count: 24
  slug: alayacare-care-plan-goal
- name: CarePlanList
  property_count: 4
  slug: alayacare-care-plan-list
- name: CarePlanSummary
  property_count: 12
  slug: alayacare-care-plan-summary
- name: CarePlanTags
  property_count: 4
  slug: alayacare-care-plan-tags
- name: CarePlanUpdate
  property_count: 3
  slug: alayacare-care-plan-update
- name: CareProviderNoteCategoryCursorList
  property_count: 2
  slug: alayacare-care-provider-note-category-cursor-list
- name: CareProviderNoteCursorList
  property_count: 2
  slug: alayacare-care-provider-note-cursor-list
- name: CareProviderNoteDetail
  property_count: 11
  slug: alayacare-care-provider-note-detail
- name: AlayaCare Careplan API Schemas
  property_count: 0
  slug: alayacare-careplan
- name: ClientContactCreate
  property_count: 15
  slug: alayacare-client-contact-create
- name: ClientContact
  property_count: 15
  slug: alayacare-client-contact
- name: ClientCreate
  property_count: 10
  slug: alayacare-client-create
- name: ClientDetails
  property_count: 14
  slug: alayacare-client-details
- name: ClientList
  property_count: 4
  slug: alayacare-client-list
- name: AlayaCare Client API Schemas
  property_count: 0
  slug: alayacare-client
- name: ClientStatusCreated
  property_count: 1
  slug: alayacare-client-status-created
- name: ClientStatusDetails
  property_count: 9
  slug: alayacare-client-status-details
- name: ClientStatusList
  property_count: 4
  slug: alayacare-client-status-list
- name: AlayaCare Clinical API Schemas
  property_count: 0
  slug: alayacare-clinical
- name: ContactList
  property_count: 4
  slug: alayacare-contact-list
- name: CostCentreClientCreate
  property_count: 2
  slug: alayacare-cost-centre-client-create
- name: CostCentreClientResponse
  property_count: 2
  slug: alayacare-cost-centre-client-response
- name: CostCentreEmployeeCreateSchema
  property_count: 2
  slug: alayacare-cost-centre-employee-create-schema
- name: CostCentreEmployeeResponse
  property_count: 2
  slug: alayacare-cost-centre-employee-response
- name: CostCentreList
  property_count: 4
  slug: alayacare-cost-centre-list
- name: CreateCarePlanDiagnosis
  property_count: 9
  slug: alayacare-create-care-plan-diagnosis
- name: CreateCarePlanGoal
  property_count: 12
  slug: alayacare-create-care-plan-goal
- name: CreateCarePlanIntervention
  property_count: 17
  slug: alayacare-create-care-plan-intervention
- name: DailyActivityList
  property_count: 4
  slug: alayacare-daily-activity-list
- name: DeleteDirectoryActionSchema
  property_count: 1
  slug: alayacare-delete-directory-action-schema
- name: DemandTakeRateCollectionResponse
  property_count: 1
  slug: alayacare-demand-take-rate-collection-response
- name: DemandTakeRateCreateRequest
  property_count: 1
  slug: alayacare-demand-take-rate-create-request
- name: DepartmentList
  property_count: 4
  slug: alayacare-department-list
- name: DesignationList
  property_count: 4
  slug: alayacare-designation-list
- name: EmployeeContactCreate
  property_count: 8
  slug: alayacare-employee-contact-create
- name: EmployeeContactDetails
  property_count: 9
  slug: alayacare-employee-contact-details
- name: EmployeeContactUpdate
  property_count: 7
  slug: alayacare-employee-contact-update
- name: EmployeeCreate
  property_count: 21
  slug: alayacare-employee-create
- name: EmployeeDetails
  property_count: 28
  slug: alayacare-employee-details
- name: EmployeeList
  property_count: 4
  slug: alayacare-employee-list
- name: EmployeeNotesCreate
  property_count: 3
  slug: alayacare-employee-notes-create
- name: EmployeeNotesDetailsList
  property_count: 4
  slug: alayacare-employee-notes-details-list
- name: EmployeeNotesDetails
  property_count: 6
  slug: alayacare-employee-notes-details
- name: AlayaCare Employee API Schemas
  property_count: 0
  slug: alayacare-employee
- name: EmployeeSkillCreate
  property_count: 3
  slug: alayacare-employee-skill-create
- name: EmployeeSkillDetails
  property_count: 7
  slug: alayacare-employee-skill-details
- name: EmployeeSkillList
  property_count: 4
  slug: alayacare-employee-skill-list
- name: EmployeeSkillUpdate
  property_count: 2
  slug: alayacare-employee-skill-update
- name: EmployeeStatusUpdate
  property_count: 2
  slug: alayacare-employee-status-update
- name: EmployeeUpdate
  property_count: 18
  slug: alayacare-employee-update
- name: EmploymentTypeDetailsList
  property_count: 4
  slug: alayacare-employment-type-details-list
- name: EVVExportLatestExportDate
  property_count: 1
  slug: alayacare-evvexport-latest-export-date
- name: EVVExportList
  property_count: 4
  slug: alayacare-evvexport-list
- name: EVVExport
  property_count: 17
  slug: alayacare-evvexport
- name: EVVVisitList
  property_count: 4
  slug: alayacare-evvvisit-list
- name: FacilityList
  property_count: 4
  slug: alayacare-facility-list
- name: FacilityVisitCreate
  property_count: 12
  slug: alayacare-facility-visit-create
- name: FacilityVisitDetails
  property_count: 27
  slug: alayacare-facility-visit-details
- name: FacilityVisitList
  property_count: 4
  slug: alayacare-facility-visit-list
- name: FacilityVisit
  property_count: 16
  slug: alayacare-facility-visit
- name: FacilityVisitUpdate
  property_count: 10
  slug: alayacare-facility-visit-update
- name: FormList
  property_count: 4
  slug: alayacare-form-list
- name: FunderCreateSchema
  property_count: 0
  slug: alayacare-funder-create-schema
- name: FunderList
  property_count: 4
  slug: alayacare-funder-list
- name: FunderScalarSchema
  property_count: 0
  slug: alayacare-funder-scalar-schema
- name: FunderUpdateSchema
  property_count: 0
  slug: alayacare-funder-update-schema
- name: GoalTypeList
  property_count: 1
  slug: alayacare-goal-type-list
- name: GroupList
  property_count: 4
  slug: alayacare-group-list
- name: GroupsList
  property_count: 4
  slug: alayacare-groups-list
- name: InboxClientTasksUpdateRequest
  property_count: 1
  slug: alayacare-inbox-client-tasks-update-request
- name: InboxFormSubmissionCreationRequest
  property_count: 6
  slug: alayacare-inbox-form-submission-creation-request
- name: InboxFormSubmissionCreationResponse
  property_count: 7
  slug: alayacare-inbox-form-submission-creation-response
- name: InboxFormTemplateDetailResponse
  property_count: 20
  slug: alayacare-inbox-form-template-detail-response
- name: InboxOfferAcceptRequest
  property_count: 1
  slug: alayacare-inbox-offer-accept-request
- name: InboxOfferDeclineRequest
  property_count: 2
  slug: alayacare-inbox-offer-decline-request
- name: InboxOfferDetailResponse
  property_count: 9
  slug: alayacare-inbox-offer-detail-response
- name: InboxOfferPageResponse
  property_count: 5
  slug: alayacare-inbox-offer-page-response
- name: InboxReferralCancelRequest
  property_count: 1
  slug: alayacare-inbox-referral-cancel-request
- name: InboxReferralDetailResponse
  property_count: 9
  slug: alayacare-inbox-referral-detail-response
- name: InboxReferralPageResponse
  property_count: 5
  slug: alayacare-inbox-referral-page-response
- name: InboxSequencePageResponse
  property_count: 5
  slug: alayacare-inbox-sequence-page-response
- name: InboxVisitAssignRequest
  property_count: 6
  slug: alayacare-inbox-visit-assign-request
- name: InboxVisitDetailResponse
  property_count: 3
  slug: alayacare-inbox-visit-detail-response
- name: InboxVisitRescheduleResponse
  property_count: 3
  slug: alayacare-inbox-visit-reschedule-response
- name: InboxVisitScheduleRequest
  property_count: 5
  slug: alayacare-inbox-visit-schedule-request
- name: InboxVisitScheduleResponse
  property_count: 6
  slug: alayacare-inbox-visit-schedule-response
- name: InboxVisitTasksCreationResponse
  property_count: 1
  slug: alayacare-inbox-visit-tasks-creation-response
- name: InboxWorkSessionEndRequest
  property_count: 7
  slug: alayacare-inbox-work-session-end-request
- name: InboxWorkSessionStartRequest
  property_count: 6
  slug: alayacare-inbox-work-session-start-request
- name: InboxWorkSessionStartResponse
  property_count: 7
  slug: alayacare-inbox-work-session-start-response
- name: InterventionList
  property_count: 4
  slug: alayacare-intervention-list
- name: Intervention
  property_count: 28
  slug: alayacare-intervention
- name: InterventionTypeList
  property_count: 1
  slug: alayacare-intervention-type-list
- name: InvoiceQuerySchema
  property_count: 31
  slug: alayacare-invoice-query-schema
- name: IvrVisitInterventions
  property_count: 6
  slug: alayacare-ivr-visit-interventions
- name: AlayaCare Market API Schemas
  property_count: 0
  slug: alayacare-market
- name: MedicationAdministrationCreate
  property_count: 37
  slug: alayacare-medication-administration-create
- name: MedicationAdministrationList
  property_count: 4
  slug: alayacare-medication-administration-list
- name: MedicationAdministration
  property_count: 37
  slug: alayacare-medication-administration
- name: MedicationCreate
  property_count: 34
  slug: alayacare-medication-create
- name: AlayaCare Medication API Schemas
  property_count: 0
  slug: alayacare-medication
- name: MedicationUpdate
  property_count: 20
  slug: alayacare-medication-update
- name: OrgAdminFilePresignedDetailResponse
  property_count: 1
  slug: alayacare-org-admin-file-presigned-detail-response
- name: OrgAdminMessageDetailResponse
  property_count: 3
  slug: alayacare-org-admin-message-detail-response
- name: OrgAdminMessagePageResponse
  property_count: 5
  slug: alayacare-org-admin-message-page-response
- name: OrgAdminMessageSendRequest
  property_count: 5
  slug: alayacare-org-admin-message-send-request
- name: OutboxBundleOfferCreateRequest
  property_count: 4
  slug: alayacare-outbox-bundle-offer-create-request
- name: OutboxBundleOfferCreateResponse
  property_count: 2
  slug: alayacare-outbox-bundle-offer-create-response
- name: OutboxFormSubmissionDetailResponse
  property_count: 11
  slug: alayacare-outbox-form-submission-detail-response
- name: OutboxOfferAssignRequest
  property_count: 1
  slug: alayacare-outbox-offer-assign-request
- name: OutboxOfferAssignmentSettingUpdateRequest
  property_count: 1
  slug: alayacare-outbox-offer-assignment-setting-update-request
- name: OutboxOfferAssignmentSettingUpdateResponse
  property_count: 1
  slug: alayacare-outbox-offer-assignment-setting-update-response
- name: OutboxOfferCloseRequest
  property_count: 2
  slug: alayacare-outbox-offer-close-request
- name: OutboxOfferCreateRequest
  property_count: 8
  slug: alayacare-outbox-offer-create-request
- name: OutboxOfferDetailResponse
  property_count: 11
  slug: alayacare-outbox-offer-detail-response
- name: OutboxOfferMatchPageResponse
  property_count: 5
  slug: alayacare-outbox-offer-match-page-response
- name: OutboxOfferPageResponse
  property_count: 5
  slug: alayacare-outbox-offer-page-response
- name: OutboxReferralCancelRequest
  property_count: 2
  slug: alayacare-outbox-referral-cancel-request
- name: OutboxReferralCreateRequest
  property_count: 8
  slug: alayacare-outbox-referral-create-request
- name: OutboxReferralDetailResponse
  property_count: 9
  slug: alayacare-outbox-referral-detail-response
- name: OutboxReferralPageResponse
  property_count: 5
  slug: alayacare-outbox-referral-page-response
- name: OutboxReferralUpdateRequest
  property_count: 9
  slug: alayacare-outbox-referral-update-request
- name: OutboxSequencePageResponse
  property_count: 5
  slug: alayacare-outbox-sequence-page-response
- name: OutboxShiftOfferCreateRequest
  property_count: 4
  slug: alayacare-outbox-shift-offer-create-request
- name: OutboxShiftOfferCreateResponse
  property_count: 2
  slug: alayacare-outbox-shift-offer-create-response
- name: OutboxVisitDetailResponse
  property_count: 4
  slug: alayacare-outbox-visit-detail-response
- name: OutboxVisitPageResponse
  property_count: 5
  slug: alayacare-outbox-visit-page-response
- name: OutboxWorkSessionPageResponse
  property_count: 1
  slug: alayacare-outbox-work-session-page-response
- name: PaginatedList
  property_count: 4
  slug: alayacare-paginated-list
- name: PaginatedSubTaskList
  property_count: 1
  slug: alayacare-paginated-sub-task-list
- name: PayorInvoicingBillingPeriodCollection
  property_count: 5
  slug: alayacare-payor-invoicing-billing-period-collection
- name: PayorInvoicingBillingPeriod
  property_count: 28
  slug: alayacare-payor-invoicing-billing-period
- name: PremiumCreateSchema
  property_count: 4
  slug: alayacare-premium-create-schema
- name: PremiumExtendedSchema
  property_count: 7
  slug: alayacare-premium-extended-schema
- name: PremiumUpdateSchema
  property_count: 3
  slug: alayacare-premium-update-schema
- name: PremiumsList
  property_count: 4
  slug: alayacare-premiums-list
- name: PrivateInvoicesSchema
  property_count: 15
  slug: alayacare-private-invoices-schema
- name: ProfilePictureUrl
  property_count: 1
  slug: alayacare-profile-picture-url
- name: ProgressNoteCreate
  property_count: 3
  slug: alayacare-progress-note-create
- name: ProgressNoteDetails
  property_count: 9
  slug: alayacare-progress-note-details
- name: ProgressNotesList
  property_count: 4
  slug: alayacare-progress-notes-list
- name: RegionalTakeRateDetailResponse
  property_count: 1
  slug: alayacare-regional-take-rate-detail-response
- name: RegionalTakeRateUpdateRequest
  property_count: 1
  slug: alayacare-regional-take-rate-update-request
- name: RiskCreate
  property_count: 3
  slug: alayacare-risk-create
- name: RiskDetails
  property_count: 8
  slug: alayacare-risk-details
- name: RiskList
  property_count: 4
  slug: alayacare-risk-list
- name: RiskUpdate
  property_count: 3
  slug: alayacare-risk-update
- name: RoleList
  property_count: 4
  slug: alayacare-role-list
- name: AlayaCare Scheduler API Schemas
  property_count: 0
  slug: alayacare-scheduler
- name: ServiceDetails
  property_count: 19
  slug: alayacare-service-details
- name: ServiceFormList
  property_count: 4
  slug: alayacare-service-form-list
- name: ServiceStatusCreate
  property_count: 5
  slug: alayacare-service-status-create
- name: ServiceTagList
  property_count: 4
  slug: alayacare-service-tag-list
- name: ServiceUpdate
  property_count: 8
  slug: alayacare-service-update
- name: AlayaCare Services API Schemas
  property_count: 0
  slug: alayacare-services
- name: SkillCategoryList
  property_count: 4
  slug: alayacare-skill-category-list
- name: SkillCreate
  property_count: 4
  slug: alayacare-skill-create
- name: SkillDetails
  property_count: 5
  slug: alayacare-skill-details
- name: SkillList
  property_count: 4
  slug: alayacare-skill-list
- name: SkillUpdate
  property_count: 3
  slug: alayacare-skill-update
- name: StatusHealthzResponse
  property_count: 1
  slug: alayacare-status-healthz-response
- name: StatusReasonsList
  property_count: 4
  slug: alayacare-status-reasons-list
- name: Sub Task Patch Request
  property_count: 5
  slug: alayacare-sub-task-patch-request
- name: Sub Task
  property_count: 10
  slug: alayacare-sub-task
- name: SubmissionList
  property_count: 5
  slug: alayacare-submission-list
- name: Submission
  property_count: 28
  slug: alayacare-submission
- name: SuccessProgressNoteCreate
  property_count: 3
  slug: alayacare-success-progress-note-create
- name: Success
  property_count: 1
  slug: alayacare-success
- name: SysAdminMessageDetailResponse
  property_count: 3
  slug: alayacare-sys-admin-message-detail-response
- name: SysAdminMessagePageResponse
  property_count: 5
  slug: alayacare-sys-admin-message-page-response
- name: SysAdminOfferDetailResponse
  property_count: 11
  slug: alayacare-sys-admin-offer-detail-response
- name: SysAdminReferralDetailResponse
  property_count: 10
  slug: alayacare-sys-admin-referral-detail-response
- name: SysAdminReferralPageResponse
  property_count: 5
  slug: alayacare-sys-admin-referral-page-response
- name: SysAdminSequencePageResponse
  property_count: 5
  slug: alayacare-sys-admin-sequence-page-response
- name: SysAdminVisitDetailResponse
  property_count: 4
  slug: alayacare-sys-admin-visit-detail-response
- name: SysAdminVisitPageResponse
  property_count: 5
  slug: alayacare-sys-admin-visit-page-response
- name: TaskCommentList
  property_count: 0
  slug: alayacare-task-comment-list
- name: Task Comment
  property_count: 6
  slug: alayacare-task-comment
- name: Task Patch Request
  property_count: 12
  slug: alayacare-task-patch-request
- name: Task
  property_count: 24
  slug: alayacare-task
- name: TaskUpdate
  property_count: 8
  slug: alayacare-task-update
- name: AlayaCare Tasks API Schemas
  property_count: 0
  slug: alayacare-tasks
- name: AlayaCare Tasks-V2 API Schemas
  property_count: 0
  slug: alayacare-tasks-v2
- name: TimeOffList
  property_count: 4
  slug: alayacare-time-off-list
- name: TransactionExtendedSchema
  property_count: 22
  slug: alayacare-transaction-extended-schema
- name: TransactionSchema
  property_count: 20
  slug: alayacare-transaction-schema
- name: UnavailabilitiesList
  property_count: 4
  slug: alayacare-unavailabilities-list
- name: UnavailabilityCreate
  property_count: 6
  slug: alayacare-unavailability-create
- name: UnavailabilityCreated
  property_count: 1
  slug: alayacare-unavailability-created
- name: Unavailability
  property_count: 9
  slug: alayacare-unavailability
- name: UnavailabilityUpdate
  property_count: 6
  slug: alayacare-unavailability-update
- name: UpdateCarePlanDiagnosis
  property_count: 9
  slug: alayacare-update-care-plan-diagnosis
- name: UpdateCarePlanGoal
  property_count: 12
  slug: alayacare-update-care-plan-goal
- name: VisitAccounting
  property_count: 4
  slug: alayacare-visit-accounting
- name: VisitInterventionsList
  property_count: 4
  slug: alayacare-visit-interventions-list
- name: VisitInterventionsUpdate
  property_count: 1
  slug: alayacare-visit-interventions-update
- name: VisitNoteCreate
  property_count: 1
  slug: alayacare-visit-note-create
- name: VisitPremiumCreateSchema
  property_count: 4
  slug: alayacare-visit-premium-create-schema
- name: VisitPremiumDetails
  property_count: 4
  slug: alayacare-visit-premium-details
- name: VisitPremiumUpdateSchema
  property_count: 3
  slug: alayacare-visit-premium-update-schema
- name: VisitPremiumsList
  property_count: 4
  slug: alayacare-visit-premiums-list
- name: Visit
  property_count: 15
  slug: alayacare-visit
- name: VisitSubmissionCountResponse
  property_count: 1
  slug: alayacare-visit-submission-count-response
- name: VisitTagCreate
  property_count: 0
  slug: alayacare-visit-tag-create
- name: VisitTagList
  property_count: 4
  slug: alayacare-visit-tag-list
- name: VisitVerificationDetails
  property_count: 6
  slug: alayacare-visit-verification-details
- name: VitalCreate
  property_count: 12
  slug: alayacare-vital-create
- name: VitalLatestList
  property_count: 4
  slug: alayacare-vital-latest-list
- name: VitalList
  property_count: 4
  slug: alayacare-vital-list
- name: VitalMetadataList
  property_count: 1
  slug: alayacare-vital-metadata-list
- name: Vital
  property_count: 14
  slug: alayacare-vital
jsonld:
- class_count: 16
  name: Alayacare Context
  property_count: 49
  slug: alayacare-context
layout: provider
modified: '2026-06-13'
name: AlayaCare
nav: Providers
network: true
overview: 'AlayaCare publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 113 APIs, including Accounts API, Activities of Daily Living (ADL) API, Activity Codes API, and 110 more. Tagged areas include Home Care, Community Care, Healthcare, Scheduling, and Clinical.


  The AlayaCare catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AlayaCare''s developer surface includes changelog, API reference, getting-started guide, authentication, documentation, GitHub presence, engineering blog, and 28 more developer resources.'
plans:
- name: AlayaCare Plans Pricing
  plan_count: 4
  slug: alayacare-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: AlayaCare Rate Limits
  slug: alayacare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: AlayaCare — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: alayacare-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: AlayaCare API Rules
  rule_count: 50
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 17
  slug: alayacare-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.27
  coverage:
    artifact_dirs: 34
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 69.6
    developer_ergonomics: 57.4
    discoverability: 82.1
    operational_transparency: 26.2
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 74.0
      derived: 0
      marker_coverage: 0.0
      total: 104
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/alayacare/alayacare-2026-06-20T171503.png
security:
- kind: authentication
  name: AlayaCare Authentication
  slug: alayacare-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AlayaCare Domain Security
  slug: alayacare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: alayacare-billcodes-create-and-retrieve
  slug: alayacare-billcodes-create-and-retrieve
  url: https://artifacts.apis.io/alayacare/skills/alayacare-billcodes-create-and-retrieve.md
- name: alayacare-create-and-retrieve-account
  slug: alayacare-create-and-retrieve-account
  url: https://artifacts.apis.io/alayacare/skills/alayacare-create-and-retrieve-account.md
- name: alayacare-create-and-retrieve-service
  slug: alayacare-create-and-retrieve-service
  url: https://artifacts.apis.io/alayacare/skills/alayacare-create-and-retrieve-service.md
- name: alayacare-create-and-retrieve-visit
  slug: alayacare-create-and-retrieve-visit
  url: https://artifacts.apis.io/alayacare/skills/alayacare-create-and-retrieve-visit.md
slug: alayacare
tags:
- Home Care
- Community Care
- Healthcare
- Scheduling
- Clinical
- Billing
- Client Management
- Care Management
- Aged Care
- Workforce Management
website: https://alayacare.com/
---
