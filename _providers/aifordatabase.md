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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Send natural-language messages and receive AI-generated SQL and insights
  name: AI for Database Chat API
  phrasing_intents:
  - id: sendChatMessage
    intent: Ask a database question in plain language
    question: Can my agent ask a database a question in plain English?
  phrasing_ops: 1
  slug: aifordatabase-chat-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Manage database connections, schemas, annotations, and execute SQL queries
  name: AI for Database Connections API
  phrasing_intents:
  - id: listConnections
    intent: List database connections
    question: Which database connections do I have access to?
  - id: createConnection
    intent: Create a database connection
    question: How do I add a new database connection?
  - id: getConnection
    intent: Get a database connection
    question: What host and port does a particular connection use?
  - id: updateConnection
    intent: Update a database connection
    question: Can I change the host or port of an existing connection?
  - id: deleteConnection
    intent: Delete a database connection
    question: How do I remove a database connection?
  - id: testConnection
    intent: Test a database connection
    question: How do I check that a connection can actually reach the database?
  - id: getConnectionSchema
    intent: Get a connection's cached schema
    question: What tables and columns does a connection's cached schema show?
  - id: introspectConnectionSchema
    intent: Re-introspect a connection's schema
    question: How do I refresh the cached schema of a connection from the live database?
  phrasing_ops: 15
  slug: aifordatabase-connections-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Manage chat conversation history
  name: AI for Database Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List chat conversations
    question: Which chat conversations exist in my organization?
  - id: createConversation
    intent: Start a new chat conversation
    question: How do I start a new chat conversation with the AI agent?
  - id: getConversation
    intent: Get a chat conversation
    question: What messages are in a particular conversation?
  - id: updateConversation
    intent: Rename a chat conversation
    question: Can I rename an existing conversation?
  - id: deleteConversation
    intent: Delete a chat conversation
    question: How do I delete a conversation and its messages?
  - id: listConversationMessages
    intent: List messages in a conversation
    question: What did the AI and I say in a conversation?
  phrasing_ops: 6
  slug: aifordatabase-conversations-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Create and manage dashboards and their widgets
  name: AI for Database Dashboards API
  phrasing_intents:
  - id: listDashboards
    intent: List organization dashboards
    question: Which dashboards exist in my organization?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard for my data?
  - id: getDashboard
    intent: Get a dashboard and its widgets
    question: What widgets are on a particular dashboard?
  - id: updateDashboard
    intent: Rename or reconfigure a dashboard
    question: Can I rename an existing dashboard?
  - id: deleteDashboard
    intent: Delete a dashboard and its widgets
    question: How do I delete a dashboard I no longer need?
  - id: listWidgets
    intent: List the widgets on a dashboard
    question: What widgets are on a dashboard, in order?
  - id: createWidget
    intent: Add a widget to a dashboard
    question: How do I add a chart or table widget to a dashboard?
  - id: updateWidget
    intent: Rename or reconfigure a widget
    question: Can I change the title or query of an existing widget?
  phrasing_ops: 10
  slug: aifordatabase-dashboards-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Manage platform API keys
  name: AI for Database Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List active API keys
    question: Which API keys are still active for my organization?
  - id: createApiKey
    intent: Create a new API key
    question: How do I generate a new API key for my organization?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I disable an API key so it can't authenticate anymore?
  phrasing_ops: 3
  slug: aifordatabase-keys-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Define and evaluate metric formulas against connections
  name: AI for Database Metrics API
  phrasing_intents:
  - id: listMetrics
    intent: List SQL metrics
    question: Which SQL metrics have I defined for my database connections?
  - id: createMetric
    intent: Create a SQL metric
    question: How do I define a new metric from an SQL formula?
  - id: getMetric
    intent: Get a SQL metric definition
    question: What formula and dimensions does a specific metric use?
  - id: updateMetric
    intent: Update a SQL metric
    question: Can I change the formula of an existing metric?
  - id: deleteMetric
    intent: Delete a SQL metric
    question: How do I remove a metric I no longer need?
  - id: getMetricValue
    intent: Run a SQL metric and return its value
    question: What is the current computed value of a metric?
  phrasing_ops: 6
  slug: aifordatabase-metrics-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Submit queries for human approval before execution
  name: AI for Database Query Approval API
  phrasing_intents:
  - id: listApprovalRules
    intent: List query approval rules
    question: Which SQL queries need human approval before running?
  - id: createApprovalRule
    intent: Create a query approval rule
    question: How do I require approval for queries on a specific connection?
  - id: getApprovalRule
    intent: Get a query approval rule
    question: Who is authorized to approve queries under a given rule?
  - id: updateApprovalRule
    intent: Update a query approval rule
    question: Can I change who approves queries under a rule?
  - id: deleteApprovalRule
    intent: Delete a query approval rule
    question: How do I remove an approval rule?
  - id: submitQueryForApproval
    intent: Submit a query for approval
    question: How do I get a SQL query approved before it runs?
  - id: getQueryApprovalStatus
    intent: Check a pending query's approval status
    question: Has my submitted query been approved yet?
  - id: listPendingQueries
    intent: List queries awaiting approval
    question: Which queries are still waiting on an approver?
  phrasing_ops: 10
  slug: aifordatabase-query-approval-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Store, parameterize, and execute reusable SQL queries
  name: AI for Database Saved Queries API
  phrasing_intents:
  - id: listSavedQueries
    intent: List saved queries
    question: Which saved queries do I have?
  - id: createSavedQuery
    intent: Save a reusable query
    question: How do I save a SQL query so I can reuse it?
  - id: getSavedQuery
    intent: Get a saved query
    question: What SQL is in a saved query?
  - id: updateSavedQuery
    intent: Update a saved query
    question: Can I change the SQL of a saved query?
  - id: deleteSavedQuery
    intent: Delete a saved query
    question: How do I remove a saved query?
  - id: executeSavedQuery
    intent: Run a saved query
    question: How do I run a saved query with parameter values?
  phrasing_ops: 6
  slug: aifordatabase-saved-queries-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: View usage records and budget information
  name: AI for Database Usage API
  phrasing_intents:
  - id: listUsageRecords
    intent: List AI usage records
    question: How much has my organization used AI database access this billing period?
  - id: getUsageBudget
    intent: Get the AI usage budget
    question: What is my organization's AI usage budget for this billing period?
  phrasing_ops: 2
  slug: aifordatabase-usage-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Manage webhook endpoints, deliveries, and test events
  name: AI for Database Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints does my organization have?
  - id: createWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I get webhook notifications when my data changes?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint
    question: What events does a given webhook endpoint subscribe to?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change which events a webhook listens for?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop webhook notifications by deleting the endpoint?
  - id: listWebhookDeliveries
    intent: List a webhook's delivery attempts
    question: Did my webhook endpoint receive a delivery?
  - id: testWebhookEndpoint
    intent: Send a test event to a webhook
    question: Can I check that a webhook endpoint is reachable by sending a test event?
  phrasing_ops: 7
  slug: aifordatabase-webhooks-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Manage encrypted, destination-bound credentials for workflow actions
  name: AI for Database Workflow Credentials API
  phrasing_intents:
  - id: listWorkflowCredentials
    intent: List encrypted workflow credentials
    question: Which database credentials are set up for workflows?
  - id: createWorkflowCredential
    intent: Create a workflow credential
    question: How do I add a credential for a workflow to connect to a database host?
  - id: getWorkflowCredential
    intent: Get a workflow credential's metadata
    question: What hosts is a given workflow credential allowed to reach?
  - id: rotateWorkflowCredential
    intent: Rotate a workflow credential's secret
    question: How do I rotate the secret of a workflow credential without changing its hosts?
  - id: deleteWorkflowCredential
    intent: Delete a workflow credential
    question: Can I remove a workflow credential that a workflow still references?
  phrasing_ops: 5
  slug: aifordatabase-workflow-credentials-api
