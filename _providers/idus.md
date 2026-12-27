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
- group: other
  href: https://artifacts.apis.io/idus/hosts/idus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idus-hosts.yml
- group: other
  href: https://artifacts.apis.io/idus/vendors/idus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idus-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.idus.com/v2/terms/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.global.idus.com/
- group: auth
  href: https://artifacts.apis.io/idus/security/idus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.idus.com
coverage:
  checked: '2026-12-03'
  detail: The provider's website returns a JavaScript shell with no machine-readable documentation.
  evidence:
  - status: 200
    url: https://www.idus.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: 아이디어스는 한국의 온라인 마켓플레이스로, 다양한 핸드메이드·디자인 제품을 판매하고 구매할 수 있는 플랫폼입니다. 백패커(Backpacker Inc.)가 운영하며, 사용자들은 모바일 앱과 웹을 통해 상품을 탐색하고 주문할 수 있습니다. 아이디어스는 크리에이터와 소비자를 연결하는 커뮤니티 역할을 수행하고, 다양한 이벤트와 프로모션을 제공하여 활발한 거래를 지원합니다.
image: https://www.idus.com/v2/ogimg-idus.png
layout: provider
modified: '2026-12-03'
name: 아이디어스
nav: Providers
network: true
overview: '아이디어스 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  아이디어스''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idus/idus-2026-12-08T215857.png
security:
- kind: domain-security
  name: 아이디어스 Domain Security
  slug: idus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: idus
tags:
- Company
website: https://www.idus.com
---
