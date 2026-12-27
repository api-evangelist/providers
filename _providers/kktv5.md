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
  type: Blog
  url: https://www.kktv5.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.kktv5.com
- group: company
  title: ''
  type: About
  url: https://www.kktv5.com/help/aboutUs?cataId=1
- group: operate
  title: ''
  type: Contact
  url: https://www.kktv5.com/help/connectUs?cataId=2
- group: operate
  title: ''
  type: Support
  url: https://www.kktv5.com/help/serviceCenter?source=third
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kktv5.com/help/content?noticeId=194
- group: other
  title: ''
  type: Download
  url: https://www.kktv5.com/download
- group: other
  title: ''
  type: SiteMap
  url: https://www.kktv5.com/help/siteMap
- group: auth
  href: https://artifacts.apis.io/kktv5/security/kktv5-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kktv5-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kktv5/llms/kktv5-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kktv5-llms.txt
created: '2026-07-17'
description: 'KK直播 (KK Live) is a Chinese mobile-first video livestreaming and social entertainment platform operated by 杭州米络文化传播有限公司 (Hangzhou Melot Culture Communication Co., Ltd.), part of 米络星集团 (Melot Group), headquartered in Hangzhou with offices in Beijing, Changsha, Xi''an, Shenyang, Los Angeles and Mumbai. Founded in 2012 to fill the gap in mobile livestreaming variety shows, the platform pairs talent and performance streaming with interactive social features — virtual gifting, bullet comments (弹幕), multi-person live connections, PK mini-games, karaoke rooms, outdoor streaming and paid companionship. The company reports more than 100,000 independent streamers, over 600 partner talent agencies and 150 million registered users. Melot Group runs three business lines — entertainment livestreaming, online education and video service solutions — under the KK, 棒直播 and 米乐 brands. Backed by Qiming Venture Partners (启明创投), Sequoia China (红杉资本), CMC Capital (华人文化基金) and Shanda Capital (盛大资本).
  KK Live is a business-to-consumer product: as of this enrichment pass it publishes no public developer portal, API documentation, SDKs or machine-readable API specifications.'
image: https://www.kktv5.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: KK直播 (KK Live)
nav: Providers
network: true
overview: 'KK直播 (KK Live) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Live Streaming, Video, Social Network, and Entertainment.


  KK直播 (KK Live)''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kktv5/kktv5-2026-07-25T223930.png
security:
- kind: domain-security
  name: KK直播 (KK Live) Domain Security
  slug: kktv5-domain-security
  summary_line: TLSv1.3
slug: kktv5
tags:
- Company
- Live Streaming
- Video
- Social Network
- Entertainment
- Consumer
- Mobile App
- China
website: https://www.kktv5.com
---
