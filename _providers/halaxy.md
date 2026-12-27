---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Halaxy Agentic Access
  operation_count: 49
  slug: halaxy-agentic-access
  summary_line: 49 operations · 15 acting
api_count: 1
apis:
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Appointment API from Halaxy — 4 operation(s) for appointment.
  name: Halaxy Appointment API
  phrasing_intents:
  - id: findAppointments
    intent: List appointments
    question: Which appointments are booked for a patient?
  - id: bookAppointment
    intent: Book an appointment
    question: How do I book a patient's appointment with a practitioner?
  - id: findAvailableAppointments
    intent: Find available appointment slots
    question: What appointment slots are free for a practitioner?
  - id: getAppointment
    intent: Get an appointment
    question: What are the details of a specific appointment?
  - id: patchAppointment
    intent: Update an appointment
    question: How do I change the start time of an appointment?
  phrasing_ops: 5
  slug: halaxy-appointment-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The ChargeItemDefinition API from Halaxy — 2 operation(s) for chargeitemdefinition.
  name: Halaxy Charge Item Definition API
  phrasing_intents:
  - id: findChargeItemDefinitions
    intent: List fee definitions
    question: What fees are defined in Halaxy?
  - id: getChargeItemDefinition
    intent: Get one fee definition
    question: How do I look up a single fee definition?
  phrasing_ops: 2
  slug: halaxy-chargeitemdefinition-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Coverage API from Halaxy — 2 operation(s) for coverage.
  name: Halaxy Coverage API
  phrasing_intents:
  - id: findCoverage
    intent: List patient coverage records
    question: Which patients have a health plan coverage on file?
  - id: createCoverage
    intent: Create a patient coverage record
    question: How do I add a new health plan coverage for a patient?
  - id: getCoverage
    intent: Get a patient coverage record
    question: What are the details of one coverage record?
  - id: patchCoverage
    intent: Update fields in a patient coverage record
    question: Can I change the status of an existing coverage record?
  phrasing_ops: 4
  slug: halaxy-coverage-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Invoice API from Halaxy — 2 operation(s) for invoice.
  name: Halaxy Invoice API
  phrasing_intents:
  - id: findInvoice
    intent: List invoices in a practice group
    question: Which invoices have been issued to a patient in my practice?
  - id: getInvoice
    intent: Get an invoice
    question: How do I look up one invoice by its ID?
  phrasing_ops: 2
  slug: halaxy-invoice-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The InvoiceLine API from Halaxy — 2 operation(s) for invoiceline.
  name: Halaxy Invoice Line API
  phrasing_intents:
  - id: findInvoiceLine
    intent: List invoice lines
    question: Which fees have been added to a patient's invoice?
  - id: getInvoiceLine
    intent: Get an invoice line
    question: How do I look up one fee on an invoice?
  phrasing_ops: 2
  slug: halaxy-invoiceline-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Organization API from Halaxy — 2 operation(s) for organization.
  name: Halaxy Organization API
  phrasing_intents:
  - id: findOrganization
    intent: List organizations in a practice group
    question: Which clinics and practice groups are in my practice group?
  - id: createOrganisation
    intent: Create a practice organization
    question: How do I add a new clinic or practice location?
  - id: getOrganization
    intent: Get an organization
    question: What details are stored for one organization?
  phrasing_ops: 3
  slug: halaxy-organization-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Patient API from Halaxy — 3 operation(s) for patient.
  name: Halaxy Patient API
  phrasing_intents:
  - id: findPatient
    intent: List patients
    question: How do I find patients by name or email?
  - id: createPatient
    intent: Create a patient record
    question: How do I add a new patient to the practice?
  - id: getPatientIds
    intent: Export patient references
    question: Can I get just the patient references I'm allowed to access without fetching full records?
  - id: getPatient
    intent: Get a patient record
    question: How do I retrieve one patient's full record?
  - id: patchPatient
    intent: Update fields of a patient
    question: Can I change just a patient's phone number without resending the whole record?
  - id: updatePatient
    intent: Replace a patient record
    question: How do I overwrite a patient's entire record with new data?
  phrasing_ops: 6
  slug: halaxy-patient-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The PaymentTransaction API from Halaxy — 2 operation(s) for paymenttransaction.
  name: Halaxy Payment Transaction API
  phrasing_intents:
  - id: findPaymentTransaction
    intent: List payment transactions
    question: Which payments have been made on a patient's invoice?
  - id: getPaymentTransaction
    intent: Get a payment transaction
    question: How do I look up one payment transaction by ID?
  phrasing_ops: 2
  slug: halaxy-paymenttransaction-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Practitioner API from Halaxy — 2 operation(s) for practitioner.
  name: Halaxy Practitioner API
  phrasing_intents:
  - id: findPractitioner
    intent: List practitioners and administrators
    question: Which practitioners and administrators are in my practice group?
  - id: createPractitioner
    intent: Add a professional contact practitioner
    question: How do I add an external practitioner to my practice group?
  - id: getPractitioner
    intent: Get a practitioner record
    question: What are the details of a specific practitioner?
  phrasing_ops: 3
  slug: halaxy-practitioner-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Referral API from Halaxy — 2 operation(s) for referral.
  name: Halaxy Referral API
  phrasing_intents:
  - id: findReferral
    intent: List referrals for a patient
    question: How do I find referrals issued to a patient in a practice group?
  - id: createReferral
    intent: Create a referral
    question: How do I create a referral for a patient?
  - id: getReferral
    intent: Get a referral
    question: How do I look up one referral by its ID?
  - id: patchReferral
    intent: Update a referral
    question: How do I change the expiry type on an existing referral?
  phrasing_ops: 4
  slug: halaxy-referral-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The ReferralDefinition API from Halaxy — 2 operation(s) for referraldefinition.
  name: Halaxy Referral Definition API
  phrasing_intents:
  - id: findReferralDefinition
    intent: List referral type definitions
    question: Which referral types can a practice group send?
  - id: getReferralDefinition
    intent: Get a referral type definition
    question: What does a specific referral type definition contain?
  phrasing_ops: 2
  slug: halaxy-referraldefinition-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Schedule API from Halaxy — 3 operation(s) for schedule.
  name: Halaxy Schedule API
  phrasing_intents:
  - id: findSchedules
    intent: List practitioner schedules
    question: Which practitioners' schedules are available in my practice group?
  - id: createSchedule
    intent: Create a practitioner schedule
    question: How do I create a schedule for a practitioner so appointments can be booked?
  - id: getSchedule
    intent: Get a practitioner schedule
    question: What time slots are defined on a specific schedule?
  - id: generateScheduleSlots
    intent: Populate a schedule with slots
    question: How do I generate appointment slots for a schedule?
  phrasing_ops: 4
  slug: halaxy-schedule-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Slot API from Halaxy — 2 operation(s) for slot.
  name: Halaxy Slot API
  phrasing_intents:
  - id: findSlots
    intent: List appointment slots
    question: Which time slots are available for booking appointments?
  - id: getSlot
    intent: Get an appointment slot
    question: What are the details of a specific appointment slot?
  phrasing_ops: 2
  slug: halaxy-slot-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Capability Statement API from Halaxy — 1 operation(s) for capability statement.
  name: Halaxy Capability Statement API
  phrasing_intents:
  - id: api_metadata_get
    intent: Get the FHIR capability statement
    question: What does the FHIR server support, as a CapabilityStatement?
  phrasing_ops: 1
  slug: halaxy-capability-statement-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Document Reference API from Halaxy — 1 operation(s) for document reference.
  name: Halaxy Document Reference API
  phrasing_intents:
  - id: createNote
    intent: Create a clinical note for a patient
    question: How do I add a clinical note to a patient's profile?
  phrasing_ops: 1
  slug: halaxy-document-reference-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Healthcare Service API from Halaxy — 2 operation(s) for healthcare service.
  name: Halaxy Healthcare Service API
  phrasing_intents:
  - id: findHealthcareService
    intent: List appointment types
    question: What appointment types are available for booking?
  - id: getHealthcareService
    intent: Get an appointment type
    question: How do I look up one appointment type by id?
  phrasing_ops: 2
  slug: halaxy-healthcare-service-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  description: The Practitioner Role API from Halaxy — 2 operation(s) for practitioner role.
  name: Halaxy Practitioner Role API
  phrasing_intents:
  - id: findPractitionerRole
    intent: List practitioner clinic IDs in a practice group
    question: Which practitioners are assigned to which clinic locations in my practice group?
  - id: createPractitionerRole
    intent: Create a practitioner clinic ID
    question: How do I create a new professional contact identifier for a practitioner at a clinic?
  - id: getPractitionerRole
    intent: Get a practitioner clinic ID
    question: What clinic location is a given practitioner role assigned to?
  phrasing_ops: 3
  slug: halaxy-practitioner-role-api
