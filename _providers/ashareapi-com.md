---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: ashareapi-com Agentic Access
  operation_count: 97
  slug: ashareapi-com-agentic-access
  summary_line: 97 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.ashareapi.com
  baseurl_source: declared
  description: The free API from ashareapi-com — 10 operation(s) for free.
  name: ashareapi-com Free API
  phrasing_intents:
  - id: list_models_v1_models_get
    intent: List models compatible with OpenAI or Anthropic SDK
    question: Which models can I use with my OpenAI or Anthropic SDK?
  - id: health_v1_health_get
    intent: Check service health and data readiness
    question: Is the data service up and ready to return numbers?
  - id: challenge_v1_challenge_get
    intent: Get a PoW challenge for anonymous rate limiting
    question: How do I get an extra 10 requests per minute without a paid key?
  - id: quote_v1_quote_get
    intent: Get a real-time stock quote
    question: What is the current price of a stock?
  - id: kline_v1_kline_get
    intent: Get historical K-line data
    question: What has a stock's price done over time?
  - id: wiki_v1_wiki_get
    intent: Search the product documentation
    question: What does a particular field mean or what unit is it in?
  - id: hot_v1_hot_get
    intent: Get the market's hottest stocks, news and sectors
    question: Which stocks are trending right now?
  - id: market_overview_v1_market_overview_get
    intent: Get a market overview
    question: How is the market doing today?
  phrasing_ops: 10
  slug: ashareapi-com-free-api
- baseURL: https://api.ashareapi.com
  baseurl_source: declared
  description: The Market Kline API from ashareapi-com — 1 operation(s) for market kline.
  name: ashareapi-com Market Kline API
  phrasing_intents:
  - id: market_kline_v1_market_kline_get
    intent: Get full A-share daily K lines
    question: Can I pull every A-share's daily K line in one request?
  phrasing_ops: 1
  slug: ashareapi-com-market-kline-api
- baseURL: https://api.ashareapi.com
  baseurl_source: declared
  description: The pro API from ashareapi-com — 84 operation(s) for pro.
  name: ashareapi-com Pro API
  phrasing_intents:
  - id: agent_search_v1_agent_search_get
    intent: 用自然语言检索 A股数据并附证据链
    question: 宁德时代最近资金流入情况怎么样?
  - id: agent_ask_v1_agent_ask_post
    intent: 自然语言提问并得到带引用的答案
    question: 能直接问一个问题并拿到带引用的答案吗?
  - id: messages_v1_messages_post
    intent: 用 Anthropic Messages 协议聊天
    question: Claude Code 或 Anthropic SDK 能接入这个服务吗?
  - id: chat_completions_v1_chat_completions_post
    intent: 用 OpenAI Chat Completions 协议聊天
    question: OpenAI SDK 或 ChatBox 这类客户端能接入这个服务吗?
  - id: responses_v1_responses_post
    intent: 用 OpenAI Responses 协议发请求
    question: Codex 或 openai SDK 2.x 能用这个服务吗?
  - id: agent_research_post_v1_agent_research_post
    intent: 提交异步深度研究任务
    question: 怎么提交一个带引用报告的 A股深度研究任务?
  - id: agent_research_get_v1_agent_research__task_id__get
    intent: 查询研究任务的进度和报告
    question: 我提交的研究任务跑完了吗?
  - id: kline_full_v1_kline_full_get
    intent: 取 A股全历史日线
    question: 怎么拿到一只 A股的全部历史日线做回测?
  phrasing_ops: 86
  slug: ashareapi-com-pro-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/ashareapi-com/capabilities/ashareapi-com-capability-edges.yml
  title: ashareapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ashareapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ashareapi-com/agentic-access/ashareapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ashareapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ashareapi-com/rate-limits/ashareapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ashareapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ashareapi-com/plans/ashareapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ashareapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ashareapi-com/rules/ashareapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ashareapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ashareapi-com/json-ld/ashareapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ashareapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ashareapi-com/vocabulary/ashareapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ashareapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ashareapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ashareapi-com/data-model/ashareapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ashareapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ashareapi-com/conventions/ashareapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ashareapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ashareapi-com/authentication/ashareapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ashareapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ashareapi-com/errors/ashareapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ashareapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ashareapi-com/conformance/ashareapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ashareapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ashareapi-com/llms/ashareapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ashareapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/ashareapi-com/mcp/ashareapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ashareapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ashareapi-com/mcp/ashareapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ashareapi-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ashareapi-com/hosts/ashareapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ashareapi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/ashareapi-com/packages/ashareapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ashareapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ashareapi-com/packages/ashareapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/ashareapi-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/ashareapi-com/security/ashareapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ashareapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ashareapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ashareapi.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ashareapi.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://ashareapi.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ashareapi.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://ashareapi.com/status/
- group: docs
  title: ''
  type: APIReference
  url: https://ashareapi.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ashareapi.com/docs/
- group: commercial
  href: https://artifacts.apis.io/ashareapi-com/terms/ashareapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ashareapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ashareapi-com/eligibility/ashareapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ashareapi-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ashareapi-com/data-license/ashareapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ashareapi-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ashareapi.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: AshareAPI provides free and paid endpoints for Chinese stock market data, covering real-time quotes, K-line charts, market overviews, financial statements, and more. Users can access a set of free endpoints without registration, while full access requires an API key obtainable via the pricing page. The service offers MCP integration for AI agents, detailed documentation, and a status page showing data source health. It targets developers building financial analysis, trading bots, and data-driven applications in China.
finops:
- has_sources: true
  method: derived
  name: ashareapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: ashareapi-com-finops
  template: true
image: https://ashareapi.com/og-image.png
jsonld:
- class_count: 2
  name: Ashareapi Com Context
  property_count: 6
  slug: ashareapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ashareapi.com.
  name: ashareapi-com MCP Server
  slug: ashareapi-com-mcp-yml
modified: '2026-10-30'
name: ashareapi-com
nav: Providers
network: true
overview: 'ashareapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Free API, Market Kline API, and Pro API. Tagged areas include Company, Finance, Stock Market, Data API, and China.


  The ashareapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ashareapi-com''s developer surface includes authentication, documentation, pricing, support, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: ashareapi-com Plans Pricing
  plan_count: 4
  slug: ashareapi-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: ashareapi-com Rate Limits
  slug: ashareapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: ashareapi-com API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: ashareapi-com-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 41
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 49.0
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 19.0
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
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ashareapi-com/ashareapi-com-2026-11-03T121156.png
security:
- kind: authentication
  name: ashareapi-com Authentication
  slug: ashareapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ashareapi-com Domain Security
  slug: ashareapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ashareapi-com-agent-search
  slug: ashareapi-com-agent-search
  url: https://artifacts.apis.io/ashareapi-com/skills/ashareapi-com-agent-search.md
slug: ashareapi-com
tags:
- Company
- Finance
- Stock Market
- Data API
- China
website: https://ashareapi.com/
---
