---
access_model:
  confidence: high
  label: Self-serve signup, pay-as-you-go, free tier
  onboarding: self-serve
  pricing: unknown
  public: true
  source:
  - https://docs.parallel.ai/getting-started/pricing
  - https://parallel.ai/pricing
  - https://docs.parallel.ai/integrations/mcp/search-mcp
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Parallel Agentic Access
  operation_count: 36
  slug: parallel-agentic-access
  summary_line: 36 operations · 18 acting
api_count: 11
apis:
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: The Chat API provides a programmatic chat-style text generation interface. It accepts a sequence of messages and returns model responses. Intended for assistant-like interactions and evaluation. Strea
  name: Parallel Chat API (Beta) API
  phrasing_intents:
  - id: chat_completions_v1beta_chat_completions_post
    intent: Get chat completions
    question: How do I get a chat response from a model given a conversation?
  phrasing_ops: 1
  slug: parallel-ai-chat-api-beta-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: Extract returns excerpts or full content from one or more URLs. Inputs are a list of URLs and an optional search objective and keyword queries. The returned excerpts or full content is formatted as ma
  name: Parallel Extract API
  phrasing_intents:
  - id: extract_v1_extract_post
    intent: Extract content from web URLs
    question: How do I pull the main content out of a batch of web pages?
  phrasing_ops: 1
  slug: parallel-ai-extract-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: The FindAll API discovers and evaluates entities that match complex criteria from natural language objectives. Submit a high-level goal and the service automatically generates structured match conditi
  name: Parallel Find All API
  phrasing_intents:
  - id: findall_entity_search_v1beta_findall_entity_search_post
    intent: Search entities by natural language objective
    question: How do I find companies that match a natural language objective in a few seconds?
  - id: ingest_findall_run_v1beta_findall_ingest_post
    intent: Generate a FindAll spec from a natural language objective
    question: Can I turn a search objective into a structured FindAll spec?
  - id: findall_runs_v1_v1beta_findall_runs_post
    intent: Start a FindAll run
    question: How do I start a FindAll run to find companies matching certain conditions?
  - id: findall_runs_v1_get_v1beta_findall_runs__findall_id__get
    intent: Check a FindAll run's status
    question: Has my FindAll run finished yet?
  - id: cancel_findall_run_v1beta_findall_runs__findall_id__cancel_post
    intent: Cancel a FindAll run
    question: Can I stop a FindAll run that is still running?
  - id: enrich_findall_run_v1beta_findall_runs__findall_id__enrich_post
    intent: Add enrichment to a FindAll run
    question: Can I enrich the results of a FindAll run with more data?
  - id: get_findall_events_v1beta_findall_runs__findall_id__events_get
    intent: Stream events from a FindAll run
    question: Can I get live event updates from a FindAll run?
  - id: extend_findall_run_v1beta_findall_runs__findall_id__extend_post
    intent: Extend a FindAll run's match limit
    question: Can I find more matches in a FindAll run after it has started?
  phrasing_ops: 10
  slug: parallel-ai-findall-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: The Memory API retrieves and manages memories created by Tasks, Monitors, and FindAll runs. Memories can be personal or isolated with a `memory_scope_key`.
  name: Parallel Memory API
  phrasing_intents:
  - id: clear_memory_v1beta_memory_clear_post
    intent: Clear all entries from a memory scope
    question: How do I wipe every entry out of a memory scope without deleting the tasks or monitors behind it?
  - id: evict_memory_source_v1beta_memory_evict_post
    intent: Evict a task, monitor or FindAll run from memory
    question: How do I remove a monitor run from my memory without deleting the monitor?
  - id: retrieve_memory_v1beta_memory_retrieve_post
    intent: Retrieve recent or relevant runs from memory
    question: What did my agents remember most recently?
  phrasing_ops: 3
  slug: parallel-ai-memory-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: The Monitor API watches the web for material changes on a fixed frequency. Each monitor runs once on creation and then on its configured schedule, emitting events when meaningful changes are detected.
  name: Parallel Monitor API
  phrasing_intents:
  - id: create_monitor_v1_monitors_post
    intent: Create a web content monitor
    question: How do I monitor a search query for material changes?
  - id: list_monitors_v1_monitors_get
    intent: List web content monitors
    question: Which web content monitors am I running?
  - id: monitor_stats_v1_monitors_stats_get
    intent: Count my web content monitors
    question: How many of my web content monitors are in each status?
  - id: retrieve_monitor_v1_monitors__monitor_id__get
    intent: Get a web content monitor
    question: What frequency and webhook does a specific monitor have?
  - id: cancel_monitor_v1_monitors__monitor_id__cancel_post
    intent: Cancel a web content monitor
    question: How do I permanently stop a monitor from running?
  - id: list_monitor_events_v1_monitors__monitor_id__events_get
    intent: List a monitor's events
    question: What material changes did a monitor detect in its latest run?
  - id: trigger_monitor_run_v1_monitors__monitor_id__trigger_post
    intent: Run a monitor immediately
    question: Can I trigger a monitor run outside its normal schedule?
  - id: update_monitor_v1_monitors__monitor_id__update_post
    intent: Update a web content monitor
    question: How do I change the frequency of an existing monitor?
  phrasing_ops: 8
  slug: parallel-ai-monitor-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: An OpenAI-Responses-compatible interface for answers grounded in live web research, with URL citations. Point any Responses-API client — the OpenAI Python SDK, OpenAI TypeScript SDK, the Agents SDK, o
  name: Parallel Responses API
  phrasing_intents:
  - id: create_response_v1_responses_post
    intent: Generate an AI response with web research and citations
    question: Can Parallel research the web to answer a factual question and cite sources?
  phrasing_ops: 1
  slug: parallel-ai-responses-api-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: Search returns ranked URLs with extended excerpts suitable for LLM consumption. Inputs are a natural-language objective and optional keyword queries. Source policies allow including or excluding speci
  name: Parallel Search API
  phrasing_intents:
  - id: v1_search_v1_search_post
    intent: Search the web for an objective
    question: How do I search the web for a given objective?
  phrasing_ops: 1
  slug: parallel-ai-search-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: 'Decisions grounded in the live web: answer typed questions (predicates, choices and scores) using current web evidence with citations (POST /v1/decisions).'
  name: Parallel Decisions API
  phrasing_intents:
  - id: grounded_decisions_v1_decisions_post
    intent: Answer questions with web evidence
    question: Can I get answers to my questions grounded in current web evidence?
  phrasing_ops: 1
  slug: parallel-ai-decisions-api
