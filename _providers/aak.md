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
  href: https://artifacts.apis.io/aak/security/aak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aak.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aak.com/about-AAK/data-privacy-information/
- group: company
  title: ''
  type: Blog
  url: https://www.aak.com/news-and-media/news/
- group: other
  href: https://artifacts.apis.io/aak/privacy/aak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aak-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: AAK AB manufactures plant-based oils and fats for food and industrial customers and sells a physical ingredient through a co-development sales model, so there is nothing to expose programmatically — aak.com carries no developer, API or integration section anywhere in its navigation, every named /.well-known/ and contract path returns 404 on both aak.com and www.aak.com, api/developer/developers/docs/portal/my hostnames are all NXDOMAIN, and no GitHub organization for the company exists.
  evidence:
  - status: 200
    url: https://www.aak.com/
  - status: 404
    url: https://www.aak.com/.well-known/security.txt
  - status: 404
    url: https://www.aak.com/openapi.json
  - status: 404
    url: https://www.aak.com/.well-known/agent-card.json
  - status: 404
    url: https://www.aak.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: 'AAK AB is a Swedish producer of value-adding plant-based oils and fats, headquartered in Malmö and listed on Nasdaq Stockholm (ticker AAK) in the Food & Beverage large-cap segment. It was formed in 2005 through the merger of Denmark''s Aarhus United and Sweden''s Karlshamns AB, and describes more than 150 years of combined experience in specialty vegetable oils. The company employs roughly 4,000 people across 19 production facilities, 25 regional sales offices and 16 Customer Innovation Centers, and works through a co-development model with customers in chocolate and confectionery, bakery, dairy and ice cream, plant-based foods, special nutrition, foodservice and retail, personal care, animal nutrition, candles and technical products such as fatty acids and glycerine. Its product is a physical industrial ingredient, not software: no developer program, public API, SDK, developer portal, machine-readable contract or GitHub organization could be found, and no api/developer/docs/portal
  hostname resolves under aak.com.'
image: https://www.aak.com/globalassets/adobestock_463258443_web.jpg
layout: provider
modified: '2026-09-05'
name: AAK
nav: Providers
network: true
overview: 'AAK is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Ingredients, Vegetable Oils, and Fats.


  AAK''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aak/aak-2026-10-11T092346.png
security:
- kind: domain-security
  name: AAK Domain Security
  slug: aak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aak
tags:
- Company
- Food and Beverage
- Ingredients
- Vegetable Oils
- Fats
- Manufacturing
- Chemicals
- Consumer Goods
- Agriculture
- Sweden
website: https://www.aak.com/
---
