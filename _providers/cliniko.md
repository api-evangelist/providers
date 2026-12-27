---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Cliniko Agentic Access
  operation_count: 25
  slug: cliniko-agentic-access
  summary_line: 25 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.au1.cliniko.com/v1
  baseurl_source: declared
  description: The named services a clinic offers.
  name: Cliniko Appointment Types API
  slug: cliniko-appointment-types-api
- baseURL: https://api.au1.cliniko.com/v1
  baseurl_source: declared
  description: Individual appointments and the unified bookings feed.
  name: Cliniko Appointments API
  slug: cliniko-appointments-api
- baseURL: https://api.au1.cliniko.com/v1
  baseurl_source: declared
  description: Businesses / physical locations in a Cliniko account.
  name: Cliniko Businesses API
  slug: cliniko-businesses-api
- baseURL: https://api.au1.cliniko.com/v1
  baseurl_source: declared
  description: Patient and appointment invoices.
  name: Cliniko Invoices API
  slug: cliniko-invoices-api
- baseURL: https://api.au1.cliniko.com/v1
  baseurl_source: declared
  description: The people who book in for appointments.
  name: Cliniko Patients API
  slug: cliniko-patients-api
- baseURL: https://api.au1.cliniko.com/v1
  baseurl_source: declared
  description: Practitioners and the businesses (locations) they work from.
  name: Cliniko Practitioners API
  slug: cliniko-practitioners-api
- baseURL: https://api.au1.cliniko.com/v1
  baseurl_source: declared
  description: Structured clinical notes about a patient visit.
  name: Cliniko Treatment Notes API
  slug: cliniko-treatment-notes-api
artifact_total: 39
collections:
- collection_type: open
  name: Cliniko Appointment Types API
  slug: open-cliniko-appointment-types-api
- collection_type: open
  name: Cliniko Appointment Types Appointments API
  slug: open-cliniko-appointments-api
- collection_type: open
  name: Cliniko Appointment Types Businesses API
  slug: open-cliniko-businesses-api
- collection_type: open
  name: Cliniko Appointment Types Invoices API
  slug: open-cliniko-invoices-api
- collection_type: open
  name: Cliniko Appointment Types Patients API
  slug: open-cliniko-patients-api
- collection_type: open
  name: Cliniko Appointment Types Practitioners API
  slug: open-cliniko-practitioners-api
- collection_type: open
  name: Cliniko Appointment Types Treatment Notes API
  slug: open-cliniko-treatment-notes-api
- collection_type: open
  name: Cliniko API
  slug: open-cliniko
common:
- group: design
  href: https://artifacts.apis.io/cliniko/rules/cliniko-rules.yml
  title: ''
  type: Spectral
  url: rules/cliniko-rules.yml
- group: design
  href: https://artifacts.apis.io/cliniko/json-ld/cliniko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cliniko-context.jsonld
- group: design
  href: https://artifacts.apis.io/cliniko/vocabulary/cliniko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cliniko-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cliniko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cliniko/data-model/cliniko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cliniko-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cliniko/changelog/cliniko-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cliniko-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cliniko.com/security/
- group: design
  href: https://artifacts.apis.io/cliniko/errors/cliniko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cliniko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cliniko/conformance/cliniko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cliniko-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cliniko/llms/cliniko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cliniko-llms.txt
- group: auth
  href: https://artifacts.apis.io/cliniko/well-known/cliniko-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cliniko-help-security.txt
- group: agent
  href: https://artifacts.apis.io/cliniko/well-known/cliniko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cliniko-well-known.yml
- group: other
  href: https://artifacts.apis.io/cliniko/hosts/cliniko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cliniko-hosts.yml
- group: build
  href: https://artifacts.apis.io/cliniko/integrations/cliniko-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cliniko-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cliniko/vendors/cliniko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cliniko-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cliniko.com/policies/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.cliniko.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cliniko.com
- group: auth
  title: ''
  type: Security
  url: https://www.cliniko.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cliniko.com/policies/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cliniko.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.cliniko.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.api.cliniko.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cliniko.com/en/articles/3420485-getting-started-with-patient-cases
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.cliniko.com/openapi
- group: auth
  href: https://artifacts.apis.io/cliniko/security/cliniko-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cliniko-trust-center.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cliniko.com/blog/