- baseURL: https://api.parallel.ai/account
  baseurl_source: declared
  description: Application management endpoints
  name: Parallel Apps API
  phrasing_intents:
  - id: list_apps_service_v1_apps_get
    intent: List my organization's apps
    question: Which apps does my organization have?
  - id: create_app_service_v1_apps_post
    intent: Create an app
    question: How do I create a new app?
  - id: delete_app_service_v1_apps__app_id__delete
    intent: Delete an app
    question: How do I delete an app?
  phrasing_ops: 3
  slug: parallel-ai-apps-api
- baseURL: https://api.parallel.ai/account
  baseurl_source: declared
  description: Organization balance endpoints
  name: Parallel Balance API
  phrasing_intents:
  - id: get_balance_service_v1_balance_get
    intent: Check the prepaid credit balance
    question: How much prepaid credit is left on my account?
  - id: add_balance_service_v1_balance_add_post
    intent: Charge and add to the prepaid credit balance
    question: How do I add more prepaid credit to my account?
  phrasing_ops: 2
  slug: parallel-ai-balance-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: 'Image Search returns ranked images from the web. Inputs are keyword queries and an optional natural-language objective. `fast`: lowest latency and cost. `advanced` (default): slower, with higher-quali'
  name: Parallel Image Search API
  phrasing_intents:
  - id: image_search_v1_images_search_post
    intent: Search the web for images
    question: How do I find images of a product or scene described in plain language?
  phrasing_ops: 1
  slug: parallel-ai-image-search-api
