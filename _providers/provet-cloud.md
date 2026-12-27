---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Provet Cloud Agentic Access
  operation_count: 55
  slug: provet-cloud-agentic-access
  summary_line: 55 operations · 29 acting
api_count: 1
apis:
- baseURL: https://provetcloud.com/{provet_id}/api/0.1
  baseurl_source: declared
  description: Appointments and online booking.
  name: Provet Cloud Appointments API
  phrasing_intents:
  - id: createAppointment
    intent: Schedule an appointment for a patient
    question: How do I book a vet appointment for a patient in a department?
  - id: sendAppointmentConfirmation
    intent: Send a confirmation for an appointment
    question: Can I send a reminder email or SMS for an appointment?
  - id: createAppointmentReminder
    intent: Create an appointment reminder
    question: Can I set up a reminder for an appointment?
  - id: createOnlineBookingClient
    intent: Register a client for online booking
    question: How do I register a client for the self-service online booking portal?
  - id: createOnlineBookingPatient
    intent: Register a patient for online booking
    question: Can I add a new pet to the online booking portal?
  phrasing_ops: 5
  slug: provet-cloud-appointments-api
- baseURL: https://provetcloud.com/{provet_id}/api/0.1
  baseurl_source: declared
  description: Invoices, refunds, and payments.
  name: Provet Cloud Billing API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been sent to a customer?
  - id: fullRefundInvoice
    intent: Issue a full credit note
    question: How do I issue a complete credit note for an invoice?
  - id: partialRefundInvoice
    intent: Issue a partial credit note
    question: Can I refund only some rows of an invoice?
  - id: listInvoiceRows
    intent: List invoice line items
    question: What line items make up an invoice?
  - id: getInvoiceRow
    intent: Get an invoice line item
    question: What are the details of one invoice row?
  - id: listInvoicePayments
    intent: List payments on invoices
    question: Which payments have been recorded against invoices?
  - id: createInvoicePayment
    intent: Record a payment against an invoice
    question: How do I record a payment against a finalized invoice?
  - id: cancelInvoicePayment
    intent: Cancel an invoice payment
    question: How do I reverse a payment I recorded by mistake?
  phrasing_ops: 10
  slug: provet-cloud-billing-api
- baseURL: https://provetcloud.com/{provet_id}/api/0.1
  baseurl_source: declared
  description: Animal owners / bill payers.
  name: Provet Cloud Clients API
  phrasing_intents:
  - id: listClients
    intent: List clients
    question: How do I find a client by email address?
  - id: createClient
    intent: Create a client
    question: How do I add a new client to the practice management system?
  - id: updateClient
    intent: Update a client
    question: How do I change a client's email address?
  - id: getClientCustomFieldValues
    intent: Get a client's custom field values
    question: What custom field values are stored on a client?
  - id: setClientCustomFieldValues
    intent: Set a client's custom field values
    question: How do I save custom field values on a client?
  - id: listPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers are linked to a client?
  - id: createPhoneNumber
    intent: Add a phone number to a client
    question: How do I add a phone number to a client?
  phrasing_ops: 7
  slug: provet-cloud-clients-api
- baseURL: https://provetcloud.com/{provet_id}/api/0.1
  baseurl_source: declared
  description: Clinical visits and their items.
  name: Provet Cloud Consultations API
  phrasing_intents:
  - id: listConsultations
    intent: List consultations
    question: Which consultations have been recorded in Provet Cloud?
  - id: createConsultation
    intent: Create a consultation
    question: How do I create a new consultation for a patient?
  - id: getConsultation
    intent: Get a consultation
    question: What are the details of one consultation?
  - id: updateConsultationStatus
    intent: Advance a consultation through its lifecycle
    question: How do I move a consultation to the next lifecycle state?
  - id: markConsultationSent
    intent: Mark a consultation as sent
    question: How do I mark a consultation as exported to an external system?
  - id: listConsultationMedicines
    intent: List medicines on a consultation
    question: Which medicines were prescribed in a consultation?
  - id: addConsultationMedicine
    intent: Add a medicine to a consultation
    question: How do I prescribe a medicine on a consultation?
  - id: listConsultationProcedures
    intent: List procedures on a consultation
    question: Which procedures were performed in a consultation?
  phrasing_ops: 17
  slug: provet-cloud-consultations-api
- baseURL: https://provetcloud.com/{provet_id}/api/0.1
  baseurl_source: declared
  description: The animals under care.
  name: Provet Cloud Patients API
  phrasing_intents:
  - id: listPatients
    intent: List animals registered as patients
    question: Which animals are registered as patients at a practice?
  - id: createPatient
    intent: Add a single animal as a patient
    question: How do I register a new animal as a patient?
  - id: bulkCreatePatients
    intent: Add many animals as patients at once
    question: Can I register a batch of animals as patients in one request?
  - id: updatePatient
    intent: Update an animal's patient record
    question: Can I change an animal's microchip number or weight?
  - id: getPatientCustomFieldValues
    intent: Read custom field values for a patient
    question: What custom field values are stored on a patient?
  - id: setPatientCustomFieldValues
    intent: Set custom field values for a patient
    question: Can I store custom fields on an animal's patient record?
  phrasing_ops: 6
  slug: provet-cloud-patients-api
