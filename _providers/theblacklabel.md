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
  href: https://artifacts.apis.io/theblacklabel/hosts/theblacklabel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theblacklabel-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theblacklabel.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://theblacklabel.com/news
- group: auth
  href: https://artifacts.apis.io/theblacklabel/security/theblacklabel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theblacklabel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theblacklabel.com
coverage:
  checked: '2026-12-18'
  detail: Probing api.theblacklabel.com returned … no Open‑API, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: '0'
    url: https://api.theblacklabel.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: THEBLACKLABEL은 음악이라는 본질에서 시작되는 크리에이티브 엔터테인먼트 회사입니다. 음악적 완성도와 독창적인 감각을 바탕으로 설립된 이 회사는 빌보드가 선정한 21세기 가장 위대한 프로듀서 50인 중 아시아 최고 순위인 25위에 이름을 올린 총괄 프로듀서 TEDDY와 함께 음악을 중심으로 새로운 콘텐츠와 아티스트를 발굴·지원합니다. 다양한 음악 프로젝트와 협업을 통해 글로벌 시장에서도 영향력을 확대하고 있습니다.
image: https://theblacklabel.com/wp-content/uploads/2026/07/icon1.png
layout: provider
modified: '2026-12-17'
name: Theblacklabel
nav: Providers
network: true
overview: Theblacklabel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 22
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 5.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.43
  coverage:
    artifact_dirs: 7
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
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theblacklabel Domain Security
  slug: theblacklabel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theblacklabel
tags:
- Company
website: https://theblacklabel.com
---
