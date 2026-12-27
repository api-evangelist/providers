---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: ezyVet Agentic Access
  operation_count: 47
  slug: ezyvet-agentic-access
  summary_line: 47 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Animal (patient) records and reference data. (Modeled.)
  name: ezyVet Animals API
  phrasing_intents:
  - id: listAnimals
    intent: List animals (patients)
    question: Which animals are on my practice list?
  - id: createAnimal
    intent: Create an animal (patient)
    question: How do I add a new pet to the practice?
  - id: getAnimal
    intent: Retrieve an animal
    question: What details are stored for one animal?
  - id: updateAnimal
    intent: Update an animal
    question: Can I change an animal's details?
  - id: deleteAnimal
    intent: Delete an animal
    question: How do I remove a pet from the practice?
  - id: listSpecies
    intent: List animal species
    question: What species can I record on animals?
  - id: listBreeds
    intent: List animal breeds
    question: Which breeds can I choose for an animal?
  phrasing_ops: 7
  slug: ezyvet-animals-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Appointments, types, and statuses. (Modeled.)
  name: ezyVet Appointments API
  phrasing_intents:
  - id: listAppointments
    intent: List appointments
    question: Can I list appointments for a specific date range?
  - id: createAppointment
    intent: Book an appointment
    question: How do I book a new appointment for a patient?
  - id: getAppointment
    intent: Retrieve an appointment
    question: How do I look up one appointment by ID?
  - id: updateAppointment
    intent: Update an appointment
    question: How do I change the date or time of an existing appointment?
  - id: listAppointmentTypes
    intent: List appointment types
    question: What appointment types are available for booking?
  - id: listAppointmentStatuses
    intent: List appointment statuses
    question: What appointment statuses can an appointment have?
  phrasing_ops: 6
  slug: ezyvet-appointments-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: OAuth 2.0 Client Credentials token exchange. (Confirmed.)
  name: ezyVet Authentication API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an OAuth access token
    question: How do I get a bearer access token for the ezyVet API?
  phrasing_ops: 1
  slug: ezyvet-authentication-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Clinical consultation records. (Modeled.)
  name: ezyVet Consultations API
  phrasing_intents:
  - id: listConsults
    intent: List clinical consultations
    question: What consultations have been recorded in ezyVet?
  - id: createConsult
    intent: Record a new consultation
    question: How do I record a new consultation for a patient?
  - id: getConsult
    intent: Retrieve a consultation
    question: How do I look up one consultation by ID?
  - id: updateConsult
    intent: Update a consultation
    question: Can I edit an existing consultation?
  - id: listHealthStatuses
    intent: List health statuses
    question: What health statuses can I record on a consultation?
  phrasing_ops: 5
  slug: ezyvet-consultations-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Contacts (clients / pet owners) and their details. (Confirmed CRUD.)
  name: ezyVet Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List clients, businesses, vendors and staff
    question: Who are all the clients, businesses, vendors and staff in my practice?
  - id: createContact
    intent: Create a new contact
    question: How do I add a new client or vendor to the practice?
  - id: getContact
    intent: Retrieve a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: Can I change a client's phone number or email?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a client or vendor from the practice?
  - id: listAddresses
    intent: List addresses linked to contacts
    question: Which addresses are linked to contacts in the practice?
  phrasing_ops: 6
  slug: ezyvet-contacts-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Diagnostic requests and results (Standard Diagnostic Integration). (Confirmed integration.)
  name: ezyVet Diagnostics API
  phrasing_intents:
  - id: listDiagnostics
    intent: List diagnostic definitions
    question: What diagnostic tests are defined in ezyVet for lab and imaging?
  - id: listDiagnosticRequests
    intent: List diagnostic requests
    question: Which lab and imaging requests have been raised on my consultations?
  - id: createDiagnosticRequest
    intent: Create a diagnostic request
    question: How do I raise a lab or imaging request for a patient?
  - id: listDiagnosticResults
    intent: List diagnostic results
    question: What lab and imaging results have come back for a patient?
  - id: createDiagnosticResult
    intent: Push a diagnostic result
    question: How does a lab partner push results back to a patient's record?
  phrasing_ops: 5
  slug: ezyvet-diagnostics-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Invoices, invoice lines, and payments. (Modeled.)
  name: ezyVet Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been issued to my customers?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create a new invoice for a customer?
  - id: getInvoice
    intent: Retrieve an invoice
    question: What are the details of a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change an invoice after it has been issued?
  - id: listInvoiceLines
    intent: List invoice lines
    question: What line items make up an invoice?
  - id: listPayments
    intent: List payments against invoices
    question: Which payments have been recorded against my invoices?
  - id: createPayment
    intent: Record a payment against an invoice
    question: How do I record a payment made against an invoice?
  phrasing_ops: 7
  slug: ezyvet-invoices-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Prescriptions and vaccinations. (Partially confirmed.)
  name: ezyVet Prescriptions API
  phrasing_intents:
  - id: listPrescriptions
    intent: List prescriptions (v1)
    question: Can I list prescriptions using the v1 prescriptions endpoint?
  - id: createPrescription
    intent: Create a prescription
    question: How do I create a new prescription for a pet?
  - id: listPrescriptionsV2
    intent: List prescriptions (v2)
    question: Which v2 prescriptions endpoint should I use?
  - id: listVaccinations
    intent: List vaccinations
    question: Can I list vaccination records?
  - id: createVaccination
    intent: Record a vaccination
    question: How do I record a vaccination for a pet?
  phrasing_ops: 5
  slug: ezyvet-prescriptions-api
