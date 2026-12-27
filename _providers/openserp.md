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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: OpenSERP Agentic Access
  operation_count: 18
  slug: openserp-agentic-access
  summary_line: 18 operations · 4 acting
api_count: 1
apis:
- description: The managed, hosted version of the OpenSERP search API. Bearer-token authenticated, credit-metered pay-as-you-go REST API exposing single-engine web and image search across Google, Bing, Yandex, Baidu
  name: OpenSERP Cloud API
  slug: openserp-cloud
- baseURL: https://api.openserp.org
  baseurl_source: declared
  description: OpenAPI and Swagger UI endpoints
  name: OpenSERP Docs API
  phrasing_intents:
  - id: getOpenAPISpec
    intent: Get the raw OpenAPI spec
    question: Where is the raw OpenAPI YAML for the search API?
  - id: getSwaggerUI
    intent: Open the interactive API docs
    question: How do I try the search API endpoints interactively?
  phrasing_ops: 2
  slug: openserp-docs-api
- baseURL: https://api.openserp.org
  baseurl_source: declared
  description: Health and readiness endpoints
  name: OpenSERP Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check service health
    question: Is the OpenSERP service up and responding?
  - id: readinessCheck
    intent: Check service readiness
    question: Is the service ready to accept search requests?
  phrasing_ops: 2
  slug: openserp-health-api
- baseURL: https://api.openserp.org
  baseurl_source: declared
  description: Cross-engine aggregated search endpoints
  name: OpenSERP Mega API
  phrasing_intents:
  - id: megaSearch
    intent: Search across multiple engines
    question: How do I search Google, Bing and DuckDuckGo together?
  - id: megaImageSearch
    intent: Image search across multiple engines
    question: Can I search images across several engines at once?
  - id: listMegaEngines
    intent: List available search engines
    question: Which engines does the mega search endpoint support?
  phrasing_ops: 3
  slug: openserp-mega-api
- baseURL: https://api.openserp.org
  baseurl_source: declared
  description: Dedicated per-engine search endpoints
  name: OpenSERP Search API
  phrasing_intents:
  - id: searchWeb
    intent: Search the web with a keyword
    question: How do I search Google for a keyword and get the results back?
  - id: searchImages
    intent: Search images with a keyword
    question: Can I search Google Images for a keyword?
  - id: parseGoogleHTML
    intent: Parse raw Google HTML into structured results
    question: How do I turn raw Google search results HTML into structured JSON?
  - id: parseBingHTML
    intent: Parse raw Bing HTML into structured results
    question: How do I parse a Bing search results page that arrived as raw HTML?
  - id: extractURL
    intent: Extract clean text from a single URL
    question: How do I get the clean article text from a news site?
  - id: extractURLPost
    intent: Extract clean text from a URL in a POST body
    question: Can I send a URL in a POST body to extract its content?
  - id: extractBatch
    intent: Extract content from many URLs at once
    question: How do I extract clean text from a batch of URLs in one request?
  phrasing_ops: 7
  slug: openserp-search-api
- baseURL: https://api.openserp.org
  baseurl_source: declared
  description: Runtime statistics endpoints
  name: OpenSERP Stats API
  phrasing_intents:
  - id: getStats
    intent: Get combined cache, proxy and circuit-breaker stats
    question: What are the combined cache, proxy and circuit-breaker stats?
  - id: getCacheStats
    intent: Get only the cache statistics
    question: How much cache is being used across engines?
  - id: getProxyStats
    intent: Get proxy pool and per-engine proxy stats
    question: How many proxies are in the pool for each engine?
  - id: getCircuitBreakerStats
    intent: Get circuit breaker state per engine
    question: Is the circuit breaker tripped for any engine?
  phrasing_ops: 4
  slug: openserp-stats-api
artifact_total: 20
asyncapis:
- description: ''
  name: Openserp Monitor Webhooks
  slug: openserp-monitor-webhooks
collections:
- collection_type: open
  name: OpenSERP API
  slug: open-openserp-oss
common:
- group: other
  href: https://artifacts.apis.io/openserp/capabilities/openserp-capability-edges.yml
  title: OpenSERP Business Capability Map
  type: CapabilityMap
  url: capabilities/openserp-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openserp/plans/openserp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openserp-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/karust/openserp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/karust/openserp/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/karust/openserp/blob/main/docs/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/karust/openserp/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openserp/agentic-access/openserp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openserp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openserp/security/openserp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openserp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openserp.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openserp.org/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://openserp.org/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://openserp.org/docs/cloud-endpoints/
- group: start
  title: ''
  type: GettingStarted
  url: https://openserp.org/docs/cloud-quickstart/
- group: auth
  title: ''
  type: Authentication
  url: https://openserp.org/docs/cloud-authentication/
- group: design
  title: ''
  type: ErrorCatalog
  url: https://openserp.org/docs/cloud-errors/
- group: commercial
  title: ''
  type: Pricing
  url: https://openserp.org/pricing/
- group: commercial
  title: ''
  type: Plans
  url: https://openserp.org/docs/cloud-pricing/
- group: company
  title: ''
  type: Blog
  url: https://openserp.org/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://openserp.org/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openserpapi
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/karust/openserp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://openserp.org/llms.txt
- group: agent
  title: ''
  type: WellKnown
  url: https://openserp.org/.well-known/api-catalog
- group: agent
  title: ''
  type: MCPServer
  url: https://openserp.org/.well-known/mcp.json
