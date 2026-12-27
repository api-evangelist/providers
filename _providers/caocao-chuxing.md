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
  href: https://artifacts.apis.io/caocao-chuxing/hosts/caocao-chuxing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caocao-chuxing-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caocao.com.cn/legal/privacy
- group: auth
  href: https://artifacts.apis.io/caocao-chuxing/security/caocao-chuxing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caocao-chuxing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caocao.com.cn
coverage:
  checked: '2026-12-13'
  detail: No public documentation host provides a machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.caocao.com.cn/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: 曹操出行是吉利控股集团布局新能源汽车共享生态的战略性投资业务，提供舒适、静谧的共享出行服务，包括专车、公务用车等多种业务。公司致力于通过科技创新提升绿色出行体验，打造安全、专业的司机团队，并在全国多个城市运营。
layout: provider
modified: '2026-12-12'
name: Caocao Chuxing
nav: Providers
network: true
overview: Caocao Chuxing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Ride Hailing, Green Transport, and China.
random_paper: 17
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 5.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 6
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
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Caocao Chuxing Domain Security
  slug: caocao-chuxing-domain-security
  summary_line: TLSv1.2
slug: caocao-chuxing
tags:
- Company
- Mobility
- Ride Hailing
- Green Transport
- China
website: https://caocao.com.cn
---