- baseURL: https://api.parallel.ai/account
  baseurl_source: declared
  description: API key management endpoints
  name: Parallel Keys API
  phrasing_intents:
  - id: create_key_service_v1_apps__app_id__keys_post
    intent: Create an API key for an app
    question: How do I generate a new API key for my app?
  - id: delete_key_service_v1_apps__app_id__keys__api_key_id__delete
    intent: Delete an API key from an app
    question: How do I revoke an API key from my app?
  phrasing_ops: 2
  slug: parallel-ai-keys-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: 'Place Search finds places such as restaurants, shops and attractions near a location. Inputs are a query, and a location name or coordinates. `fast`: lowest latency, with fewer results. `advanced` (de'
  name: Parallel Place Search API
  phrasing_intents:
  - id: place_search_v1_places_search_post
    intent: Search places near a location
    question: How do I find restaurants or shops near a city or address?
  phrasing_ops: 1
  slug: parallel-ai-place-search-api
- baseURL: https://api.parallel.ai/account
  baseurl_source: declared
  description: Organization usage endpoints
  name: Parallel Usage API
  phrasing_intents:
  - id: get_usage_service_v1_usage_get
    intent: Get billed usage over a date range
    question: How much did my organization spend on Parallel over the last month?
  phrasing_ops: 1
  slug: parallel-ai-usage-api
- baseURL: https://api.parallel.ai
  baseurl_source: declared
  description: The Task API executes web research and extraction tasks. Clients submit a natural-language objective with an optional input schema; the service plans retrieval, fetches relevant URLs, and returns outp
  name: Parallel Tasks API
  phrasing_intents:
  - id: tasks_taskgroups_post_v1_tasks_groups_post
    intent: Create a task group
    question: How do I group several task runs together so I can track them as one unit?
  - id: tasks_taskgroups_get_v1_tasks_groups__taskgroup_id__get
    intent: Get a task group's aggregated status
    question: What is the overall status of every run in a task group?
  - id: tasks_sessions_events_get_v1_tasks_groups__taskgroup_id__events_get
    intent: Stream events from a task group
    question: How do I watch status updates and run completions for a task group in real time?
  - id: tasks_taskgroups_runs_post_v1_tasks_groups__taskgroup_id__runs_post
    intent: Add runs to a task group
    question: How do I kick off several task runs inside an existing task group?
  - id: tasks_taskgroups_runs_get_v1_tasks_groups__taskgroup_id__runs_get
    intent: List runs in a task group
    question: Which individual task runs belong to a task group?
  - id: tasks_taskgroups_runs_id_get_v1_tasks_groups__taskgroup_id__runs__run_id__get
    intent: Get a run in a task group
    question: What is the status of one specific run inside a task group?
  - id: tasks_runs_post_v1_tasks_runs_post
    intent: Start a task run
    question: How do I kick off a single task run against a processor?
  - id: tasks_runs_get_v1_tasks_runs__run_id__get
    intent: Get a task run's status
    question: Has my task run finished yet?
  phrasing_ops: 12
  slug: parallel-ai-tasks-api
artifact_total: 89
asyncapis:
- description: ''
  name: Parallel Webhooks
  slug: parallel-webhooks
collections:
- collection_type: postman
  name: Parallel Chat API (Beta) Chat API (Beta) Chat API (Beta) API
  slug: postman-parallel-chat-api-beta-api
- collection_type: postman
  name: Parallel Chat API (Beta) Chat API (Beta) Extract API
  slug: postman-parallel-extract-api
- collection_type: postman
  name: Parallel Chat API (Beta) Chat API (Beta) FindAll API
  slug: postman-parallel-findall-api
- collection_type: postman
  name: Parallel Chat API (Beta) Chat API (Beta) Monitor API
  slug: postman-parallel-monitor-api
- collection_type: postman
  name: Parallel Chat API (Beta) Chat API (Beta) Search API
  slug: postman-parallel-search-api
- collection_type: postman
  name: Parallel Chat API (Beta) Chat API (Beta) Tasks API
  slug: postman-parallel-tasks-api
- collection_type: open
  name: Parallel Chat API (Beta) Chat API (Beta) Chat API (Beta) API
  slug: open-parallel-chat-api-beta-api
- collection_type: open
  name: Parallel Chat API (Beta) Chat API (Beta) Extract API
  slug: open-parallel-extract-api
- collection_type: open
  name: Parallel Chat API (Beta) Chat API (Beta) FindAll API
  slug: open-parallel-findall-api
- collection_type: open
  name: Parallel Chat API (Beta) Chat API (Beta) Monitor API
  slug: open-parallel-monitor-api
