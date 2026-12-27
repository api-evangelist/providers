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
- group: other
  href: https://artifacts.apis.io/infield/hosts/infield-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infield-hosts.yml
- group: other
  href: https://artifacts.apis.io/infield/vendors/infield-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infield-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: http://www.infield.com/news
- group: start
  title: ''
  type: Login
  url: https://www.infield.com/login
- group: auth
  href: https://artifacts.apis.io/infield/security/infield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infield-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infield.com/
coverage:
  checked: '2026-12-04'
  detail: No machine-readable API specification was found on the provider's hosts; attempts to fetch common spec URLs returned errors or empty.
  evidence:
  - status: 0
    url: https://api.infield.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Infield Systems provides oil, gas and marine business analysis and intelligence services. It offers market intelligence tools, consulting, forecasting reports, and data subscriptions covering offshore energy assets, rig fleets, and industry sectors. Clients can access detailed market data, analytics, and strategic insights through its InfieldLive platform and specialized tools for decommissioning, renewables, and vessel tracking.
layout: provider
modified: '2026-12-04'
name: Infield
nav: Providers
network: true
overview: Infield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oil and Gas, Marine, Market Intelligence, and Data Services.
random_paper: 11
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infield/infield-2026-12-08T220434.png
security:
- kind: domain-security
  name: Infield Domain Security
  slug: infield-domain-security
  summary_line: TLSv1.3
slug: infield
tags:
- Company
- Oil and Gas
- Marine
- Market Intelligence
- Data Services
website: https://www.infield.com/
---
