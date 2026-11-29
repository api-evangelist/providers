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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Cloro Incorporation Ltd. Agentic Access
  operation_count: 18
  slug: cloro-dev-agentic-access
  summary_line: 18 operations · 12 acting
api_count: 3
apis:
- description: ''
  name: cloro MCP server
  slug: mcp-server
- description: 'Hosted Model Context Protocol server (Streamable HTTP) wrapping the sync monitor endpoints of api.cloro.dev as seven tools: scrape_chatgpt, scrape_gemini, scrape_google_ai_mode, scrape_google, scrape_'
  name: cloro REST API
  slug: cloro-mcp-server
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  description: The Async API from cloro — 5 operation(s) for async.
  name: cloro Async API
  phrasing_intents:
  - id: createAsyncTask
    intent: Submit an asynchronous AI task
    question: How do I send a long-running AI task to Cloro for background processing?
  - id: createBatchAsyncTasks
    intent: Submit many async tasks in one request
    question: Can I submit up to 500 async tasks in a single request?
  - id: getTaskStatus
    intent: Check an async task's status and result
    question: Has my async task finished and what did it return?
  - id: getAsyncStatus
    intent: Check the async queue
    question: How many async tasks are queued or in progress right now?
  - id: clearAsyncQueue
    intent: Clear queued async tasks
    question: Can I clear every async task still waiting in the queue?
  phrasing_ops: 5
  slug: cloro-dev-async-api
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  description: The Countries API from cloro — 1 operation(s) for countries.
  name: cloro Countries API
  phrasing_intents:
  - id: getCountries
    intent: List supported countries
    question: Which countries are supported for AI models?
  phrasing_ops: 1
  slug: cloro-dev-countries-api
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  description: The Credits API from cloro — 1 operation(s) for credits.
  name: cloro Credits API
  phrasing_intents:
  - id: getCredits
    intent: Check my organization's credit balance
    question: How many credits does my organization have left?
  phrasing_ops: 1
  slug: cloro-dev-credits-api
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  description: The Monitor API from cloro — 9 operation(s) for monitor.
  name: cloro Monitor API
  phrasing_intents:
  - id: monitorChatgpt
    intent: Extract structured data from ChatGPT responses
    question: Can I get the cited sources and shopping cards from a ChatGPT answer for a prompt in a given country?
  - id: monitorGemini
    intent: Extract structured data from Gemini responses
    question: Can I get the generated answer and cited sources from Google Gemini for a prompt in a given country?
  - id: monitorGrok
    intent: Extract structured data from Grok responses
    question: Can I get the answer text and X/Twitter references from Grok for a prompt in a given country?
  - id: monitorGoogle
    intent: Extract structured data from Google Search
    question: Can I get the organic results, People Also Ask and related searches from Google Search for a query?
  - id: resolveGoogleGoto
    intent: Resolve a Google redirect link
    question: Can I resolve a Google redirect link to its destination URL?
  - id: monitorGoogleNews
    intent: Extract Google News articles with snippets and thumbnails
    question: How do I get the headlines, links and thumbnails from Google News results?
  - id: monitorCopilot
    intent: Extract structured data from Copilot responses
    question: Can I get the generated answer from Microsoft Copilot for a prompt in a given country?
  - id: monitorPerplexity
    intent: Extract structured data from Perplexity responses
    question: Can I get the generated answer from Perplexity AI for a prompt in a given country?
  phrasing_ops: 11
  slug: cloro-dev-monitor-api
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  description: The States API from cloro — 1 operation(s) for states.
  name: cloro States API
  phrasing_intents:
  - id: getStates
    intent: List US states for geo-targeting
    question: Which US states can I geo-target by state?
  phrasing_ops: 1
  slug: cloro-dev-states-api
artifact_total: 37
asyncapis:
- description: ''
  name: Cloro Dev Webhooks
  slug: cloro-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cloro-dev/capabilities/cloro-dev-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cloro-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cloro-dev/finops/cloro-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/cloro-dev-finops.yml
