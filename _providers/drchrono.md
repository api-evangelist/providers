---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 164
  human_in_the_loop: 0
  name: drchrono Agentic Access
  operation_count: 331
  slug: drchrono-agentic-access
  summary_line: 331 operations · 164 acting
api_count: 2
apis:
- baseURL: https://app.drchrono.com/api
  baseurl_source: declared
  description: Create and manage administrative resources
  name: drchrono Administrative API
  phrasing_intents:
  - id: user_groups_list
    intent: List user groups
    question: What user groups exist in the practice?
  - id: doctor_options_list
    intent: List doctor options in the practice group
    question: What settings or options are configured for doctors in the practice group?
  - id: doctors_read
    intent: Retrieve a doctor
    question: How do I get the profile of one doctor by ID?
  - id: users_read
    intent: Retrieve a user
    question: How do I find out which user is currently logged in?
  - id: users_list
    intent: List practice users
    question: Who are the users in my drchrono practice?
  - id: doctor_options_read
    intent: Retrieve a doctor's options
    question: How do I read one doctor options record by ID?
  - id: doctors_list
    intent: List doctors in the practice group
    question: Which doctors are in my practice group?
  - id: user_groups_read
    intent: Retrieve a user group
    question: How do I see who belongs to a particular user group?
  phrasing_ops: 8
  slug: drchrono-administrative-api
- baseURL: https://app.drchrono.com/api
  baseurl_source: declared
  description: Search Audit Logs
  name: drchrono Audit API
  phrasing_intents:
  - id: audit_log_list
    intent: Search audit logs
    question: Who accessed a patient's chart and when?
  phrasing_ops: 1
  slug: drchrono-audit-api
- baseURL: https://app.drchrono.com/api
  baseurl_source: declared
  description: The Availability API from drchrono — 1 operation(s) for availability.
  name: drchrono Availability API
  phrasing_intents:
  - id: availability
    intent: Find open appointment slots
    question: What appointment slots are open at an office on a given day?
  phrasing_ops: 1
  slug: drchrono-availability-api
- baseURL: https://app.drchrono.com/api
  baseurl_source: declared
  description: Create and manage billing resources
  name: drchrono Billing API
  phrasing_intents:
  - id: daysheet_charges_list
    intent: Run the daysheet charges report
    question: What charges did we post between two dates on the daysheet?
  - id: eligibility_checks_list
    intent: Search past insurance eligibility checks
    question: Which insurance eligibility checks have been run for a patient?
  - id: patient_authorizations_list
    intent: Search patient insurance authorizations
    question: Which prior authorizations are on file for a patient?
  - id: custom_insurance_plan_names_read
    intent: Retrieve a custom insurance plan name
    question: How do I look up one custom insurance plan name by ID?
  - id: line_items_list_create
    intent: Request a bulk export of billing line items
    question: Can I request billing line items in bulk for a service date range?
  - id: line_items_list_list
    intent: Fetch a batch of billing line items
    question: Where do I collect the results of a bulk line items request?
  - id: day_sheet_patient_payments_list
    intent: Run the daysheet cash report
    question: How much cash did patients pay us over a date range?
  - id: eligibility_checks_read
    intent: Retrieve a past eligibility check
    question: How do I see the result of one specific eligibility check?
  phrasing_ops: 38
  slug: drchrono-billing-api
