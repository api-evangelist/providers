---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: MCP public API for LoLipop! rental server, documented at the developer portal but no machine‑readable contract was found.
  name: MCP Public API
  slug: mcp-public-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/lolipop-jp/well-known/lolipop-jp-pepabo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lolipop-jp-pepabo-security.txt
- group: other
  href: https://artifacts.apis.io/lolipop-jp/vendors/lolipop-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lolipop-jp-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/lolipop-jp/plans/lolipop-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lolipop-jp-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://pepabo.com/contact/vulnerability-reporting/
- group: agent
  href: https://artifacts.apis.io/lolipop-jp/llms/lolipop-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lolipop-jp-llms.txt
- group: auth
  href: https://artifacts.apis.io/lolipop-jp/well-known/lolipop-jp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lolipop-jp-security.txt
- group: agent
  href: https://artifacts.apis.io/lolipop-jp/well-known/lolipop-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lolipop-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/lolipop-jp/hosts/lolipop-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lolipop-jp-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lolipop.jp/terms/tos/
- group: operate
  title: ''
  type: Support
  url: https://support.lolipop.jp/hc/ja
- group: company
  title: ''
  type: Newsroom
  url: https://lolipop.jp/media/
- group: docs
  title: ''
  type: Documentation
  url: https://lolipop.jp/img/docs/proposal.pdf
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lolipop.jp/rentalserver/developers/
- group: auth
  href: https://artifacts.apis.io/lolipop-jp/security/lolipop-jp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lolipop-jp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lolipop-jp/security/lolipop-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lolipop-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lolipop.jp/
coverage:
  checked: '2026-11-17'
  detail: The developer portal mentions the MCP public API but provides only HTML documentation with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files.
  evidence:
  - status: 200
    url: https://lolipop.jp/rentalserver/developers/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: ロリポップ！レンタルサーバーは、GMOペパボが提供する日本国内向けのレンタルサーバーサービスです。個人・法人向けに低価格プランを提供し、WordPressの簡単セットアップや無料ドメイン、AIエージェントによるサーバー操作など多彩な機能を備えています。月額330円から利用でき、10日間の無料トライアルがあり、ユーザーはWebベースの管理画面からサーバー設定やメール、データベースを容易に管理できます。
image: https://lolipop.jp/img/common/ogimage.png
layout: provider
modified: '2026-11-17'
name: ロリポップ！レンタルサーバー
nav: Providers
network: true
overview: 'ロリポップ！レンタルサーバー is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Cloud, Japanese, Web, and Software-as-a-Service.


  ロリポップ！レンタルサーバー''s developer surface includes support, documentation, and 14 more developer resources.'
plans:
- name: ロリポップ！レンタルサーバー Plans Pricing
  plan_count: 5
  slug: lolipop-jp-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 20.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lolipop-jp/lolipop-jp-2026-12-08T225236.png
security:
- kind: domain-security
  name: ロリポップ！レンタルサーバー Domain Security
  slug: lolipop-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ロリポップ！レンタルサーバー Vulnerability Disclosure
  slug: lolipop-jp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lolipop-jp
tags:
- Hosting
- Cloud
- Japanese
- Web
- Software-as-a-Service
- Company
website: https://lolipop.jp/
---
