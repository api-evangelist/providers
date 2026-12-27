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
- description: 薬機法 言い換え帳は、化粧品・健康食品・育毛の広告やアフィリエイト記事で注意が必要な表現を一覧化し、AIで無料チェックできるサービスです。
  name: 薬機法 言い換え帳 API
  slug: api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/iikae-cho-com/hosts/iikae-cho-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iikae-cho-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iikae-cho-com/vendors/iikae-cho-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iikae-cho-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iikae-cho-com/security/iikae-cho-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iikae-cho-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iikae-cho.com/
coverage:
  checked: '2026-11-12'
  detail: The provider's website renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://iikae-cho.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: 薬機法 言い換え帳は、化粧品・健康食品・育毛の広告やアフィリエイト記事で注意が必要な表現を一覧化し、AIで無料チェックできるサービスです。美容・健康に関する1,946本の紹介記事を調査し、NG表現とその言い換え例を提供します。
layout: provider
modified: '2026-11-12'
name: 薬機法 言い換え帳
nav: Providers
network: true
overview: 薬機法 言い換え帳 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Japanese, Cosmetics, Health, Artificial Intelligence, and Regulations.
random_paper: 38
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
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
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iikae-cho-com/iikae-cho-com-2026-12-08T215949.png
security:
- kind: domain-security
  name: 薬機法 言い換え帳 Domain Security
  slug: iikae-cho-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iikae-cho-com
tags:
- Japanese
- Cosmetics
- Health
- Artificial Intelligence
- Regulations
website: https://iikae-cho.com/
---
