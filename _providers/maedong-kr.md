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
- group: agent
  href: https://artifacts.apis.io/maedong-kr/llms/maedong-kr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maedong-kr-llms.txt
- group: other
  href: https://artifacts.apis.io/maedong-kr/hosts/maedong-kr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maedong-kr-hosts.yml
- group: other
  href: https://artifacts.apis.io/maedong-kr/vendors/maedong-kr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maedong-kr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maedong.kr/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maedong.kr/privacy
- group: auth
  href: https://artifacts.apis.io/maedong-kr/security/maedong-kr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maedong-kr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maedong.kr/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known API endpoints.
  evidence:
  - status: 405
    url: https://maedong.kr/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: 매동은 한국 증시의 외국인·기관·개인 투자자들의 매매 동향을 실시간으로 제공하는 서비스입니다. 일일 시그널 36종과 차트 이론을 검증하고, 주요 종목의 거래대금 및 가격 변동을 상세히 공개합니다. 이를 통해 투자자는 시장 흐름을 파악하고 전략을 수립할 수 있습니다. KOSPI·KOSDAQ 동반 약세 상황에서도 종목별 상승·하락 비율과 상한가·하락가 정보를 제공하여 투자 판단에 도움을 줍니다.
image: https://maedong.kr/og/daily/2026-11-17.png
layout: provider
modified: '2026-11-17'
name: Maedong
nav: Providers
network: true
overview: Maedong is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Stock Market, Korean, Real-Time Data, and Investment.
random_paper: 37
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maedong-kr/maedong-kr-2026-12-08T225726.png
security:
- kind: domain-security
  name: Maedong Domain Security
  slug: maedong-kr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: maedong-kr
tags:
- Finance
- Stock Market
- Korean
- Real-Time Data
- Investment
website: https://maedong.kr/
---
