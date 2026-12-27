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
  href: https://artifacts.apis.io/tuliucom/hosts/tuliucom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tuliucom-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tuliucom/security/tuliucom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuliucom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tuliu.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://company.tuliu.com/help/
coverage:
  checked: '2026-12-25'
  detail: Tuliu.com is a Chinese land-transfer marketplace with no documented developer program; api.tuliu.com has no DNS, and the corporate site at company.tuliu.com (which redirects to www.tuliu.com.cn) advertises only end-user information, transaction, finance and countryside service platforms with no mention of API, SDK, 开放平台 or 开发者.
  evidence:
  - status: 0
    url: https://api.tuliu.com
  - status: 301
    url: https://company.tuliu.com
  - status: 200
    url: http://www.tuliu.com.cn/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tuliu.com (土流网, Tuliu Network) is a Chinese online land transaction platform founded in 2009 and headquartered in Changsha, Hunan. The site lists arable land, forest, pasture, orchards, aquaculture sites and industrial-warehouse parcels across every province of China, and brokers transfer, leasing and sale between landholders and buyers. Alongside the listings marketplace, Tuliu Group operates an information service platform, a transaction service center, rural financial-technology products and a wider rural-services platform under the mission of "making land more valuable" (让土地更有价值).
layout: provider
modified: '2026-12-25'
name: Tuliu.com
nav: Providers
network: true
overview: Tuliu.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, China, Land, Real Estate, and Agriculture.
random_paper: 2
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tuliu.com Domain Security
  slug: tuliucom-domain-security
  summary_line: no transport/DNS hardening detected
slug: tuliucom
tags:
- Company
- China
- Land
- Real Estate
- Agriculture
- Rural
- Marketplace
- Land Transfer
- Hunan
website: https://www.tuliu.com
---