- baseURL: https://provetcloud.com/{provet_id}/api/0.1
  baseurl_source: declared
  description: Items, departments, users, and code lists.
  name: Provet Cloud Reference Data API
  phrasing_intents:
  - id: listItems
    intent: List medicines, procedures, supplies and food
    question: What medicines, procedures, supplies and food are in the master catalog?
  - id: getDepartment
    intent: Get a department
    question: How do I look up a single department by id?
  - id: getReason
    intent: Get an appointment reason
    question: How do I look up an appointment reason by id?
  - id: getUser
    intent: Get a user
    question: How do I look up a staff user by id?
  - id: listCustomFields
    intent: List custom field definitions
    question: What custom fields are defined for the practice?
  - id: listSpeciesCodes
    intent: List species codes
    question: Which species codes are available?
  - id: listBreedCodes
    intent: List breed codes
    question: Which breeds are in the breed code list?
  - id: listDiagnosisCodes
    intent: List diagnosis codes
    question: What diagnosis codes are available for animals?
  phrasing_ops: 8
  slug: provet-cloud-reference-data-api
- baseURL: https://provetcloud.com/{provet_id}/api/0.1
  baseurl_source: declared
  description: Event subscriptions.
  name: Provet Cloud Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up on my practice?
  - id: createWebhook
    intent: Subscribe a URL to a trigger
    question: How do I send a webhook to my own URL when a patient is discharged?
  phrasing_ops: 2
  slug: provet-cloud-webhooks-api
artifact_total: 23
collections:
- collection_type: open
  name: Provet Cloud REST Appointments API
  slug: open-provet-cloud-appointments-api
- collection_type: open
  name: Provet Cloud REST Appointments Billing API
  slug: open-provet-cloud-billing-api
- collection_type: open
  name: Provet Cloud REST Appointments Clients API
  slug: open-provet-cloud-clients-api
- collection_type: open
  name: Provet Cloud REST Appointments Consultations API
  slug: open-provet-cloud-consultations-api
- collection_type: open
  name: Provet Cloud REST Appointments Patients API
  slug: open-provet-cloud-patients-api
- collection_type: open
  name: Provet Cloud REST Appointments Reference Data API
  slug: open-provet-cloud-reference-data-api
- collection_type: open
  name: Provet Cloud REST Appointments Webhooks API
  slug: open-provet-cloud-webhooks-api
- collection_type: open
  name: Provet Cloud REST API
  slug: open-provet-cloud
common:
- group: other
  href: https://artifacts.apis.io/provet-cloud/capabilities/provet-cloud-capability-edges.yml
  title: Provet Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/provet-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/provet-cloud/agentic-access/provet-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/provet-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/provet-cloud/security/provet-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provet-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/provet-cloud/authentication/provet-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/provet-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/provet-cloud/scopes/provet-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/provet-cloud-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/provetcloud
- group: company
  title: ''
  type: Website
  url: https://www.provet.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://developers.provetcloud.com/restapi/
- group: commercial
  href: https://artifacts.apis.io/provet-cloud/plans/provet-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/provet-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/provet-cloud/rate-limits/provet-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/provet-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/provet-cloud/finops/provet-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/provet-cloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.provet.com/blog
created: '2026-07-03'
description: Provet Cloud is a cloud-based veterinary practice management system (PIMS) built by Nordhealth for animal clinics, hospitals, and referral practices. It exposes a documented REST API (base https://provetcloud.com/<provet_id>/api/0.1/, regional domains such as us.provetcloud.com) that gives approved integration partners programmatic access to clients, patients (animals), consultations, appointments and online booking, invoicing and payments, items, and reference data, plus a webhook system with 60+ triggers for reacting to changes in a Provet Cloud installation. Access is OAuth 2.0 authorized (Client Credentials for backend services, Authorization Code with PKCE for user-facing apps); integrations are registered and approved by Provet's support team per installation. The documentation at developers.provetcloud.com is freely browsable by any customer or developer.
finops:
- has_sources: true
  method: generated
  name: Provet Cloud Finops
  primary_unit: ''
  service_category: Business Application Software (Veterinary PIMS)
  slug: provet-cloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/provet-cloud.png
layout: provider
modified: '2026-07-03'
name: Provet Cloud
nav: Providers
network: true
overview: 'Provet Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointments API, Billing API, Clients API, and 4 more. Tagged areas include Veterinary, Practice Management, PIMS, Healthcare, and Nordhealth.


  The Provet Cloud catalog on APIs.io includes 1 Spectral governance ruleset.


  Provet Cloud''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Provet Cloud Plans Pricing
  plan_count: 3
  slug: provet-cloud-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Provet Cloud Rate Limits
  slug: provet-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Provet Cloud API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: provet-cloud-rules
scopes:
- name: Provet Cloud Scopes
  scope_count: 2
  slug: provet-cloud-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 42.6
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/provet-cloud/provet-cloud-2026-09-02T152308.png
security:
- kind: authentication
  name: Provet Cloud Authentication
  slug: provet-cloud-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Provet Cloud Domain Security
  slug: provet-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: provet-cloud
tags:
- Veterinary
- Practice Management
- PIMS
- Healthcare
- Nordhealth
- Animal Health
- Appointments
- Billing
website: https://www.provet.cloud
---
