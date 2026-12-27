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
  href: https://artifacts.apis.io/linggas/hosts/linggas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linggas-hosts.yml
- group: auth
  href: https://artifacts.apis.io/linggas/security/linggas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linggas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linggas.com
coverage:
  checked: '2026-12-06'
  detail: Home page returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://linggas.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: 天津绿菱气体股份有限公司是一家专注于高纯度气体生产与供应的企业，主要服务于半导体、光伏、航空航天等高科技行业。公司位于天津经济技术开发区，拥有先进的气体制备与检测设施，提供氮气、氩气、氢气、氟化气体等多种产品，并提供定制化解决方案和技术支持。公司坚持质量第一、客户至上的理念，已通过多项国际质量认证，致力于为客户提供安全、可靠的气体产品和服务。
layout: provider
modified: '2026-12-05'
name: 天津绿菱气体股份有限公司
nav: Providers
network: true
overview: 天津绿菱气体股份有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gas, Semiconductors, Manufacturing, and China.
random_paper: 21
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linggas/linggas-2026-12-08T224806.png
security:
- kind: domain-security
  name: 天津绿菱气体股份有限公司 Domain Security
  slug: linggas-domain-security
  summary_line: TLSv1.2
slug: linggas
tags:
- Company
- Gas
- Semiconductors
- Manufacturing
- China
website: https://linggas.com
---
