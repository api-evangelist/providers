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
- description: 1,070만+ 부동산 실거래 데이터를 REST API와 MCP 서버로 제공합니다. 전국 아파트 시세, 단지 정보, 투자 분석.
  name: RealtyAPI
  slug: realtyapi
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/naru-build/llms/naru-build-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naru-build-llms.txt
- group: other
  href: https://artifacts.apis.io/naru-build/hosts/naru-build-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naru-build-hosts.yml
- group: other
  href: https://artifacts.apis.io/naru-build/vendors/naru-build-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naru-build-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naru.build/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://api.naru.build/docs
- group: company
  title: ''
  type: Blog
  url: https://naru.build/blog/
- group: auth
  href: https://artifacts.apis.io/naru-build/security/naru-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naru-build-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naru.build/
coverage:
  checked: '2026-11-19'
  detail: Docs at https://api.naru.build/docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://api.naru.build/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: 나루 Studio는 공공데이터·AI 공모전에 라이브 데모로 출품하는 1인 스튜디오로, 조달·환경·지역재정·무역 등 실제 문제를 골라 기획부터 배포·운영까지 직접 만들어 출품하고, 출품이 끝나도 서비스를 지속 운영합니다. 또한 2026 공공조달데이터·AI 활용 창업경진대회에서 우수상을 수상한 경험이 있습니다.
image: https://naru.build/og.png
layout: provider
modified: '2026-11-19'
name: 나루 Studio
nav: Providers
network: true
overview: '나루 Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public Data, Artificial Intelligence, and RAG.


  나루 Studio''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 13.3
      score: 4.5
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.34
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
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 나루 Studio Domain Security
  slug: naru-build-domain-security
  summary_line: TLSv1.3 · HSTS
slug: naru-build
tags:
- Public Data
- Artificial Intelligence
- RAG
website: https://naru.build/
---
