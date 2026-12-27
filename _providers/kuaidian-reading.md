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
  url: https://www.kuaidianyuedu.com/
- group: company
  title: ''
  type: About
  url: https://www.kuaidianyuedu.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kuaidianyuedu.com/legal/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:jubao@skyplatanus.com
- group: start
  title: ''
  type: CreatorPortal
  url: https://editor.kuaidianyuedu.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.skyplatanus.com/
- group: other
  title: ''
  type: iOSApp
  url: https://itunes.apple.com/cn/app/id1228112060
- group: other
  title: ''
  type: AndroidApp
  url: https://asset.hecdn.com/apk/crucio/53502/kuaidian-53502-release-1.apk
- group: auth
  href: https://artifacts.apis.io/kuaidian-reading/security/kuaidian-reading-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuaidian-reading-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kuaidian-reading/llms/kuaidian-reading-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuaidian-reading-llms.txt
- group: other
  href: https://artifacts.apis.io/kuaidian-reading/privacy/kuaidian-reading-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kuaidian-reading-privacy-policy.yml
created: '2026-07-17'
description: Kuaidian Reading (快点阅读) is a Chinese mobile reading community operated by Beijing Tiantong Interactive Technology Co., Ltd. (Sky Platanus Interactive, 天桐互动), positioning itself as China's first dialogue-based reading app. Instead of long-form web fiction, the platform publishes chat-style novels rendered as character dialogue, which it argues gives clearer characterization, tighter pacing and stronger reader immersion. Content is user-generated at scale — the company claims over 20,000 new novels uploaded daily — and distributed through a decentralized recommendation algorithm rather than editorial merchandising. Social mechanics include barrage-style inline comments, author tipping, and a co-writing mode that lowers the barrier for first-time writers. Authors work in a separate creation console at editor.kuaidianyuedu.com. The company was surfaced as a portfolio company of DCM Ventures. As of this enrichment pass Kuaidian Reading publishes no public API, SDK, developer portal,
  or /.well-known/ discovery surface; it is a consumer-app company with no developer-facing program.
image: https://asset.hecdn.com/crucio/image/applogo-1024.png
layout: provider
modified: '2026-07-19'
name: Kuaidian Reading
nav: Providers
network: true
overview: Kuaidian Reading is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Reading, Publishing, and Content.
random_paper: 13
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.4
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
screenshot: https://apis.io/screenshots/kuaidian-reading/kuaidian-reading-2026-07-25T224311.png
security:
- kind: domain-security
  name: Kuaidian Reading Domain Security
  slug: kuaidian-reading-domain-security
  summary_line: TLSv1.2
slug: kuaidian-reading
tags:
- Company
- Consumer
- Reading
- Publishing
- Content
- Mobile App
- Social
- China
website: https://www.kuaidianyuedu.com/
---
