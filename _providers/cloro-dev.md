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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 75.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: cloro Agentic Access
  operation_count: 18
  slug: cloro-dev-agentic-access
  summary_line: 18 operations · 12 acting
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server (Streamable HTTP) wrapping the api.cloro.dev monitor endpoints as tools: scrape_chatgpt, scrape_gemini, scrape_google, scrape_google_ai_mode, scrape_google_news, s'
  name: cloro MCP server
  slug: cloro-mcp-server
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Submit monitor prompts as background tasks or batches, poll task status, read the async queue status and clear queued tasks; results can also be delivered to signed webhooks.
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
  conformant_ops: 0
  description: List the ISO country codes cloro can geo-target, optionally filtered to the countries a given engine supports.
  name: cloro Countries API
  phrasing_intents:
  - id: getCountries
    intent: List supported countries
    question: Which countries are supported for AI models?
  phrasing_ops: 1
  slug: cloro-dev-countries-api
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Read the account's remaining credit balance.
  name: cloro Credits API
  phrasing_intents:
  - id: getCredits
    intent: Check my organization's credit balance
    question: How many credits does my organization have left?
  phrasing_ops: 1
  slug: cloro-dev-credits-api
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  description: Synchronously submit a prompt or query to ChatGPT, Gemini, Google Search, Google AI Mode, Google News, Bing, Bing AI Mode or Meta AI and get the structured answer, sources, entities, shopping cards an
  name: cloro Monitor API
  phrasing_intents:
  - id: monitorChatgpt
    intent: Extract structured data from ChatGPT responses
    question: Can I get the cited sources and shopping cards from a ChatGPT answer for a prompt in a given country?
  - id: monitorGemini
    intent: Extract structured data from Gemini responses
    question: Can I get the generated answer and cited sources from Google Gemini for a prompt in a given country?
  - id: monitorGoogle
    intent: Extract structured data from Google Search
    question: Can I get the organic results, People Also Ask and related searches from Google Search for a query?
  - id: getGoogleProduct
    intent: Get a Google Shopping Card product
    question: Can I get the merchant offers, description and reviews for a Google Shopping Card product?
  - id: resolveGoogleGoto
    intent: Resolve a Google redirect link
    question: Can I resolve a Google redirect link to its destination URL?
  - id: monitorGoogleNews
    intent: Extract Google News articles with snippets and thumbnails
    question: How do I get the headlines, links and thumbnails from Google News results?
  - id: monitorAiMode
    intent: Extract structured data from AI Mode responses
    question: Can I get the answer and sources from AI Mode for a prompt in a given country?
  - id: monitorBingAiMode
    intent: Extract Bing AI Mode answers and citations
    question: Can Cloro read the Bing AI Mode answer and its sources for a prompt?
  phrasing_ops: 8
  slug: cloro-dev-monitor-api
- baseURL: https://api.cloro.dev
  baseurl_source: declared
  conformant_ops: 1
  description: List the state codes available for state-level geo-targeting within a country.
  name: cloro States API
  phrasing_intents:
  - id: getStates
    intent: List US states for geo-targeting
    question: Which US states can I geo-target by state?
  phrasing_ops: 1
  slug: cloro-dev-states-api
artifact_total: 39
asyncapis:
- description: ''
  name: Cloro Dev Webhooks
  slug: cloro-dev-webhooks
common:
- group: start
  href: https://artifacts.apis.io/cloro-dev/well-known/cloro-dev-api-onboarding.json
  title: API Onboarding Descriptor (derived from a recorded agent onboarding, 2026-12-21)
  type: APIOnboarding
  url: well-known/cloro-dev-api-onboarding.json
- group: auth
  title: Operation Certification (live-call conformance, 3 operations, 2026-12-21)
  type: Certification
  url: https://artifacts.apis.io/cloro-dev/certification/status.yml
- group: design
  href: https://artifacts.apis.io/cloro-dev/json-ld/cloro-dev-agent-onboarding-howto.jsonld
  title: 'HowTo: scrape Google results with cloro as an AI agent'
  type: JSONLD
  url: json-ld/cloro-dev-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/cloro-dev/json-ld/cloro-dev-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with cloro'
  type: JSONLD
  url: json-ld/cloro-dev-agent-onboarding-faq.jsonld