- collection_type: open
  name: Parallel Chat API (Beta) Chat API (Beta) Search API
  slug: open-parallel-search-api
- collection_type: open
  name: Parallel Chat API (Beta) Chat API (Beta) Tasks API
  slug: open-parallel-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/parallel-ai/finops/parallel-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/parallel-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/rules/parallel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/parallel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/json-ld/parallel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parallel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/parallel-ai/vocabulary/parallel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parallel-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/data-model/parallel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parallel-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/conventions/parallel-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/parallel-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/conventions/parallel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parallel-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/errors/parallel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parallel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/conformance/parallel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parallel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parallel-ai/llms/parallel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallel-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/parallel-ai/hosts/parallel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parallel-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/parallel-ai/integrations/parallel-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/parallel-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parallel-ai/vendors/parallel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parallel-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parallel-ai/security/parallel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallel-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/parallel-ai/capabilities/parallel-ai-capability-edges.yml
  title: Parallel Business Capability Map
  type: CapabilityMap
  url: capabilities/parallel-ai-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.parallel.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parallel.ai/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parallel.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parallel.ai/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.parallel.ai/getting-started/pricing
- group: company
  title: ''
  type: Blog
  url: https://parallel.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parallel-web
- group: start
  title: ''
  type: SignUp
  url: https://platform.parallel.ai
- group: operate
  title: ''
  type: Support
  url: https://docs.parallel.ai/resources/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parallel.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parallel.ai/privacy-policy
- group: operate
  href: https://artifacts.apis.io/parallel-ai/changelog/parallel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parallel-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parallel.ai/
- group: operate
  href: https://artifacts.apis.io/parallel-ai/lifecycle/parallel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/parallel-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/parallel-ai/authentication/parallel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parallel-authentication.yml
- group: build
  href: https://artifacts.apis.io/parallel-ai/packages/parallel-packages.yml
  title: ''
  type: Packages
  url: packages/parallel-packages.yml
- group: build
  href: https://artifacts.apis.io/parallel-ai/packages/parallel-packages.yml
  title: ''
  type: SDKs
  url: packages/parallel-packages.yml
- group: build
  href: https://artifacts.apis.io/parallel-ai/cli/parallel-cli.yml
  title: ''
  type: CLI
  url: cli/parallel-cli.yml
- group: agent
  href: https://artifacts.apis.io/parallel-ai/mcp/parallel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parallel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parallel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/parallel-ai/llms/parallel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallel-llms.txt
- group: other
  href: https://artifacts.apis.io/parallel-ai/overlays/parallel-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/parallel-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/parallel-ai/well-known/parallel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parallel-well-known.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/conformance/parallel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parallel-conformance.yml
- group: auth
  href: https://artifacts.apis.io/parallel-ai/security/parallel-trust-center.yml
  title: ''
  type: Compliance
  url: security/parallel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parallel-ai/security/parallel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parallel-trust-center.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/errors/parallel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parallel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/lifecycle/parallel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parallel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/conventions/parallel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parallel-conventions.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/data-model/parallel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parallel-data-model.yml
- group: operate
  href: https://artifacts.apis.io/parallel-ai/rate-limits/parallel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parallel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/parallel-ai/asyncapi/parallel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parallel-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/parallel-ai/security/parallel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallel-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/parallel-ai/agentic-access/parallel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parallel-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/parallel-ai/a2a/parallel-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/parallel-a2a.yml
- group: build
  href: https://artifacts.apis.io/parallel-ai/mcp/parallel-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/parallel-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/parallel-ai/plans/parallel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parallel-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/parallel-ai/scopes/parallel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parallel-scopes.yml
- group: start
  href: https://artifacts.apis.io/parallel-ai/sandbox/parallel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/parallel-sandbox.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:partnerships@parallel.ai
- group: company
  title: ''
  type: Website
  url: https://parallel.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.parallel.ai/resources/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://parallel.ai/press
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.parallel.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:support@parallel.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parallel-web/about/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@parallelwebsystems
- group: commercial
  href: https://artifacts.apis.io/parallel-ai/terms/parallel-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parallel-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parallel-ai/privacy/parallel-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parallel-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parallel-ai/compliance/parallel-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/parallel-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/parallel-ai/eligibility/parallel-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parallel-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/parallel-ai/data-license/parallel-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parallel-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://parallel.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.parallel.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.parallel.ai/.well-known/skills/index.json
