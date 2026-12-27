---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 1
  name: Toolhouse Agentic Access
  operation_count: 124
  slug: toolhouse-agentic-access
  summary_line: 124 operations · 57 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Toolhouse Workers API (historically the "Agents API") enables HTTP execution of any deployed Toolhouse worker. Workers defined via the Agent Editor or as code are reachable at https://agents.toolh
  name: Toolhouse Workers API
  slug: workers-api
- baseURL: https://agents.toolhouse.ai
  baseurl_source: declared
  description: The Agent Runs API from Toolhouse — 4 operation(s) for agent runs.
  name: Toolhouse Agent Runs API
  phrasing_intents:
  - id: get_user_agent_runs_me_agent_runs_get
    intent: List my agent runs
    question: What agent runs have I run?
  - id: get_user_agent_run_me_agent_runs__run_id__get
    intent: Get one agent run
    question: What happened in one of my agent runs?
  - id: get_user_agent_run_mcp_server_logs_me_agent_runs__run_id__mcp_server_logs_get
    intent: Get an agent run's MCP server logs
    question: Where can I see the MCP server logs for an agent run?
  - id: get_user_agent_run_logs_me_agent_runs__run_id__logs_get
    intent: Get an agent run's agent logs
    question: What did my agent actually do in a run?
  phrasing_ops: 4
  slug: toolhouse-agent-runs-api
- baseURL: https://agents.toolhouse.ai
  baseurl_source: declared
  description: The API Keys API from Toolhouse — 3 operation(s) for api keys.
  name: Toolhouse API Keys API
  phrasing_intents:
  - id: get_api_keys_me_api_keys_get
    intent: List my API keys
    question: Which API keys have I created?
  - id: post_create_api_key_me_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: get_default_api_key_me_api_keys_default_get
    intent: Get my default API key
    question: What is my default API key?
  - id: get_api_key_me_api_keys__api_key_id__get
    intent: Get an API key
    question: How do I look up one API key by ID?
  - id: delete_api_key_me_api_keys__api_key_id__delete
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 5
  slug: toolhouse-api-keys-api
- baseURL: https://agents.toolhouse.ai
  baseurl_source: declared
  description: The Backoffice API from Toolhouse — 15 operation(s) for backoffice.
  name: Toolhouse Backoffice API
  phrasing_intents:
  - id: bo_create_agent_run_from_schedule_backoffice_agent_runs_from_schedule_post
    intent: Run an agent schedule on behalf of a user
    question: How do I kick off an agent schedule for a user from the back office?
  - id: post_create_api_key_backoffice_api_keys_post
    intent: Create an API key for a user
    question: How do I generate a new API key for a user?
  - id: get_user_credits_request_backoffice_users__user_id__credits_get
    intent: Get a user's credit balance
    question: How many credits does a user have left?
  - id: update_user_credits_request_backoffice_users__user_id__monthly_credit_allowance_put
    intent: Change a user's monthly credit allowance
    question: How do I give a user more free credits each month?
  - id: post_reset_credit_allowance_backoffice_users_reset_credit_allowance_post
    intent: Reset all users' credit allowances
    question: How do I give every user a fresh monthly credit allowance?
  - id: proxy_to_customerio_backoffice_events_post
    intent: Forward an event to Customer.io
    question: How do I send a customer event to Customer.io from the back office?
  - id: create_run_backoffice_onboarding_runs_post
    intent: Start an onboarding run
    question: How do I kick off an onboarding run for a new user?
  - id: get_active_schedules_backoffice_schedules_get
    intent: List active agent schedules
    question: Which agent schedules are currently active?
  phrasing_ops: 16
  slug: toolhouse-backoffice-api
- baseURL: https://agents.toolhouse.ai
  baseurl_source: declared
  description: The Logs API from Toolhouse — 2 operation(s) for logs.
  name: Toolhouse Logs API
  phrasing_intents:
  - id: get_user_logs_me_executions_get
    intent: List my execution logs
    question: What did my installed tools execute recently?
  - id: get_user_log_by_id_me_executions__log_id__get
    intent: Get one of my execution logs
    question: How do I read a single execution log?
  phrasing_ops: 2
  slug: toolhouse-logs-api
