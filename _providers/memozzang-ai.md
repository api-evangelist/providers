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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 메모짱 API provides endpoints for note management, AI chatbot integration, and real-time synchronization.
  name: memozzang-ai API
  slug: memozzang-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/memozzang-ai/hosts/memozzang-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memozzang-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/memozzang-ai/vendors/memozzang-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memozzang-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://memozzang.ai/login
- group: auth
  href: https://artifacts.apis.io/memozzang-ai/security/memozzang-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memozzang-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memozzang.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memozzang.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memozzang.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://memozzang.ai/support
coverage:
  checked: '2026-11-18'
  detail: The main site returns a JavaScript shell with no machine‑readable API spec despite links to docs.
  evidence:
  - status: 200
    url: https://memozzang.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: 메모짱은 가족·친구와 함께 사용하는 메모 앱으로, AI 도구 연동, 실시간 동기화, 사진·음성·텍스트 메모 등 다양한 기능을 제공합니다. 사용자는 쇼핑 리스트, 여행 준비, 회의 내용 등을 공유 폴더에 기록하고, 서로의 기기에서 바로 확인·수정할 수 있습니다. AI 챗봇과 연동해 대화 중 나온 할 일을 바로 메모에 추가하고, 알림 기능으로 중요한 일정을 놓치지 않게 도와줍니다. 개인·가족·팀 모두가 함께 쓰는 협업 메모 서비스로, 편리한 UI와 클라우드 동기화를 통해 언제 어디서나 접근이 가능합니다.
image: https://memozzang.ai/opengraph-image.png?opengraph-image.3fwtybzvci38v.png
layout: provider
modified: '2026-11-18'
name: 메모짱
nav: Providers
network: true
overview: '메모짱 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Artificial Intelligence, Productivity, and Family.


  메모짱''s developer surface includes support and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memozzang-ai/memozzang-ai-2026-12-08T230726.png
security:
- kind: domain-security
  name: 메모짱 Domain Security
  slug: memozzang-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memozzang-ai
tags:
- Company
- Collaboration
- Artificial Intelligence
- Productivity
- Family
website: https://memozzang.ai/
---
