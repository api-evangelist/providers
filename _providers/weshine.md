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
api_count: 1
apis:
- description: 'The Weshine (闪萌) Expression API (表情API) is a business-to-business GIF/animated-sticker service with three interfaces: a hot/trending interface (热门接口), a real-time search interface (搜索接口) supporting gi'
  name: Weshine Expression API
  slug: weshine-expression-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/weshine/security/weshine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weshine-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/weshine/llms/weshine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weshine-llms.txt
- group: company
  title: ''
  type: Website
  url: http://www.weshineapp.com/
created: '2026-07-17'
description: Weshine (闪萌, Shanmeng), operated by Beijing Shanqu Information Technology Co., Ltd (北京闪趣信息技术有限公司), is a Chinese GIF and animated-sticker (表情) search engine. It offers a business-to-business "Expression API" (表情API) with three documented interfaces — a hot/trending interface (热门接口) that returns trending GIFs by category refreshed hourly, a real-time search interface (搜索接口) supporting gif/webp/mp4 and multi-dimensional ranking, and a "magic image" interface (神配图接口) that semantically matches a phrase to a background GIF and composites a caption onto it. The platform reports 800M+ users covered, 300M+ daily searches, and 200M+ animated images sent per day, powering social apps, input methods (including its own KK Keyboard), and browsers. API access is via business partnership; no public self-serve developer portal, OpenAPI specification, or SDK is published.
image: http://www.weshineapp.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Weshine
nav: Providers
network: true
overview: Weshine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, GIF, Stickers, and Search.
random_paper: 35
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.4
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
screenshot: https://apis.io/screenshots/weshine/weshine-2026-09-02T170627.png
security:
- kind: domain-security
  name: Weshine Domain Security
  slug: weshine-domain-security
  summary_line: TLSv1.2
slug: weshine
tags:
- Company
- Consumer
- GIF
- Stickers
- Search
- Image
- Media
- Emoji
- Content
website: http://www.weshineapp.com/
---
