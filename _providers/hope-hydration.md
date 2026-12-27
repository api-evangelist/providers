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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hope-hydration/well-known/hope-hydration-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hope-hydration-well-known.yml
- group: other
  href: https://artifacts.apis.io/hope-hydration/hosts/hope-hydration-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hope-hydration-hosts.yml
- group: other
  href: https://artifacts.apis.io/hope-hydration/vendors/hope-hydration-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hope-hydration-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hopehydration.com/terms
- group: company
  title: ''
  type: Newsroom
  url: https://www.hopehydration.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.hopehydration.com/
- group: auth
  href: https://artifacts.apis.io/hope-hydration/security/hope-hydration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hope-hydration-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hopehydration.com/
coverage:
  checked: '2026-12-04'
  detail: HOPE Hydration offers a water refill service with no public developer API.
  evidence:
  - status: 200
    url: https://www.hopehydration.com/
  reason: tenant-only
  state: none
created: '2026-12-03'
description: HOPE Hydration provides free, filtered drinking water through a network of digital out‑of‑home HydroStations placed in high‑traffic venues across the United States. The company combines water refill stations with a digital advertising platform, turning each refill into a revenue opportunity for venues and brands while reducing plastic waste. Their mission is to make clean water universally accessible and environmentally sustainable.
image: https://hopehydration.com/og-default.jpg
layout: provider
modified: '2026-12-03'
name: HOPE Hydration
nav: Providers
network: true
overview: HOPE Hydration is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Water, Sustainability, Advertising, Digital Out Of Home, and Hydration.
random_paper: 11
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hope-hydration/hope-hydration-2026-12-08T215023.png
security:
- kind: domain-security
  name: HOPE Hydration Domain Security
  slug: hope-hydration-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hope-hydration
tags:
- Water
- Sustainability
- Advertising
- Digital Out Of Home
- Hydration
website: https://www.hopehydration.com/
---
