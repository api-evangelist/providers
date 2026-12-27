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
  href: https://artifacts.apis.io/senadtechnology/hosts/senadtechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/senadtechnology-hosts.yml
- group: auth
  href: https://artifacts.apis.io/senadtechnology/security/senadtechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senadtechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://senad.cn
- group: company
  title: ''
  type: About
  url: https://senad.cn/about
- group: company
  title: ''
  type: Newsroom
  url: https://senad.cn/news/1
- group: company
  title: ''
  type: Careers
  url: https://senad.cn/join
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://senad.cn/ystk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://senad.cn/flsm
coverage:
  checked: '2026-12-24'
  detail: senad.cn (赛那德科技有限公司) is a robotics manufacturer's server-rendered marketing site with no developer portal, API reference or SDK links, and probes of senad.cn/openapi.json, /swagger.json and /api-docs returned 404 while pre-flight found no contract on senad.cn or api.senad.cn.
  evidence:
  - status: 200
    url: https://senad.cn
  - status: 404
    url: https://senad.cn/openapi.json
  - status: 404
    url: https://senad.cn/swagger.json
  - status: 404
    url: https://senad.cn/api-docs
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Senad Technology (赛那德科技有限公司, SENAD) is a Shanghai-headquartered robotics company building embodied-AI loading and unloading robots (the iLoabot line) and machine-vision logistics equipment such as singulation systems and dynamic and static barcode-reading, weighing and dimensioning (DWS) devices, with solutions for smart factories, warehousing and logistics driven by its own Robot Insight model. It has branches in Shenzhen and Beijing and subsidiaries in Singapore and Hong Kong. No public API, developer portal or API documentation was found on its website.
image: https://senad.oss-rg-china-mainland.aliyuncs.com/uploads/images/202611/1c81a4fa13af2dc5c321e7cb682f855e.png
layout: provider
modified: '2026-12-24'
name: Senad Technology
nav: Providers
network: true
overview: Senad Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Embodied AI, Logistics, and Machine Vision.
random_paper: 7
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Senad Technology Domain Security
  slug: senadtechnology-domain-security
  summary_line: TLSv1.3 · HSTS
slug: senadtechnology
tags:
- Company
- Robotics
- Embodied AI
- Logistics
- Machine Vision
- Warehouse Automation
- China
website: https://senad.cn
---
