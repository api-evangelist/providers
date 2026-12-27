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
  href: https://artifacts.apis.io/xingyungroup-com/hosts/xingyungroup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xingyungroup-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.xingyungroup.com/news/GroupNews
- group: auth
  href: https://artifacts.apis.io/xingyungroup-com/security/xingyungroup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xingyungroup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xingyungroup.com
coverage:
  checked: '2026-12-15'
  detail: No public machine‑readable API specification was found; attempts to fetch OpenAPI at https://api.xingyungroup.com/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://api.xingyungroup.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: 行云集团是一家中国领先的全球商品B2B服务平台，成立于2015年，致力于提供全球渠道运营、分销及跨境贸易服务。公司打造了一体化的品牌出海战略、跨境物流、渠道服务等综合解决方案，帮助企业实现品牌国际化和供应链数字化。通过其技术平台，行云集团连接全球买家和供应商，提供从商品展示、订单管理到物流配送的一站式服务，支持多语言、多地区运营，推动全球商品流通和数字供应链创新。
layout: provider
modified: '2026-12-14'
name: 行云集团
nav: Providers
network: true
overview: 行云集团 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Global Trade, Logistics, and Digital Supply Chain.
random_paper: 27
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 3.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.12
  coverage:
    artifact_dirs: 6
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
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 行云集团 Domain Security
  slug: xingyungroup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xingyungroup-com
tags:
- Company
- B2B
- Global Trade
- Logistics
- Digital Supply Chain
website: https://xingyungroup.com
---
