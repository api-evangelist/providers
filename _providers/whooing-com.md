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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://whooing.com/info/privacy
- group: auth
  href: https://artifacts.apis.io/whooing-com/well-known/whooing-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/whooing-com-security.txt
- group: agent
  href: https://artifacts.apis.io/whooing-com/well-known/whooing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whooing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/whooing-com/hosts/whooing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whooing-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/whooing-com/packages/whooing-com-packages.yml
  title: ''
  type: SDKs
  url: packages/whooing-com-packages.yml
- group: build
  href: https://artifacts.apis.io/whooing-com/packages/whooing-com-packages.yml
  title: ''
  type: Packages
  url: packages/whooing-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://whooing.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.whooing.com/
- group: start
  title: ''
  type: SignUp
  url: https://whooing.com/auth/register
- group: auth
  href: https://artifacts.apis.io/whooing-com/security/whooing-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whooing-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whooing-com/security/whooing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whooing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whooing.com/
coverage:
  checked: '2026-11-28'
  detail: The API reference page https://whooing.com/api returns a 404 page rendered via JavaScript, with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://whooing.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: 후잉가계부는 인터넷 기반 가계부 서비스로, 간편한 입력과 상세한 재무제표 제공을 목표로 합니다. 사용자는 기간별 손익, 자산·부채 현황, 목표·예산 관리 등을 웹과 모바일에서 손쉽게 이용할 수 있습니다. 이 서비스는 무료로 제공되며, 복식부기와 재무상담 기능을 포함하고 있어 개인 및 소규모 사업자에게 적합합니다. 또한, 핀테크 기술을 활용해 실시간 데이터 동기화와 보안을 강화했습니다.
image: https://static.whooing.com/assets/img/thumbnail.jpg
layout: provider
modified: '2026-11-28'
name: 후잉가계부
nav: Providers
network: true
overview: '후잉가계부 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Personal Finance, Budgeting, Accounting, and Fintech.


  후잉가계부''s developer surface includes support, signup flow, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 후잉가계부 Domain Security
  slug: whooing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 후잉가계부 Vulnerability Disclosure
  slug: whooing-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: whooing-com
tags:
- Finance
- Personal Finance
- Budgeting
- Accounting
- Fintech
website: https://whooing.com/
---