created: '2026-07-17'
description: 'Parallel Web Systems builds web APIs purpose-built for AI agents: a high-accuracy Search API, an Extract API that turns URLs into clean LLM-ready markdown, a Task/Deep Research API with tiered processors (lite through ultra), FindAll for natural-language entity discovery and enrichment, a Monitor API for scheduled web-change tracking, an OpenAI-compatible Responses and Chat Completions pair, and a Memory API that lets agents reuse past research. The platform is API-key authenticated over https://api.parallel.ai, ships official Python and TypeScript SDKs and a CLI, emits Standard Webhooks and SSE event streams, and is SOC 2 Type I/II certified. Its agent surface is unusually complete: an anonymous hosted MCP server whose tools are publicly introspectable, an OAuth-gated Task MCP server, a conformant A2A agent card backed by a live /a2a endpoint, provider-published Agent Skills with a discovery document, an llms.txt, and markdown twins of every documentation page. Pricing is
  pay-as-you-go per request per product. Originally surfaced as a Kleiner Perkins portfolio company and enriched from Parallel''s public developer surface.'
finops:
- has_sources: true
  method: derived
  name: Parallel Finops
  primary_unit: 1,000 requests
  service_category: ''
  slug: parallel-ai-finops
  template: false
image: https://cdn.sanity.io/images/5hzduz3y/production/3e8afb3fd62096a800a8135910fdc375971e17ba-3600x1890.jpg?w=1200&h=630&fit=crop
json_schemas:
- name: AddBalanceRequest
  property_count: 2
  slug: parallel-ai-add-balance-request
- name: BalanceResponse
  property_count: 4
  slug: parallel-ai-balance-response
- name: ChatCompletionRequest
  property_count: 11
  slug: parallel-ai-chat-completion-request
- name: ChatCompletionResponseChunk
  property_count: 12
  slug: parallel-ai-chat-completion-response-chunk
- name: ChatCompletion
  property_count: 11
  slug: parallel-ai-chat-completion
- name: CreateApiKeyRequestModel
  property_count: 2
  slug: parallel-ai-create-api-key-request-model
- name: CreateKeyResponse
  property_count: 10
  slug: parallel-ai-create-key-response
- name: CreateMonitorRequest
  property_count: 7
  slug: parallel-ai-create-monitor-request
- name: FindAllCandidateMatchStatusEvent
  property_count: 4
  slug: parallel-ai-find-all-candidate-match-status-event
- name: FindAllRunInput
  property_count: 9
  slug: parallel-ai-find-all-run-input
- name: FindAllRunResult
  property_count: 3
  slug: parallel-ai-find-all-run-result
- name: FindAllRun
  property_count: 6
  slug: parallel-ai-find-all-run
- name: FindAllSchema
  property_count: 6
  slug: parallel-ai-find-all-schema
- name: FindAllSchemaUpdatedEvent
  property_count: 4
  slug: parallel-ai-find-all-schema-updated-event
- name: GetAppsForOrgResponseModel
  property_count: 1
  slug: parallel-ai-get-apps-for-org-response-model
- name: Decision request
  property_count: 4
  slug: parallel-ai-grounded-decision-request
- name: Decision response
  property_count: 5
  slug: parallel-ai-grounded-decision-response
- name: ImageSearchRequest
  property_count: 6
  slug: parallel-ai-image-search-request
- name: ImageSearchResponse
  property_count: 5
  slug: parallel-ai-image-search-response
- name: MemoryClearRequest
  property_count: 1
  slug: parallel-ai-memory-clear-request
- name: MemoryEvictRequest
  property_count: 3
  slug: parallel-ai-memory-evict-request
- name: MemoryRetrieveRequest
  property_count: 5
  slug: parallel-ai-memory-retrieve-request
- name: MemoryRetrieveResponse
  property_count: 1
  slug: parallel-ai-memory-retrieve-response
- name: MonitorResponse
  property_count: 11
  slug: parallel-ai-monitor-response
- name: MonitorStatsResponse
  property_count: 2
  slug: parallel-ai-monitor-stats-response
- name: PaginatedMonitorEvents
  property_count: 3
  slug: parallel-ai-paginated-monitor-events