- baseURL: https://au-api.halaxy.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Search Parameter API from Halaxy — 1 operation(s) for search parameter.
  name: Halaxy Search Parameter API
  phrasing_intents:
  - id: findSearchParameters
    intent: List the server's search parameters
    question: Which search parameters can I use to query this FHIR server?
  phrasing_ops: 1
  slug: halaxy-search-parameter-api
artifact_total: 80
common:
- group: other
  href: https://artifacts.apis.io/halaxy/capabilities/halaxy-capability-edges.yml
  title: Halaxy Business Capability Map
  type: CapabilityMap
  url: capabilities/halaxy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/halaxy/agentic-access/halaxy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/halaxy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/halaxy/rate-limits/halaxy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/halaxy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/halaxy/plans/halaxy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/halaxy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/halaxy/rules/halaxy-rules.yml
  title: ''
  type: Spectral
  url: rules/halaxy-rules.yml
- group: design
  href: https://artifacts.apis.io/halaxy/json-ld/halaxy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/halaxy-context.jsonld
- group: design
  href: https://artifacts.apis.io/halaxy/vocabulary/halaxy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/halaxy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/halaxy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/halaxy/data-model/halaxy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/halaxy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/halaxy/changelog/halaxy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/halaxy-changelog.yml
- group: design
  href: https://artifacts.apis.io/halaxy/conventions/halaxy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halaxy-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.halaxy.com/