- baseURL: https://app.drchrono.com/api
  baseurl_source: declared
  description: Create and manage clinical resources
  name: drchrono Clinical API
  phrasing_intents:
  - id: claim_billing_notes_create
    intent: Add a billing note to a claim
    question: How do I add a billing note to an appointment's claim in drchrono?
  - id: claim_billing_notes_list
    intent: List claim billing notes
    question: Can I see the billing notes attached to a patient's claim?
  - id: signed_consent_forms_create
    intent: Record a patient's consent form signature
    question: How do I record that a patient signed a consent form for an appointment?
  - id: signed_consent_forms_partial_update
    intent: Update or archive a consent signature
    question: Can I archive a patient's consent form signature?
  - id: signed_consent_forms_list
    intent: List signed consent forms
    question: Which consent forms has a patient already signed?
  - id: custom_appointment_fields_create
    intent: Create a custom appointment field
    question: How do I add my own field to appointments?
  - id: custom_appointment_fields_list
    intent: List custom appointment fields
    question: What custom fields have we added to appointments?
  - id: lab_orders_update
    intent: Replace a lab order
    question: How do I overwrite a lab order with fully updated details?
  phrasing_ops: 231
  slug: drchrono-clinical-api
- baseURL: https://app.drchrono.com/api
  baseurl_source: declared
  description: Create and manage practice management resources
  name: drchrono Practice Management API
  phrasing_intents:
  - id: doctor_work_schedule_update
    intent: Replace a doctor's entire work schedule
    question: Can I overwrite a doctor's whole work schedule in one request?
  - id: doctor_work_schedule_partial_update
    intent: Adjust part of a doctor's work schedule
    question: Can I change just one day of a doctor's work schedule without resending the rest?
  - id: doctor_work_schedule_read
    intent: Retrieve a doctor work schedule
    question: How do I look up a specific doctor work schedule by its ID?
  - id: messages_create
    intent: Add a message to the message center
    question: Can I post a new message into a doctor's message center through the API?
  - id: messages_list
    intent: Search messages in the message center
    question: How do I list messages in a doctor's message center for one patient?
  - id: task_categories_create
    intent: Create a task category
    question: Can I add a new category for organizing tasks?
  - id: task_categories_list
    intent: List task categories
    question: What task categories are set up in my practice?
  - id: offices_add_exam_room
    intent: Add an exam room to an office
    question: Can I add a new exam room to an existing office?
  phrasing_ops: 52
  slug: drchrono-practice-management-api
- description: The ONC-certified SMART on FHIR R4 interoperability API for the DrChrono EHR. Read-only, 27 US Core resource types, FHIR 4.0.1, with a live CapabilityStatement, SMART App Launch discovery, OpenID Conn
  name: drchrono SMART on FHIR R4 API
  slug: drchrono-fhir-r4-api
arazzos:
- description: Read a patient record, book an appointment, then read the appointment back to confirm it was created.
  name: drChrono Appointment Scheduling
  slug: drchrono-appointment-scheduling-workflow
- description: Pull a patient chart by reading the patient, listing problems and medications, and exporting a C-CDA document.
  name: drChrono Chart Export
  slug: drchrono-chart-export-workflow
- description: Document a patient visit by recording a problem, a medication, and a clinical note.
  name: drChrono Clinical Documentation
  slug: drchrono-clinical-documentation-workflow
- description: Run the revenue cycle by checking insurance eligibility, reviewing day sheet charges, and adding a claim billing note.
  name: drChrono Eligibility and Billing
  slug: drchrono-eligibility-and-billing-workflow
- description: Search for an existing patient by name and update it if found, otherwise create a new patient record.
  name: drChrono Patient Registration (Upsert)
  slug: drchrono-patient-registration-workflow
artifact_total: 205
asyncapis:
- description: 'AsyncAPI description of the DrChrono EHR webhook surface, generated faithfully from the webhook reference DrChrono publishes at https://app.drchrono.com/api-docs/. Every event name, header, body key, '
  name: DrChrono EHR Webhooks
  slug: drchrono-webhooks-asyncapi
collections:
- collection_type: open
  name: DrChrono EHR REST Administrative API
  slug: open-drchrono-administrative-api
- collection_type: open
  name: DrChrono EHR REST Administrative Audit API
  slug: open-drchrono-audit-api
- collection_type: open
  name: DrChrono EHR REST Administrative Availability API
  slug: open-drchrono-availability-api
