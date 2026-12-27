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
- group: agent
  href: https://artifacts.apis.io/lanboto/llms/lanboto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lanboto-llms.txt
- group: other
  href: https://artifacts.apis.io/lanboto/hosts/lanboto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lanboto-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.lanboto.com/news/3/
- group: auth
  href: https://artifacts.apis.io/lanboto/security/lanboto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lanboto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lanboto.com
coverage:
  checked: '2026-12-05'
  detail: The provider's website returns only a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.lanboto.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: 南京朗博特动物药业有限公司是一家集合研发、生产、销售、服务为一体的创新驱动型高科技动保企业，致力于为宠物提供安全有效的药品和健康解决方案。公司拥有先进的研发中心和生产基地，深度合作宠物医院，服务数十万宠物主人，推动宠物健康科技的发展。
layout: provider
modified: '2026-12-05'
name: 南京朗博特动物药业有限公司
nav: Providers
network: true
overview: 南京朗博特动物药业有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Animal Health, Pharmaceuticals, Pet Care, and China.
random_paper: 31
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
  coverage:
    artifact_dirs: 9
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
    discoverability: 44.6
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
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 南京朗博特动物药业有限公司 Domain Security
  slug: lanboto-domain-security
  summary_line: TLSv1.3
slug: lanboto
tags:
- Company
- Animal Health
- Pharmaceuticals
- Pet Care
- China
website: https://www.lanboto.com
---
