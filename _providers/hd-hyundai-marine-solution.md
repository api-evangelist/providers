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
- description: API reference discovered but no machine-readable contract found.
  name: HD Marine Solution API
  slug: hd-marine-solution-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hd-hyundai-marine-solution/hosts/hd-hyundai-marine-solution-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hd-hyundai-marine-solution-hosts.yml
- group: other
  href: https://artifacts.apis.io/hd-hyundai-marine-solution/vendors/hd-hyundai-marine-solution-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hd-hyundai-marine-solution-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://hd-marinesolution.com/kr/sustainability/society/security/contents
- group: company
  title: ''
  type: Newsroom
  url: https://hd-marinesolution.com/kr/mediahub/news/list
- group: auth
  href: https://artifacts.apis.io/hd-hyundai-marine-solution/security/hd-hyundai-marine-solution-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hd-hyundai-marine-solution-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hd-marinesolution.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hd-marinesolution.com/kr/privacy-policy/index
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hd-marinesolution.com/kr/terms/index
- group: company
  title: ''
  type: Blog
  url: https://blog.naver.com/hdhyundaigs
- group: operate
  title: ''
  type: Support
  url: https://hd-marinesolution.com/kr/support/contact-us/contents
coverage:
  checked: '2026-12-14'
  detail: Main site returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://hd-marinesolution.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: HD현대마린솔루션은 선박의 전 생애주기를 아우르는 솔루션과 전략으로 세계 최고의 해양 종합 솔루션 기업으로 도약하고 있습니다. 회사는 선박 설계, 건조, 운영, 유지보수 등 전 과정에 걸친 통합 서비스를 제공하며, 디지털 트윈 및 스마트 해양 기술을 활용해 효율성과 안전성을 높이고 있습니다. 또한 글로벌 파트너와 협력해 해양 모빌리티와 친환경 선박 솔루션을 확대하고 있습니다.
layout: provider
modified: '2026-12-13'
name: HD현대마린솔루션
nav: Providers
network: true
overview: 'HD현대마린솔루션 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  HD현대마린솔루션''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HD현대마린솔루션 Domain Security
  slug: hd-hyundai-marine-solution-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: hd-hyundai-marine-solution
tags:
- Company
website: https://hd-marinesolution.com
---
