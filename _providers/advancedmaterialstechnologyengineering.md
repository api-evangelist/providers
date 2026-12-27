---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://openapi.amteglobal.cn
  baseurl_source: declared
  description: The Object API from Advanced Materials Technology & Engineering — 1 operation(s) for object.
  name: Advanced Materials Technology & Engineering Object API
  slug: advancedmaterialstechnologyengineering-object-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/advancedmaterialstechnologyengineering/security/advancedmaterialstechnologyengineering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advancedmaterialstechnologyengineering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amteglobal.cn/
- group: company
  title: ''
  type: Blog
  url: https://www.amteglobal.cn/enews/31.html
- group: operate
  title: ''
  type: Support
  url: https://www.amteglobal.cn/econtact/32.html
- group: commercial
  href: https://artifacts.apis.io/advancedmaterialstechnologyengineering/plans/advancedmaterialstechnologyengineering-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advancedmaterialstechnologyengineering-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/advancedmaterialstechnologyengineering/rate-limits/advancedmaterialstechnologyengineering-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advancedmaterialstechnologyengineering-rate-limits.yml
created: '2026-09-07'
description: Advanced Materials Technology & Engineering, Inc. (AMTE; Chinese entity 无锡邑文微电子科技股份有限公司, Wuxi Yiwen Microelectronics Technology / 邑文科技) is a Chinese semiconductor capital-equipment maker founded in 2011 and headquartered at No. 1 Guanshan Road, Wuxi, Jiangsu, with a production center at No. 1 Jinshan Road, Rudong, Nantong that runs more than 2,000 square meters of class-10,000 cleanroom plus a class-1,000 specialty-gas process laboratory. AMTE designs and manufactures front-end wafer-fabrication equipment — plasma etch systems and thin-film deposition (PECVD) systems — for IC and OSD production, with a stated focus on compound semiconductor, MEMS and advanced-packaging process lines; the company says its tools qualified into 12-inch fabs including SMIC and SK Hynix from 2016-2017, and it holds Chinese national high-tech enterprise status (2017) and ISO 9001 certification (2015). It raised a Series D of more than RMB 550 million (about USD 70.5 million) in 2024, co-led by CICC
  Capital and a Haitong Securities alternative-investment vehicle, and its shares appear on the EquityZen secondary marketplace, which is how the company entered the API Evangelist harvest backlog. AMTE sells physical process equipment, refurbished tools, spare parts and field service — not software. It operates no developer program, publishes no public API, and serves no machine-readable API contract of any kind.
image: https://www.amteglobal.cn/Public/bnimg/5f4c4e4d5825a.png
layout: provider
modified: '2026-09-07'
name: Advanced Materials Technology & Engineering
nav: Providers
network: true
overview: 'Advanced Materials Technology & Engineering publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Object API. Tagged areas include Company, Semiconductors, Semiconductor Equipment, Wafer Fabrication, and Thin Film Deposition.


  The Advanced Materials Technology & Engineering catalog on APIs.io includes 1 Spectral governance ruleset.


  Advanced Materials Technology & Engineering''s developer surface includes engineering blog, support, and 4 more developer resources.'
plans:
- name: Advanced Materials Technology & Engineering Plans Pricing
  plan_count: 0
  slug: advancedmaterialstechnologyengineering-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Advanced Materials Technology & Engineering Rate Limits
  slug: advancedmaterialstechnologyengineering-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Advanced Materials Technology & Engineering API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: advancedmaterialstechnologyengineering-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 44.4
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 20.9
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/advancedmaterialstechnologyengineering/advancedmaterialstechnologyengineering-2026-10-11T092855.png
security:
- kind: authentication
  name: Advanced Materials Technology & Engineering Authentication
  slug: advancedmaterialstechnologyengineering-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Advanced Materials Technology & Engineering Domain Security
  slug: advancedmaterialstechnologyengineering-domain-security
  summary_line: TLSv1.3 · HSTS
slug: advancedmaterialstechnologyengineering
tags:
- Company
- Semiconductors
- Semiconductor Equipment
- Wafer Fabrication
- Thin Film Deposition
- Plasma Etch
- MEMS
- Compound Semiconductors
- Advanced Packaging
- Manufacturing
- Industrial Hardware
- China
website: https://www.amteglobal.cn/
---