- baseURL: https://app.aifordatabase.com/api/v1
  baseurl_source: declared
  description: Build and run scheduled or manual multi-step workflows
  name: AI for Database Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List the organization's workflows
    question: Which workflows have I built in my organization?
  - id: createWorkflow
    intent: Create a workflow draft
    question: How do I build a new workflow that runs on a schedule?
  - id: getWorkflow
    intent: Get a workflow with its steps and actions
    question: What steps and actions does a particular workflow contain?
  - id: updateWorkflow
    intent: Edit a workflow draft or publish it
    question: How do I change the steps of a workflow that is still a draft?
  - id: deleteWorkflow
    intent: Delete a workflow and its history
    question: How do I permanently remove a workflow?
  - id: triggerWorkflow
    intent: Run a workflow's draft immediately
    question: How do I run a workflow right now instead of waiting for its schedule?
  - id: previewWorkflow
    intent: Preview a workflow's query steps without sending actions
    question: Can I see what a workflow would return before it actually runs?
  - id: testWorkflowAction
    intent: Send a test delivery for one workflow action
    question: How do I send a test email or webhook from a workflow without running the whole thing?
  phrasing_ops: 9
  slug: aifordatabase-workflows-api
artifact_total: 26
asyncapis:
- description: ''
  name: Aifordatabase Webhooks
  slug: aifordatabase-webhooks
common:
- group: other
  href: https://artifacts.apis.io/aifordatabase/capabilities/aifordatabase-capability-edges.yml
  title: AI for Database Business Capability Map
  type: CapabilityMap
  url: capabilities/aifordatabase-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.aifordatabase.com/
