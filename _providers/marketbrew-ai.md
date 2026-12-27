---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: Market Brew Agentic Access
  operation_count: 105
  slug: marketbrew-ai-agentic-access
  summary_line: 105 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Account-authorized dashboard analyses, draft previews, and explicit Launchpad additions.
  name: Market Brew AI Content Tools API
  slug: marketbrew-ai-ai-content-tools-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Public diagnostic that shows how a brand appears in AI answers and how closely the homepage supports the target prompt.
  name: Market Brew AI Visibility Audit API
  slug: marketbrew-ai-ai-visibility-audit-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Monthly AI mention history for licensed websites
  name: Market Brew AI Visibility Reporting API
  slug: marketbrew-ai-ai-visibility-reporting-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Conversational answers backed by crawled customer content, knowledge bases, and Ask Widget configuration.
  name: Market Brew Ask Chat API
  slug: marketbrew-ai-ask-chat-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Chat and content-gap reporting endpoints for the MarketBrew Ask widget.
  name: Market Brew Ask Widget API
  slug: marketbrew-ai-ask-widget-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Authenticated chunk and separation overlay lookup for live page browser extensions.
  name: Market Brew Chunk Overlay API
  slug: marketbrew-ai-chunk-overlay-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: AI-assisted content generation workflows that turn search intent, brand data, and knowledge bases into publishable content.
  name: Market Brew Content Booster API
  slug: marketbrew-ai-content-booster-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Crew endpoints
  name: Market Brew Crew API
  slug: marketbrew-ai-crew-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Customer-license retrieval and application
  name: Market Brew Customer Licenses API
  slug: marketbrew-ai-customer-licenses-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: The Health Check API from Market Brew — 1 operation(s) for health check.
  name: Market Brew Health Check API
  slug: marketbrew-ai-health-check-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Knowledge Base management endpoints
  name: Market Brew Knowledge Base API
  slug: marketbrew-ai-knowledge-base-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Launchpad content-gap endpoints.
  name: Market Brew Launchpad API
  slug: marketbrew-ai-launchpad-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Reusable customer-license definitions
  name: Market Brew License Definitions API
  slug: marketbrew-ai-license-definitions-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Listen keyword-monitoring endpoints.
  name: Market Brew Listen API
  slug: marketbrew-ai-listen-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: The Oauth2 API from Market Brew — 4 operation(s) for oauth2.
  name: Market Brew Oauth2 API
  slug: marketbrew-ai-oauth2-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Semantic retrieval over a customer's crawled site content, returning relevant pages, snippets, and ranking signals.
  name: Market Brew Search API
  slug: marketbrew-ai-search-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Optimization tasks generated by individual Ranking Sensor calibration snapshots.
  name: Market Brew Tasks API
  slug: marketbrew-ai-tasks-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Prioritized SEO and AI visibility tasks aggregated across Ranking Sensors, including point totals and forecast impact.
  name: Market Brew Top Tasks API
  slug: marketbrew-ai-top-tasks-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Aggregate Market Brew usage metrics for customers, Flight Engineers, and admins.
  name: Market Brew Usage Metrics API
  slug: marketbrew-ai-usage-metrics-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: Configured usage reports and report history.
  name: Market Brew Usage Reports API
  slug: marketbrew-ai-usage-reports-api
- baseURL: https://brew.marketbrew.ai
  baseurl_source: declared
  description: The Websites API from Market Brew — 18 operation(s) for websites.
  name: Market Brew Websites API
  slug: marketbrew-ai-websites-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/marketbrew-ai/capabilities/marketbrew-ai-capability-edges.yml
  title: Market Brew Business Capability Map
  type: CapabilityMap
  url: capabilities/marketbrew-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marketbrew-ai/agentic-access/marketbrew-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketbrew-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/marketbrew-ai/rules/marketbrew-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/marketbrew-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/marketbrew-ai/json-ld/marketbrew-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketbrew-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketbrew-ai/vocabulary/marketbrew-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketbrew-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marketbrew-ai/data-model/marketbrew-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketbrew-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketbrew-ai/errors/marketbrew-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketbrew-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketbrew-ai/conformance/marketbrew-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketbrew-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marketbrew-ai/mcp/marketbrew-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marketbrew-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marketbrew-ai/well-known/marketbrew-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketbrew-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketbrew-ai/hosts/marketbrew-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketbrew-ai-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketbrew.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/marketbrew-ai/authentication/marketbrew-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketbrew-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marketbrew-ai/security/marketbrew-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketbrew-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketbrew.ai/
- group: other
  title: ''
  type: Platform
  url: https://marketbrew.ai/platform
- group: other
  title: ''
  type: Features
  url: https://marketbrew.ai/features
- group: other
  title: ''
  type: Resources
  url: https://marketbrew.ai/resources
created: '2026-11-17'
description: Market Brew provides AI-driven visibility modeling for brands, helping them understand how search and large language models evaluate their presence. The platform captures structural and behavioral signals, aligns them with real customer intent, and offers predictive insights to improve SEO, content strategy, and AI visibility. Trusted by top brands, Market Brew enables enterprises to model and optimize their digital architecture for better search rankings and AI-driven discovery.
image: https://marketbrew.ai/images/uploads/home-video-image.png
json_schemas:
- name: ContentBoosterAssetDTO
  property_count: 29
  slug: marketbrew-ai-content-booster-asset-dto
- name: ContentBoosterCreationBody
  property_count: 28
  slug: marketbrew-ai-content-booster-creation-body
- name: ContentToolAnalysisBody
  property_count: 26
  slug: marketbrew-ai-content-tool-analysis-body
- name: LicenseDefinitionDTO
  property_count: 15
  slug: marketbrew-ai-license-definition-dto
- name: TaskCalibrationHistoryResponse
  property_count: 17
  slug: marketbrew-ai-task-calibration-history-response
- name: TaskDTO
  property_count: 26
  slug: marketbrew-ai-task-dto
jsonld:
- class_count: 120
  name: Marketbrew Ai Context
  property_count: 410
  slug: marketbrew-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at brew.marketbrew.ai.
  name: Market Brew MCP Server
  slug: marketbrew-ai-mcp-yml
modified: '2026-11-17'
name: Market Brew
nav: Providers
network: true
overview: 'Market Brew publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including AI Content Tools API, AI Visibility Audit API, AI Visibility Reporting API, and 18 more. Tagged areas include Artificial Intelligence, SEO, Marketing, Visibility, and LLM.


  The Market Brew catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Market Brew''s developer surface includes authentication and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Market Brew API Rules
  rule_count: 41
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 8
  slug: marketbrew-ai-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 29.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.81
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/marketbrew-ai/marketbrew-ai-2026-12-08T230140.png
security:
- kind: authentication
  name: Market Brew Authentication
  slug: marketbrew-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Market Brew Domain Security
  slug: marketbrew-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marketbrew-ai
tags:
- Artificial Intelligence
- SEO
- Marketing
- Visibility
- LLM
website: https://marketbrew.ai/
---