- baseURL: https://agents.toolhouse.ai
  baseurl_source: declared
  description: The Metrics API from Toolhouse — 4 operation(s) for metrics.
  name: Toolhouse Metrics API
  phrasing_intents:
  - id: get_agent_run_metrics_me_metrics_agent_runs_get
    intent: Get my agent run metrics
    question: How many agent runs have I had in the last 30 days?
  - id: get_agent_run_metrics_summary_me_metrics_agent_runs_summary_get
    intent: Summarize my agent run metrics
    question: What is the total number of agent runs I've made?
  - id: get_agent_run_metrics_volume_me_metrics_agent_runs_volume_get
    intent: Get my agent run volume
    question: How many agent runs have I completed?
  - id: get_agent_run_metrics_agents_me_metrics_agent_runs_agents_get
    intent: List my agent run metrics by agent
    question: Which agent has run the most of my agent runs?
  phrasing_ops: 4
  slug: toolhouse-metrics-api
- baseURL: https://agents.toolhouse.ai
  baseurl_source: declared
  description: The SDK API API from Toolhouse — 20 operation(s) for sdk api.
  name: Toolhouse SDK API
  phrasing_intents:
  - id: get_all_agent_runs_v1_agent_runs_get
    intent: List my agent runs
    question: Which agent runs have I run on Toolhouse?
  - id: create_agent_run_v1_agent_runs_post
    intent: Run an agent chat
    question: How do I start an agent run from a chat?
  - id: get_agent_run_v1_agent_runs__run_id__get
    intent: Get an agent run
    question: What did a specific agent run return?
  - id: put_agent_run_v1_agent_runs__run_id__put
    intent: Send a message to an agent run
    question: How do I send a follow-up message to an agent run?
  - id: get_agent_files_for_service_v1_agents__agent_id__files_get
    intent: List an agent's enabled files
    question: Which files are enabled for an agent?
  - id: get_all_chats_v1_agents_get
    intent: List my chats
    question: What chats have I saved?
  - id: upsert_agent_v1_agents_post
    intent: Save or update a chat
    question: How do I save a chat so I can reuse it?
  - id: get_chat_v1_agents__chat_id__get
    intent: Get a chat
    question: What is in a specific chat?
  phrasing_ops: 30
  slug: toolhouse-sdk-api-api
- baseURL: https://agents.toolhouse.ai
  baseurl_source: declared
  description: The User API API from Toolhouse — 58 operation(s) for user api.
  name: Toolhouse User API
  phrasing_intents:
  - id: get_user_agent_runs_me_agent_runs_get
    intent: List my agent runs
    question: Which agent runs have I done?
  - id: get_user_agent_run_me_agent_runs__run_id__get
    intent: Get one agent run
    question: What happened in a specific agent run?
  - id: get_user_agent_run_mcp_server_logs_me_agent_runs__run_id__mcp_server_logs_get
    intent: Get an agent run's MCP server logs
    question: Where can I see the MCP server logs for an agent run?
  - id: get_user_agent_run_logs_me_agent_runs__run_id__logs_get
    intent: Get an agent run's logs
    question: Can I read the logs of an agent run?
  - id: subscribe_to_agent_me_agents__agent_id__subscribe_post
    intent: Subscribe to a paid agent
    question: How do I pay for and subscribe to a paid agent?
  - id: unsubscribe_from_agent_me_agents__agent_id__unsubscribe_post
    intent: Unsubscribe from a paid agent
    question: How do I stop paying for a paid agent?
  - id: list_agent_subscriptions_me_subscriptions_get
    intent: List my agent subscriptions
    question: Which paid agents am I subscribed to?
  - id: get_agent_subscription_me_subscriptions__agent_id__get
    intent: Get one agent subscription
    question: What are the details of a specific agent subscription?
  phrasing_ops: 78
  slug: toolhouse-user-api-api
artifact_total: 98
collections:
- collection_type: postman
  name: Toolhouse Agent Runs API
  slug: postman-toolhouse-agent-runs-api
- collection_type: postman
  name: Toolhouse Agent Runs API Keys API
  slug: postman-toolhouse-api-keys-api
- collection_type: postman
  name: Toolhouse Agent Runs Backoffice API
  slug: postman-toolhouse-backoffice-api
- collection_type: postman
  name: Toolhouse Agent Runs Logs API
  slug: postman-toolhouse-logs-api
- collection_type: postman
  name: Toolhouse Agent Runs Metrics API
  slug: postman-toolhouse-metrics-api
- collection_type: postman
  name: Toolhouse Agent Runs SDK API API
  slug: postman-toolhouse-sdk-api-api
- collection_type: postman
  name: Toolhouse Agent Runs User API API
  slug: postman-toolhouse-user-api-api
- collection_type: open
  name: Toolhouse Agent Runs API
  slug: open-toolhouse-agent-runs-api
- collection_type: open
  name: Toolhouse Agent Runs API Keys API
  slug: open-toolhouse-api-keys-api
- collection_type: open
  name: Toolhouse Agent Runs Backoffice API
  slug: open-toolhouse-backoffice-api
