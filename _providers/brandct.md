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
  href: https://artifacts.apis.io/brandct/security/brandct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandct-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brandct.com/
created: '2026-07-17'
description: BrandCT (品牌CT) is an offline-retail market-monitoring service operated by Mashangying (马上赢市场调查 / yikuaigao), a Chinese retail-data company. It has built a national offline-retail monitoring network based on POS data from a panel of sample stores, and delivers brand owners a "BrandCT" service that scans more than 10 million products across offline retail formats to quantify market share, distribution (铺市率), and product sell-through. The platform supports quantitative analysis of product innovation, channel competition, and category trends to speed up and sharpen client decision-making. The product is delivered through a login-gated web dashboard (WeChat, phone, and email verification sign-in); no public developer API, OpenAPI specification, or /.well-known discovery surface was found during enrichment.
image: https://cdn.dev.yikuaigao.com/qrpay-website/latest/images/website-home-h5.png
layout: provider
modified: '2026-07-18'
name: BrandCT
nav: Providers
network: true
overview: BrandCT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Retail, Market Research, and Retail Analytics.
random_paper: 14
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brandct/brandct-2026-07-25T203723.png
security:
- kind: domain-security
  name: BrandCT Domain Security
  slug: brandct-domain-security
  summary_line: no transport/DNS hardening detected
slug: brandct
tags:
- Company
- Enterprise
- Retail
- Market Research
- Retail Analytics
- Point-of-Sale
- Consumer Packaged Goods
- China
website: https://brandct.com/
---
