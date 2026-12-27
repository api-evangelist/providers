---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for MedSeal provider platform allowing providers to manage their profile and patient interactions.
  name: MedSeal Provider API
  slug: medseal-provider-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/medseal-app/plans/medseal-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medseal-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/medseal-app/conformance/medseal-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medseal-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medseal-app/llms/medseal-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medseal-app-llms.txt
- group: other
  href: https://artifacts.apis.io/medseal-app/hosts/medseal-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medseal-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/medseal-app/vendors/medseal-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medseal-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medseal.app/en/terms
- group: start
  title: ''
  type: SignUp
  url: https://medseal.app/signup?locale=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medseal.app/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://medseal.app/en/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MedSeal
- group: auth
  href: https://artifacts.apis.io/medseal-app/security/medseal-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medseal-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medseal.app/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.medseal.app/openapi.json
  - status: 404
    url: https://medseal.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MedSeal is a healthcare provider directory platform that helps users find doctors, dentists, and specialists in their area. The service offers searchable listings, patient reviews, ratings, and detailed provider information to assist individuals in selecting the right medical professional for their needs. By aggregating data from various sources, MedSeal aims to improve access to quality healthcare and streamline the process of locating trusted medical services.
image: https://medseal.app/assets/patient-doctor-faces-8b461907b74eef2ef444c98387225ff2cc34902a9eeeef5ba768cf27369ca71e.png
layout: provider
modified: '2026-11-18'
name: MedSeal
nav: Providers
network: true
overview: 'MedSeal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Directory, Doctors, Patients, and Reviews.


  MedSeal''s developer surface includes signup flow, pricing, and 10 more developer resources.'
plans:
- name: MedSeal Plans Pricing
  plan_count: 3
  slug: medseal-app-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 21.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medseal-app/medseal-app-2026-12-08T230614.png
security:
- kind: domain-security
  name: MedSeal Domain Security
  slug: medseal-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medseal-app
tags:
- Healthcare
- Directory
- Doctors
- Patients
- Reviews
website: https://medseal.app/
---