- collection_type: open
  name: Toolhouse Agent Runs Logs API
  slug: open-toolhouse-logs-api
- collection_type: open
  name: Toolhouse Agent Runs Metrics API
  slug: open-toolhouse-metrics-api
- collection_type: open
  name: Toolhouse Agent Runs SDK API API
  slug: open-toolhouse-sdk-api-api
- collection_type: open
  name: Toolhouse Agent Runs User API API
  slug: open-toolhouse-user-api-api
common:
- group: other
  href: https://artifacts.apis.io/toolhouse/capabilities/toolhouse-capability-edges.yml
  title: Toolhouse Business Capability Map
  type: CapabilityMap
  url: capabilities/toolhouse-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/toolhouse/vendor-facets/toolhouse-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/toolhouse-vendor-facets.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/toolhouse/overview
- group: agent
  href: https://artifacts.apis.io/toolhouse/agentic-access/toolhouse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toolhouse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toolhouse/security/toolhouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolhouse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toolhouse/authentication/toolhouse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toolhouse-authentication.yml
- group: company
  title: Toolhouse Website
  type: Website
  url: https://toolhouse.ai/
- group: docs
  title: Toolhouse Documentation
  type: Documentation
  url: https://docs.toolhouse.ai/toolhouse
- group: company
  title: Toolhouse Blog
  type: Blog
  url: https://toolhouse.ai/blog
- group: commercial
  title: Toolhouse Pricing
  type: Pricing
  url: https://toolhouse.ai/pricing
- group: start
  title: Toolhouse Login
  type: Login
  url: https://app.toolhouse.ai
- group: company
  title: Toolhouse About
  type: About
  url: https://toolhouse.ai/about
- group: build
  title: Toolhouse GitHub
  type: GitHubOrganization
  url: https://github.com/toolhouseai
- group: commercial
  title: Toolhouse Privacy Policy
  type: PrivacyPolicy
  url: https://toolhouse.ai/privacy
- group: commercial
  title: Toolhouse Terms of Service
  type: TermsOfService
  url: https://toolhouse.ai/tos
- group: company
  title: Toolhouse Twitter
  type: Twitter
  url: https://x.com/toolhouseai
- group: company
  title: Toolhouse LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/toolhouseai
- group: operate
  title: Toolhouse Discord
  type: Discord
  url: https://discord.com/invite/xPvyBxhHtu
- group: learn
  title: Toolhouse YouTube
  type: YouTube
  url: https://youtube.com/@toolhouseai
- group: operate
  title: Toolhouse Support
  type: Support
  url: https://help.toolhouse.ai/
- group: operate
  title: Toolhouse Status
  type: StatusPage
  url: https://toolhouse.betteruptime.com/
- group: other
  title: Toolhouse Documentation Sitemap
  type: Sitemap
  url: https://docs.toolhouse.ai/toolhouse/sitemap.md
- group: agent
  title: Toolhouse LLMs.txt
  type: LlmsText
  url: https://docs.toolhouse.ai/toolhouse/llms-full.txt
- group: build
  title: Toolhouse Python SDK
  type: SDKs
  url: https://github.com/toolhouseai/toolhouse-sdk-python
- group: build
  title: Toolhouse TypeScript SDK
  type: SDKs
  url: https://github.com/toolhouseai/toolhouse-sdk-typescript
- group: build
  title: Toolhouse Client (JavaScript)
  type: SDKs
  url: https://github.com/toolhouseai/client
- group: build
  title: Toolhouse MCP Server
  type: Integrations
  url: https://github.com/toolhouseai/toolhouse-mcp
- group: other
  title: MCP Distributed
  type: OpenSource
  url: https://github.com/toolhouseai/mcp-distributed
- group: build
  title: Toolhouse n8n Integration
  type: Integrations
  url: https://github.com/toolhouseai/n8n-nodes-toolhouse
- group: build
  title: Toolhouse Examples
  type: SampleApplications
  url: https://github.com/toolhouseai/toolhouse-examples
- group: build
  title: Fastlane Demo
  type: SampleApplication
  url: https://github.com/toolhouseai/fastlane-demo
- group: build
  title: Toolhouse Assessment
  type: Tools
  url: https://github.com/toolhouseai/toolhouse-assessment
- group: build
  title: Toolhouse Teleprompter
  type: SampleApplication
  url: https://github.com/toolhouseai/toolhouse-teleprompter
- group: build
  title: Toolhouse Agentic Labs
  type: SampleApplication
  url: https://github.com/toolhouseai/toolhouse-agenticlabs
