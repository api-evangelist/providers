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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Novibio provides a GraphQL API at /api/graphql (requires POST requests for introspection).
  name: Novibio API
  slug: novibio-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/novibio/llms/novibio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novibio-llms.txt
- group: agent
  href: https://artifacts.apis.io/novibio/well-known/novibio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novibio-well-known.yml
- group: other
  href: https://artifacts.apis.io/novibio/hosts/novibio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novibio-hosts.yml
- group: other
  href: https://artifacts.apis.io/novibio/vendors/novibio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novibio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://novibio.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/novibio/security/novibio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novibio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novibio.com
created: '2026-12-17'
description: Novibio is a Canadian company founded in 2001 that develops non‑medicated feed additives and liquid products for animal nutrition. Their mission is to improve animal health, performance and welfare while reducing antibiotic use in livestock production. Novibio offers solutions for poultry, swine, cattle, aquaculture, equine, canine and feline sectors, focusing on natural, science‑based innovations and sustainable feed technology.
image: http://novibio.com/cdn/shop/files/Novibio_-_Tagline_logo_256x256_fc00656b-16ed-42f2-a8a4-7d95be39e85f.webp?height=628&pad_color=fff&v=1673377196&width=1200
layout: provider
modified: '2026-12-17'
name: Novibio
nav: Providers
network: true
overview: Novibio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Animal Nutrition, Feed Additives, Sustainable Agriculture, and Canadian.
random_paper: 38
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novibio Domain Security
  slug: novibio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: novibio
tags:
- Company
- Animal Nutrition
- Feed Additives
- Sustainable Agriculture
- Canadian
website: https://novibio.com
---
