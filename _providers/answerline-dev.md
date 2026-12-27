---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: answerline-dev Agentic Access
  operation_count: 17
  slug: answerline-dev-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.answerline.dev
  baseurl_source: declared
  description: The Async API from answerline-dev — 5 operation(s) for async.
  name: answerline-dev Async API
  phrasing_intents:
  - id: createAsyncTask
    intent: Queue an async task for an engine
    question: How do I send a long-running query to Answerline and get the result later?
  - id: createBatchAsyncTasks
    intent: Submit many async tasks at once
    question: Can I queue up to 500 async tasks in one request?
  - id: getTaskStatus
    intent: Check an async task's status
    question: Has my async task finished yet?
  - id: getAsyncStatus
    intent: Check the async queue metrics
    question: How many async tasks are queued and in progress right now?
  - id: clearAsyncQueue
    intent: Clear queued async tasks
    question: How do I empty the pending async backlog?
  phrasing_ops: 5
  slug: answerline-dev-async-api
- baseURL: https://api.answerline.dev
  baseurl_source: declared
  description: The Countries API from answerline-dev — 1 operation(s) for countries.
  name: answerline-dev Countries API
  phrasing_intents:
  - id: getCountries
    intent: List supported countries
    question: Which countries can I geo-target my requests to?
  phrasing_ops: 1
  slug: answerline-dev-countries-api
- baseURL: https://api.answerline.dev
  baseurl_source: declared
  description: The Credits API from answerline-dev — 1 operation(s) for credits.
  name: answerline-dev Credits API
  phrasing_intents:
  - id: getCredits
    intent: Check the account's credit balance
    question: How many Answerline credits does my account have left?
  phrasing_ops: 1
  slug: answerline-dev-credits-api
- baseURL: https://api.answerline.dev
  baseurl_source: declared
  description: The Monitor API from answerline-dev — 9 operation(s) for monitor.
  name: answerline-dev Monitor API
  phrasing_intents:
  - id: monitorChatgpt
    intent: Track ChatGPT answers
    question: How do I get ChatGPT's answer to a prompt in a specific country?
  - id: monitorGemini
    intent: Track Gemini answers
    question: How do I get Google Gemini's answer to a prompt in a specific country?
  - id: monitorGrok
    intent: Track Grok answers in a country
    question: Can I see how Grok answers a prompt, with its sources, in a specific country?
  - id: monitorGoogle
    intent: Track Google Search results
    question: How do I get Google Search results for a query in a specific country?
  - id: resolveGoogleGoto
    intent: Resolve a Google redirect link
    question: How do I find out where a Google redirect link leads?
  - id: monitorGoogleNews
    intent: Track Google News results
    question: How do I get Google News headlines for a topic in a specific country?
  - id: monitorCopilot
    intent: Track Copilot answers in a country
    question: What does Copilot say about a product prompt in each region I target?
  - id: monitorPerplexity
    intent: Track Perplexity answers
    question: How do I get Perplexity AI's answer to a prompt in a specific country?
  phrasing_ops: 9
  slug: answerline-dev-monitor-api
- baseURL: https://api.answerline.dev
  baseurl_source: declared
  description: The States API from answerline-dev — 1 operation(s) for states.
  name: answerline-dev States API
  phrasing_intents:
  - id: getStates
    intent: List US state codes for geo-targeting
    question: Which US state codes can I geo-target for Answerline?
  phrasing_ops: 1
  slug: answerline-dev-states-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/answerline-dev/capabilities/answerline-dev-capability-edges.yml
  title: answerline-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/answerline-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/answerline-dev/agentic-access/answerline-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/answerline-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/answerline-dev/rate-limits/answerline-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/answerline-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/rules/answerline-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/answerline-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/json-ld/answerline-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/answerline-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/answerline-dev/vocabulary/answerline-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/answerline-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/answerline-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/data-model/answerline-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/answerline-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/answerline-dev/changelog/answerline-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/answerline-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/conventions/answerline-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/answerline-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/conventions/answerline-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/answerline-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/answerline-dev/security/answerline-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/answerline-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/answerline-dev/authentication/answerline-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/answerline-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/answerline-dev/lifecycle/answerline-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/answerline-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/lifecycle/answerline-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/answerline-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/errors/answerline-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/answerline-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/answerline-dev/conformance/answerline-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/answerline-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/answerline-dev/llms/answerline-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/answerline-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/answerline-dev/mcp/answerline-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/answerline-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/answerline-dev/mcp/answerline-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/answerline-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/answerline-dev/well-known/answerline-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/answerline-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/answerline-dev/well-known/answerline-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/answerline-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/answerline-dev/hosts/answerline-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/answerline-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/answerline-dev/vendors/answerline-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/answerline-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/answerline-dev/packages/answerline-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/answerline-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/answerline-dev/packages/answerline-dev-packages.yml
  title: ''
  type: Packages
  url: packages/answerline-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://answerline.dev/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://answerline.dev/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://answerline.dev/engines/perplexity/media/
