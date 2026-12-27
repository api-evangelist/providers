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
- description: API reference not publicly documented; no machine-readable spec found.
  name: TXP Medical API
  slug: txp-medical-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/txpmedical/hosts/txpmedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/txpmedical-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://txpmedical.jp/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://txpmedical.jp/news
- group: other
  title: ''
  type: Leadership
  url: https://txpmedical.jp/team
- group: auth
  href: https://artifacts.apis.io/txpmedical/security/txpmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/txpmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://txpmedical.jp
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.txpmedical.jp/openapi.json
  - status: 404
    url: https://txpmedical.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: TXP Medical株式会社は、病院や自治体向けに医療データを統合・活用するシステムを提供している。救急情報システム「NSER mobile」や急性期病院向けの救急外来システム「NEXT Stage ER」など、電子カルテ、ICUダッシュボード、生成AIによる医療文書作成、臨床試験用EDC構築運用サービスなど、多様な医療データプラットフォームを展開し、医療現場の業務効率化とデータに基づく意思決定を支援している。
image: https://txpmedical.jp/ogp_1.jpg
layout: provider
modified: '2026-12-24'
name: TXP Medical株式会社
nav: Providers
network: true
overview: TXP Medical株式会社 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Data, Emergency Medicine, and Artificial Intelligence.
random_paper: 27
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 7.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TXP Medical株式会社 Domain Security
  slug: txpmedical-domain-security
  summary_line: TLSv1.3
slug: txpmedical
tags:
- Company
- Healthcare
- Medical Data
- Emergency Medicine
- Artificial Intelligence
website: https://txpmedical.jp
---
