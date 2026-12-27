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
- description: API reference for VIP Cars services
  name: VIP Cars API
  slug: vip-cars-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vip-cars-hr/llms/vip-cars-hr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vip-cars-hr-llms.txt
- group: other
  href: https://artifacts.apis.io/vip-cars-hr/hosts/vip-cars-hr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vip-cars-hr-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://vip-cars.hr/hr/blog
- group: auth
  href: https://artifacts.apis.io/vip-cars-hr/security/vip-cars-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vip-cars-hr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vip-cars.hr/
coverage:
  checked: '2026-11-28'
  detail: Documentation redirects to HTML pages but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 404
    url: https://vip-cars.hr/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: VIP Cars d.o.o. is a Croatian company specializing in the sale and servicing of high‑quality used cars. Operating from Kaštel Stari, they offer a wide range of pre‑owned vehicles across all major brands, each inspected for safety, mileage, and condition. The firm provides transparent pricing, financing assistance, and test‑drive opportunities, aiming to deliver trustworthy, reliable automotive solutions to customers throughout Croatia.
image: https://vip-cars.hr/hr/opengraph-image?3a5689b3ab6bf13e
layout: provider
modified: '2026-11-27'
name: VIP Cars
nav: Providers
network: true
overview: 'VIP Cars is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Used Cars, Croatia, Marketplace, and Sales.


  VIP Cars'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: unknown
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
  name: VIP Cars Domain Security
  slug: vip-cars-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vip-cars-hr
tags:
- Automotive
- Used Cars
- Croatia
- Marketplace
- Sales
website: https://vip-cars.hr/
---