- group: operate
  title: ''
  type: ChangeLog
  url: https://answerline.dev/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.answerline.dev</code
- group: auth
  href: https://artifacts.apis.io/answerline-dev/security/answerline-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/answerline-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/answerline-dev/security/answerline-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/answerline-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://answerline.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://answerline.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://answerline.dev/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://answerline.dev/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://answerline.dev/pricing/
- group: operate
  title: ''
  type: Support
  url: https://answerline.dev/contact/
- group: company
  title: ''
  type: Blog
  url: https://answerline.dev/blog/
- group: commercial
  href: https://artifacts.apis.io/answerline-dev/terms/answerline-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/answerline-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/answerline-dev/privacy/answerline-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/answerline-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/answerline-dev/eligibility/answerline-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/answerline-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/answerline-dev/data-license/answerline-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/answerline-dev-data-license.yml
created: '2026-10-30'
description: AnswerLine provides an AI answers API that tracks brand visibility by retrieving what AI models like ChatGPT, Gemini, and Google’s AI respond to any prompt. The service returns structured JSON with cited sources, supports country targeting, and offers both synchronous answers and asynchronous tasks with webhook callbacks. It is designed for brands, agencies, and SEO teams to monitor AI‑generated content about their products, and for developers building AI visibility tools.
image: https://answerline.dev/og.png
json_schemas:
- name: AiModeMonitorResponse
  property_count: 2
  slug: answerline-dev-ai-mode-monitor-response
- name: AsyncStatusResponse
  property_count: 4
  slug: answerline-dev-async-status-response
- name: BatchTaskRequest
  property_count: 5
  slug: answerline-dev-batch-task-request
- name: BatchTaskResponse
  property_count: 3
  slug: answerline-dev-batch-task-response
- name: ChatGPTMonitorResponse
  property_count: 2
  slug: answerline-dev-chat-gptmonitor-response
- name: ClearQueueAccepted
  property_count: 2
  slug: answerline-dev-clear-queue-accepted
- name: ClearQueueResponse
  property_count: 2
  slug: answerline-dev-clear-queue-response
- name: CopilotMonitorResponse
  property_count: 2
  slug: answerline-dev-copilot-monitor-response
- name: CreditsResponse
  property_count: 3
  slug: answerline-dev-credits-response
- name: GeminiMonitorResponse
  property_count: 2
  slug: answerline-dev-gemini-monitor-response
- name: GoogleMonitorResponse
  property_count: 2
  slug: answerline-dev-google-monitor-response
- name: PerplexityMonitorResponse
  property_count: 2
  slug: answerline-dev-perplexity-monitor-response
- name: TaskStatusResponse
  property_count: 3
  slug: answerline-dev-task-status-response
jsonld:
- class_count: 58
  name: Answerline Dev Context
  property_count: 130
  slug: answerline-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.answerline.dev requiring an API key.
  name: answerline-dev MCP Server
  slug: answerline-dev-mcp-yml
modified: '2026-10-30'
name: answerline-dev
nav: Providers
network: true
overview: 'answerline-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Async API, Countries API, Credits API, and 2 more. Tagged areas include Artificial Intelligence, Visibility, Marketing, and Analytics.


  The answerline-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  answerline-dev''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 37 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 1
  name: answerline-dev Rate Limits
  slug: answerline-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: answerline-dev API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: answerline-dev-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.45
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 59.9
    discoverability: 78.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/answerline-dev/answerline-dev-2026-11-03T120854.png
security:
- kind: authentication
  name: answerline-dev Authentication
  slug: answerline-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: answerline-dev Domain Security
  slug: answerline-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: answerline-dev Vulnerability Disclosure
  slug: answerline-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: monitor-aimode
  slug: answerline-dev-aimode-monitor
  url: https://artifacts.apis.io/answerline-dev/skills/answerline-dev-aimode-monitor.md
- name: monitor-chatgpt
  slug: answerline-dev-chatgpt-monitor
  url: https://artifacts.apis.io/answerline-dev/skills/answerline-dev-chatgpt-monitor.md
- name: monitor-copilot
  slug: answerline-dev-copilot-monitor
  url: https://artifacts.apis.io/answerline-dev/skills/answerline-dev-copilot-monitor.md
- name: monitor-gemini
  slug: answerline-dev-gemini-monitor
  url: https://artifacts.apis.io/answerline-dev/skills/answerline-dev-gemini-monitor.md
- name: monitor-grok
  slug: answerline-dev-grok-monitor
  url: https://artifacts.apis.io/answerline-dev/skills/answerline-dev-grok-monitor.md
- name: monitor-perplexity
  slug: answerline-dev-perplexity-monitor
  url: https://artifacts.apis.io/answerline-dev/skills/answerline-dev-perplexity-monitor.md
slug: answerline-dev
tags:
- Artificial Intelligence
- Visibility
- Marketing
- Analytics
website: https://answerline.dev/
---
