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
  url: https://xiudan.net
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.xiudan.net/privacy.html
- group: auth
  href: https://artifacts.apis.io/xiudan/security/xiudan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xiudan-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xiudan/llms/xiudan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xiudan-llms.txt
- group: other
  href: https://artifacts.apis.io/xiudan/privacy/xiudan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xiudan-privacy-policy.yml
created: '2026-07-17'
description: Shenzhen Xiudan Technology Co., Ltd. (深圳秀蛋科技有限公司) is the Chinese company behind Showball (秀蛋), a virtual social "meta" mobile app where users create avatars and socialize in virtual spaces, distributed through the iOS App Store and an Android download on xiudan.net. A Qiming Venture Partners portfolio company, Xiudan publishes no public developer program, API documentation, or machine-readable API artifacts as of July 2026 - this profile records the company identity and probe results for the API Evangelist network.
image: https://xiudan.net/images/index/xiudan.png
layout: provider
modified: '2026-07-21'
name: Xiudan (Showball)
nav: Providers
network: true
overview: Xiudan (Showball) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Avatars, Virtual Worlds, and Mobile App.
random_paper: 9
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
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
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xiudan/xiudan-2026-09-02T171135.png
security:
- kind: domain-security
  name: Xiudan (Showball) Domain Security
  slug: xiudan-domain-security
  summary_line: DNSSEC
slug: xiudan
tags:
- Company
- Social
- Avatars
- Virtual Worlds
- Mobile App
- Metaverse
- China
website: https://xiudan.net
---