- collection_type: open
  name: DrChrono EHR REST Administrative Billing API
  slug: open-drchrono-billing-api
- collection_type: open
  name: DrChrono EHR REST Administrative Clinical API
  slug: open-drchrono-clinical-api
- collection_type: open
  name: DrChrono EHR REST Administrative Practice Management API
  slug: open-drchrono-practice-management-api
common:
- group: design
  href: https://artifacts.apis.io/drchrono/rules/drchrono-rules.yml
  title: ''
  type: Spectral
  url: rules/drchrono-rules.yml
- group: design
  href: https://artifacts.apis.io/drchrono/rules/drchrono-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/drchrono-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/drchrono/json-ld/drchrono-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/drchrono-context.jsonld
- group: design
  href: https://artifacts.apis.io/drchrono/vocabulary/drchrono-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drchrono-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/drchrono/hosts/drchrono-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drchrono-hosts.yml
- group: build
  href: https://artifacts.apis.io/drchrono/integrations/drchrono-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/drchrono-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/drchrono/vendors/drchrono-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drchrono-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.drchrono.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.drchrono.com/feed/
- group: other
  href: https://artifacts.apis.io/drchrono/capabilities/drchrono-capability-edges.yml
  title: drchrono Business Capability Map
  type: CapabilityMap
  url: capabilities/drchrono-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/drchrono/conventions/drchrono-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drchrono-conventions.yml
- group: design
  href: https://artifacts.apis.io/drchrono/errors/drchrono-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/drchrono-problem-types.yml
- group: design
  href: https://artifacts.apis.io/drchrono/lifecycle/drchrono-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drchrono-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/drchrono/lifecycle/drchrono-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/drchrono-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/drchrono/changelog/drchrono-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/drchrono-changelog.yml
- group: design
  href: https://artifacts.apis.io/drchrono/conformance/drchrono-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drchrono-conformance.yml
- group: auth
  href: https://artifacts.apis.io/drchrono/conformance/drchrono-conformance.yml
  title: ''
  type: Compliance
  url: conformance/drchrono-conformance.yml
- group: design
  href: https://artifacts.apis.io/drchrono/data-model/drchrono-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drchrono-data-model.yml
- group: agent
  href: https://artifacts.apis.io/drchrono/well-known/drchrono-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drchrono-well-known.yml
- group: agent
  href: https://artifacts.apis.io/drchrono/llms/drchrono-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drchrono-llms.txt
- group: docs
  href: https://artifacts.apis.io/drchrono/asyncapi/drchrono-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/drchrono-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/drchrono/asyncapi/drchrono-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/drchrono-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/drchrono/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/drchrono/sandbox/drchrono-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/drchrono-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/drchrono/security/drchrono-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/drchrono-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/drchrono/security/drchrono-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/drchrono-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/drchrono/mcp/drchrono-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/drchrono-mcp.yml
- group: other
  href: https://artifacts.apis.io/drchrono/fhir/drchrono-fhir-r4-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: fhir/drchrono-fhir-r4-capabilitystatement.json
- group: other
  href: https://artifacts.apis.io/drchrono/fhir/drchrono-fhir.yml
  title: ''
  type: FHIR
  url: fhir/drchrono-fhir.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.drchrono.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://app.drchrono.com/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://app.drchrono.com/api-docs/tutorial/
- group: operate
  title: ''
  type: Support
  url: https://support.drchrono.com/home/api
- group: start
  title: ''
  type: SignUp
  url: https://www.drchrono.com/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drchrono.com/privacy-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.drchrono.com/security-policy/
- group: auth
  title: ''
  type: BugBounty
  url: https://hackerone.com/drchrono
- group: agent
  href: https://artifacts.apis.io/drchrono/agentic-access/drchrono-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drchrono-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/drchrono/security/drchrono-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drchrono-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/drchrono/authentication/drchrono-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drchrono-authentication.yml
