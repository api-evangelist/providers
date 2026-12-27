---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'IT連携マップ API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: IT連携マップ API
  slug: renkeimap-jp-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/renkeimap-jp/rate-limits/renkeimap-jp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/renkeimap-jp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/renkeimap-jp/plans/renkeimap-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renkeimap-jp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/renkeimap-jp/rules/renkeimap-jp-rules.yml
  title: ''
  type: Spectral
  url: rules/renkeimap-jp-rules.yml
- group: design
  href: https://artifacts.apis.io/renkeimap-jp/vocabulary/renkeimap-jp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/renkeimap-jp-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/renkeimap-jp/authentication/renkeimap-jp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/renkeimap-jp-authentication.yml
- group: design
  href: https://artifacts.apis.io/renkeimap-jp/conformance/renkeimap-jp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/renkeimap-jp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/renkeimap-jp/llms/renkeimap-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renkeimap-jp-llms.txt
- group: other
  href: https://artifacts.apis.io/renkeimap-jp/hosts/renkeimap-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/renkeimap-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/renkeimap-jp/vendors/renkeimap-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/renkeimap-jp-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://renkeimap.jp/guide/learn/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renkeimap.jp/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://renkeimap.jp/status
- group: auth
  title: ''
  type: Security
  url: https://renkeimap.jp/security
- group: start
  title: ''
  type: Sandbox
  url: https://renkeimap.jp/guide/learn/sandbox
- group: start
  title: ''
  type: Login
  url: https://renkeimap.jp/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.renkeimap.jp/
- group: auth
  href: https://artifacts.apis.io/renkeimap-jp/security/renkeimap-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renkeimap-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renkeimap.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://renkeimap.jp/guide
created: '2026-11-23'
description: IT連携マップは、日本の業務システム・SaaS・Webサービス間の連携・接続仕様を一次情報として整理・掲載するサイトです。編集部が公式情報を確認し、出典URLと調査日を添えて客観的に掲載しています。無料で情報提供や訂正依頼が可能で、API公開状況や連携ツール情報も網羅しています。
layout: provider
modified: '2026-11-23'
name: IT連携マップ
nav: Providers
network: true
overview: 'IT連携マップ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Software-as-a-Service, and Japanese.


  The IT連携マップ catalog on APIs.io includes 1 Spectral governance ruleset.


  IT連携マップ''s developer surface includes authentication, sandbox, documentation, and 16 more developer resources.'
plans:
- name: IT連携マップ Plans Pricing
  plan_count: 3
  slug: renkeimap-jp-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 12
  name: IT連携マップ Rate Limits
  slug: renkeimap-jp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: IT連携マップ API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: renkeimap-jp-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 35.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 24.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 10.9
    developer_ergonomics: 37.2
    discoverability: 42.9
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: IT連携マップ Authentication
  slug: renkeimap-jp-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: IT連携マップ Domain Security
  slug: renkeimap-jp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: renkeimap-jp
tags:
- Company
- Integration
- Software-as-a-Service
- Japanese
website: https://renkeimap.jp/
---
