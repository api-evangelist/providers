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
  href: https://artifacts.apis.io/hongchenlingjing-com/llms/hongchenlingjing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hongchenlingjing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hongchenlingjing-com/hosts/hongchenlingjing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hongchenlingjing-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hongchenlingjing.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/hongchenlingjing-com/security/hongchenlingjing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hongchenlingjing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hongchenlingjing.com/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known hosts.
  evidence:
  - status: error
    url: https://api.hongchenlingjing.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: 灵数求解器是一款确定性数值方程组求解工具，支持范围±100万，最多6变量，提供全精度坐标输出。该工具为评估版，离线零数据，已验证解保真，适用于数学、工程等领域的方程求解。用户协议声明禁止用于医疗、航空、汽车、军工、核电、金融自动交易等安全攸关或生命攸关场景。
layout: provider
modified: '2026-11-11'
name: 灵数求解器
nav: Providers
network: true
overview: 灵数求解器 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mathematics, Engineering, Tool, and Chinese.
random_paper: 16
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 4.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 灵数求解器 Domain Security
  slug: hongchenlingjing-com-domain-security
  summary_line: TLSv1.3
slug: hongchenlingjing-com
tags:
- Mathematics
- Engineering
- Tool
- Chinese
website: https://hongchenlingjing.com/
---
