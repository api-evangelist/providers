---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: Website
  url: https://brandless.com
coverage:
  checked: '2026-08-08'
  detail: Brandless sold physical consumer packaged goods through a Shopify storefront and never ran a developer program; its own domain brandless.com now returns SERVFAIL (the delegated Cloudflare nameservers answer REFUSED) and the last archived captures show a domain-parking lander, so there is no host left to probe for a spec, .well-known document or agent card.
  evidence:
  - status: 0
    url: https://brandless.com/
  - status: 0
    url: https://www.brandless.com/
  - status: 200
    url: http://web.archive.org/web/20260118162303/http://brandless.com/
  - status: 200
    url: https://brandless.shop/
  - status: 403
    url: https://forgeglobal.com/brandless_stock/
  reason: defunct
  state: none
created: '2026-08-08'
description: Brandless is an American direct-to-consumer e-commerce retailer of own-label food, beauty, personal care and household goods, founded in 2016 by Tina Sharkey and Ido Leffler and launched in July 2017. SoftBank-backed, it ceased operations on 10 February 2020; its assets were bought in June 2020 by Clarke Capital Partners and Ikonifi and the brand relaunched that summer under Utah-based ownership, later led by Cydni Tetro and then Tiffany Vail. The storefront ran on Shopify and sold physical consumer packaged goods only — Brandless never operated a developer program, public API, SDK or webhook surface of its own. As of this profile the brandless.com domain no longer resolves and the site is parked, so there is no live company surface to profile.
layout: provider
modified: '2026-08-08'
name: Brandless
nav: Providers
network: true
overview: Brandless is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Consumer Packaged Goods, and Direct to Consumer.
random_paper: 38
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 2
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
      reason: never_enriched
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: brandless
tags:
- Company
- E-Commerce
- Retail
- Consumer Packaged Goods
- Direct to Consumer
- Household Products
- Personal Care
website: https://brandless.com
---