- group: auth
  title: ''
  type: Compliance
  url: https://cloro.dev/security/
- group: auth
  href: https://artifacts.apis.io/cloro-dev/security/cloro-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloro-dev-trust-center.yml
- group: other
  href: https://artifacts.apis.io/cloro-dev/capabilities/cloro-dev-capability-edges.yml
  title: Cloro Incorporation Ltd. Business Capability Map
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
  type: Integrations
  url: https://cloro.dev/integrations/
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
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloro-dev/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloro-dev/openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloro-dev/claude-seo-cloro
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cloro.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cloro.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cloro.dev/.well-known/skills/index.json
created: '2026-10-07'
description: 'cloro (Cloro Incorporation Ltd.) is the API for AI answers: a REST surface at api.cloro.dev that submits a prompt to ChatGPT, Google Search, Google News, Google AI Overview, Google AI Mode, Gemini, Bing Search, Bing AI Mode (Copilot Search in Bing) and Meta AI from a chosen country (and US state) and returns the engine''s answer as structured JSON with parsed text, markdown, cited sources, brand entities, shopping cards and ads, plus helpers to resolve Google redirect links and fetch Google shopping products. Perplexity, Grok and Copilot app monitors are discontinued. Sync monitor endpoints answer in-line; async tasks and batches run in the background with polling or signed webhooks. Credit-based subscription billing with a free monthly tier, one hosted MCP server at mcp.cloro.dev with OAuth, official Python and TypeScript SDKs, n8n, Zapier and LangChain integrations.'
finops:
- has_sources: true
  method: derived
  name: cloro Finops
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
- class_count: 0
  name: Cloro Dev Agent Onboarding Faq Context
  property_count: 0
  slug: cloro-dev-agent-onboarding-faq
- class_count: 0
  name: Cloro Dev Agent Onboarding Howto Context
  property_count: 0
  slug: cloro-dev-agent-onboarding-howto
- class_count: 61
  name: Cloro Dev Context
  property_count: 135
  slug: cloro-dev-context
layout: provider
mcp_servers:
- description: cloro's hosted Model Context Protocol server. A thin wrapper over api.cloro.dev exposing the sync monitor endpoints as tools; each request forwards the caller's own credential so the API enforces auth
  name: cloro MCP server
  slug: cloro
modified: '2026-12-06'
name: cloro
nav: Providers
network: true
overview: 'cloro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Async API, Countries API, Credits API, and 3 more. Tagged areas include Company, Search, Artificial Intelligence, Web Scraping, and SERP.


  The cloro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 1 Spectral governance ruleset.


  cloro''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 66 more developer resources.'
plans:
- name: cloro Plans Pricing
  plan_count: 11
  slug: cloro-dev-plans-pricing
- name: cloro Price Estimates
  plan_count: 0
  slug: cloro-dev-price-estimates
random_paper: 27
rate_limits:
- limit_count: 2
  name: cloro Rate Limits
  slug: cloro-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: cloro API Rules
  rule_count: 72
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 4
  slug: cloro-dev-rules
scopes:
- name: cloro Scopes
  scope_count: 3
  slug: cloro-dev-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 78.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.61
  coverage:
    artifact_dirs: 47
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 77.5
    developer_ergonomics: 69.1
    discoverability: 85.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 78.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloro-dev/cloro-dev-2026-10-11T103054.png
security:
- kind: authentication
  name: cloro Authentication
  slug: cloro-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: cloro Domain Security
  slug: cloro-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: cloro Vulnerability Disclosure
  slug: cloro-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: cloro Trust Center
  slug: cloro-dev-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: google-serp-and-ai-overview
  slug: cloro-dev-google-serp-and-ai-overview
  url: https://artifacts.apis.io/cloro-dev/skills/cloro-dev-google-serp-and-ai-overview.md
- name: monitor-ai-answer
  slug: cloro-dev-monitor-ai-answer
  url: https://artifacts.apis.io/cloro-dev/skills/cloro-dev-monitor-ai-answer.md
- name: track-prompts-async
  slug: cloro-dev-track-prompts-async
  url: https://artifacts.apis.io/cloro-dev/skills/cloro-dev-track-prompts-async.md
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