- group: auth
  href: https://artifacts.apis.io/drchrono/scopes/drchrono-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/drchrono-scopes.yml
- group: auth
  href: https://artifacts.apis.io/drchrono/scopes/drchrono-fhir-smart-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/drchrono-fhir-smart-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.drchrono.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.drchrono.com/api-docs/tutorial/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/drchrono
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/drchrono
- group: company
  title: ''
  type: Blog
  url: https://blog.drchrono.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.drchrono.com/plans-and-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.drchrono.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/drchrono
- group: commercial
  href: https://artifacts.apis.io/drchrono/plans/drchrono-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drchrono-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/drchrono/rate-limits/drchrono-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drchrono-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drchrono/finops/drchrono-finops.yml
  title: ''
  type: FinOps
  url: finops/drchrono-finops.yml
- group: company
  title: ''
  type: Partners
  url: https://www.drchrono.com/partners/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.drchrono.com/api-terms/
- group: commercial
  title: ''
  type: APITerms
  url: https://www.drchrono.com/api-development-terms-conditions/
- group: start
  title: ''
  type: SupportPortal
  url: https://support.drchrono.com/home/api
- group: design
  title: ''
  type: ArazzoWorkflows
  url: ''
- group: commercial
  href: https://artifacts.apis.io/drchrono/terms/drchrono-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/drchrono-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/drchrono/privacy/drchrono-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/drchrono-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/drchrono/eligibility/drchrono-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/drchrono-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/drchrono/ai-preferences/drchrono-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/drchrono-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/drchrono/data-license/drchrono-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/drchrono-data-license.yml
created: '2026-06-13'
description: drchrono, part of EverCommerce's EverHealth portfolio, is an all-in-one EHR, practice management and medical billing platform for independent US medical practices. It publishes two distinct machine-readable API surfaces. The proprietary REST v4 API (codename Hunt Valley) is an OAuth 2.0-secured contract of 170 paths and 329 operations covering patients, scheduling, clinical documentation, e-prescribing, labs, tasks, messaging and the full revenue cycle, published as a live OpenAPI 3.0 at https://app.drchrono.com/openapi-schema and complemented by a 27-event webhook surface. Alongside it drchrono runs a read-only, ONC-certified SMART on FHIR R4 server exposing 27 US Core resource types for USCDI interoperability, with SMART App Launch and OpenID Connect discovery, FHIR Bulk Data Export, and a public service base directory covering 105 practices. The two estates share no tokens, no scopes and no identifier space.
examples:
- key_count: 5
  name: Appointment Example
  slug: appointment-example
- key_count: 5
  name: Appointmentprofile Example
  slug: appointmentprofile-example
- key_count: 5
  name: Appointmenttemplate Example
  slug: appointmenttemplate-example
- key_count: 5
  name: Billinglineitem Example
  slug: billinglineitem-example
- key_count: 5
  name: Billingprofile Example
  slug: billingprofile-example
- key_count: 5
  name: Careplan Example
  slug: careplan-example
- key_count: 5
  name: Careteammember Example
  slug: careteammember-example
- key_count: 5
  name: Cashpayment Example
  slug: cashpayment-example
- key_count: 5
  name: Cashpaymentlog Example
  slug: cashpaymentlog-example
- key_count: 5
  name: Claimbillingnotes Example
  slug: claimbillingnotes-example
- key_count: 5
  name: Clinicalnote Example
  slug: clinicalnote-example
- key_count: 5
  name: Consentform Example
  slug: consentform-example
- key_count: 5
  name: Coverage Example
  slug: coverage-example
- key_count: 5
  name: Customappointmentfieldtype Example
  slug: customappointmentfieldtype-example
- key_count: 5
  name: Custominsuranceplanname Example
  slug: custominsuranceplanname-example
- key_count: 5
  name: Custompatientfieldtype Example
  slug: custompatientfieldtype-example