- group: build
  href: https://artifacts.apis.io/cloro-dev/integrations/cloro-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloro-dev-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloro-dev/agentic-access/cloro-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloro-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cloro-dev/rate-limits/cloro-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloro-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloro-dev/plans/cloro-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloro-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/rules/cloro-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/cloro-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/json-ld/cloro-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloro-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloro-dev/vocabulary/cloro-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloro-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloro-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/asyncapi/cloro-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloro-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/data-model/cloro-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloro-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cloro-dev/changelog/cloro-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloro-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/conventions/cloro-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloro-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/conventions/cloro-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloro-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloro-dev/security/cloro-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cloro-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloro-dev/scopes/cloro-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloro-dev-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloro.dev/docs/guides/versioning
- group: design
  href: https://artifacts.apis.io/cloro-dev/lifecycle/cloro-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloro-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/errors/cloro-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloro-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/conformance/cloro-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloro-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloro-dev/overlays/cloro-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloro-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloro-dev/llms/cloro-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloro-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloro-dev/llms/cloro-dev-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloro-dev-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/cloro-dev/a2a/cloro-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cloro-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/cloro-dev/mcp/cloro-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloro-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloro-dev/mcp/cloro-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloro-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cloro-dev/well-known/cloro-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloro-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/cloro-dev/well-known/cloro-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloro-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloro-dev/hosts/cloro-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloro-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloro-dev/vendors/cloro-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloro-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/cloro-dev/packages/cloro-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/cloro-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/cloro-dev/packages/cloro-dev-packages.yml
  title: ''
  type: Packages
  url: packages/cloro-dev-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cloro.dev/perplexity/media/
- group: auth
  href: https://artifacts.apis.io/cloro-dev/authentication/cloro-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloro-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloro-dev/security/cloro-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloro-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloro-dev/security/cloro-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloro-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloro.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.cloro.dev
- group: docs
  title: ''
  type: Documentation
  url: https://cloro.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloro.dev/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://cloro.dev/docs/introduction/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloro.dev/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://cloro.dev/pricing/
- group: company
  title: ''
  type: Blog
  url: https://cloro.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloro-dev
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.cloro.dev/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloro.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloro.dev/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloro.dev
- group: operate
  title: ''
  type: Support
  url: https://cloro.dev/contact/
- group: company
  title: ''
  type: About
  url: https://cloro.dev/about/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cloro.dev/llms.txt
- group: build
  title: ''
  type: SDK
  url: https://github.com/cloro-dev/cloro-python
- group: build
  title: ''
  type: SDK
  url: https://github.com/cloro-dev/cloro-node
- group: commercial
  href: https://artifacts.apis.io/cloro-dev/terms/cloro-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloro-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloro-dev/privacy/cloro-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloro-dev-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cloro-dev/deprecation/cloro-dev-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cloro-dev-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/cloro-dev/eligibility/cloro-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloro-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloro-dev/ai-preferences/cloro-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloro-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloro-dev/data-license/cloro-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloro-dev-data-license.yml
created: '2026-10-07'
description: 'cloro is one API for Google Search and AI answer engines: a REST surface at api.cloro.dev that submits a prompt to ChatGPT, Gemini, Google AI Mode, Google Search, Google AI Overview and Google News from a chosen country (and US state) and returns the engine''s answer as structured JSON with parsed text, markdown, cited sources, brand entities, shopping cards and ads. Sync monitor endpoints answer in-line; async tasks and batches of up to 500 run in the background with polling or signed webhooks. Credit-based subscription billing, a free tier of 500 monthly credits, a hosted MCP server at mcp.cloro.dev with OAuth, official Python and TypeScript SDKs, n8n, Zapier and LangChain integrations.'
finops:
- has_sources: true
  method: derived
  name: Cloro Incorporation Ltd. Finops
  primary_unit: subscription
  service_category: ''
  slug: cloro-dev-finops
  template: false
image: https://cloro.dev/opengraph.jpg
json_schemas:
- name: AiModeMonitorResponse
  property_count: 2
  slug: cloro-dev-ai-mode-monitor-response
