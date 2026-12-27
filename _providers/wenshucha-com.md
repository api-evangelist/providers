---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP service provides AI-powered legal document search and analysis.
  name: Wenshucha MCP
  slug: wenshucha-mcp
- baseURL: https://mcp.wenshucha.com
  baseurl_source: declared
  description: 深圳星谱网络科技有限公司 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: 深圳星谱网络科技有限公司 API
  slug: wenshucha-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/wenshucha-com/plans/wenshucha-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wenshucha-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wenshucha-com/rules/wenshucha-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wenshucha-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wenshucha-com/json-ld/wenshucha-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wenshucha-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wenshucha-com/vocabulary/wenshucha-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wenshucha-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wenshucha-com/data-model/wenshucha-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wenshucha-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wenshucha-com/conformance/wenshucha-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wenshucha-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wenshucha-com/llms/wenshucha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wenshucha-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wenshucha-com/hosts/wenshucha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wenshucha-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wenshucha.com/mcp/quickstart/
- group: auth
  href: https://artifacts.apis.io/wenshucha-com/security/wenshucha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wenshucha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wenshucha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wenshucha.com/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wenshucha.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.wenshucha.com/blog/
- group: company
  title: ''
  type: About
  url: https://www.wenshucha.com/about/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite accessible documentation.
  evidence:
  - status: 200
    url: https://www.wenshucha.com/mcp/quickstart/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: 深圳星谱网络科技有限公司（文书查）提供基于公开裁判文书的法律检索与AI辅助平台，面向律所、企业法务及科研机构，提供裁判文书智能检索、案例研判、文书起草、合同审查等功能。平台支持本地部署，保障数据安全，且提供按数据范围和调用量计费的授权模式，帮助用户高效获取、分析司法判决数据。
image: https://www.wenshucha.com/og-image.svg
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: wenshucha-com-post-mcp-request
jsonld:
- class_count: 1
  name: Wenshucha Com Context
  property_count: 4
  slug: wenshucha-com-context
layout: provider
modified: '2026-11-28'
name: 深圳星谱网络科技有限公司
nav: Providers
network: true
overview: '深圳星谱网络科技有限公司 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Artificial Intelligence, Data, Search, and China.


  The 深圳星谱网络科技有限公司 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  深圳星谱网络科技有限公司''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: 深圳星谱网络科技有限公司 Plans Pricing
  plan_count: 3
  slug: wenshucha-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: 深圳星谱网络科技有限公司 API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: wenshucha-com-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 24.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.47
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 23.3
    discoverability: 55.4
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
  previous_composite: 23.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 深圳星谱网络科技有限公司 Domain Security
  slug: wenshucha-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wenshucha-com
tags:
- Legal Tech
- Artificial Intelligence
- Data
- Search
- China
website: https://www.wenshucha.com/
---
