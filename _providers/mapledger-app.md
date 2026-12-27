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
api_count: 1
apis:
- description: Free business data API providing access to local business, zoning, and land use information across major US cities.
  name: MapLedger API
  slug: mapledger-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mapledger-app/llms/mapledger-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapledger-app-llms.txt
- group: other
  href: https://artifacts.apis.io/mapledger-app/hosts/mapledger-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapledger-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/mapledger-app/vendors/mapledger-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapledger-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mapledger.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mapledger.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://mapledger.app/docs
- group: auth
  href: https://artifacts.apis.io/mapledger-app/security/mapledger-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapledger-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mapledger.app/
coverage:
  checked: '2026-11-18'
  detail: API documentation is served as a JavaScript-rendered page without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://mapledger.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MapLedger provides a data platform that aggregates local business, zoning, and land use information across six major U.S. cities. Users can query property details, zoning regulations, and business listings without creating an account, receiving results that cite public records and include links to source documents. The service offers free access to basic queries and paid plans for deeper data such as lot file reports, supporting developers and planners with JSON or CSV exports for integration into applications.
layout: provider
modified: '2026-11-17'
name: MapLedger
nav: Providers
network: true
overview: 'MapLedger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Real Estate, Zoning, and Business Directory.


  MapLedger''s developer surface includes documentation and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mapledger-app/mapledger-app-2026-12-08T230020.png
security:
- kind: domain-security
  name: MapLedger Domain Security
  slug: mapledger-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mapledger-app
tags:
- Data
- Real Estate
- Zoning
- Business Directory
website: https://mapledger.app/
---
