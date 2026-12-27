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
  href: https://artifacts.apis.io/immunosens/hosts/immunosens-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immunosens-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immunosens.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://immunosens.com/news/
- group: auth
  href: https://artifacts.apis.io/immunosens/security/immunosens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immunosens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immunosens.com
coverage:
  checked: '2026-12-04'
  detail: No public API documentation or machine‑readable contract was found on immunosens.com.
  evidence:
  - status: 404
    url: https://immunosens.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: 株式会社イムノセンスは、独自の免疫測定法GLEIA（グライア）を用いて、様々な健康情報を手軽に測定できるサービスを提供する日本のバイオテクノロジー企業です。GLEIA技術により、個人の免疫状態や健康リスクを可視化し、予防的な健康管理を支援します。2020年に設立され、最新のセンサーと測定機器を開発・販売し、健康寿命の延伸を目指しています。
image: https://immunosens.com/cms/wp-content/uploads/2023/07/cp_logo-1.jpg
layout: provider
modified: '2026-12-04'
name: 株式会社イムノセンス
nav: Providers
network: true
overview: 株式会社イムノセンス is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Health Tech, Immunology, and Sensors.
random_paper: 22
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 5.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immunosens/immunosens-2026-12-08T220214.png
security:
- kind: domain-security
  name: 株式会社イムノセンス Domain Security
  slug: immunosens-domain-security
  summary_line: TLSv1.3
slug: immunosens
tags:
- Company
- Biotechnology
- Health Tech
- Immunology
- Sensors
website: https://immunosens.com
---
