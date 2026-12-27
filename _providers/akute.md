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
  band: agent-aware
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
    error_semantics: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Akute Health Agentic Access
  operation_count: 42
  slug: akute-agentic-access
  summary_line: 42 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Appointments API from Akute Health — 4 operation(s) for appointments.
  name: Akute Health Appointments API
  slug: akute-appointments-api
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Documents API from Akute Health — 2 operation(s) for documents.
  name: Akute Health Documents API
  slug: akute-documents-api
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Encounters API from Akute Health — 2 operation(s) for encounters.
  name: Akute Health Encounters API
  slug: akute-encounters-api
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Labs API from Akute Health — 11 operation(s) for labs.
  name: Akute Health Labs API
  slug: akute-labs-api
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Medications API from Akute Health — 4 operation(s) for medications.
  name: Akute Health Medications API
  slug: akute-medications-api
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Patients API from Akute Health — 3 operation(s) for patients.
  name: Akute Health Patients API
  slug: akute-patients-api
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Tasks API from Akute Health — 2 operation(s) for tasks.
  name: Akute Health Tasks API
  slug: akute-tasks-api
- baseURL: https://api.akutehealth.com/v1
  baseurl_source: declared
  description: The Webhooks API from Akute Health — 2 operation(s) for webhooks.
  name: Akute Health Webhooks API
  slug: akute-webhooks-api
artifact_total: 24
collections:
- collection_type: open
  name: Akute Health Customer Appointments API
  slug: open-akute-appointments-api
- collection_type: open
  name: Akute Health Customer Appointments Documents API
  slug: open-akute-documents-api
- collection_type: open
  name: Akute Health Customer Appointments Encounters API
  slug: open-akute-encounters-api
- collection_type: open
  name: Akute Health Customer Appointments Labs API
  slug: open-akute-labs-api
- collection_type: open
  name: Akute Health Customer Appointments Medications API
  slug: open-akute-medications-api
- collection_type: open
  name: Akute Health Customer Appointments Patients API
  slug: open-akute-patients-api
- collection_type: open
  name: Akute Health Customer Appointments Tasks API
  slug: open-akute-tasks-api
- collection_type: open
  name: Akute Health Customer Appointments Webhooks API
  slug: open-akute-webhooks-api
- collection_type: open
  name: Akute Health Customer API
  slug: open-akute
common:
- group: other
  href: https://artifacts.apis.io/akute/capabilities/akute-capability-edges.yml
  title: Akute Health Business Capability Map
  type: CapabilityMap
  url: capabilities/akute-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/akute/agentic-access/akute-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akute-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akute/security/akute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akute-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/akute/authentication/akute-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akute-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akute-health-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akute-health
- group: company
  title: ''
  type: Website
  url: https://www.akutehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.akutehealth.com/
- group: commercial
  href: https://artifacts.apis.io/akute/plans/akute-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akute-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akute/rate-limits/akute-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akute-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akute/finops/akute-finops.yml
  title: ''
  type: FinOps
  url: finops/akute-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://akutehealth.com/blog
created: '2026-06-21'
description: Akute Health is an automation-first, API- and developer-friendly EHR (electronic health record) platform for digital health, telehealth, direct primary care, and GLP-1 weight-loss clinics. Its REST API at https://api.akutehealth.com/v1 exposes FHIR-aligned resources - patients, appointments, clinical notes, tasks, documents, medications and e-prescribing, lab orders and results, plus signed webhooks - so customers can enrich the record and build patient-facing or internal applications.
finops:
- has_sources: true
  method: generated
  name: Akute Health Finops
  primary_unit: ''
  service_category: Healthcare
  slug: akute-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akute.png
layout: provider
modified: '2026-06-21'
name: Akute Health
nav: Providers
network: true
overview: 'Akute Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Appointments API, Documents API, Encounters API, and 5 more. Tagged areas include Healthcare, Electronic Health Records, FHIR, Digital Health, and Telehealth.


  The Akute Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Akute Health''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Akute Health Plans Pricing
  plan_count: 4
  slug: akute-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Akute Health Rate Limits
  slug: akute-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Akute Health API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: akute-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.59
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/akute/akute-2026-07-25T195526.png
security:
- kind: authentication
  name: Akute Health Authentication
  slug: akute-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Akute Health Domain Security
  slug: akute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: akute
tags:
- Healthcare
- Electronic Health Records
- FHIR
- Digital Health
- Telehealth
website: https://www.akutehealth.com/
---
