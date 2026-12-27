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
  title: Conagra Brands
  type: ParentCompany
  url: https://apis.io/providers/conagra-brands/
- group: auth
  href: https://artifacts.apis.io/pinnacle-foods/security/pinnacle-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinnacle-foods-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pinnacle-foods-group-llc
- group: company
  title: ''
  type: Website
  url: https://www.pinnaclefoods.com
description: Pinnacle Foods was an American producer of branded packaged foods, including Birds Eye, Duncan Hines, Vlasic, Mrs. Paul's, and Hungry-Man, before being acquired by Conagra Brands in 2018.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pinnacle-foods.png
layout: provider
modified: '2026-04-28'
name: Pinnacle Foods
nav: Providers
network: true
overview: Pinnacle Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000.
press:
- date: ''
  title: Pinnacle Foods to exit certain non-strategic Aunt Jemima frozen ...
  url: https://www.reuters.com/article/business/pinnacle-foods-to-exit-certain-non-strategic-aunt-jemima-frozen-breakfast-produc-idUSFWN1IA0HG/
- date: ''
  title: Conagra Brands Completes Acquisition Of Pinnacle Foods
  url: https://www.prnewswire.com/news-releases/conagra-brands-completes-acquisition-of-pinnacle-foods-300738613.html
- date: ''
  title: Conagra buying Boulder Brands owner Pinnacle Foods in ...
  url: https://www.denverpost.com/2018/06/27/conagra-buys-boulder-brands-pinnacle-foods/
- date: ''
  title: Conagra Brands to Acquire Pinnacle Foods
  url: https://njbmagazine.com/njb-news-now/conagra-brands-to-acquire-pinnacle-foods/
- date: ''
  title: Conagra Brands 'agrees to buy Pinnacle Foods'
  url: https://www.just-food.com/news/conagra-brands-agrees-to-buy-pinnacle-foods/
random_paper: 26
score:
  band: minimal
  composite: 0.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 2.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.66
  coverage:
    artifact_dirs: 6
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 0.7
  provenance: null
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
screenshot: https://apis.io/screenshots/pinnacle-foods/pinnacle-foods-2026-06-20T191717.png
security:
- kind: domain-security
  name: Pinnacle Foods Domain Security
  slug: pinnacle-foods-domain-security
  summary_line: DMARC
slug: pinnacle-foods
tags:
- Fortune 1000
website: https://www.pinnaclefoods.com
---
