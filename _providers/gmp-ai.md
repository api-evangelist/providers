---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 2
  name: GMP.ai Agentic Access
  operation_count: 173
  slug: gmp-ai-agentic-access
  summary_line: 173 operations · 99 acting · 2 human-in-the-loop
api_count: 4
apis:
- description: Unified advertising spend, impression, click and conversion data across domestic and global ad media (Google, Meta, TikTok, Naver, Kakao and others), isolated per advertiser. The REST endpoint is POST
  name: AIR Advertising Media Integration API
  slug: air-api
- description: Unified marketing, commerce, behavior and attribution data in one standard schema that agents query in natural language or SQL. POST-only REST with a module/action/params JSON body, authenticated by X
  name: CANON Unified Marketing Data API
  slug: canon-api
- description: 'Free MCP server over Korean public data from data.go.kr: Korea ON-line E-Procurement System (G2B) bid notices, small-business commercial district data, TourAPI, AirKorea air quality, Korea Meteorologi'
  name: Public Data MCP Server
  slug: public-data-mcp
- baseURL: https://api.gmp.ai/geocare-user
  baseurl_source: declared
  description: 실행 도구 — confirm:true 필요
  name: GMP.ai Action API
  slug: gmp-ai-action-api
- baseURL: https://api.gmp.ai/contentlauncher
  baseurl_source: declared
  description: AI 호출(LLM 과금) — scope=write · ai + 역할 ∈ [owner,admin,editor]
  name: GMP.ai AI API
  slug: gmp-ai-ai-api
- baseURL: https://api.gmp.ai/logger-act/v1
  baseurl_source: declared
  description: '# 대화 명령: act_ask · act_confirm ## act_ask - message(필수): 에이전트에게 보낼 문장. 예: 「지난주 광고비 대비 매출이 떨어진 캠페인을 찾아 원인을 정리해 줘」 - history(선택): 이전 문답 최근 10개. 같은 대화를 이어 갈 때 넣습니다. - thread_id(선택): 대화 묶음 식별자. 확인 카드 기록에 '
  name: GMP.ai 대화 명령 API
  slug: gmp-ai-default-api
- baseURL: https://api.gmp.ai/contentlauncher
  baseurl_source: declared
  description: 발행 — scope=write · publish + 역할 ∈ [owner,admin]
  name: GMP.ai Publish API
  slug: gmp-ai-publish-api
- baseURL: https://api.gmp.ai/contentlauncher
  baseurl_source: declared
  description: 변경 — scope=write + 역할 ∈ [owner,admin,editor]
  name: GMP.ai Write API
  slug: gmp-ai-write-api
- baseURL: https://api.gmp.ai/contentlauncher
  baseurl_source: declared
  description: 조회 — 모든 키/모든 역할
  name: GMP.ai Read API
  slug: gmp-ai-read-api
artifact_total: 30
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.gmp.ai/geocare-user
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.gmp.ai/contentlauncher
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.gmp.ai/smartdash
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.gmp.ai/logger-act
- group: build
  href: https://artifacts.apis.io/gmp-ai/integrations/gmp-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gmp-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/gmp-ai/agentic-access/gmp-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gmp-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gmp-ai/rate-limits/gmp-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gmp-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gmp-ai/plans/gmp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gmp-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gmp-ai/rules/gmp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gmp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gmp-ai/json-ld/gmp-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gmp-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gmp-ai/vocabulary/gmp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gmp-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gmp-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gmp-ai/data-model/gmp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gmp-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gmp-ai/changelog/gmp-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gmp-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/gmp-ai/conventions/gmp-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gmp-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/gmp-ai/conventions/gmp-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gmp-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/gmp-ai/sandbox/gmp-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gmp-ai-sandbox.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://daas.gmp.ai/status
- group: design
  href: https://artifacts.apis.io/gmp-ai/lifecycle/gmp-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gmp-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gmp-ai/errors/gmp-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gmp-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gmp-ai/conformance/gmp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gmp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gmp-ai/llms/gmp-ai-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmp-ai-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/gmp-ai/llms/gmp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmp-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/gmp-ai/mcp/gmp-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gmp-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gmp-ai/well-known/gmp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gmp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gmp-ai/hosts/gmp-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gmp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gmp-ai/vendors/gmp-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gmp-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gmp-ai/scopes/gmp-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gmp-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gmp-ai/authentication/gmp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gmp-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gmp.ai/