- group: start
  title: ''
  type: Login
  url: https://openserp.org/login/
- group: start
  title: ''
  type: SignUp
  url: https://openserp.org/register/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openserp.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openserp.org/privacy/
- group: operate
  title: ''
  type: Support
  url: mailto:support@openserp.org
- group: operate
  title: ''
  type: Community
  url: https://t.me/openserp_cloud
- group: auth
  href: https://artifacts.apis.io/openserp/authentication/openserp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openserp-authentication.yml
- group: design
  href: https://artifacts.apis.io/openserp/conventions/openserp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openserp-conventions.yml
- group: design
  href: https://artifacts.apis.io/openserp/errors/openserp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openserp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openserp/lifecycle/openserp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openserp-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/openserp/changelog/openserp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openserp-changelog.yml
- group: build
  href: https://artifacts.apis.io/openserp/packages/openserp-packages.yml
  title: ''
  type: Packages
  url: packages/openserp-packages.yml
- group: build
  href: https://artifacts.apis.io/openserp/packages/openserp-packages.yml
  title: ''
  type: SDKs
  url: packages/openserp-packages.yml
- group: build
  href: https://artifacts.apis.io/openserp/cli/openserp-cli.yml
  title: ''
  type: CLI
  url: cli/openserp-cli.yml
- group: start
  href: https://artifacts.apis.io/openserp/sandbox/openserp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/openserp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/openserp/data-model/openserp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openserp-data-model.yml
- group: design
  href: https://artifacts.apis.io/openserp/conformance/openserp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openserp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openserp/well-known/openserp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openserp-well-known.yml
- group: other
  href: https://artifacts.apis.io/openserp/well-known/openserp-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/openserp-robots.txt
- group: agent
  href: https://artifacts.apis.io/openserp/llms/openserp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openserp-llms.txt
- group: agent
  href: https://artifacts.apis.io/openserp/mcp/openserp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openserp-mcp.yml
- group: build
  href: https://artifacts.apis.io/openserp/mcp/openserp-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/openserp-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/openserp/asyncapi/openserp-monitor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openserp-monitor-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/openserp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/openserp/overlays/openserp-oss-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openserp-oss-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/openserp/terms/openserp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openserp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openserp/privacy/openserp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openserp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openserp/eligibility/openserp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openserp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openserp/ai-preferences/openserp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openserp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openserp/data-license/openserp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openserp-data-license.yml
created: '2026-08-10'
description: OpenSERP is an open-source, self-hostable SERP API that returns structured search results from Google, Bing, Yandex, Baidu, DuckDuckGo and Ecosia through one REST interface, alongside OpenSERP Cloud, a managed pay-as-you-go version of the same API adding page extraction, multi-engine megasearch, image search and scheduled rank monitoring. The self-hosted server ships an MIT-licensed Go binary and CLI with a published OpenAPI 3.0.3 contract, a v2 response envelope carrying query echo, metadata, normalized results and pagination, plus cache, proxy-pool and circuit-breaker telemetry endpoints. OpenSERP Cloud adds bearer-token authentication, credit-metered billing, engine health routing, batch URL extraction and Search Monitor webhooks, and the project publishes first-party JavaScript and Python SDKs, an MCP server and an n8n community node.
finops:
- has_sources: true
  method: derived
  name: OpenSERP Finops
  primary_unit: credit
  service_category: ''
  slug: openserp-finops
  template: false
image: https://openserp.org/icon.svg
layout: provider
mcp_servers:
- description: ''
  name: OpenSERP MCP Server
  slug: mcp-json
modified: '2026-08-10'
name: OpenSERP
nav: Providers
network: true
overview: 'OpenSERP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Docs API, Health API, Mega API, and 3 more. Tagged areas include Company, Search, SERP, Web Scraping, and Content Extraction.


  The OpenSERP catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OpenSERP''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, engineering blog, signup flow, and 47 more developer resources.'
plans:
- name: OpenSERP Plans Pricing
  plan_count: 6
  slug: openserp-plans-pricing
- name: OpenSERP Price Estimates
  plan_count: 0
  slug: openserp-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: OpenSERP API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: openserp-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: base
      contribution: -0.85
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.48
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 47.9
    developer_ergonomics: 80.8
    discoverability: 81.7
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openserp/openserp-2026-08-17T081125.png
security:
- kind: authentication
  name: OpenSERP Authentication
  slug: openserp-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: OpenSERP Domain Security
  slug: openserp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Check where a page ranks across search engines
  slug: openserp-check-a-rank-across-engines
  url: https://artifacts.apis.io/openserp/skills/openserp-check-a-rank-across-engines.md
- name: Extract clean page content from URLs
  slug: openserp-extract-clean-page-content
  url: https://artifacts.apis.io/openserp/skills/openserp-extract-clean-page-content.md
- name: Ground an answer in live web search
  slug: openserp-ground-an-answer-in-live-search
  url: https://artifacts.apis.io/openserp/skills/openserp-ground-an-answer-in-live-search.md
- name: Operate a self-hosted OpenSERP server
  slug: openserp-operate-a-self-hosted-server
  url: https://artifacts.apis.io/openserp/skills/openserp-operate-a-self-hosted-server.md
slug: openserp
tags:
- Company
- Search
- SERP
- Web Scraping
- Content Extraction
- AI Grounding
- Rank Tracking
- Open Source
- Developer Tools
website: https://openserp.org
---
