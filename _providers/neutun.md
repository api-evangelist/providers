---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/neutun/security/neutun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neutun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neutun.com
created: '2026-07-17'
description: 'Neutun (Neutun Labs) was a consumer digital-health startup based in Toronto and San Francisco that built a mobile app for people living with epilepsy — helping them track and log seizure activity, manage and fulfill medications, share their journey with a care-circle of loved ones, and surface research-backed health insights to help reduce and prevent seizures. It was surfaced as a 500 Global portfolio company and added to the API Evangelist network as a stub lead. Enrichment probing (2026-07-20) found the company appears defunct: neutun.com is still registered but resolves to no live website (last Wayback Machine snapshot October 2018), and no developer portal, API reference, SDK, OpenAPI, or any public API surface was ever published — only a consumer application with social OAuth sign-in.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neutun.png
layout: provider
modified: '2026-09-15'
name: Neutun
nav: Providers
network: true
overview: Neutun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Epilepsy, and Seizure Tracking.
random_paper: 31
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neutun Domain Security
  slug: neutun-domain-security
  summary_line: DNSSEC
slug: neutun
tags:
- Company
- Health
- Digital Health
- Epilepsy
- Seizure Tracking
- Medication Management
- Consumer Health
- Mobile App
- Defunct
website: https://neutun.com
---