- group: other
  href: https://artifacts.apis.io/aifordatabase/overlays/aifordatabase-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aifordatabase-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aifordatabase/mcp/aifordatabase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aifordatabase-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.aifordatabase.com/for-agents/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aifordatabase.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.aifordatabase.com/docs/endpoints/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aifordatabase.com/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://www.aifordatabase.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.aifordatabase.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aifordatabase.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.aifordatabase.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.aifordatabase.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aifordatabase.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aifordatabase.com/privacy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.aifordatabase.com/trust/
- group: commercial
  href: https://artifacts.apis.io/aifordatabase/plans/aifordatabase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aifordatabase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aifordatabase/rate-limits/aifordatabase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aifordatabase-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/aifordatabase/sandbox/aifordatabase-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aifordatabase-sandbox.yml
- group: build
  href: https://artifacts.apis.io/aifordatabase/packages/aifordatabase-packages.yml
  title: ''
  type: Packages
  url: packages/aifordatabase-packages.yml
- group: agent
  href: https://artifacts.apis.io/aifordatabase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/aifordatabase/security/aifordatabase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aifordatabase-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aifordatabase/terms/aifordatabase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aifordatabase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aifordatabase/privacy/aifordatabase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aifordatabase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aifordatabase/compliance/aifordatabase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aifordatabase-compliance.yml
- group: other
  href: https://artifacts.apis.io/aifordatabase/eligibility/aifordatabase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aifordatabase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aifordatabase/ai-preferences/aifordatabase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aifordatabase-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.aifordatabase.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aifordatabase.com/.well-known/agent-skills/index.json
created: '2026-08-26'
description: 'AI for Database is a natural-language data layer for operational databases, built by Wavicle.tech. It connects read-only to PostgreSQL, MySQL, MariaDB, SQL Server, MongoDB, SQLite and Google Sheets, translates plain-English questions into SQL, returns the SQL alongside the answer, pins results as self-refreshing dashboards, and runs scheduled workflows that fire email, webhook or Slack alerts when a query condition becomes true. The public REST API is explicitly designed for AI agents: a scoped Bearer-auth contract (afd_ keys, nine permission scopes) documented by a live OpenAPI 3.1 spec with 80 operations, a paused-draft workflow lifecycle with a real dry-run preview and a confirmation-gated live action test, human query approval, and agent-native discovery surfaces at llms.txt, llms-full.txt and a JSON capability manifest.'
finops:
- has_sources: true
  method: derived
  name: AI for Database Finops
  primary_unit: user
  service_category: ''
  slug: aifordatabase-finops
  template: false
image: https://www.aifordatabase.com/logo.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 9 tools listed.
  name: AI for Database MCP Server
  slug: aifordatabase-mcp
modified: '2026-08-26'
name: AI for Database
nav: Providers
network: true
overview: 'AI for Database publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Chat API, Connections API, Conversations API, and 9 more. Tagged areas include Artificial Intelligence, Database, Analytics, Developer Tools, and Natural Language Query.


  The AI for Database catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AI for Database''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 22 more developer resources.'
plans:
- name: AI for Database Plans Pricing
  plan_count: 3
  slug: aifordatabase-plans-pricing
- name: AI for Database Price Estimates
  plan_count: 0
  slug: aifordatabase-price-estimates
random_paper: 30
rate_limits:
- limit_count: 6
  name: AI for Database Rate Limits
  slug: aifordatabase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: AI for Database API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 6
  slug: aifordatabase-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.07
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 69.3
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 35.7
  previous_composite: 63.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/aifordatabase/aifordatabase-2026-09-02T144117.png
security:
- kind: authentication
  name: AI for Database Authentication
  slug: aifordatabase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AI for Database Domain Security
  slug: aifordatabase-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: AI for Database Trust Center
  slug: aifordatabase-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: aifordatabase-answer-a-database-question
  slug: aifordatabase-answer-a-database-question
  url: https://artifacts.apis.io/aifordatabase/skills/aifordatabase-answer-a-database-question.md
- name: aifordatabase-govern-query-approval
  slug: aifordatabase-govern-query-approval
  url: https://artifacts.apis.io/aifordatabase/skills/aifordatabase-govern-query-approval.md
- name: aifordatabase-ship-a-scheduled-alert
  slug: aifordatabase-ship-a-scheduled-alert
  url: https://artifacts.apis.io/aifordatabase/skills/aifordatabase-ship-a-scheduled-alert.md
- name: aifordatabase-subscribe-to-events
  slug: aifordatabase-subscribe-to-events
  url: https://artifacts.apis.io/aifordatabase/skills/aifordatabase-subscribe-to-events.md
slug: aifordatabase
tags:
- Artificial Intelligence
- Database
- Analytics
- Developer Tools
- Natural Language Query
- Text-to-SQL
- Dashboards
- Business Intelligence
- Workflow Automation
- Alerts
- Agent-Native
- llms.txt
- OpenAPI
- Webhook
- MCP
- PostgreSQL
- MySQL
- MongoDB
website: https://www.aifordatabase.com/
---
