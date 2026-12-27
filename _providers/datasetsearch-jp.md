---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/datasetsearch-jp/llms/datasetsearch-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datasetsearch-jp-llms.txt
- group: other
  href: https://artifacts.apis.io/datasetsearch-jp/hosts/datasetsearch-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datasetsearch-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/datasetsearch-jp/vendors/datasetsearch-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datasetsearch-jp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datasetsearch.jp/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.datasetsearch.jp/support/
- group: start
  title: ''
  type: Sandbox
  url: https://www.datasetsearch.jp/game/console/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datasetsearch.jp/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.datasetsearch.jp/news/
- group: start
  title: ''
  type: Login
  url: https://www.datasetsearch.jp/login/
- group: auth
  href: https://artifacts.apis.io/datasetsearch-jp/security/datasetsearch-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datasetsearch-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datasetsearch.jp/
coverage:
  checked: '2026-11-05'
  detail: The provider's documentation site renders content via JavaScript, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://www.datasetsearch.jp/mcp/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-05'
description: コエカツは無料でアンケートの作成・投票ができる日本のアンケートサイトです。ユーザーはログイン不要で投票でき、棒・円グラフで集計を確認できます。無料アカウント登録後にアンケートを作成・公開でき、集計データは自由に再利用可能です。
image: https://www.datasetsearch.jp/images/koe-ogp.png?v=1782279889
layout: provider
modified: '2026-11-05'
name: コエカツ
nav: Providers
network: true
overview: 'コエカツ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Surveys, Free, Japanese, Data, and Community.


  コエカツ''s developer surface includes support, sandbox, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: コエカツ Domain Security
  slug: datasetsearch-jp-domain-security
  summary_line: TLSv1.3 · HSTS
slug: datasetsearch-jp
tags:
- Surveys
- Free
- Japanese
- Data
- Community
website: https://datasetsearch.jp/
---
