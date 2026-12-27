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
  href: https://artifacts.apis.io/msxf/llms/msxf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/msxf-llms.txt
- group: other
  href: https://artifacts.apis.io/msxf/hosts/msxf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/msxf-hosts.yml
- group: auth
  href: https://artifacts.apis.io/msxf/security/msxf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/msxf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.msxf.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.msxf.com/legal
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://msxf.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: 马上消费金融股份有限公司（简称“马上消费”）是一家经中国银保监会批准，持有消费金融牌照的科技驱动型金融机构。公司于2015年6月正式开业，随后多次增资扩股，注册资本金达40亿元。业务涵盖个人消费贷款、金融产品创新及数字化服务，致力于为用户提供灵活的贷款额度和透明的利率。公司总部位于重庆，拥有多元化的股东背景，包括央企和地方国资。
layout: provider
modified: '2026-12-14'
name: 马上消费金融股份有限公司
nav: Providers
network: true
overview: 马上消费金融股份有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Consumer Loans, Technology, China, and Financial Services.
random_paper: 6
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 5.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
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
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 马上消费金融股份有限公司 Domain Security
  slug: msxf-domain-security
  summary_line: no transport/DNS hardening detected
slug: msxf
tags:
- Finance
- Consumer Loans
- Technology
- China
- Financial Services
website: https://www.msxf.com
---
