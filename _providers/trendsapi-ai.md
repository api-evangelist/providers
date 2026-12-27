---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: trendsapi-ai Agentic Access
  operation_count: 1
  slug: trendsapi-ai-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.trendsapi.ai
  baseurl_source: declared
  description: Trend data operations
  name: trendsapi-ai Trends API
  phrasing_intents:
  - id: queryTrends
    intent: Get trend data for a keyword
    question: How do I see how much a keyword is trending on Google Trends?
  phrasing_ops: 1
  slug: trendsapi-ai-trends-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/trendsapi-ai/agentic-access/trendsapi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trendsapi-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trendsapi-ai/plans/trendsapi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trendsapi-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trendsapi-ai/rules/trendsapi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/trendsapi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/trendsapi-ai/json-ld/trendsapi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trendsapi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/trendsapi-ai/vocabulary/trendsapi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trendsapi-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trendsapi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trendsapi-ai/data-model/trendsapi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trendsapi-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/trendsapi-ai/authentication/trendsapi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trendsapi-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/trendsapi-ai/errors/trendsapi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trendsapi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trendsapi-ai/conformance/trendsapi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trendsapi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trendsapi-ai/llms/trendsapi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trendsapi-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/trendsapi-ai/mcp/trendsapi-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/trendsapi-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trendsapi-ai/mcp/trendsapi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trendsapi-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trendsapi-ai/well-known/trendsapi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trendsapi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trendsapi-ai/hosts/trendsapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trendsapi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trendsapi-ai/vendors/trendsapi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trendsapi-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/trendsapi-ai/packages/trendsapi-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/trendsapi-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/trendsapi-ai/packages/trendsapi-ai-packages.yml
  title: ''
  type: Packages
  url: packages/trendsapi-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://trendsapi.ai/docs/mcp
- group: auth
  href: https://artifacts.apis.io/trendsapi-ai/security/trendsapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trendsapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trendsapi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://trendsapi.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://trendsapi.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://trendsapi.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://trendsapi.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trendsapi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trendsapi.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://trendsapi.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/trendsapi-ai/terms/trendsapi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trendsapi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trendsapi-ai/privacy/trendsapi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trendsapi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trendsapi-ai/eligibility/trendsapi-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trendsapi-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trendsapi-ai/ai-preferences/trendsapi-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trendsapi-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trendsapi-ai/data-license/trendsapi-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trendsapi-ai-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://trendsapi.ai/openapi.json
  - status: null
    url: https://api.trendsapi.ai/mcp
  - status: 401
    url: https://trendsapi.ai/mcp
  - status: 200
    url: https://trendsapi.ai/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Trends API provides a single REST endpoint delivering trend data aggregated from 49 platforms including Google, TikTok, Amazon, Reddit, YouTube, Steam, npm and more. The service normalizes scores on a 0‑100 scale, offers 100 free requests per month with no credit‑card required, and supports JSON responses for easy integration into applications, dashboards, and analytics pipelines. It aims to simplify access to up‑to‑date popularity metrics across major online services for developers, marketers, and data scientists.
finops:
- has_sources: true
  method: derived
  name: trendsapi-ai Finops
  primary_unit: ''
  service_category: ''
  slug: trendsapi-ai-finops
  template: true
image: https://trendsapi.ai/og-image.png
json_schemas:
- name: GetContextRequest
  property_count: 5
  slug: trendsapi-ai-get-context-request
- name: GetGrowthRequest
  property_count: 7
  slug: trendsapi-ai-get-growth-request
- name: GetTimeSeriesRequest
  property_count: 6
  slug: trendsapi-ai-get-time-series-request
- name: GetTopPostsRequest
  property_count: 4
  slug: trendsapi-ai-get-top-posts-request
- name: GetTopTrendsRequest
  property_count: 8
  slug: trendsapi-ai-get-top-trends-request
- name: TopTrendsResponse
  property_count: 10
  slug: trendsapi-ai-top-trends-response
jsonld:
- class_count: 10
  name: Trendsapi Ai Context
  property_count: 40
  slug: trendsapi-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.trendsapi.ai.
  name: trendsapi-ai MCP Server
  slug: trendsapi-ai-mcp-yml
modified: '2026-10-29'
name: trendsapi-ai
nav: Providers
network: true
overview: 'trendsapi-ai publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Trends API. Tagged areas include Company, Data, Trends, Analytics, and Marketing.


  The trendsapi-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  trendsapi-ai''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: trendsapi-ai Plans Pricing
  plan_count: 4
  slug: trendsapi-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: trendsapi-ai Rate Limits
  slug: trendsapi-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: trendsapi-ai API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: trendsapi-ai-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.88
  coverage:
    artifact_dirs: 45
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 55.1
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trendsapi-ai/trendsapi-ai-2026-11-03T145049.png
security:
- kind: authentication
  name: trendsapi-ai Authentication
  slug: trendsapi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: trendsapi-ai Domain Security
  slug: trendsapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: get-context
  slug: trendsapi-ai-get-context
  url: https://artifacts.apis.io/trendsapi-ai/skills/trendsapi-ai-get-context.md
- name: get-growth
  slug: trendsapi-ai-get-growth
  url: https://artifacts.apis.io/trendsapi-ai/skills/trendsapi-ai-get-growth.md
- name: get-time-series
  slug: trendsapi-ai-get-time-series
  url: https://artifacts.apis.io/trendsapi-ai/skills/trendsapi-ai-get-time-series.md
- name: get-top-posts
  slug: trendsapi-ai-get-top-posts
  url: https://artifacts.apis.io/trendsapi-ai/skills/trendsapi-ai-get-top-posts.md
- name: get-top-trends
  slug: trendsapi-ai-get-top-trends
  url: https://artifacts.apis.io/trendsapi-ai/skills/trendsapi-ai-get-top-trends.md
slug: trendsapi-ai
tags:
- Company
- Data
- Trends
- Analytics
- Marketing
website: https://trendsapi.ai/
---