- group: other
  href: https://artifacts.apis.io/cliniko/capabilities/cliniko-capability-edges.yml
  title: Cliniko Business Capability Map
  type: CapabilityMap
  url: capabilities/cliniko-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cliniko/agentic-access/cliniko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cliniko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cliniko/security/cliniko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cliniko-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cliniko/authentication/cliniko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cliniko-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redguava
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cliniko
- group: company
  title: ''
  type: Website
  url: https://www.cliniko.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.cliniko.com
- group: commercial
  href: https://artifacts.apis.io/cliniko/plans/cliniko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cliniko-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cliniko/rate-limits/cliniko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cliniko-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cliniko/finops/cliniko-finops.yml
  title: ''
  type: FinOps
  url: finops/cliniko-finops.yml
created: '2026-07-12'
description: Cliniko is practice management software for allied health practices and clinics - physiotherapy, osteopathy, chiropractic, podiatry, psychology, massage, and similar - covering patient records, appointment scheduling and online bookings, practitioners and businesses (locations), treatment notes, invoicing, and payments. Cliniko exposes a well-documented public REST API over HTTPS. The API is region-sharded - the base host is derived from the shard suffix on your API key (for example `https://api.au1.cliniko.com/v1/`) - and is authenticated with an API key passed as the username in HTTP Basic authentication. Every request must also send a `User-Agent` header containing an app/vendor name and a valid contact email, or requests may be blocked.
finops:
- has_sources: true
  method: generated
  name: Cliniko Finops
  primary_unit: ''
  service_category: Practice Management Software (SaaS)
  slug: cliniko-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cliniko.png
json_schemas:
- name: AppointmentType
  property_count: 15
  slug: cliniko-appointment-type
- name: Booking
  property_count: 15
  slug: cliniko-booking
- name: Business
  property_count: 21
  slug: cliniko-business
- name: IndividualAppointmentInput
  property_count: 7
  slug: cliniko-individual-appointment-input
- name: IndividualAppointment
  property_count: 26
  slug: cliniko-individual-appointment
- name: Invoice
  property_count: 21
  slug: cliniko-invoice
- name: Links
  property_count: 3
  slug: cliniko-links
- name: PatientInput
  property_count: 13
  slug: cliniko-patient-input
- name: Patient
  property_count: 35
  slug: cliniko-patient
- name: Practitioner
  property_count: 15
  slug: cliniko-practitioner
- name: TreatmentNoteInput
  property_count: 5
  slug: cliniko-treatment-note-input
- name: TreatmentNote
  property_count: 9
  slug: cliniko-treatment-note
jsonld:
- class_count: 16
  name: Cliniko Context
  property_count: 106
  slug: cliniko-context
layout: provider
modified: '2026-10-06'
name: Cliniko
nav: Providers
network: true
overview: 'Cliniko publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointment Types API, Appointments API, Businesses API, and 4 more. Tagged areas include Practice Management, Healthcare, Allied Health, Appointments, and Scheduling.


  The Cliniko catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cliniko''s developer surface includes changelog, support, pricing, getting-started guide, API reference, engineering blog, authentication, and 31 more developer resources.'
plans:
- name: Cliniko Plans Pricing
  plan_count: 8
  slug: cliniko-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Cliniko Rate Limits
  slug: cliniko-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Cliniko API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: cliniko-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.67
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 70.7
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cliniko/cliniko-2026-07-25T205628.png
security:
- kind: authentication
  name: Cliniko Authentication
  slug: cliniko-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cliniko Domain Security
  slug: cliniko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cliniko Trust Center
  slug: cliniko-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR, FIPS 140
skill_count: 3
skills:
- name: cliniko-appointments-create-and-retrieve
  slug: cliniko-appointments-create-and-retrieve
  url: https://artifacts.apis.io/cliniko/skills/cliniko-appointments-create-and-retrieve.md
- name: cliniko-create-and-get-treatment-note
  slug: cliniko-create-and-get-treatment-note
  url: https://artifacts.apis.io/cliniko/skills/cliniko-create-and-get-treatment-note.md
- name: cliniko-create-and-retrieve-patient
  slug: cliniko-create-and-retrieve-patient
  url: https://artifacts.apis.io/cliniko/skills/cliniko-create-and-retrieve-patient.md
slug: cliniko
tags:
- Practice Management
- Healthcare
- Allied Health
- Appointments
- Scheduling
- Patients
- Electronic Health Records
- Clinics
- Booking
- Software-as-a-Service
website: https://www.cliniko.com
---
