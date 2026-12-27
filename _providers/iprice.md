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
- group: company
  title: ''
  type: Website
  url: https://ipricegroup.com
- group: company
  title: ''
  type: Blog
  url: https://ipricegroup.medium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iPriceVentures
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ipricegroup
- group: company
  title: ''
  type: Careers
  url: https://ipricegroup.com/career.html
- group: auth
  href: https://artifacts.apis.io/iprice/security/iprice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iprice-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/iprice/llms/iprice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iprice-llms.txt
created: '2026-07-17'
description: 'iPrice Group is a Southeast Asian e-commerce aggregator and price-comparison platform headquartered in Kuala Lumpur, Malaysia. It aggregates billions of live product offers and thousands of coupons from more than a thousand retail partners, letting shoppers compare prices, discover deals, and make more informed purchases across seven markets: Malaysia, Indonesia, Singapore, Thailand, Vietnam, the Philippines, and Hong Kong. Backed by 500 Global as part of the Asia Venture Group portfolio, iPrice serves tens of millions of monthly visitors and is known for its large SEA e-commerce dataset. As of this profile, iPrice does not publish a public consumer or partner API, developer portal, or OpenAPI; this record is a company profile in the API Evangelist network.'
image: https://ipricegroup.com/source/faviconX16.png
layout: provider
modified: '2026-07-19'
name: iPrice
nav: Providers
network: true
overview: 'iPrice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Price Comparison, Southeast Asia, and Retail.


  iPrice''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 4.5
  provenance: null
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
screenshot: https://apis.io/screenshots/iprice/iprice-2026-07-25T222835.png
security:
- kind: domain-security
  name: iPrice Domain Security
  slug: iprice-domain-security
  summary_line: TLSv1.3
slug: iprice
tags:
- Company
- E-Commerce
- Price Comparison
- Southeast Asia
- Retail
- Coupons
- Shopping
- Aggregator
website: https://ipricegroup.com
---
