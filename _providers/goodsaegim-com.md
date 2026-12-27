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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/goodsaegim-com/well-known/goodsaegim-com-goodsaegim-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodsaegim-com-goodsaegim-security.txt
- group: auth
  href: https://artifacts.apis.io/goodsaegim-com/security/goodsaegim-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/goodsaegim-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/goodsaegim-com/llms/goodsaegim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodsaegim-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/goodsaegim-com/well-known/goodsaegim-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodsaegim-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/goodsaegim-com/well-known/goodsaegim-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodsaegim-com-security.txt
- group: agent
  href: https://artifacts.apis.io/goodsaegim-com/well-known/goodsaegim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodsaegim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodsaegim-com/hosts/goodsaegim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodsaegim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodsaegim-com/vendors/goodsaegim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodsaegim-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodsaegim.com/policy/terms
- group: operate
  title: ''
  type: Support
  url: https://www.goodsaegim.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodsaegim.com/policy/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.goodsaegim.com/blog
- group: auth
  href: https://artifacts.apis.io/goodsaegim-com/security/goodsaegim-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goodsaegim-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goodsaegim-com/security/goodsaegim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodsaegim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodsaegim.com/
coverage:
  detail: Provider site serves only a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://goodsaegim.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: 굿새김(플래드)은 업태 "제조업(기타 인쇄업)"으로 등록된 제조 사업자이며, 주문하신 굿즈는 대구 사업장에서 직접 제작·검수·배송합니다. 2018년 설립된 이 회사는 아크릴 키링·스탠드·스티커·포토카드 등 1개부터 3,000개까지 맞춤형 굿즈를 전국 택배로 제공하며, 다양한 결제 수단과 고객 서비스를 지원합니다.
image: https://www.goodsaegim.com/opengraph-image?2e497ba903b30cfd
layout: provider
modified: '2026-11-10'
name: 굿새김 GOODSAEGIM
nav: Providers
network: true
overview: '굿새김 GOODSAEGIM is profiled on the [APIs.io](https://apis.io/) network.


  굿새김 GOODSAEGIM''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodsaegim-com/goodsaegim-com-2026-12-08T212917.png
security:
- kind: domain-security
  name: 굿새김 GOODSAEGIM Domain Security
  slug: goodsaegim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 굿새김 GOODSAEGIM Vulnerability Disclosure
  slug: goodsaegim-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: goodsaegim-com
website: https://goodsaegim.com/
---
