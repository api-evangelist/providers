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
  href: https://artifacts.apis.io/fullcryo/hosts/fullcryo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fullcryo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fullcryo/security/fullcryo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullcryo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fullcryo.com
coverage:
  checked: '2026-12-02'
  detail: FullCryo provides hardware and industrial services with no public API surface.
  evidence:
  - status: 200
    url: https://fullcryo.com
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: 中科富海科技股份有限公司（FullCryo）成立于2016年，是一家专注于大型低温装备、氢氦制冷、工业气体及绿色能源解决方案的高新技术企业。公司提供低温制冷、氦液化、LNG-BOG提氦、稀有气体分离、电子特种气体以及氢能储运系统等产品与服务，服务范围覆盖航空航天、石油化工、半导体等行业，致力于推动低温技术与清洁能源的创新与应用。
layout: provider
modified: '2026-12-02'
name: 中科富海科技股份有限公司
nav: Providers
network: true
overview: 中科富海科技股份有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Low Temperature, Industrial Gas, Hydrogen, and Cryogenics.
random_paper: 0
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
    artifact_dirs: 8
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
  previous_composite: 1.7
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/fullcryo/fullcryo-2026-12-08T211036.png
security:
- kind: domain-security
  name: 中科富海科技股份有限公司 Domain Security
  slug: fullcryo-domain-security
  summary_line: TLSv1.2 · DMARC
slug: fullcryo
tags:
- Company
- Low Temperature
- Industrial Gas
- Hydrogen
- Cryogenics
- Energy
website: https://fullcryo.com
---
