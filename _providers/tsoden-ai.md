---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 2
  name: TsoDen AI Bureau Agentic Access
  operation_count: 218
  slug: tsoden-ai-agentic-access
  summary_line: 218 operations · 101 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: Remote Streamable HTTP MCP server exposing the account tools (rankings, competitors, answer-engine visibility, content drafts, Search Console data) to AI assistants, authenticated with OAuth or an sk-
  name: Tsoden SEO & AEO MCP Server
  slug: tsoden-seo-mcp
- description: 'Free, no-account remote MCP server with live checks of any website: AI crawler access in robots.txt, llms.txt validity, entity structured data, prompt opportunities and an AI-readiness benchmark.'
  name: Tsoden AI Visibility Audit MCP Server
  slug: ai-visibility-audit-mcp
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: 'Answer Engine Optimization: prompts, checks, visibility, screenshots'
  name: TsoDen AI Bureau AEO API
  slug: tsoden-ai-aeo-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Visibility history, GSC/GA data, movers, opportunities
  name: TsoDen AI Bureau Analytics API
  slug: tsoden-ai-analytics-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: App Store Optimization apps, keywords, rankings, reviews, and diagnostics
  name: TsoDen AI Bureau ASO API
  slug: tsoden-ai-aso-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Client (site) management
  name: TsoDen AI Bureau Clients API
  slug: tsoden-ai-clients-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Competitor tracking and discovery
  name: TsoDen AI Bureau Competitors API
  slug: tsoden-ai-competitors-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Service health and status
  name: TsoDen AI Bureau Health API
  slug: tsoden-ai-health-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: URL indexing acceleration
  name: TsoDen AI Bureau Indexing API
  slug: tsoden-ai-indexing-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: SERP check jobs — start, monitor, results
  name: TsoDen AI Bureau Jobs API
  slug: tsoden-ai-jobs-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Keyword management, history, and bulk operations
  name: TsoDen AI Bureau Keywords API
  slug: tsoden-ai-keywords-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Cross-client learning system (admin only)
  name: TsoDen AI Bureau Learning API
  slug: tsoden-ai-learning-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Model Context Protocol endpoint for integration tools
  name: TsoDen AI Bureau MCP API
  slug: tsoden-ai-mcp-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Internal messaging and strategy assistant
  name: TsoDen AI Bureau Messaging API
  slug: tsoden-ai-messaging-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: The PublicSearchAPI API from TsoDen AI Bureau, for publicsearchapi.
  name: TsoDen AI Bureau Public Search API
  slug: tsoden-ai-publicsearchapi-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Serper-compatible search proxy (search, news, images, etc.)
  name: TsoDen AI Bureau SERP Surface API
  slug: tsoden-ai-serp-surface-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Strategy assistant sessions and action execution
  name: TsoDen AI Bureau Strategy Assistant API
  slug: tsoden-ai-strategy-assistant-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Internal JSON utility endpoints
  name: TsoDen AI Bureau Utility API
  slug: tsoden-ai-utility-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: GA/GSC analytics report upload and analysis
  name: TsoDen AI Bureau Analytics Reports API
  slug: tsoden-ai-analytics-reports-api
- baseURL: https://serp.tsoden.ai
  baseurl_source: declared
  description: Named API key management — create, list, delete keys for third-party integrations
  name: TsoDen AI Bureau API Keys API
  slug: tsoden-ai-api-keys-api
artifact_total: 47
common:
- group: agent
  href: https://artifacts.apis.io/tsoden-ai/agentic-access/tsoden-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tsoden-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tsoden-ai/rate-limits/tsoden-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tsoden-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tsoden-ai/plans/tsoden-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tsoden-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tsoden-ai/rules/tsoden-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tsoden-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tsoden-ai/json-ld/tsoden-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tsoden-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tsoden-ai/vocabulary/tsoden-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tsoden-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tsoden-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tsoden-ai/data-model/tsoden-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tsoden-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/tsoden-ai/conventions/tsoden-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tsoden-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/tsoden-ai/conventions/tsoden-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tsoden-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tsoden-ai/security/tsoden-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tsoden-ai-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://serp.tsoden.ai/security
- group: auth
  href: https://artifacts.apis.io/tsoden-ai/security/tsoden-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tsoden-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tsoden-ai/scopes/tsoden-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tsoden-ai-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://serp.tsoden.ai/status
- group: design
  href: https://artifacts.apis.io/tsoden-ai/lifecycle/tsoden-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tsoden-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tsoden-ai/errors/tsoden-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tsoden-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tsoden-ai/conformance/tsoden-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tsoden-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tsoden-ai/llms/tsoden-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tsoden-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/tsoden-ai/mcp/tsoden-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tsoden-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tsoden-ai/well-known/tsoden-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tsoden-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tsoden-ai/hosts/tsoden-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tsoden-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tsoden-ai/integrations/tsoden-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tsoden-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/tsoden-ai/authentication/tsoden-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tsoden-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tsoden-ai/security/tsoden-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsoden-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tsoden.ai/
