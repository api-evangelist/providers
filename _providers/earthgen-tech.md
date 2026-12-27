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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/earthgen-tech/llms/earthgen-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earthgen-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/earthgen-tech/well-known/earthgen-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earthgen-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/earthgen-tech/hosts/earthgen-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/earthgen-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/earthgen-tech/vendors/earthgen-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/earthgen-tech-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.earthgen.com.tw/blog
- group: auth
  href: https://artifacts.apis.io/earthgen-tech/security/earthgen-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earthgen-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://earthgen.com.tw
coverage:
  checked: '2026-12-15'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.earthgen.com.tw/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Earthgen Tech（擎壤科技）是一家源自成功大學航太實驗室、以台灣製造為核心的農用無人機品牌，提供噴灑、撒肥、載重及多場景無人機，服務農業、漁業、林業、光電清洗與巡檢等應用。公司提供 EG3、EG4 plus、EG5、EG7 等機型，並提供免費試飛、設備銷售、代噴服務、維修保固、技術支援及政府與企業合作方案。亦提供農用無人機飛手培訓、證照輔導與團體課程，強調合法飛行、售後服務及提升作業效率與人員安全。網站列有台南總部與花蓮據點資訊，並提供電話、電子郵件及 LINE 作為聯絡管道。
image: https://static.wixstatic.com/media/023b94_9d9738e3ff8140dabde4aca2cbdc5366%7Emv2.png/v1/fit/w_2500,h_1330,al_c/023b94_9d9738e3ff8140dabde4aca2cbdc5366%7Emv2.png
layout: provider
modified: '2026-12-15'
name: Earthgen Tech
nav: Providers
network: true
overview: 'Earthgen Tech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Drone, Technology, Taiwan, and Robotics.


  Earthgen Tech''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 7.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.05
  coverage:
    artifact_dirs: 6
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
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Earthgen Tech Domain Security
  slug: earthgen-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: earthgen-tech
tags:
- Agriculture
- Drone
- Technology
- Taiwan
- Robotics
website: https://earthgen.com.tw
---