- baseURL: https://api.ezyvet.com
  baseurl_source: declared
  description: Product / inventory catalog. (Modeled.)
  name: ezyVet Products API
  phrasing_intents:
  - id: listProducts
    intent: List billable products and services
    question: What products, services and inventory items are set up in ezyVet?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product or service to ezyVet?
  - id: getProduct
    intent: Retrieve a product
    question: What are the details of one product?
  - id: updateProduct
    intent: Update a product
    question: How do I change an existing product?
  - id: listProductGroups
    intent: List product groups
    question: Which product groups are set up in ezyVet?
  phrasing_ops: 5
  slug: ezyvet-products-api
artifact_total: 28
collections:
- collection_type: open
  name: ezyVet Animals API
  slug: open-ezyvet-animals-api
- collection_type: open
  name: ezyVet Animals Appointments API
  slug: open-ezyvet-appointments-api
- collection_type: open
  name: ezyVet Animals Authentication API
  slug: open-ezyvet-authentication-api
- collection_type: open
  name: ezyVet Animals Consultations API
  slug: open-ezyvet-consultations-api
- collection_type: open
  name: ezyVet Animals Contacts API
  slug: open-ezyvet-contacts-api
- collection_type: open
  name: ezyVet Animals Diagnostics API
  slug: open-ezyvet-diagnostics-api
- collection_type: open
  name: ezyVet Animals Invoices API
  slug: open-ezyvet-invoices-api
- collection_type: open
  name: ezyVet Animals Prescriptions API
  slug: open-ezyvet-prescriptions-api
- collection_type: open
  name: ezyVet Animals Products API
  slug: open-ezyvet-products-api
- collection_type: open
  name: ezyVet API
  slug: open-ezyvet
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ezyvet.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ezyvet.com/pricing/us
- group: other
  href: https://artifacts.apis.io/ezyvet/capabilities/ezyvet-capability-edges.yml
  title: ezyVet Business Capability Map
  type: CapabilityMap
  url: capabilities/ezyvet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ezyvet/agentic-access/ezyvet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ezyvet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ezyvet/security/ezyvet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ezyvet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ezyvet/security/ezyvet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezyvet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ezyvet/authentication/ezyvet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ezyvet-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ezyvet
- group: company
  title: ''
  type: Website
  url: https://www.ezyvet.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ezyvet.com/docs/v1/
- group: commercial
  href: https://artifacts.apis.io/ezyvet/plans/ezyvet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezyvet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ezyvet/rate-limits/ezyvet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ezyvet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ezyvet/finops/ezyvet-finops.yml
  title: ''
  type: FinOps
  url: finops/ezyvet-finops.yml
created: '2026-07-04'
description: ezyVet is cloud-based veterinary practice information management software (PIMS) for clinics, specialty, and emergency hospitals, covering patient records, scheduling, clinical workflows, billing, inventory, and diagnostics. Founded in New Zealand in 2006, ezyVet was acquired by IDEXX Laboratories in June 2021 and sits alongside IDEXX's Cornerstone and Neo PIMS offerings (the acquisition also included Vet Radar). ezyVet exposes a documented RESTful API of roughly 216 endpoints over animals/patients, contacts/clients, appointments, consultations, invoices, products, and diagnostics. The API is partner-gated - developer access requires an approved integration application and issued client credentials - but the endpoint catalog, best-practice guides, and a full Postman collection are publicly documented at developers.ezyvet.com. Authentication is OAuth 2.0 Client Credentials with 12-hour bearer tokens.
finops:
- has_sources: true
  method: generated
  name: ezyVet Finops
  primary_unit: ''
  service_category: Veterinary Practice Management Software
  slug: ezyvet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ezyvet.png
layout: provider
modified: '2026-10-06'
name: ezyVet
nav: Providers
network: true
overview: 'ezyVet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Animals API, Appointments API, Authentication API, and 6 more. Tagged areas include Veterinary, Practice Management, PIMS, Healthcare, and Animal Health.


  The ezyVet catalog on APIs.io includes 1 Spectral governance ruleset.


  ezyVet''s developer surface includes engineering blog, pricing, authentication, documentation, and 9 more developer resources.'
plans:
- name: ezyVet Plans Pricing
  plan_count: 1
  slug: ezyvet-plans-pricing
- name: ezyVet Price Estimates
  plan_count: 0
  slug: ezyvet-price-estimates
random_paper: 39
rate_limits:
- limit_count: 2
  name: ezyVet Rate Limits
  slug: ezyvet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ezyVet API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: ezyvet-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 53.6
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ezyvet/ezyvet-2026-07-25T214103.png
security:
- kind: authentication
  name: ezyVet Authentication
  slug: ezyvet-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ezyVet Domain Security
  slug: ezyvet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ezyVet Vulnerability Disclosure
  slug: ezyvet-vulnerability-disclosure
  summary_line: no policy recorded
slug: ezyvet
tags:
- Veterinary
- Practice Management
- PIMS
- Healthcare
- Animal Health
- IDEXX
website: https://www.ezyvet.com
---