- name: AsyncStatusResponse
  property_count: 4
  slug: cloro-dev-async-status-response
- name: AsyncTaskCreateResponse
  property_count: 3
  slug: cloro-dev-async-task-create-response
- name: BatchTaskRequest
  property_count: 5
  slug: cloro-dev-batch-task-request
- name: BatchTaskResponse
  property_count: 3
  slug: cloro-dev-batch-task-response
- name: ChatGPTMonitorResponse
  property_count: 2
  slug: cloro-dev-chat-gptmonitor-response
- name: ClearQueueResponse
  property_count: 2
  slug: cloro-dev-clear-queue-response
- name: CopilotMonitorResponse
  property_count: 2
  slug: cloro-dev-copilot-monitor-response
- name: CreditsResponse
  property_count: 3
  slug: cloro-dev-credits-response
- name: GeminiMonitorResponse
  property_count: 2
  slug: cloro-dev-gemini-monitor-response
- name: GoogleMonitorRequest
  property_count: 10
  slug: cloro-dev-google-monitor-request
- name: GoogleMonitorResponse
  property_count: 2
  slug: cloro-dev-google-monitor-response
- name: PerplexityMonitorResponse
  property_count: 2
  slug: cloro-dev-perplexity-monitor-response
- name: TaskStatusResponse
  property_count: 4
  slug: cloro-dev-task-status-response
jsonld:
- class_count: 61
  name: Cloro Dev Context
  property_count: 135
  slug: cloro-dev-context
layout: provider
mcp_servers:
- description: cloro's hosted Model Context Protocol server. A thin wrapper over api.cloro.dev exposing the sync monitor endpoints as tools; each request forwards the caller's own credential so the API enforces auth
  name: cloro MCP server
  slug: cloro
modified: '2026-10-07'
name: Cloro Incorporation Ltd.
nav: Providers
network: true
overview: 'Cloro Incorporation Ltd. publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including cloro Async API, cloro Countries API, cloro Credits API, and 4 more. Tagged areas include Company, Search, Artificial Intelligence, Web Scraping, and SERP.


  The Cloro Incorporation Ltd. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cloro Incorporation Ltd.''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 54 more developer resources.'
plans:
- name: Cloro Incorporation Ltd. Plans Pricing
  plan_count: 11
  slug: cloro-dev-plans-pricing
- name: Cloro Incorporation Ltd. Price Estimates
  plan_count: 0
  slug: cloro-dev-price-estimates
random_paper: 23
rate_limits:
- limit_count: 2
  name: Cloro Incorporation Ltd. Rate Limits
  slug: cloro-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Cloro Incorporation Ltd. API Rules
  rule_count: 70
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 3
  slug: cloro-dev-rules
scopes:
- name: Cloro Incorporation Ltd. Scopes
  scope_count: 3
  slug: cloro-dev-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 77.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.33
      facet: regulatory
      mean: 15.1
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.55
  coverage:
    artifact_dirs: 47
    catalog_earned: 78.8
    catalog_earned_first_party: 20.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 77.5
    developer_ergonomics: 80.2
    discoverability: 75.0
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 77.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloro-dev/cloro-dev-2026-10-11T103054.png
security:
- kind: authentication
  name: Cloro Incorporation Ltd. Authentication
  slug: cloro-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cloro Incorporation Ltd. Domain Security
  slug: cloro-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloro Incorporation Ltd. Vulnerability Disclosure
  slug: cloro-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: google-serp-and-ai-overview
  slug: cloro-dev-google-serp-and-ai-overview
- name: monitor-ai-answer
  slug: cloro-dev-monitor-ai-answer
- name: track-prompts-async
  slug: cloro-dev-track-prompts-async
slug: cloro-dev
tags:
- Company
- Search
- Artificial Intelligence
- Web Scraping
- SERP
- Generative Engine Optimization
- SEO
- Brand Monitoring
- Market Research
- Data Extraction
- MCP
website: https://cloro.dev
---