- group: company
  title: ''
  type: Blog
  url: https://tsoden.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tsoden.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tsoden.ai/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://serp.tsoden.ai/public/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://serp.tsoden.ai/public/api/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://serp.tsoden.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://serp.tsoden.ai/signup
- group: start
  title: ''
  type: Login
  url: https://serp.tsoden.ai/login
- group: operate
  title: ''
  type: Support
  url: https://tsoden.ai/contact/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/notformal/tsoden-ai-plugins
- group: start
  title: ''
  type: Portal
  url: https://serp.tsoden.ai/
- group: other
  title: ''
  type: Subprocessors
  url: https://serp.tsoden.ai/security/vendor-pack
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://serp.tsoden.ai/privacy-policy
created: '2026-12-24'
description: TsoDen AI Bureau (tsoden.ai, operated by Denha Nexus s.r.o., Bratislava) is an AI search optimization agency that builds Tsoden SERP Checker (serp.tsoden.ai), an SEO and answer-engine optimization (AEO) platform for Google rank tracking, brand visibility in ChatGPT, Claude, Gemini, Perplexity and Google AI Overviews, technical site audits, GA4 and Search Console analytics and white-label client reports. It publishes a REST API with an OpenAPI contract, an authenticated MCP server and a free no-account MCP server for AI visibility audits.
image: https://tsoden.ai/wp-content/uploads/2025/08/cropped-logo-fav.png
json_schemas:
- name: AsoAppCreate
  property_count: 9
  slug: tsoden-ai-aso-app-create
- name: AsoFullRefreshAction
  property_count: 7
  slug: tsoden-ai-aso-full-refresh-action
- name: AsoSummary
  property_count: 14
  slug: tsoden-ai-aso-summary
- name: IndexingStatus
  property_count: 3
  slug: tsoden-ai-indexing-status
- name: KeywordUpdate
  property_count: 14
  slug: tsoden-ai-keyword-update
- name: SerperResponse
  property_count: 7
  slug: tsoden-ai-serper-response
jsonld:
- class_count: 55
  name: Tsoden Ai Context
  property_count: 166
  slug: tsoden-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at serp.tsoden.ai.
  name: Tsoden SERP Checker MCP servers
  slug: tsoden-serp-checker-mcp-servers
modified: '2026-12-24'
name: TsoDen AI Bureau
nav: Providers
network: true
overview: 'TsoDen AI Bureau publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including AEO API, Analytics API, ASO API, and 17 more. Tagged areas include Company, SEO, Answer Engine Optimization, Rank Tracking, and AI Visibility.


  The TsoDen AI Bureau catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TsoDen AI Bureau''s developer surface includes authentication, engineering blog, documentation, API reference, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: TsoDen AI Bureau Plans Pricing
  plan_count: 8
  slug: tsoden-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: TsoDen AI Bureau Rate Limits
  slug: tsoden-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TsoDen AI Bureau API Rules
  rule_count: 57
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 20
  slug: tsoden-ai-rules
scopes:
- name: TsoDen AI Bureau Scopes
  scope_count: 5
  slug: tsoden-ai-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.01
  coverage:
    artifact_dirs: 25
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 34.9
    developer_ergonomics: 51.2
    discoverability: 80.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 18
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: TsoDen AI Bureau Authentication
  slug: tsoden-ai-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: TsoDen AI Bureau Domain Security
  slug: tsoden-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TsoDen AI Bureau Vulnerability Disclosure
  slug: tsoden-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: TsoDen AI Bureau Trust Center
  slug: tsoden-ai-trust-center
  summary_line: trust center published
skill_count: 10
skills:
- name: ai-search-readiness-audit
  slug: tsoden-ai-ai-search-readiness-audit
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-ai-search-readiness-audit.md
- name: answer-engine-visibility-report
  slug: tsoden-ai-answer-engine-visibility-report
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-answer-engine-visibility-report.md
- name: content-scale-safety
  slug: tsoden-ai-content-scale-safety
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-content-scale-safety.md
- name: entity-schema-builder
  slug: tsoden-ai-entity-schema-builder
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-entity-schema-builder.md
- name: llms-txt-builder
  slug: tsoden-ai-llms-txt-builder
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-llms-txt-builder.md
- name: prompt-opportunity-plan
  slug: tsoden-ai-prompt-opportunity-plan
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-prompt-opportunity-plan.md
- name: rank-drop-diagnosis
  slug: tsoden-ai-rank-drop-diagnosis
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-rank-drop-diagnosis.md
- name: run-serp-rank-check
  slug: tsoden-ai-run-serp-rank-check
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-run-serp-rank-check.md
- name: track-answer-engine-visibility
  slug: tsoden-ai-track-answer-engine-visibility
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-track-answer-engine-visibility.md
- name: weekly-seo-brief
  slug: tsoden-ai-weekly-seo-brief
  url: https://artifacts.apis.io/tsoden-ai/skills/tsoden-ai-weekly-seo-brief.md
slug: tsoden-ai
tags:
- Company
- SEO
- Answer Engine Optimization
- Rank Tracking
- AI Visibility
- MCP
- Analytics
- Marketing
website: https://tsoden.ai/
---
