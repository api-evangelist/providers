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
  href: https://artifacts.apis.io/preludecorp/llms/preludecorp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preludecorp-llms.txt
- group: other
  href: https://artifacts.apis.io/preludecorp/hosts/preludecorp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/preludecorp-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://preludecorp.com/news
- group: auth
  href: https://artifacts.apis.io/preludecorp/security/preludecorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preludecorp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preludecorp.com
coverage:
  checked: '2026-12-20'
  detail: All attempted OpenAPI spec URLs on the API host returned 404, providing no machine‑readable contract.
  evidence:
  - status: 404
    url: https://api.preludecorp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: 苏州博尔杰电子科技有限公司（博尔杰PTS）是一家专注于工业标签标识打印整体解决方案的企业，拥有二十余年行业经验。公司整合美国 Brady、ZEBRA、SATO、TSC 等国际品牌资源，提供标签打印机、标签材料、标识软件及技术支持，服务航空航天、石油化工、生物医药等九大行业。公司通过自有品牌矩阵 Prelude、BRD、BOS、BST，提供从产品选型到售后全链条服务。
image: https://preludecorp.com/images/common/logo.png
layout: provider
modified: '2026-12-19'
name: 苏州博尔杰电子科技有限公司
nav: Providers
network: true
overview: 苏州博尔杰电子科技有限公司 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial, Labels, Printing, Solutions, and China.
random_paper: 29
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 苏州博尔杰电子科技有限公司 Domain Security
  slug: preludecorp-domain-security
  summary_line: TLSv1.3
slug: preludecorp
tags:
- Industrial
- Labels
- Printing
- Solutions
- China
website: https://preludecorp.com
---