- group: auth
  href: https://artifacts.apis.io/halaxy/security/halaxy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/halaxy-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/halaxy/lifecycle/halaxy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/halaxy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halaxy/lifecycle/halaxy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/halaxy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halaxy/errors/halaxy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/halaxy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/halaxy/conformance/halaxy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halaxy-conformance.yml
- group: other
  href: https://artifacts.apis.io/halaxy/overlays/halaxy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/halaxy-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/halaxy/llms/halaxy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halaxy-llms.txt
- group: auth
  href: https://artifacts.apis.io/halaxy/well-known/halaxy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/halaxy-security.txt
- group: agent
  href: https://artifacts.apis.io/halaxy/well-known/halaxy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/halaxy-well-known.yml
- group: other
  href: https://artifacts.apis.io/halaxy/hosts/halaxy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/halaxy-hosts.yml
- group: build
  href: https://artifacts.apis.io/halaxy/integrations/halaxy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/halaxy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/halaxy/vendors/halaxy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/halaxy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/halaxy/authentication/halaxy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halaxy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.halaxy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.halaxy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.halaxy.com/docs/about-this-guide
- group: docs
  title: ''
  type: APIReference
  url: https://developers.halaxy.com/reference/patient
- group: learn
  title: ''
  type: Recipes
  url: https://developers.halaxy.com/recipes
- group: operate
  title: ''
  type: Support
  url: https://support.halaxy.com/hc/en-au
- group: company
  title: ''
  type: Blog
  url: https://blog.halaxy.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://blog.halaxy.com/tag/whats-new/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.halaxy.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.halaxy.com/a/signup
- group: start
  title: ''
  type: Login
  url: https://www.halaxy.com/a/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.halaxy.com/terms/practitioner/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.halaxy.com/privacy/
- group: company
  title: ''
  type: AboutUs
  url: https://www.halaxy.com/article/about-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/halaxy
- group: other
  title: ''
  type: Email
  url: mailto:community@halaxy.com
- group: auth
  href: https://artifacts.apis.io/halaxy/security/halaxy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/halaxy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/halaxy/security/halaxy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/halaxy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/halaxy/security/halaxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halaxy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/halaxy/terms/halaxy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halaxy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halaxy/privacy/halaxy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halaxy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halaxy/compliance/halaxy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/halaxy-compliance.yml
