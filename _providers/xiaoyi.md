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
  url: https://www.xiaoyi.com
- group: operate
  title: ''
  type: Support
  url: https://www.xiaoyi.com/Contact_Us.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xiaoyi.com/fuwu.html
- group: auth
  href: https://artifacts.apis.io/xiaoyi/security/xiaoyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xiaoyi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xiaoyi/llms/xiaoyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xiaoyi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/xiaoyi/terms/xiaoyi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xiaoyi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xiaoyi/eligibility/xiaoyi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xiaoyi-eligibility.yml
created: '2026-07-17'
description: Xiaoyi Technology (小蚁科技), operated by Shanghai Yunyi Zhilian Technology (上海云蚁智联) and best known for its YI-brand cameras, is a Shanghai-based smart-imaging company that emerged from the Xiaomi ecosystem. It builds action cameras, the M1 mirrorless camera, smart home/security cameras, dash cams and in-car rearview systems, VR cameras, and handheld gimbals, and now positions itself around computer vision, edge intelligence, and edge computing solutions for smart mobility, smart home, smart retail, smart parks, and smart communities, selling through JD and Tmall storefronts. Surfaced as a Qiming Venture Partners portfolio company. No public developer API surface was found during enrichment - the developer subdomain (dev.xiaoyi.com) returns 502, api.xiaoyi.com serves only a placeholder page, and no API documentation, OpenAPI specs, official GitHub organization, or first-party registry packages were located.
image: https://xiaoyi-publicfiles.oss-cn-shanghai.aliyuncs.com/index/img/ydilogo.png
layout: provider
modified: '2026-07-21'
name: xiaoyi
nav: Providers
network: true
overview: 'xiaoyi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Computer Vision, Edge Computing, Camera, and Smart Home.


  xiaoyi''s developer surface includes support and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xiaoyi/xiaoyi-2026-09-02T171131.png
security:
- kind: domain-security
  name: xiaoyi Domain Security
  slug: xiaoyi-domain-security
  summary_line: TLSv1.2
slug: xiaoyi
tags:
- Company
- Computer Vision
- Edge Computing
- Camera
- Smart Home
- Consumer Electronics
- IoT
- China
website: https://www.xiaoyi.com
---