- group: docs
  title: Toolhouse Workers API Documentation
  type: Documentation
  url: https://docs.toolhouse.ai/toolhouse/developers/workers-api
- group: auth
  title: Toolhouse Authentication Documentation
  type: Authentication
  url: https://docs.toolhouse.ai/toolhouse/developers/authentication
- group: operate
  title: Toolhouse Changelog (August 2025)
  type: ChangeLog
  url: https://toolhouse.ai/blog/toolhouse-changelog-august-2025
- group: other
  title: Introducing MCP Discovery
  type: Article
  url: https://toolhouse.ai/blog/introducing-mcp-discovery-effortless-agent-superpowers-in-toolhouse
- group: other
  title: Toolhouse RAG Announcement
  type: Article
  url: https://toolhouse.ai/blog/introducing-toolhouse-rag-free-yourself-from-rag-complexity
- group: other
  title: Toolhouse Zapier Integration Announcement
  type: Article
  url: https://toolhouse.ai/blog/connect-toolhouse-agents-to-zapier-in-minutes
- group: other
  title: Now Running On Together AI Models
  type: Article
  url: https://toolhouse.ai/blog/now-running-on-together-ai-models
- group: commercial
  href: https://artifacts.apis.io/toolhouse/plans/toolhouse-plans-pricing.yml
  title: Toolhouse Plans And Pricing
  type: Plans
  url: plans/toolhouse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toolhouse/rate-limits/toolhouse-rate-limits.yml
  title: Toolhouse Rate Limits
  type: RateLimits
  url: rate-limits/toolhouse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toolhouse/finops/toolhouse-finops.yml
  title: Toolhouse FinOps
  type: FinOps
  url: finops/toolhouse-finops.yml
- group: design
  href: https://artifacts.apis.io/toolhouse/json-ld/toolhouse-context.jsonld
  title: Toolhouse JSON-LD Context
  type: JSONLD
  url: json-ld/toolhouse-context.jsonld
- group: docs
  href: https://artifacts.apis.io/toolhouse/json-schema/toolhouse-agent-schema.json
  title: Toolhouse Agent Schema
  type: JSONSchema
  url: json-schema/toolhouse-agent-schema.json
- group: design
  href: https://artifacts.apis.io/toolhouse/json-structure/toolhouse-agent-structure.json
  title: Toolhouse Agent Structure
  type: JSONStructure
  url: json-structure/toolhouse-agent-structure.json
- group: design
  href: https://artifacts.apis.io/toolhouse/rules/toolhouse-rules.yml
  title: Toolhouse Spectral Rules
  type: SpectralRules
  url: rules/toolhouse-rules.yml
- group: design
  href: https://artifacts.apis.io/toolhouse/vocabulary/toolhouse-vocabulary.yml
  title: Toolhouse Vocabulary
  type: Vocabulary
  url: vocabulary/toolhouse-vocabulary.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/toolhouseai/toolhouse-mcp
- group: commercial
  href: https://artifacts.apis.io/toolhouse/terms/toolhouse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/toolhouse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/toolhouse/privacy/toolhouse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/toolhouse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/toolhouse/eligibility/toolhouse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/toolhouse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/toolhouse/ai-preferences/toolhouse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/toolhouse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/toolhouse/data-license/toolhouse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/toolhouse-data-license.yml
created: '2026-03-26'
description: 'Toolhouse is a Backend-as-a-Service platform for building, deploying, and managing "AI workers" (Toolhouse''s current product noun, used interchangeably with "AI agents"). The homepage frames the value proposition as "Turn your AI chats into affordable and reliable AI workers that do work while you''re busy," and the docs define a worker as "a system that carries out a task with three components: a trigger, a process that may include specialized skills, and tools or systems it can connect to." Builders describe a task in plain language in the Agent Editor and ship a worker to production; developers can do the same programmatically via SDKs. Every worker is automatically wired into Toolhouse''s pre-integrated capabilities, including web and social media search, scraping, Toolhouse RAG, persistent memory, the Virtual Computer code-execution sandbox, image generation/editing and vision, document parsing, file download, and MCP Discovery for connecting to thousands of MCP servers
  at runtime. The platform exposes a Workers API (agents.toolhouse.ai) for invoking deployed workers over REST with text and NDJSON streaming and stateful conversation continuity (X-Toolhouse-Run-ID), a Platform API for full worker and run lifecycle management, scheduling (10-minute minimum cadence), metrics, monetization, and integrations, plus no-code workflow integration through Zapier and Toolhouse n8n Nodes. Toolhouse runs on a broad model substrate including OpenAI, Anthropic, Together AI, Groq, and NVIDIA model offerings. The current public pricing surface is Business ($500/mo, 25,000 credits, 50 workers), Business Max ($1,200/mo, 80,000 credits, 500 workers), and custom Enterprise — all plans include "free unlimited tokens" and a 14-day free trial. Toolhouse reports 7,000+ teams on the platform and 40+ integrations and is backed by NextGenerationEU funding.'
