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
  url: https://www.gokinsolar.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.gokinsolar.com/en/news/company-news
- group: operate
  title: ''
  type: Support
  url: https://www.gokinsolar.com/en/contact
- group: auth
  href: https://artifacts.apis.io/gokin/security/gokin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gokin-domain-security.yml
created: '2026-07-17'
description: Gokin Solar Co., Ltd. (高景太阳能股份有限公司) is a Chinese photovoltaic manufacturer founded in 2019 and headquartered in Jiangsu, China. The company produces monocrystalline silicon ingots and wafers (N-type and P-type) and high-efficiency solar modules (GOKIN BC and FLAMINGO series), operating four major production bases with roughly 100 GW of wafer and 16 GW of module annual capacity. Ranked among the top three global silicon-wafer shippers, Gokin employs 6,000+ people, holds 500+ patents, and serves utility, commercial, and residential solar projects across 30+ countries. Backed by IDG Capital, Gokin is a solar-hardware manufacturer with a corporate marketing website and no public developer or API surface.
image: https://gokinsolar.com/static/home/images/101.png
layout: provider
modified: '2026-07-19'
name: Gokin
nav: Providers
network: true
overview: 'Gokin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Technology, Solar, Photovoltaics, and Clean Energy.


  Gokin''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.53
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gokin/gokin-2026-07-25T220029.png
security:
- kind: domain-security
  name: Gokin Domain Security
  slug: gokin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gokin
tags:
- Company
- Consumer Technology
- Solar
- Photovoltaics
- Clean Energy
- Renewable Energy
- Manufacturing
- Hardware
website: https://www.gokinsolar.com/en
---
