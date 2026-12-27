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
  href: https://artifacts.apis.io/humanforest/hosts/humanforest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanforest-hosts.yml
- group: auth
  href: https://artifacts.apis.io/humanforest/security/humanforest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanforest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanforest.co.jp/
coverage:
  checked: '2026-12-03'
  detail: No API documentation or machine-readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://humanforest.co.jp/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Humanforest株式会社は、電子機器の試作開発を中心に、基板設計・部品実装・IT事業部によるソフトウェア開発など、トータルサポートを提供する日本の企業です。創業以来、専門分野の技術を活かし、顧客の要望に合わせた迅速かつ柔軟な開発サービスを展開しています。主な事業領域は、プリント基板設計・作成、部品実装、受託ソフトウェア開発、IoTデバイス開発などで、製薬機器や計測機器、医療機器など多様な分野のプロトタイプから量産までを支援しています。
layout: provider
modified: '2026-12-03'
name: Humanforest
nav: Providers
network: true
overview: Humanforest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics, Prototyping, Manufacturing, and Software.
random_paper: 36
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humanforest/humanforest-2026-12-08T215413.png
security:
- kind: domain-security
  name: Humanforest Domain Security
  slug: humanforest-domain-security
  summary_line: TLSv1.3 · HSTS
slug: humanforest
tags:
- Company
- Electronics
- Prototyping
- Manufacturing
- Software
website: https://humanforest.co.jp/
---