- group: other
  href: https://artifacts.apis.io/halaxy/eligibility/halaxy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halaxy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/halaxy/data-license/halaxy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halaxy-data-license.yml
created: '2026-10-22'
description: Halaxy is a global health platform built for both practitioners and patients, providing free practice management software including online bookings, clinical notes, invoicing and payments, telehealth and patient records for allied health and medical practices in Australia, New Zealand, the UK, Ireland, Canada, Singapore and other countries. Its developer portal at developers.halaxy.com documents the Halaxy API, a FHIR R4-based REST API (OAuth-secured, with AU and EU production hosts) covering resources such as Patient, Appointment, Practitioner, Schedule, Slot, Invoice and Coverage, plus webhooks.
examples:
- key_count: 17
  name: Halaxy Fhir Capabilitystatement
  slug: halaxy-fhir-capabilitystatement
finops:
- has_sources: true
  method: derived
  name: Halaxy Finops
  primary_unit: ''
  service_category: ''
  slug: halaxy-finops
  template: true
image: https://files.readme.io/8dfcf90955338f72c92553c41e4bf930d700d518db32bffdab5ba77c44b3656a-logo.png
json_schemas:
- name: Appointment.BundleResource.jsonfhir
  property_count: 11
  slug: halaxy-appointment-bundle-resource-jsonfhir
- name: Appointment.BundleResource
  property_count: 11
  slug: halaxy-appointment-bundle-resource
- name: Appointment.jsonfhir
  property_count: 15
  slug: halaxy-appointment-jsonfhir
- name: Appointment
  property_count: 15
  slug: halaxy-appointment
- name: CapabilityStatement.jsonfhir
  property_count: 26
  slug: halaxy-capability-statement-jsonfhir
- name: CapabilityStatement
  property_count: 26
  slug: halaxy-capability-statement
- name: ChargeItemDefinition.jsonfhir
  property_count: 12
  slug: halaxy-charge-item-definition-jsonfhir
- name: ChargeItemDefinition
  property_count: 12
  slug: halaxy-charge-item-definition
- name: Coverage.jsonfhir
  property_count: 14
  slug: halaxy-coverage-jsonfhir
- name: Coverage
  property_count: 14
  slug: halaxy-coverage
- name: DocumentReference.jsonfhir
  property_count: 17
  slug: halaxy-document-reference-jsonfhir
- name: DocumentReference
  property_count: 17
  slug: halaxy-document-reference
- name: FhirParameter.jsonfhir
  property_count: 8
  slug: halaxy-fhir-parameter-jsonfhir
- name: HealthcareService.jsonfhir
  property_count: 9
  slug: halaxy-healthcare-service-jsonfhir
- name: HealthcareService
  property_count: 9
  slug: halaxy-healthcare-service
- name: Invoice.jsonfhir
  property_count: 20
  slug: halaxy-invoice-jsonfhir
- name: InvoiceLine.jsonfhir
  property_count: 18
  slug: halaxy-invoice-line-jsonfhir
- name: InvoiceLine
  property_count: 18
  slug: halaxy-invoice-line
- name: Invoice
  property_count: 20
  slug: halaxy-invoice
- name: Organization.jsonfhir
  property_count: 12
  slug: halaxy-organization-jsonfhir
- name: Organization
  property_count: 12
  slug: halaxy-organization
- name: Patient.jsonfhir
  property_count: 17
  slug: halaxy-patient-jsonfhir
- name: Patient.ParametersResource.jsonfhir
  property_count: 6
  slug: halaxy-patient-parameters-resource-jsonfhir
- name: Patient.ParametersResource
  property_count: 6
  slug: halaxy-patient-parameters-resource
- name: Patient
  property_count: 17
  slug: halaxy-patient
- name: PaymentTransaction.jsonfhir
  property_count: 17
  slug: halaxy-payment-transaction-jsonfhir
- name: PaymentTransaction
  property_count: 17
  slug: halaxy-payment-transaction
- name: Practitioner.jsonfhir
  property_count: 13
  slug: halaxy-practitioner-jsonfhir
