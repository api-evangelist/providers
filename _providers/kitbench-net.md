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
- description: Provides various free web tools such as QR code generation, character counting, password generation, and tax calculation.
  name: Kitbench Net API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kitbench-net/llms/kitbench-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitbench-net-llms.txt
- group: other
  href: https://artifacts.apis.io/kitbench-net/hosts/kitbench-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kitbench-net-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kitbench.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kitbench.net/privacy/
- group: auth
  href: https://artifacts.apis.io/kitbench-net/security/kitbench-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitbench-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kitbench.net/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite documentation of free web tools.
  evidence:
  - status: 200
    url: https://kitbench.net/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: 合同会社AI Content Hub は、無料のウェブツールや拡張機能を提供する日本の企業です。QRコード作成、文字数カウント、パスワード生成、消費税計算など、日常的に役立つツールをブラウザ上で利用でき、会員登録不要で無料で提供しています。多言語対応やモバイルフレンドリーなデザインで、幅広いユーザーに利用されています。
image: https://kitbench.net/assets/og/ja/_site.png
layout: provider
modified: '2026-11-13'
name: 合同会社AI Content Hub
nav: Providers
network: true
overview: 合同会社AI Content Hub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 12
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kitbench-net/kitbench-net-2026-12-08T222908.png
security:
- kind: domain-security
  name: 合同会社AI Content Hub Domain Security
  slug: kitbench-net-domain-security
  summary_line: TLSv1.3
slug: kitbench-net
tags:
- Company
website: https://kitbench.net/
---