- group: auth
  href: https://artifacts.apis.io/gmp-ai/security/gmp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmp-ai-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://daas.gmp.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://daas.gmp.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://daas.gmp.ai/start
- group: docs
  title: ''
  type: APIReference
  url: https://daas.gmp.ai/connect/rest
- group: commercial
  title: ''
  type: Pricing
  url: https://daas.gmp.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://daas.gmp.ai/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daas.gmp.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daas.gmp.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://daas.gmp.ai/contact
- group: start
  title: ''
  type: Login
  url: https://daas.gmp.ai/login
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://daas.gmp.ai/privacy
created: '2026-12-24'
description: 'GMP.ai (Growth Marketing Platform) is an advertising and campaign marketing AX platform from BizSpring Inc. ((주)비즈스프링) with Entrench Consulting, in which AI agents run ad operations: media integration, AI creative, search-ad auto-bidding, product feeds, conversion tracking and incremental ROAS measurement. Its shared data layer, BizSpring DaaS at daas.gmp.ai, exposes the company''s services to agents and developers through one gateway: MCP at mcp.gmp.ai/{service} and REST at api.gmp.ai/{service}, with OpenAPI 3.1 contracts for GEOcare (AI search visibility), Content Launcher (content planning, writing and multichannel publishing), SmartDash and LOGGER ACT, plus POST-only AIR and CANON marketing data APIs and a free public-data MCP server. The ai.gmp namespace in the MCP Registry publishes Content Launcher, GEOcare and nunchi.'
image: https://gmp.ai/__l5e/og-image/VrUEAeSjpTZ3bcdV5p446AZd_tH0Fe1XgF3SwV8UY_c/lovp_1ffhq6a8vz947vf8n00grwdw0v/f90ffd8085c21317dfc24915699ea4f7_1797850165971.png
json_schemas:
- name: AskResult
  property_count: 2
  slug: gmp-ai-ask-result
- name: DashboardAnswer
  property_count: 6
  slug: gmp-ai-dashboard-answer
- name: Skill
  property_count: 4
  slug: gmp-ai-skill
- name: SkillSummary
  property_count: 3
  slug: gmp-ai-skill-summary
jsonld:
- class_count: 4
  name: Gmp Ai Context
  property_count: 11
  slug: gmp-ai-context
layout: provider
mcp_servers:
- description: ''
  name: GMP.ai MCP Server
  slug: geocare-user
- description: ''
  name: GMP.ai MCP Server
  slug: contentlauncher
- description: ''
  name: GMP.ai MCP Server
  slug: smartdash
- description: ''
  name: GMP.ai MCP Server
  slug: logger-act
- description: ''
  name: GMP.ai MCP Server
  slug: air
- description: ''
  name: GMP.ai MCP Server
  slug: canon
- description: ''
  name: GMP.ai MCP Server
  slug: public
modified: '2026-12-24'
name: GMP.ai
nav: Providers
network: true
overview: 'GMP.ai publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Action API, AI API, 대화 명령 API, and 6 more. Tagged areas include Company, Marketing, Advertising, AI Search Optimization, and Content Marketing.


  The GMP.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GMP.ai''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, pricing, and 35 more developer resources.'
plans:
- name: GMP.ai Plans Pricing
  plan_count: 4
  slug: gmp-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: GMP.ai Rate Limits
  slug: gmp-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: GMP.ai API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 7
  slug: gmp-ai-rules
scopes:
- name: GMP.ai Scopes
  scope_count: 5
  slug: gmp-ai-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.45
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: GMP.ai Authentication
  slug: gmp-ai-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: GMP.ai Domain Security
  slug: gmp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: gmp-ai-measure-ai-search-visibility
  slug: gmp-ai-measure-ai-search-visibility
  url: https://artifacts.apis.io/gmp-ai/skills/gmp-ai-measure-ai-search-visibility.md
- name: gmp-ai-publish-content-launch
  slug: gmp-ai-publish-content-launch
  url: https://artifacts.apis.io/gmp-ai/skills/gmp-ai-publish-content-launch.md
slug: gmp-ai
tags:
- Company
- Marketing
- Advertising
- AI Search Optimization
- Content Marketing
- Data as a Service
- MCP
- South Korea
website: https://gmp.ai/
---