- name: PractitionerRole.jsonfhir
  property_count: 11
  slug: halaxy-practitioner-role-jsonfhir
- name: PractitionerRole
  property_count: 11
  slug: halaxy-practitioner-role
- name: Practitioner
  property_count: 13
  slug: halaxy-practitioner
- name: ReferralDefinition.jsonfhir
  property_count: 11
  slug: halaxy-referral-definition-jsonfhir
- name: ReferralDefinition
  property_count: 11
  slug: halaxy-referral-definition
- name: Referral.jsonfhir
  property_count: 20
  slug: halaxy-referral-jsonfhir
- name: Referral
  property_count: 20
  slug: halaxy-referral
- name: Schedule.BundleResource.jsonfhir
  property_count: 11
  slug: halaxy-schedule-bundle-resource-jsonfhir
- name: Schedule.BundleResource
  property_count: 11
  slug: halaxy-schedule-bundle-resource
- name: Schedule.jsonfhir
  property_count: 8
  slug: halaxy-schedule-jsonfhir
- name: Schedule.ScheduleGenerateInput.jsonfhir
  property_count: 2
  slug: halaxy-schedule-schedule-generate-input-jsonfhir
- name: Schedule.ScheduleGenerateInput
  property_count: 2
  slug: halaxy-schedule-schedule-generate-input
- name: Schedule
  property_count: 8
  slug: halaxy-schedule
- name: SearchParameter.jsonfhir
  property_count: 28
  slug: halaxy-search-parameter-jsonfhir
- name: SearchParameter
  property_count: 28
  slug: halaxy-search-parameter
- name: Slot.jsonfhir
  property_count: 12
  slug: halaxy-slot-jsonfhir
- name: Slot
  property_count: 12
  slug: halaxy-slot
jsonld:
- class_count: 120
  name: Halaxy Context
  property_count: 186
  slug: halaxy-context
layout: provider
modified: '2026-10-22'
name: Halaxy
nav: Providers
network: true
overview: 'Halaxy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Appointment API, Charge Item Definition API, Coverage API, and 15 more. Tagged areas include Company, Healthcare, Practice Management, FHIR, and Telehealth.


  The Halaxy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Halaxy''s developer surface includes changelog, authentication, documentation, API reference, support, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: Halaxy Plans Pricing
  plan_count: 4
  slug: halaxy-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Halaxy Rate Limits
  slug: halaxy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Halaxy API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 3
  slug: halaxy-rules
scopes:
- name: Halaxy Scopes
  scope_count: 0
  slug: halaxy-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.4
      facet: regulatory
      mean: 12.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.75
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 35.6
    contract_quality: 72.2
    developer_ergonomics: 33.1
    discoverability: 83.9
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/halaxy/halaxy-2026-11-03T133133.png
security:
- kind: authentication
  name: Halaxy Authentication
  slug: halaxy-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Halaxy Domain Security
  slug: halaxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Halaxy Vulnerability Disclosure
  slug: halaxy-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Halaxy Trust Center
  slug: halaxy-trust-center
  summary_line: ISO 27001
skill_count: 5
skills:
- name: halaxy-book-an-appointment
  slug: halaxy-book-an-appointment
  url: https://artifacts.apis.io/halaxy/skills/halaxy-book-an-appointment.md
- name: halaxy-create-a-referral
  slug: halaxy-create-a-referral
  url: https://artifacts.apis.io/halaxy/skills/halaxy-create-a-referral.md
- name: halaxy-publish-schedule-slots
  slug: halaxy-publish-schedule-slots
  url: https://artifacts.apis.io/halaxy/skills/halaxy-publish-schedule-slots.md
- name: halaxy-reconcile-invoices-and-payments
  slug: halaxy-reconcile-invoices-and-payments
  url: https://artifacts.apis.io/halaxy/skills/halaxy-reconcile-invoices-and-payments.md
- name: halaxy-register-and-update-a-patient
  slug: halaxy-register-and-update-a-patient
  url: https://artifacts.apis.io/halaxy/skills/halaxy-register-and-update-a-patient.md
slug: halaxy
tags:
- Company
- Healthcare
- Practice Management
- FHIR
- Telehealth
- Appointments
- Billing
- Patients
website: https://www.halaxy.com/
---
