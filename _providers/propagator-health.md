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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Propagator Agentic Access
  operation_count: 63
  slug: propagator-health-agentic-access
  summary_line: 63 operations · 15 acting
api_count: 1
apis:
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Appointment types API from Propagator, for appointment types.
  name: Propagator Appointment types API
  slug: propagator-health-appointment-types-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: Individual appointments. Searches need a `from` and `to` range.
  name: Propagator Appointments API
  slug: propagator-health-appointments-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Assessments API from Propagator, for assessments.
  name: Propagator Assessments API
  slug: propagator-health-assessments-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: When practitioners can be booked.
  name: Propagator Availabilities API
  slug: propagator-health-availabilities-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Billable items API from Propagator, for billable items.
  name: Propagator Billable items API
  slug: propagator-health-billable-items-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Communications API from Propagator, for communications.
  name: Propagator Communications API
  slug: propagator-health-communications-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Concession types API from Propagator, for concession types.
  name: Propagator Concession types API
  slug: propagator-health-concession-types-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Conditions API from Propagator, for conditions.
  name: Propagator Conditions API
  slug: propagator-health-conditions-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Contracts API from Propagator, for contracts.
  name: Propagator Contracts API
  slug: propagator-health-contracts-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Events API from Propagator, for events.
  name: Propagator Events API
  slug: propagator-health-events-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Fundings API from Propagator, for fundings.
  name: Propagator Fundings API
  slug: propagator-health-fundings-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Group appointment types API from Propagator, for group appointment types.
  name: Propagator Group appointment types API
  slug: propagator-health-group-appointment-types-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: Classes and group sessions, with their participants and slots.
  name: Propagator Group appointments API
  slug: propagator-health-group-appointments-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Invoices API from Propagator, for invoices.
  name: Propagator Invoices API
  slug: propagator-health-invoices-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Locations API from Propagator, for locations.
  name: Propagator Locations API
  slug: propagator-health-locations-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Notes API from Propagator, for notes.
  name: Propagator Notes API
  slug: propagator-health-notes-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Openapi.json API from Propagator, for openapi.json.
  name: Propagator Openapi.json API
  slug: propagator-health-openapi-json-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Openapi.yaml API from Propagator, for openapi.yaml.
  name: Propagator Openapi.yaml API
  slug: propagator-health-openapi-yaml-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The clinic's patients, as its practice management system holds them.
  name: Propagator Patients API
  slug: propagator-health-patients-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Payments API from Propagator, for payments.
  name: Propagator Payments API
  slug: propagator-health-payments-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Practitioners API from Propagator, for practitioners.
  name: Propagator Practitioners API
  slug: propagator-health-practitioners-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Products API from Propagator, for products.
  name: Propagator Products API
  slug: propagator-health-products-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Taxes API from Propagator, for taxes.
  name: Propagator Taxes API
  slug: propagator-health-taxes-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The Vendors API from Propagator, for vendors.
  name: Propagator Vendors API
  slug: propagator-health-vendors-api
- baseURL: https://propagator.health/v1
  baseurl_source: declared
  description: The running API's version. Needs no token.
  name: Propagator Version API
  slug: propagator-health-version-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/propagator-health/agentic-access/propagator-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propagator-health-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/propagator-health/plans/propagator-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propagator-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/propagator-health/rules/propagator-health-rules.yml
  title: ''
  type: Spectral
  url: rules/propagator-health-rules.yml
- group: design
  href: https://artifacts.apis.io/propagator-health/json-ld/propagator-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propagator-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/propagator-health/vocabulary/propagator-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propagator-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propagator-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propagator-health/data-model/propagator-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propagator-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/propagator-health/errors/propagator-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propagator-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propagator-health/conformance/propagator-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propagator-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propagator-health/llms/propagator-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propagator-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/propagator-health/well-known/propagator-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propagator-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/propagator-health/hosts/propagator-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propagator-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/propagator-health/vendors/propagator-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propagator-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/propagator-health/scopes/propagator-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/propagator-health-scopes.yml
- group: auth
  href: https://artifacts.apis.io/propagator-health/authentication/propagator-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propagator-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/propagator-health/security/propagator-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propagator-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propagator.health
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.propagator.health
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.propagator.health
- group: docs
  title: ''
  type: APIReference
  url: https://propagator.health/unified-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://propagator.health/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propagator.health/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propagator.health/privacy/
- group: operate
  title: ''
  type: Support
  url: https://propagator.health/contact/
created: '2026-12-02'
description: Propagator connects clinic practice management systems to the software they use, offering vetted apps and automated routines that reduce repetitive work. Based in New Zealand, it serves Australia, the UK and other regions, focusing on secure health data integration.
json_schemas:
- name: CreateNoteRequest
  property_count: 13
  slug: propagator-health-create-note-request
- name: CreatePatientRequest
  property_count: 14
  slug: propagator-health-create-patient-request
- name: Funding
  property_count: 9
  slug: propagator-health-funding
- name: Invoice
  property_count: 28
  slug: propagator-health-invoice
- name: Patient
  property_count: 17
  slug: propagator-health-patient
- name: UpdatePatientRequest
  property_count: 11
  slug: propagator-health-update-patient-request
jsonld:
- class_count: 66
  name: Propagator Health Context
  property_count: 222
  slug: propagator-health-context
layout: provider
modified: '2026-12-02'
name: Propagator
nav: Providers
network: true
overview: 'Propagator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Appointment types API, Appointments API, Assessments API, and 22 more. Tagged areas include Healthcare, Practice Management, Interoperability, FHIR, and Unified API.


  The Propagator catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Propagator''s developer surface includes authentication, documentation, API reference, pricing, support, and 19 more developer resources.'
plans:
- name: Propagator Plans Pricing
  plan_count: 1
  slug: propagator-health-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Propagator API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 16
  slug: propagator-health-rules
scopes:
- name: Propagator Scopes
  scope_count: 43
  slug: propagator-health-scopes
  summary_line: 43 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 25.0
    discoverability: 76.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Propagator Authentication
  slug: propagator-health-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Propagator Domain Security
  slug: propagator-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: propagator-health-appointments-create-and-retrieve
  slug: propagator-health-appointments-create-and-retrieve
  url: https://artifacts.apis.io/propagator-health/skills/propagator-health-appointments-create-and-retrieve.md
- name: propagator-health-communicate-create-retrieve
  slug: propagator-health-communicate-create-retrieve
  url: https://artifacts.apis.io/propagator-health/skills/propagator-health-communicate-create-retrieve.md
- name: propagator-health-create-and-retrieve-product
  slug: propagator-health-create-and-retrieve-product
  url: https://artifacts.apis.io/propagator-health/skills/propagator-health-create-and-retrieve-product.md
- name: propagator-health-patient-onboarding
  slug: propagator-health-patient-onboarding
  url: https://artifacts.apis.io/propagator-health/skills/propagator-health-patient-onboarding.md
- name: propagator-health-record-and-list-payments
  slug: propagator-health-record-and-list-payments
  url: https://artifacts.apis.io/propagator-health/skills/propagator-health-record-and-list-payments.md
slug: propagator-health
tags:
- Healthcare
- Practice Management
- Interoperability
- FHIR
- Unified API
- Patients
- Appointments
- Billing
website: https://propagator.health
---
