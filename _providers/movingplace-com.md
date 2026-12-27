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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/movingplace-com/llms/movingplace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/movingplace-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/movingplace-com/well-known/movingplace-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/movingplace-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/movingplace-com/hosts/movingplace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/movingplace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/movingplace-com/vendors/movingplace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/movingplace-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/movingplace-com/security/movingplace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movingplace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.movingplace.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.movingplace.com/about-us
- group: company
  title: ''
  type: Press
  url: https://www.movingplace.com/press
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://partner.movingplace.com/mcp
  - status: 200
    url: https://movingplace.com/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MovingPlace is a marketplace platform that connects customers with vetted professional movers across the United States. It offers full‑service moving, labor‑only assistance, packing, long‑distance moves, and additional services such as car transportation and utility setup. The company emphasizes transparent pricing, a best‑price guarantee, and service guarantees, backed by over 1,700 vetted movers and more than a million moves completed since its launch. MovingPlace is part of Porch Group, Inc., providing scale and technology to simplify the moving experience for consumers.
image: https://images.contentstack.io/v3/assets/bltf3108d72654049b3/blt5e67eea2916882ac/6a9e80c21ade6425d842d82d/iPhone_mock.jpg?environment=production&width=1200&height=630&format=webp&quality=85
layout: provider
modified: '2026-11-18'
name: MovingPlace
nav: Providers
network: true
overview: MovingPlace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Moving, Marketplace, Logistics, Home Services, and United States.
random_paper: 17
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.86
  coverage:
    artifact_dirs: 8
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
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MovingPlace Domain Security
  slug: movingplace-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: movingplace-com
tags:
- Moving
- Marketplace
- Logistics
- Home Services
- United States
website: https://www.movingplace.com/
---