- key_count: 5
  name: Customvitaltype Example
  slug: customvitaltype-example
- key_count: 5
  name: Doctor Example
  slug: doctor-example
- key_count: 5
  name: Doctorfeeschedule Example
  slug: doctorfeeschedule-example
- key_count: 5
  name: Doctormessage Example
  slug: doctormessage-example
- key_count: 5
  name: Doctoroptions Example
  slug: doctoroptions-example
- key_count: 5
  name: Eobobject Example
  slug: eobobject-example
- key_count: 5
  name: Feeschedule Example
  slug: feeschedule-example
- key_count: 5
  name: Implantabledevice Example
  slug: implantabledevice-example
- key_count: 5
  name: Insurance Example
  slug: insurance-example
- key_count: 5
  name: Inventorycategory Example
  slug: inventorycategory-example
- key_count: 5
  name: Inventoryvaccine Example
  slug: inventoryvaccine-example
- key_count: 5
  name: Laborder Example
  slug: laborder-example
- key_count: 5
  name: Laborderdocument Example
  slug: laborderdocument-example
- key_count: 5
  name: Labresult Example
  slug: labresult-example
- key_count: 5
  name: Labtest Example
  slug: labtest-example
- key_count: 5
  name: Labvendorlocation Example
  slug: labvendorlocation-example
- key_count: 5
  name: Lineitemtransaction Example
  slug: lineitemtransaction-example
- key_count: 5
  name: Office Example
  slug: office-example
- key_count: 5
  name: Patient Example
  slug: patient-example
- key_count: 5
  name: Patientallergy Example
  slug: patientallergy-example
- key_count: 5
  name: Patientamendment Example
  slug: patientamendment-example
- key_count: 5
  name: Patientcommunication Example
  slug: patientcommunication-example
- key_count: 5
  name: Patientdrug Example
  slug: patientdrug-example
- key_count: 5
  name: Patientflagtype Example
  slug: patientflagtype-example
- key_count: 5
  name: Patientintervention Example
  slug: patientintervention-example
- key_count: 5
  name: Patientlabresultset Example
  slug: patientlabresultset-example
- key_count: 5
  name: Patientmessage Example
  slug: patientmessage-example
- key_count: 5
  name: Patientphysicalexam Example
  slug: patientphysicalexam-example
- key_count: 5
  name: Patientproblem Example
  slug: patientproblem-example
- key_count: 5
  name: Patientriskassessment Example
  slug: patientriskassessment-example
- key_count: 5
  name: Patientvaccinerecord Example
  slug: patientvaccinerecord-example
- key_count: 5
  name: Phonecalllog Example
  slug: phonecalllog-example
- key_count: 5
  name: Prescriptionmessage Example
  slug: prescriptionmessage-example
- key_count: 5
  name: Procedure Example
  slug: procedure-example
- key_count: 5
  name: Reminderprofile Example
  slug: reminderprofile-example
- key_count: 5
  name: Scannedclinicaldocument Example
  slug: scannedclinicaldocument-example
- key_count: 5
  name: Scheduleblock Example
  slug: scheduleblock-example
- key_count: 5
  name: Signedconsentform Example
  slug: signedconsentform-example
- key_count: 5
  name: Soapnotecustomreport Example
  slug: soapnotecustomreport-example
- key_count: 5
  name: Soapnotelineitemfieldtype Example
  slug: soapnotelineitemfieldtype-example
- key_count: 5
  name: Soapnotelineitemfieldvalue Example
  slug: soapnotelineitemfieldvalue-example
- key_count: 5
  name: Staff Example
  slug: staff-example
- key_count: 5
  name: Task Example
  slug: task-example
- key_count: 5
  name: Taskcategory Example
  slug: taskcategory-example
- key_count: 5
  name: Tasknote Example
  slug: tasknote-example
- key_count: 5
  name: Taskstatus Example
  slug: taskstatus-example