- name: PaginatedMonitorResponse
  property_count: 2
  slug: parallel-ai-paginated-monitor-response
- name: PlaceSearchRequest
  property_count: 10
  slug: parallel-ai-place-search-request
- name: PlaceSearchResponse
  property_count: 5
  slug: parallel-ai-place-search-response
- name: ResponseCreateRequest
  property_count: 9
  slug: parallel-ai-response-create-request
- name: Response
  property_count: 33
  slug: parallel-ai-response
- name: ResponseStreamEvent
  property_count: 0
  slug: parallel-ai-response-stream-event
- name: TaskGroupResponse
  property_count: 4
  slug: parallel-ai-task-group-response
- name: TaskGroupRunResponse
  property_count: 4
  slug: parallel-ai-task-group-run-response
- name: TaskRunEvent
  property_count: 5
  slug: parallel-ai-task-run-event
- name: TaskRunInput
  property_count: 11
  slug: parallel-ai-task-run-input
- name: TaskRunProgressMessageEvent
  property_count: 3
  slug: parallel-ai-task-run-progress-message-event
- name: TaskRun
  property_count: 11
  slug: parallel-ai-task-run
- name: UpdateMonitorRequest
  property_count: 5
  slug: parallel-ai-update-monitor-request
- name: UsageResponse
  property_count: 1
  slug: parallel-ai-usage-response
- name: V1ExtractRequest
  property_count: 7
  slug: parallel-ai-v1-extract-request
- name: V1ExtractResponse
  property_count: 6
  slug: parallel-ai-v1-extract-response
- name: V1SearchRequest
  property_count: 7
  slug: parallel-ai-v1-search-request
- name: V1SearchResponse
  property_count: 5
  slug: parallel-ai-v1-search-response
jsonld:
- class_count: 120
  name: Parallel Ai Context
  property_count: 207
  slug: parallel-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.parallel.ai.
  name: Parallel MCP Server
  slug: parallel-mcp-yml
modified: '2026-11-17'
name: Parallel
nav: Providers
network: true
overview: 'Parallel publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Chat API (Beta) API, Extract API, Find All API, and 12 more. Tagged areas include Company, Artificial Intelligence, Web Search, Agents, and Deep Research.


  The Parallel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Parallel''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, support, and 63 more developer resources.'
plans:
- name: Parallel Price Estimates
  plan_count: 0
  slug: parallel-ai-price-estimates
- name: Parallel Plans Pricing
  plan_count: 10
  slug: parallel-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 10
  name: Parallel Rate Limits
  slug: parallel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Parallel API Rules
  rule_count: 68
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 18
  slug: parallel-ai-rules
scopes:
- name: Parallel Scopes
  scope_count: 1
  slug: parallel-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 75.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.19
  coverage:
    artifact_dirs: 50
    catalog_earned: 91.6
    catalog_earned_first_party: 12.0
    catalog_gap: 23.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 84.7
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 76.7
    discoverability: 91.7
    operational_transparency: 76.2
  previous_composite: 75.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parallel-ai/parallel-2026-08-17T124455.png
security:
- kind: authentication
  name: Parallel Authentication
  slug: parallel-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Parallel Domain Security
  slug: parallel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: domain-security
  name: Parallel Domain Security
  slug: parallel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parallel Trust Center
  slug: parallel-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II
skill_count: 4
skills:
- name: deep-research-task
  slug: parallel-deep-research
  url: https://artifacts.apis.io/parallel-ai/skills/parallel-deep-research.md
- name: parallel
  slug: parallel-published-skill
  url: https://artifacts.apis.io/parallel-ai/skills/parallel-published-skill.md
- name: search-and-extract
  slug: parallel-search-and-extract
  url: https://artifacts.apis.io/parallel-ai/skills/parallel-search-and-extract.md
- name: web-monitor
  slug: parallel-web-monitor
  url: https://artifacts.apis.io/parallel-ai/skills/parallel-web-monitor.md
slug: parallel-ai
tags:
- Company
- Artificial Intelligence
- Web Search
- Agents
- Deep Research
- Web Extraction
- Data Enrichment
- Web Monitoring
- LLM Tools
- A2A
- AI Agents
- MCP
- Agent Skills
- Content Extraction
- Entity Resolution
website: https://parallel.ai/
---
