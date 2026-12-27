---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/4dbim/plans/4dbim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/4dbim-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/4dbim/rate-limits/4dbim-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/4dbim-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: http://www.4dbim.ren/zh
- group: operate
  title: ''
  type: Support
  url: http://www.4dbim.ren/zh/about/contact
- group: company
  title: ''
  type: Blog
  url: http://www.4dbim.ren/zh/news
- group: auth
  href: https://artifacts.apis.io/4dbim/security/4dbim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4dbim-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/4dbim/llms/4dbim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4dbim-llms.txt
coverage:
  checked: '2026-09-05'
  detail: The 4DBIM Cloud product page markets an "API开放平台" (API open platform) as a platform capability but links to no reference and no specification, and the site has no /docs, /developers, /pricing, login or sign-up path at all — the only route offered anywhere on www.4dbim.ren is the business-cooperation address market@4dbim.ren on the contact page.
  evidence:
  - status: 200
    url: http://www.4dbim.ren/zh/products/cloud
  - status: 200
    url: http://www.4dbim.ren/zh/about/contact
  - status: 404
    url: http://www.4dbim.ren/openapi.json
  - status: 404
    url: http://www.4dbim.ren/swagger.json
  - status: 404
    url: http://www.4dbim.ren/api-docs
  - status: 404
    url: http://www.4dbim.ren/.well-known/api-catalog
  - status: 404
    url: http://www.4dbim.ren/.well-known/agent-card.json
  - status: 404
    url: http://www.4dbim.ren/llms.txt
  - status: 403
    url: http://www.4dbim.cn/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-09-05'
description: 4DBIM is the product brand of Beijing Yunjianxin Technology Co., Ltd. (北京云建信科技有限公司), a Beijing construction-technology company founded in 2015 that commercializes Tsinghua University 4D-BIM and BIM-FM research as a full-lifecycle Building Information Modeling platform for infrastructure. Its 4DBIM Cloud data centre combines a lightweight BIM+GIS graphics engine, multi-source model fusion and IoT ingestion on a microservice architecture, packaged as Power4D (construction management), Wonder4D (operations and maintenance), Skill4D (3D work instructions) and Smart4D (smart precast beam yards), plus a BIM consulting practice. It targets municipal and "national lifeline" infrastructure — metro, bridge, highway, tunnel and utility corridors — and has raised about USD 13.7M through a Series B. The 4DBIM Cloud page markets an "API开放平台" (API open platform), but 4DBIM publishes no developer portal, API reference or machine-readable contract, and www.4dbim.ren is an HTTP-only marketing
  site.
image: http://www.4dbim.ren/images/logo.png
layout: provider
modified: '2026-09-05'
name: 4DBIM
nav: Providers
network: true
overview: '4DBIM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Building Information Modeling, and BIM.


  4DBIM''s developer surface includes support, engineering blog, and 5 more developer resources.'
plans:
- name: 4DBIM Plans Pricing
  plan_count: 0
  slug: 4dbim-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: 4DBIM Rate Limits
  slug: 4dbim-rate-limits
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.44
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 5.8
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.4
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
screenshot: https://apis.io/screenshots/4dbim/4dbim-2026-10-11T092118.png
security:
- kind: domain-security
  name: 4DBIM Domain Security
  slug: 4dbim-domain-security
  summary_line: no transport/DNS hardening detected
slug: 4dbim
tags:
- Company
- Construction
- Construction Technology
- Building Information Modeling
- BIM
- Digital Twin
- Infrastructure
- Engineering
- IoT
- Software-as-a-Service
- China
website: http://www.4dbim.ren/zh
---