- key_count: 5
  name: Tasktemplate Example
  slug: tasktemplate-example
- key_count: 5
  name: Telemedicineappointment Example
  slug: telemedicineappointment-example
- key_count: 5
  name: Telemedicineappointmenteventlog Example
  slug: telemedicineappointmenteventlog-example
- key_count: 5
  name: Userprofile Example
  slug: userprofile-example
- key_count: 5
  name: Userprofilesgroup Example
  slug: userprofilesgroup-example
- key_count: 5
  name: Workschedule Example
  slug: workschedule-example
- key_count: 5
  name: Yellownotepad Example
  slug: yellownotepad-example
finops:
- has_sources: true
  method: derived
  name: drchrono Finops
  primary_unit: provider
  service_category: ''
  slug: drchrono-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drchrono.png
json_schemas:
- name: Appointment
  property_count: 57
  slug: appointment
- name: AppointmentProfile
  property_count: 9
  slug: appointmentprofile
- name: AppointmentTemplate
  property_count: 11
  slug: appointmenttemplate
- name: AsyncResourceError
  property_count: 3
  slug: asyncresourceerror
- name: AuditLog
  property_count: 13
  slug: auditlog
- name: BillingLineItem
  property_count: 31
  slug: billinglineitem
- name: BillingLineItemDeletion
  property_count: 3
  slug: billinglineitemdeletion
- name: BillingProfile
  property_count: 11
  slug: billingprofile
- name: CarePlan
  property_count: 12
  slug: careplan
- name: CareTeamMember
  property_count: 5
  slug: careteammember
- name: CashPayment
  property_count: 15
  slug: cashpayment
- name: CashPaymentLog
  property_count: 10
  slug: cashpaymentlog
- name: ClaimBillingNotes
  property_count: 5
  slug: claimbillingnotes
- name: ClinicalNote
  property_count: 5
  slug: clinicalnote
- name: ConsentForm
  property_count: 10
  slug: consentform
- name: Coverage
  property_count: 12
  slug: coverage
- name: CustomAppointmentFieldType
  property_count: 8
  slug: customappointmentfieldtype
- name: CustomInsurancePlanName
  property_count: 7
  slug: custominsuranceplanname
- name: CustomPatientFieldType
  property_count: 7
  slug: custompatientfieldtype
- name: CustomVitalType
  property_count: 10
  slug: customvitaltype
- name: Doctor
  property_count: 20
  slug: doctor
- name: DoctorFeeSchedule
  property_count: 24
  slug: doctorfeeschedule
- name: DoctorMessage
  property_count: 28
  slug: doctormessage
- name: DoctorOptions
  property_count: 13
  slug: doctoroptions
- name: Appointment
  property_count: 57
  slug: drchrono-appointment
- name: AuditLog
  property_count: 13
  slug: drchrono-audit-log
- name: BillingLineItem
  property_count: 31
  slug: drchrono-billing-line-item
- name: BillingProfile
  property_count: 11
  slug: drchrono-billing-profile
- name: CashPayment
  property_count: 15
  slug: drchrono-cash-payment
- name: Coverage
  property_count: 12
  slug: drchrono-coverage
- name: DoctorFeeSchedule
  property_count: 24
  slug: drchrono-doctor-fee-schedule
- name: DoctorMessage
  property_count: 28
  slug: drchrono-doctor-message
- name: DoctorMessageThread
  property_count: 18
  slug: drchrono-doctor-message-thread
- name: DoctorOptions
  property_count: 13
  slug: drchrono-doctor-options
- name: Doctor
  property_count: 20
  slug: drchrono-doctor
- name: InventoryVaccine
  property_count: 20
  slug: drchrono-inventory-vaccine
- name: LineItemTransaction
  property_count: 17
  slug: drchrono-line-item-transaction
- name: Office
  property_count: 18
  slug: drchrono-office
