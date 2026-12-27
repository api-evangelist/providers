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
  href: https://artifacts.apis.io/leopardaelectric/hosts/leopardaelectric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leopardaelectric-hosts.yml
- group: auth
  href: https://artifacts.apis.io/leopardaelectric/security/leopardaelectric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leopardaelectric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leopardaelectric.com
coverage:
  checked: '2026-12-05'
  detail: The main website returns a JavaScript shell that prevents machine‑readable access to any API documentation.
  evidence:
  - status: 200
    url: https://www.leopardaelectric.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Leoparda Electric is a Latin‑American company focused on accelerating electric vehicle adoption through a network of swappable battery stations and a fleet of electric motorcycles. The firm offers subscription‑based access to its vehicles, inclusive insurance and maintenance, and aims to reduce EV costs and range anxiety. By building high‑density battery swapping hubs across major cities, Leoparda seeks to provide fast, convenient charging alternatives, targeting both individual consumers and fleet operators while promoting sustainable mobility in the region.
layout: provider
modified: '2026-12-05'
name: Leoparda Electric
nav: Providers
network: true
overview: Leoparda Electric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Battery Swapping, Latin America, and Mobility.
random_paper: 3
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 2.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leopardaelectric/leopardaelectric-2026-12-08T224420.png
security:
- kind: domain-security
  name: Leoparda Electric Domain Security
  slug: leopardaelectric-domain-security
  summary_line: TLSv1.3
slug: leopardaelectric
tags:
- Company
- Electric Vehicles
- Battery Swapping
- Latin America
- Mobility
website: https://www.leopardaelectric.com
---
