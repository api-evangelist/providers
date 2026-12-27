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
  href: https://artifacts.apis.io/felfel/hosts/felfel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/felfel-hosts.yml
- group: other
  href: https://artifacts.apis.io/felfel/vendors/felfel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/felfel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.felfel.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.felfel.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.felfel.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.felfel.com/team
- group: auth
  href: https://artifacts.apis.io/felfel/security/felfel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/felfel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.felfel.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.felfel.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: FELFEL provides chef‑made office meals through smart‑fridge catering solutions. Founded in 2013, the company installs managed vending‑style fridges stocked daily with ultra‑fresh meals from top NYC restaurants, offering 24/7 access, premium coffee, and curated pantry snacks. Serving over 1,000 companies across the US and Switzerland, FELFEL emphasizes zero‑pre‑order, waste‑free dining, flexible pricing and employee wellbeing.
image: http://static1.squarespace.com/static/691e242c790aac2335a90a99/t/69b8796520baa76b732d139a/1773697381691/Screenshot+2025-12-12+at+21.41.37.png?format=1500w
layout: provider
modified: '2026-12-01'
name: Felfel
nav: Providers
network: true
overview: Felfel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Catering, Smart Fridge, Office Wellbeing, and Company.
random_paper: 22
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Felfel Domain Security
  slug: felfel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: felfel
tags:
- Food
- Catering
- Smart Fridge
- Office Wellbeing
- Company
website: https://www.felfel.com/
---