- name: PatientAuthorization
  property_count: 17
  slug: drchrono-patient-authorization
- name: PatientDrug
  property_count: 24
  slug: drchrono-patient-drug
- name: Patient
  property_count: 65
  slug: drchrono-patient
- name: PatientVaccineRecord
  property_count: 28
  slug: drchrono-patient-vaccine-record
- name: SoapNoteCustomReport
  property_count: 10
  slug: drchrono-soap-note-custom-report
- name: Task
  property_count: 15
  slug: drchrono-task
- name: TaskTemplate
  property_count: 14
  slug: drchrono-task-template
- name: UserProfile
  property_count: 8
  slug: drchrono-user-profile
- name: UserProfilesGroup
  property_count: 7
  slug: drchrono-user-profiles-group
- name: EOBObject
  property_count: 12
  slug: eobobject
- name: FeeSchedule
  property_count: 11
  slug: feeschedule
- name: FeeScheduleItem
  property_count: 23
  slug: feescheduleitem
- name: ImplantableDevice
  property_count: 16
  slug: implantabledevice
- name: Insurance
  property_count: 3
  slug: insurance
- name: InventoryCategory
  property_count: 7
  slug: inventorycategory
- name: InventoryVaccine
  property_count: 20
  slug: inventoryvaccine
- name: LabOrder
  property_count: 13
  slug: laborder
- name: LabOrderDocument
  property_count: 6
  slug: laborderdocument
- name: LabResult
  property_count: 17
  slug: labresult
- name: LabTest
  property_count: 12
  slug: labtest
- name: LabVendorLocation
  property_count: 4
  slug: labvendorlocation
- name: LineItemTransaction
  property_count: 17
  slug: lineitemtransaction
- name: Office
  property_count: 18
  slug: office
- name: Patient
  property_count: 65
  slug: patient
- name: PatientAllergy
  property_count: 11
  slug: patientallergy
- name: PatientAmendment
  property_count: 7
  slug: patientamendment
- name: PatientAuthorization
  property_count: 17
  slug: patientauthorization
- name: PatientCommunication
  property_count: 12
  slug: patientcommunication
- name: PatientDrug
  property_count: 24
  slug: patientdrug
- name: PatientFlagType
  property_count: 8
  slug: patientflagtype
- name: PatientIntervention
  property_count: 12
  slug: patientintervention
- name: PatientLabResultSet
  property_count: 19
  slug: patientlabresultset
- name: PatientMessage
  property_count: 9
  slug: patientmessage
- name: PatientPhysicalExam
  property_count: 12
  slug: patientphysicalexam
- name: PatientProblem
  property_count: 19
  slug: patientproblem
- name: PatientRiskAssessment
  property_count: 12
  slug: patientriskassessment
- name: PatientVaccineRecord
  property_count: 28
  slug: patientvaccinerecord
- name: PhoneCallLog
  property_count: 14
  slug: phonecalllog
- name: PrescriptionMessage
  property_count: 10
  slug: prescriptionmessage
- name: Procedure
  property_count: 11
  slug: procedure
- name: ReminderProfile
  property_count: 4
  slug: reminderprofile
- name: ScannedClinicalDocument
  property_count: 9
  slug: scannedclinicaldocument
- name: ScheduleBlock
  property_count: 11
  slug: scheduleblock
- name: SignedConsentForm
  property_count: 8
  slug: signedconsentform
- name: SignedConsentFormUpdate
  property_count: 5
  slug: signedconsentformupdate
- name: SoapNoteCustomReport
  property_count: 10
  slug: soapnotecustomreport
- name: SoapNoteLineItemFieldType
  property_count: 8
  slug: soapnotelineitemfieldtype
- name: SoapNoteLineItemFieldValue
  property_count: 6
  slug: soapnotelineitemfieldvalue
- name: Staff
  property_count: 12
  slug: staff
- name: Task
  property_count: 15
  slug: task