examples:
- key_count: 4
  name: Toolhouse List Agents Example
  slug: toolhouse-list-agents-example
- key_count: 4
  name: Toolhouse Upsert Agent Example
  slug: toolhouse-upsert-agent-example
features:
- name: AI Worker Deployment from a Prompt (Agent Editor)
- name: Agent Studio (v2)
- name: Workers API (REST + Streaming + NDJSON)
- name: Stateful Conversational Memory (X-Toolhouse-Run-ID)
- name: Attachments via URL or Base64 (10 MB max)
- name: MCP Discovery
- name: MCP Server Integration
- name: Toolhouse RAG
- name: Skills and Knowledge (Templates, Guidelines, Reference)
- name: Virtual Computer (Python Sandbox)
- name: Browser Automation
- name: Web and Social Media Search
- name: Image Generation, Editing, and Vision
- name: Document Parser
- name: File Download
- name: Memory
- name: Scheduled Worker Runs (cron, 10-minute floor)
- name: Worker Email Inbox
- name: Worker Run Logs (incl. MCP Server Logs)
- name: Worker Run Metrics And Volume Reporting
- name: API Key Management
- name: Organizations
- name: Agent Subscriptions, Monetization, and Transfer
- name: Streaming Responses (Text + NDJSON)
- name: Free Unlimited Tokens On All Plans
finops:
- has_sources: false
  method: generated
  name: Toolhouse Finops
  primary_unit: credit
  service_category: API
  slug: toolhouse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toolhouse.png
integrations:
- name: OpenAI
- name: Anthropic Claude
- name: Together AI
- name: Groq
- name: NVIDIA (Llama 3.1 Nemotron 70B)
- name: Tavily (Official Partner)
- name: Vercel AI SDK
- name: LlamaIndex
- name: n8n (Toolhouse n8n Nodes)
- name: Zapier
- name: Supabase
- name: Lovable
- name: GitHub
- name: GitLab
- name: Bitbucket
- name: Stripe
- name: Square
- name: QuickBooks
- name: Salesforce
- name: HubSpot
- name: Microsoft Dynamics 365
- name: Google Workspace (Sheets, Docs, Drive)
- name: Microsoft Teams
- name: Slack
- name: Discord
- name: Notion
- name: MCP Clients (via MCP Server and MCP Discovery)
json_schemas:
- name: Toolhouse Agent
  property_count: 16
  slug: toolhouse-agent
json_structures:
- name: Toolhouse Agent Structure
  property_count: 0
  slug: toolhouse-agent-structure
jsonld:
- class_count: 0
  name: Toolhouse Context
  property_count: 12
  slug: toolhouse-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Toolhouse
nav: Providers
network: true
overview: 'Toolhouse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent Runs API, API Keys API, Backoffice API, and 5 more. Tagged areas include Agent Infrastructure, AI Agents, AI Workers, Backend-as-a-Service, and MCP.


  The Toolhouse catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Toolhouse''s developer surface includes authentication, documentation, engineering blog, pricing, YouTube channel, support, tooling, and 48 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 10
  name: Toolhouse Rate Limits
  slug: toolhouse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Toolhouse — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: toolhouse-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Toolhouse API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 6
  slug: toolhouse-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.95
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 58.3
    developer_ergonomics: 45.3
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/toolhouse/toolhouse-2026-08-17T082402.png
security:
- kind: authentication
  name: Toolhouse Authentication
  slug: toolhouse-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Toolhouse Domain Security
  slug: toolhouse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toolhouse
tags:
- Agent Infrastructure
- AI Agents
- AI Workers
- Backend-as-a-Service
- MCP
- MCP Discovery
- RAG
- Tools
- Workers API
use_cases:
- name: AI Worker Backend-as-a-Service
- name: Deal Analysis and Market Research Automation
- name: Document Processing (Policy Abstraction, Summarization, Query)
- name: Knowledge Assistants For Policy and Business Data
- name: Lead Generation and Outbound Automation (SMS, Cold Calling, Inbound)
- name: Marketing and Content Creation (Listings, Copy, Image Generation)
- name: Automated Worker Scheduling
- name: Tool-Augmented LLM Pipelines
- name: Agent Studio Chat
- name: MCP Client Integration
- name: Production Worker Deployment
website: https://toolhouse.ai/
---