- name: TaskCategory
  property_count: 7
  slug: taskcategory
- name: TaskNote
  property_count: 7
  slug: tasknote
- name: TaskStatus
  property_count: 8
  slug: taskstatus
- name: TaskTemplate
  property_count: 14
  slug: tasktemplate
- name: TelemedicineAppointment
  property_count: 7
  slug: telemedicineappointment
- name: TelemedicineAppointmentEventLog
  property_count: 3
  slug: telemedicineappointmenteventlog
- name: UserProfile
  property_count: 7
  slug: userprofile
- name: UserProfilesGroup
  property_count: 7
  slug: userprofilesgroup
- name: WorkDay
  property_count: 4
  slug: workday
- name: WorkHours
  property_count: 4
  slug: workhours
- name: WorkSchedule
  property_count: 4
  slug: workschedule
- name: YellowNotepad
  property_count: 3
  slug: yellownotepad
jsonld:
- class_count: 96
  name: Drchrono Context
  property_count: 4
  slug: drchrono-context
layout: provider
modified: '2026-10-06'
name: drchrono
nav: Providers
network: true
overview: 'drchrono publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Administrative API, Audit API, Availability API, and 4 more. Tagged areas include Electronic Health Records, Healthcare, Medical Records, Practice Management, and HIPAA.


  The drchrono catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  drchrono''s developer surface includes engineering blog, changelog, sandbox, API reference, getting-started guide, support, signup flow, and 55 more developer resources.'
plans:
- name: drchrono Plans Pricing
  plan_count: 4
  slug: drchrono-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: drchrono Rate Limits
  slug: drchrono-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: drchrono — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: drchrono-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: drchrono API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 5
  slug: drchrono-rules
scopes:
- name: drchrono Fhir Smart Scopes
  scope_count: 233
  slug: drchrono-fhir-smart-scopes
  summary_line: 233 scopes
- name: drchrono Scopes
  scope_count: 23
  slug: drchrono-scopes
  summary_line: 23 scopes · authorizationCode
score:
  band: exemplar
  composite: 79.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.06
      facet: regulatory
      mean: 12.1
      score: 52.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.15
  coverage:
    artifact_dirs: 48
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 82.3
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 52.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/drchrono/drchrono-2026-06-20T180219.png
security:
- kind: authentication
  name: drchrono Authentication
  slug: drchrono-authentication
  summary_line: oauth2 · 4 schemes
- kind: domain-security
  name: drchrono Domain Security
  slug: drchrono-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: drchrono Vulnerability Disclosure
  slug: drchrono-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 5
skills:
- name: drchrono-appointment-scheduling
  slug: drchrono-appointment-scheduling
  url: https://artifacts.apis.io/drchrono/skills/drchrono-appointment-scheduling.md
- name: drchrono-clinical-documentation
  slug: drchrono-clinical-documentation
  url: https://artifacts.apis.io/drchrono/skills/drchrono-clinical-documentation.md
- name: drchrono-eligibility-and-billing
  slug: drchrono-eligibility-and-billing
  url: https://artifacts.apis.io/drchrono/skills/drchrono-eligibility-and-billing.md
- name: drchrono-fhir-record-retrieval
  slug: drchrono-fhir-record-retrieval
  url: https://artifacts.apis.io/drchrono/skills/drchrono-fhir-record-retrieval.md
- name: drchrono-patient-registration
  slug: drchrono-patient-registration
  url: https://artifacts.apis.io/drchrono/skills/drchrono-patient-registration.md
slug: drchrono
tags:
- Electronic Health Records
- Healthcare
- Medical Records
- Practice Management
- HIPAA
- Appointments
- Billing
- Prescriptions
- Lab Integration
- FHIR
- SMART on FHIR
- USCDI
- Interoperability
- Webhook
- Authentication
- ONC Certified
- Telehealth
- Revenue Cycle Management
website: https://www.drchrono.com
---
