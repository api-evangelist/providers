---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 271
  human_in_the_loop: 4
  name: Amigo Agentic Access
  operation_count: 586
  slug: amigo-agentic-access
  summary_line: 586 operations · 271 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Account API from Amigo — 1 operation(s) for account.
  name: Amigo Account API
  phrasing_intents:
  - id: create-my-workspace
    intent: Create a workspace under my identity
    question: How do I create a workspace under my own identity?
  phrasing_ops: 1
  slug: amigo-account-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Admin API from Amigo — 3 operation(s) for admin.
  name: Amigo Admin API
  phrasing_intents:
  - id: get-prompt-logs
    intent: Download prompt logs for an organization
    question: How do I download the rendered prompt logs for an organization?
  - id: submit-sql-query
    intent: Run a read-only SQL query on an organization's data
    question: Can I run a read-only SQL query against an organization's databases?
  - id: get-models
    intent: List LLM models supported for an organization
    question: Which LLM models does the platform support for my organization?
  phrasing_ops: 3
  slug: amigo-admin-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Agent Definitions API from Amigo — 4 operation(s) for agent definitions.
  name: Amigo Agent Definitions API
  phrasing_intents:
  - id: register_agent_definition_v1__workspace_id__agent_definitions_post
    intent: Register an agent definition
    question: How do I register a new agent definition in a workspace?
  - id: list_agent_definitions_v1__workspace_id__agent_definitions_get
    intent: List agent definitions in a workspace
    question: Which agent definitions exist in my workspace?
  - id: validate_agent_definition_v1__workspace_id__agent_definitions_validate_post
    intent: Validate an agent definition without saving
    question: Can I check an agent definition for clamp errors before registering it?
  - id: get_agent_definition_v1__workspace_id__agent_definitions__definition_id__get
    intent: Get an agent definition
    question: What framework and body does a specific agent definition use?
  - id: archive_agent_definition_v1__workspace_id__agent_definitions__definition_id__delete
    intent: Archive an agent definition
    question: How do I archive an agent definition I no longer use?
  - id: get_agent_definition_version_v1__workspace_id__agent_definitions__definition_id__versions__version__get
    intent: Get an agent definition version
    question: What did a particular version of an agent definition look like?
  phrasing_ops: 6
  slug: amigo-agent-definitions-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Agent Runs API from Amigo — 3 operation(s) for agent runs.
  name: Amigo Agent Runs API
  phrasing_intents:
  - id: create_agent_run_v1__workspace_id__agent_runs_post
    intent: Run a framework agent against MCP tools
    question: How do I send a user message to a framework agent and get it executed against MCP tools?
  - id: get_harness_context_v1__workspace_id__agent_runs_harness_context_get
    intent: Get the harness context for a service
    question: What identity, scope and guardrails does a service run with?
  - id: get_agent_run_v1__workspace_id__agent_runs__run_id__get
    intent: Get an agent run's result
    question: Did my agent run succeed and what did it return?
  phrasing_ops: 3
  slug: amigo-agent-runs-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Agents API from Amigo — 4 operation(s) for agents.
  name: Amigo Agents API
  phrasing_intents:
  - id: create-agent
    intent: Create an agent
    question: How do I create a new agent in a workspace?
  - id: list-agents
    intent: List agents in a workspace
    question: Which agents exist in my workspace?
  - id: get-agent
    intent: Get an agent
    question: How do I look up one agent by ID?
  - id: update-agent
    intent: Rename or redescribe an agent
    question: Can I rename an existing agent?
  - id: delete-agent
    intent: Delete an agent
    question: How do I delete an agent?
  - id: create-agent-version
    intent: Create a new agent version
    question: How do I publish a new version of an agent?
  - id: list-agent-versions
    intent: List an agent's versions
    question: What versions exist for an agent?
  - id: get-agent-version
    intent: Get an agent version
    question: How do I fetch a specific agent version?
  phrasing_ops: 8
  slug: amigo-agents-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Analytics API from Amigo — 18 operation(s) for analytics.
  name: Amigo Analytics API
  phrasing_intents:
  - id: usage_summary_v1__workspace_id__analytics_usage_get
    intent: Summarize event usage by type and date
    question: How much event usage has my workspace had each day?
  - id: call_stats_v1__workspace_id__analytics_calls_get
    intent: Get call volume and duration stats
    question: What are my total call volume and average duration?
  - id: event_breakdown_v1__workspace_id__analytics_events_get
    intent: Break down event volume by type and source
    question: Which event types and sources generate the most events?
  - id: data_quality_analytics_v1__workspace_id__analytics_data_quality_get
    intent: Get data quality metrics
    question: What are my confidence scores and review pipeline stats?
  - id: get-analytics-dashboard
    intent: Get the analytics dashboard with KPI deltas
    question: What are the top KPIs and period-over-period deltas for my workspace?
  - id: get-eval-quality-analytics
    intent: Get production-eval pass-rate trends
    question: What is my production-eval pass rate over time?
  - id: get-advanced-call-stats
    intent: Get percentile call metrics
    question: What are the p50, p95 and p99 call durations and quality scores?
  - id: get-call-comparison
    intent: Compare call metrics across two periods
    question: How do my call metrics compare between two periods?
  phrasing_ops: 18
  slug: amigo-analytics-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The API Keys API from Amigo — 4 operation(s) for api keys.
  name: Amigo API Keys API
  phrasing_intents:
  - id: create-api-key
    intent: Create an API key
    question: How do I create a new API key for a workspace?
  - id: list-api-keys
    intent: List API keys in a workspace
    question: Which API keys exist in my workspace?
  - id: get-api-key-permission-catalog
    intent: Get the API key permission catalog
    question: What roles and permissions can API keys have?
  - id: delete-api-key
    intent: Revoke an API key
    question: How do I revoke an API key?
  - id: rotate-api-key
    intent: Rotate an API key's secret
    question: How do I rotate an API key's secret without losing access?
  phrasing_ops: 5
  slug: amigo-api-keys-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Audit API from Amigo — 7 operation(s) for audit.
  name: Amigo Audit API
  phrasing_intents:
  - id: list-audit-events
    intent: List audit events in a workspace
    question: Who logged in to my workspace and what did they do?
  - id: get-phi-access-report
    intent: Get who accessed patient data
    question: Who accessed patient data in my workspace, and from where?
  - id: get-entity-access-log
    intent: Get access history for a resource
    question: What has been accessed on a specific resource?
  - id: get-audit-summary
    intent: Get audit summary statistics
    question: What does the audit summary show for my workspace?
  - id: create-audit-export
    intent: Export audit events to UC Volume
    question: How do I export audit events for a date range?
  - id: list-audit-exports
    intent: List past audit exports
    question: Which audit exports have I run before?
  - id: download-audit-export
    intent: Download an audit export
    question: How do I download an audit export file?
  phrasing_ops: 7
  slug: amigo-audit-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Auth API from Amigo — 1 operation(s) for auth.
  name: Amigo Auth API
  phrasing_intents:
  - id: get-auth-info
    intent: Check the current API key's details
    question: When does my current API key expire?
  phrasing_ops: 1
  slug: amigo-auth-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Billing API from Amigo — 17 operation(s) for billing.
  name: Amigo Billing API
  phrasing_intents:
  - id: get-billing-dashboard
    intent: Open the workspace billing dashboard
    question: What KPIs and period comparisons does the workspace billing dashboard show?
  - id: get-billing-usage
    intent: Get aggregated usage for a workspace
    question: How much has each meter cost me this billing period?
  - id: get-billing-usage-trends
    intent: Get usage trends over time
    question: How has usage of a particular meter trended over the last 30 days?
  - id: list-billing-invoices
    intent: List a workspace's invoices
    question: Which invoices has my workspace been charged on?
  - id: get-billing-invoice
    intent: Get a workspace invoice
    question: What are the line items on a specific invoice for my workspace?
  - id: get-billing-invoice-pdf
    intent: Download a workspace invoice as PDF
    question: Where do I download the PDF of a workspace invoice?
  - id: list-billing-customers
    intent: List billing customers
    question: Who are the billing customers in my billing system?
  - id: create-billing-customer
    intent: Create a billing customer
    question: How do I create a new customer for billing?
  phrasing_ops: 20
  slug: amigo-billing-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Calls API from Amigo — 10 operation(s) for calls.
  name: Amigo Calls API
  phrasing_intents:
  - id: list-calls
    intent: List completed calls
    question: Which calls did my agents make last month?
  - id: get-phone-call-volume
    intent: Count calls per phone number
    question: How many calls came in on each of my phone numbers?
  - id: get-call-benchmarks
    intent: Get workspace call quality benchmarks
    question: What are the average quality benchmarks for my calls?
  - id: get-call-intelligence
    intent: Get a call's intelligence profile
    question: What does the Layer 4 intelligence say about a completed call?
  - id: list-call-traces
    intent: List trace analyses
    question: Which calls have trace analyses available?
  - id: create-outbound-call
    intent: Make an outbound call
    question: How do I call a patient from my workspace number?
  - id: get-call-trace-analysis
    intent: Get a call's deep trace analysis
    question: What does the deep trace analysis say about a completed call?
  - id: list-call-metric-values
    intent: Get latest per-call metrics
    question: What are the latest realtime metric values for a call?
  phrasing_ops: 10
  slug: amigo-calls-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Command Center API from Amigo — 1 operation(s) for command center.
  name: Amigo Command Center API
  phrasing_intents:
  - id: get-command-center
    intent: Open the Command Center health dashboard
    question: Is my workspace's voice, pipeline, data quality and identity health all in one place?
  phrasing_ops: 1
  slug: amigo-command-center-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Compliance API from Amigo — 3 operation(s) for compliance.
  name: Amigo Compliance API
  phrasing_intents:
  - id: get-compliance-dashboard
    intent: View the HIPAA and retention compliance dashboard
    question: Is our workspace HIPAA-compliant and how long are records retained?
  - id: get-hipaa-report
    intent: Get a HIPAA evidence report for a period
    question: What does HIPAA evidence look like for the last 90 days?
  - id: get-access-review
    intent: Export API key credentials for SOC2 review
    question: Where can I download the API key credentials for SOC2 attestation?
  phrasing_ops: 3
  slug: amigo-compliance-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Config API from Amigo — 1 operation(s) for config.
  name: Amigo Config API
  phrasing_intents:
  - id: get-client-config
    intent: Get the client configuration for a workspace
    question: What client configuration is set for my workspace?
  phrasing_ops: 1
  slug: amigo-config-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Context Graphs API from Amigo — 4 operation(s) for context graphs.
  name: Amigo Context Graphs API
  phrasing_intents:
  - id: create-context_graph
    intent: Create a context graph
    question: How do I create a new context graph in a workspace?
  - id: list-context_graphs
    intent: List context graphs in a workspace
    question: Which context graphs exist in my workspace?
  - id: get-context_graph
    intent: Get a context graph
    question: What are the details of one context graph?
  - id: update-context_graph
    intent: Update a context graph's name or description
    question: Can I rename an existing context graph?
  - id: delete-context_graph
    intent: Delete a context graph
    question: How do I delete a context graph?
  - id: create-context_graph-version
    intent: Create a new version of a context graph
    question: How do I add a new version to an existing context graph?
  - id: list-context_graph-versions
    intent: List versions of a context graph
    question: What versions exist for a context graph?
  - id: get-context_graph-version
    intent: Get a context graph version
    question: How do I fetch one version of a context graph?
  phrasing_ops: 8
  slug: amigo-context-graphs-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Conversation API from Amigo — 9 operation(s) for conversation.
  name: Amigo Conversation API
  phrasing_intents:
  - id: create-conversation
    intent: Start a conversation with a service
    question: How do I open a new conversation with a service on a user's behalf?
  - id: get-conversations
    intent: List conversations in an organization
    question: Which conversations has a particular user had in my organization?
  - id: get-conversation-messages
    intent: Get the messages in a conversation
    question: What did the user and agent say in a conversation?
  - id: finish-conversation
    intent: Finish a conversation
    question: How do I end a conversation and trigger post-analysis?
  - id: recommend-responses-for-interaction
    intent: Recommend a response to a user
    question: Can the agent suggest a reply to a user who hasn't responded for a while?
  - id: get-interaction-insights
    intent: Get insights about an agent's message
    question: What did the agent reflect on after its last message?
  - id: interact-with-conversation
    intent: Send a user message to a conversation
    question: How do I send a user's message into an existing conversation?
  - id: retrieve-message-source
    intent: Get the raw source of a message
    question: Where did a voice or image message in a conversation originally come from?
  phrasing_ops: 10
  slug: amigo-conversation-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The conversations API from Amigo — 6 operation(s) for conversations.
  name: Amigo Conversations API
  phrasing_intents:
  - id: create_conversation_v1__workspace_id__conversations_post
    intent: Start a web or outbound conversation
    question: How do I start a conversation with a patient over SMS or iMessage?
  - id: switch_conversation_channel_v1__workspace_id__conversations__conversation_id__channel_post
    intent: Move a conversation to another channel
    question: Can I move an active conversation from SMS to iMessage?
  - id: get_conversation_v1__workspace_id__conversations__conversation_id__get
    intent: Get a conversation's detail
    question: What messages have been exchanged in a conversation?
  - id: close_conversation_v1__workspace_id__conversations__conversation_id__delete
    intent: Close a conversation
    question: How do I end a conversation?
  - id: create_turn_v1__workspace_id__conversations__conversation_id__turns_post
    intent: Send a message and get the agent's reply
    question: How do I send a user message to a conversation and get the agent's response?
  - id: create_turn_stream_v1__workspace_id__conversations__conversation_id__turns_stream_post
    intent: Stream an agent's response turn by turn
    question: Can I stream the agent's typed response turn by turn?
  - id: decide_conversation_approval_v1__workspace_id__conversations__conversation_id__approval_post
    intent: Approve or reject a paused write in a conversation
    question: How does a patient approve a write the agent paused for them?
  phrasing_ops: 7
  slug: amigo-conversations-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Dashboards API from Amigo — 4 operation(s) for dashboards.
  name: Amigo Dashboards API
  phrasing_intents:
  - id: create_dashboard_v1__workspace_id__dashboards_post
    intent: Create a dashboard
    question: How do I create a new dashboard in a workspace?
  - id: list_dashboards_v1__workspace_id__dashboards_get
    intent: List dashboards in a workspace
    question: Which dashboards exist in my workspace?
  - id: get_dashboard_v1__workspace_id__dashboards__dashboard_id__get
    intent: Get a dashboard
    question: What panels and filters does a specific dashboard have?
  - id: update_dashboard_v1__workspace_id__dashboards__dashboard_id__put
    intent: Update a dashboard
    question: How do I change the title or panels of an existing dashboard?
  - id: delete_dashboard_v1__workspace_id__dashboards__dashboard_id__delete
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer use?
  - id: get_dashboard_by_slug_v1__workspace_id__dashboards_by_slug__slug__get
    intent: Get a dashboard by slug
    question: How do I fetch a dashboard when I only know its slug?
  - id: execute_dashboard_v1__workspace_id__dashboards__dashboard_id__execute_post
    intent: Run a dashboard's queries
    question: How do I render a dashboard by running all its panel queries?
  phrasing_ops: 7
  slug: amigo-dashboards-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Data Query API from Amigo — 1 operation(s) for data query.
  name: Amigo Data Query API
  phrasing_intents:
  - id: query_table_v1__workspace_id__query__schema___table__get
    intent: Query a table in a workspace
    question: How do I read rows from a table in my workspace?
  phrasing_ops: 1
  slug: amigo-data-query-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Data Sources API from Amigo — 5 operation(s) for data sources.
  name: Amigo Data Sources API
  phrasing_intents:
  - id: create-data-source
    intent: Register an external data source
    question: How do I connect a new external data source to my workspace?
  - id: list-data-sources
    intent: List data sources in a workspace
    question: Which data sources are registered in my workspace?
  - id: get-data-source
    intent: Get a data source
    question: What connection config and sync settings does a data source have?
  - id: update-data-source
    intent: Update a data source's configuration
    question: Can I change the sync schedule of an existing data source?
  - id: delete-data-source
    intent: Delete a data source
    question: How do I remove a data source from my workspace?
  - id: data-source-status
    intent: Get a data source's sync status and health
    question: Is my data source syncing successfully right now?
  - id: data-source-sync-history
    intent: Get a data source's sync history
    question: What did my data source sync on each day recently?
  - id: trigger-data-source-sync
    intent: Manually trigger a data source sync
    question: Can I force a data source to sync right now instead of waiting for its schedule?
  phrasing_ops: 8
  slug: amigo-data-sources-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Dynamic Behavior Set API from Amigo — 5 operation(s) for dynamic behavior set.
  name: Amigo Dynamic Behavior Set API
  phrasing_intents:
  - id: create-dynamic-behavior-set
    intent: Create a dynamic behavior set
    question: How do I create a behavior set that applies to several services?
  - id: get-dynamic-behavior-sets
    intent: List dynamic behavior sets
    question: Which dynamic behavior sets exist in my organization?
  - id: delete-dynamic-behavior-instruction
    intent: Delete a dynamic behavior set
    question: How do I delete a behavior set I no longer use?
  - id: update-dynamic-behavior-set
    intent: Update a dynamic behavior set
    question: Can I deactivate a behavior set without deleting it?
  - id: create-dynamic-behavior-set-version
    intent: Add a version to a behavior set
    question: How do I add a new version to an existing behavior set?
  - id: get-dynamic-behavior-set-versions
    intent: List versions of a behavior set
    question: What versions exist for a behavior set?
  - id: search-dynamic-behavior-sets
    intent: Search behavior sets by name or trigger
    question: Can I search behavior sets by name or trigger?
  - id: get-dynamic-behavior-invocations
    intent: List behavior set invocations
    question: Which messages triggered a behavior set?
  phrasing_ops: 8
  slug: amigo-dynamic-behavior-set-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Entity Intelligence API from Amigo — 5 operation(s) for entity intelligence.
  name: Amigo Entity Intelligence API
  phrasing_intents:
  - id: get-entity-graph
    intent: Get an entity's relationship graph
    question: How do I see the relationships of one entity to its neighbors?
  - id: get-entity-provenance
    intent: Get an entity's data lineage
    question: Where did this entity's data come from?
  - id: get-entity-lineage
    intent: Get full data lineage for an entity
    question: Can I see where an entity's data came from, where it went and who reviewed it?
  - id: get-entity-duplicates
    intent: Find suspected duplicate entities
    question: Which entities in my workspace look like duplicates?
  - id: search-world-entities
    intent: Search entities by text
    question: How do I find entities whose name matches a search term?
  phrasing_ops: 5
  slug: amigo-entity-intelligence-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Evaluations API from Amigo — 4 operation(s) for evaluations.
  name: Amigo Evaluations API
  phrasing_intents:
  - id: create-production-eval-definition
    intent: Create a production evaluation definition
    question: How do I add a new evaluation definition to a workspace?
  - id: list-production-eval-definitions
    intent: List production evaluation definitions
    question: Which evaluation definitions are active in my workspace?
  - id: get-production-eval-definition
    intent: Get a production evaluation definition
    question: What type and expected value does a production eval definition have?
  - id: update-production-eval-definition
    intent: Update a production evaluation definition
    question: Can I change the expected value of an existing production eval definition?
  - id: delete-production-eval-definition
    intent: Delete a production evaluation definition
    question: How do I remove an evaluation definition from a workspace?
  - id: evaluate-call
    intent: Run production evaluations on a call
    question: How do I score a completed conversation against my production eval definitions?
  - id: get-call-eval-results
    intent: Get evaluation results for a call
    question: What verdicts did the production evaluations return for a call?
  phrasing_ops: 7
  slug: amigo-evaluations-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Events API from Amigo — 1 operation(s) for events.
  name: Amigo Events API
  phrasing_intents:
  - id: get-event-stream
    intent: Listen to real-time workspace events
    question: How do I get live updates of what's happening in my workspace?
  phrasing_ops: 1
  slug: amigo-events-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The External Integrations API from Amigo — 5 operation(s) for external integrations.
  name: Amigo External Integrations API
  phrasing_intents:
  - id: create-external-integration
    intent: Create an external integration
    question: How do I connect a new external integration to my workspace?
  - id: list-external-integrations
    intent: List external integrations in a workspace
    question: Which external integrations are connected to my workspace?
  - id: get-external-integration
    intent: Get an external integration
    question: What are the details of one external integration in my workspace?
  - id: update-external-integration
    intent: Update an external integration's metadata
    question: Can I rename an external integration or change its description?
  - id: delete-external-integration
    intent: Delete an external integration
    question: How do I disconnect an external integration from my workspace?
  - id: create-external-integration-credential
    intent: Issue a credential for an external integration
    question: How do I issue a new client credential for an external integration?
  - id: list-external-integration-credentials
    intent: List credentials for an external integration
    question: Which credentials have been issued for an external integration?
  - id: rotate-external-integration-credential
    intent: Rotate an external integration credential
    question: How do I rotate an external integration's credential?
  phrasing_ops: 9
  slug: amigo-external-integrations-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The External Role Assignments API from Amigo — 2 operation(s) for external role assignments.
  name: Amigo External Role Assignments API
  phrasing_intents:
  - id: list-external-role-assignments
    intent: List external role assignments
    question: Which external subjects have been assigned roles in a workspace?
  - id: upsert-external-role-assignment
    intent: Assign roles to an external subject
    question: How do I grant roles to an external user in a workspace?
  - id: get-external-role-assignment
    intent: Get one external role assignment
    question: What roles are granted to a particular external identity in a workspace?
  - id: delete-external-role-assignment
    intent: Revoke an external role assignment
    question: How do I revoke an external user's roles in a workspace?
  phrasing_ops: 4
  slug: amigo-external-role-assignments-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The External Roles API from Amigo — 2 operation(s) for external roles.
  name: Amigo External Roles API
  phrasing_intents:
  - id: list-external-roles
    intent: List external roles in a workspace
    question: Which external roles are mapped to my workspace?
  - id: create-external-role
    intent: Create an external role
    question: How do I map an external role name to my workspace?
  - id: get-external-role
    intent: Get an external role
    question: What external name is mapped to a given external role?
  - id: delete-external-role
    intent: Delete an external role
    question: How do I remove an external role mapping from my workspace?
  phrasing_ops: 4
  slug: amigo-external-roles-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The FHIR API from Amigo — 15 operation(s) for fhir.
  name: Amigo FHIR API
  phrasing_intents:
  - id: fhir-status
    intent: Get clinical data counts for a workspace
    question: How many events and entities does my workspace's clinical data have?
  - id: fhir-import
    intent: Import a FHIR Bundle
    question: How do I import a FHIR Bundle into a workspace?
  - id: fhir-import-stream
    intent: Stream FHIR resources as NDJSON
    question: Can I stream FHIR resources as NDJSON instead of a bundle?
  - id: fhir-patients-view
    intent: List patients with demographics and conditions
    question: How do I get a patient list with demographics, conditions and medications?
  - id: fhir-practitioners-view
    intent: List practitioners
    question: Who are the practitioners in my workspace?
  - id: fhir-locations-view
    intent: List locations
    question: What locations are in my workspace?
  - id: fhir-appointments-view
    intent: List appointments
    question: What appointments are scheduled in my workspace?
  - id: fhir-slots-view
    intent: List provider availability slots
    question: Which provider slots are free today?
  phrasing_ops: 17
  slug: amigo-fhir-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Form Templates API from Amigo — 3 operation(s) for form templates.
  name: Amigo Form Templates API
  phrasing_intents:
  - id: list-form-templates
    intent: List form templates in a workspace
    question: Which forms are available for a patient type in my workspace?
  - id: update-form-templates
    intent: Replace all form templates in a workspace
    question: How do I overwrite every form template in a workspace at once?
  - id: get-form-template
    intent: Get one form template
    question: What does a single form template contain?
  - id: resolve-form-template
    intent: Fill a form template from entity state
    question: How do I prefill a form with a patient's existing data?
  phrasing_ops: 4
  slug: amigo-form-templates-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Functions API from Amigo — 4 operation(s) for functions.
  name: Amigo Functions API
  phrasing_intents:
  - id: list-functions
    intent: List platform functions in a workspace
    question: Which platform functions are registered in my workspace?
  - id: get-function
    intent: Get a registered platform function
    question: How do I look up the definition of one function by name?
  - id: deploy-function
    intent: Deploy or replace a platform function
    question: How do I register a new function in a workspace?
  - id: delete-function
    intent: Remove a registered platform function
    question: How do I delete a function I no longer need?
  - id: invoke-function
    intent: Execute a registered platform function
    question: How do I run a registered function with some input?
  - id: test-function
    intent: Test a registered function and record the result
    question: How do I test a function before using it?
  phrasing_ops: 6
  slug: amigo-functions-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Insights API from Amigo — 7 operation(s) for insights.
  name: Amigo Insights API
  phrasing_intents:
  - id: execute_sql_v1__workspace_id__insights_sql_post
    intent: Run a read-only SQL query
    question: How do I run a read-only SQL query against Databricks from my workspace?
  - id: describe_schema_v1__workspace_id__insights_schema_get
    intent: List tables, columns and functions
    question: What tables, columns and functions are available in my workspace?
  - id: get_suggestions_v1__workspace_id__insights_suggestions_get
    intent: Get starter questions for the agent
    question: What starter questions does the insights agent suggest for my workspace?
  - id: get_digest_v1__workspace_id__insights_digest_get
    intent: Get a workspace health digest
    question: Is my workspace healthy right now?
  - id: create_session_v1__workspace_id__insights_sessions_post
    intent: Start an insights chat session
    question: How do I start a new insights chat session?
  - id: chat_v1__workspace_id__insights_sessions__session_id__chat_post
    intent: Chat with the insights agent
    question: How do I ask the insights agent a question in a session?
  - id: get_session_v1__workspace_id__insights_sessions__session_id__get
    intent: Get an insights session's history
    question: What has been in my insights chat session so far?
  phrasing_ops: 7
  slug: amigo-insights-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Intake API from Amigo — 20 operation(s) for intake.
  name: Amigo Intake API
  phrasing_intents:
  - id: receive_intake_file_v1__workspace_id__intake_files_external_post
    intent: Receive an intake file from a customer
    question: How does a customer upload a file to my intake workspace?
  - id: list_intake_files_v1__workspace_id__intake_files_get
    intent: List intake files in a workspace
    question: Which files have been received in my intake workspace?
  - id: upload_intake_file_v1__workspace_id__intake_files_post
    intent: Upload an intake file
    question: How do I upload a file for intake into my workspace?
  - id: download_intake_file_v1__workspace_id__intake_files__file_id__download_get
    intent: Download an intake file
    question: How do I download a file that was received for intake?
  - id: list_intake_datasets_v1__workspace_id__intake_datasets_get
    intent: List intake datasets
    question: What intake datasets are registered in my workspace?
  - id: register_intake_source_v1__workspace_id__intake_sources_post
    intent: Register an intake source
    question: How do I register a Google Drive folder as an intake source?
  - id: list_intake_sources_v1__workspace_id__intake_sources_get
    intent: List intake sources
    question: Which intake sources are registered in my workspace?
  - id: sync_intake_source_v1__workspace_id__intake_sources__source_id__sync_post
    intent: Sync an intake source
    question: How do I trigger a sync of an intake source?
  phrasing_ops: 23
  slug: amigo-intake-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Intake Upload API from Amigo — 2 operation(s) for intake upload.
  name: Amigo Intake Upload API
  phrasing_intents:
  - id: get-intake-link-info
    intent: Get intake link info
    question: What does an intake link point to and when does it expire?
  - id: upload-intake-file-via-link
    intent: Upload a file to an intake link
    question: How do I upload a file to an intake link?
  phrasing_ops: 2
  slug: amigo-intake-upload-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Integrations API from Amigo — 7 operation(s) for integrations.
  name: Amigo Integrations API
  phrasing_intents:
  - id: create-integration
    intent: Create a REST integration
    question: How do I add a new REST API as an integration?
  - id: list-integrations
    intent: List integrations in a workspace
    question: Which REST integrations are set up in my workspace?
  - id: approve-integration-write
    intent: Approve a pending integration write
    question: How do I approve a write that needs human approval?
  - id: reject-integration-write
    intent: Reject a pending integration write
    question: How do I decline a write that needs approval?
  - id: get-integration
    intent: Get a REST integration
    question: What base URL and auth does a specific integration use?
  - id: update-integration
    intent: Update a REST integration
    question: How do I change the base URL of an existing integration?
  - id: delete-integration
    intent: Delete a REST integration
    question: How do I remove a REST integration from my workspace?
  - id: create-integration-endpoint
    intent: Add an endpoint to a REST integration
    question: How do I add a new endpoint to an existing integration?
  phrasing_ops: 13
  slug: amigo-integrations-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The M42 API from Amigo — 19 operation(s) for m42.
  name: Amigo M42 API
  phrasing_intents:
  - id: list_patient_topology_v1__workspace_id__m42_patient_topology_get
    intent: List patient-level risk topology
    question: Where are the patients plotted in the Self-Image scatter?
  - id: list_district_metrics_v1__workspace_id__m42_district_metrics_get
    intent: List district-level diabetes metrics
    question: What is the observed vs predicted t2d incidence in each district?
  - id: list_anomaly_alerts_v1__workspace_id__m42_anomaly_alerts_get
    intent: List emerging health anomalies
    question: What emerging anomalies are flagged in the Sensorium?
  - id: list_forecast_fan_v1__workspace_id__m42_forecast_fan_get
    intent: List forecast fan points
    question: What does the forecast fan look like for a scenario?
  - id: list_positive_signals_v1__workspace_id__m42_positive_signals_get
    intent: List positive trend signals
    question: What positive trend signals are showing up on the Sensorium hero strip?
  - id: list_anomalies_ranked_v1__workspace_id__m42_anomalies_ranked_get
    intent: Rank anomalies for an indicator
    question: Which anomalies rank highest for a given indicator?
  - id: list_cluster_summary_v1__workspace_id__m42_clusters_summary_get
    intent: Summarize patient clusters
    question: What are the size, age, BMI and predicted-risk mean for each patient cluster?
  - id: list_cluster_forecast_v1__workspace_id__m42_clusters_forecast_get
    intent: Forecast per-cluster trends
    question: How do predicted T2D rates trend for each cluster?
  phrasing_ops: 19
  slug: amigo-m42-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Metering API from Amigo — 1 operation(s) for metering.
  name: Amigo Metering API
  phrasing_intents:
  - id: emit-metering-event
    intent: Record a metering event
    question: How do I record a usage event for metering in my workspace?
  phrasing_ops: 1
  slug: amigo-metering-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Metric API from Amigo — 7 operation(s) for metric.
  name: Amigo Metric API
  phrasing_intents:
  - id: create-metric-version
    intent: Create a version of a metric
    question: How do I add a new version to an existing metric?
  - id: get-metric-versions
    intent: List a metric's versions
    question: What versions exist for a metric?
  - id: create-metric
    intent: Create a metric
    question: How do I create a new metric?
  - id: get-metrics
    intent: List metrics
    question: Which metrics exist in my organization?
  - id: update-metric
    intent: Update a metric's properties
    question: Can I change which services a metric applies to?
  - id: delete-metric
    intent: Delete a metric
    question: How do I delete a metric?
  - id: search-metrics
    intent: Search metrics by name
    question: Can I search metrics by name?
  - id: evaluate-metrics
    intent: Evaluate metrics for a conversation
    question: How do I score a conversation against my metrics?
  phrasing_ops: 9
  slug: amigo-metric-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Metrics API from Amigo — 4 operation(s) for metrics.
  name: Amigo Metrics API
  phrasing_intents:
  - id: list-metrics
    intent: List the latest values of all metrics
    question: What is the most recent value of each metric in my workspace?
  - id: get-metric-catalog
    intent: List all available metrics
    question: Which metrics are available in my workspace?
  - id: get-metric-values
    intent: Get values for one metric
    question: What are the values of a specific metric over a time range?
  - id: get-metric-trend
    intent: Get a metric's time-series trend
    question: How has a metric trended over time?
  phrasing_ops: 4
  slug: amigo-metrics-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Network API from Amigo — 1 operation(s) for network.
  name: Amigo Network API
  phrasing_intents:
  - id: get-egress-ips
    intent: Get platform egress IP addresses
    question: Which IP addresses should I allowlist on my firewall for outbound platform traffic?
  phrasing_ops: 1
  slug: amigo-network-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Operators API from Amigo — 17 operation(s) for operators.
  name: Amigo Operators API
  phrasing_intents:
  - id: operator-dashboard
    intent: Open the operator dashboard
    question: What is the current operator status across my workspace?
  - id: operator-performance-summary
    intent: Summarize operator performance
    question: How are my operators performing overall?
  - id: list-active-escalations
    intent: List active escalations
    question: Which calls have active escalations right now?
  - id: escalation-stats
    intent: Get escalation statistics
    question: What are my escalation statistics over a period?
  - id: list-escalations
    intent: List escalation lifecycle events
    question: What escalation events happened on a workspace?
  - id: list-audit-log
    intent: Query operator audit events
    question: Who did what in the operator workspace?
  - id: get-call-transcript
    intent: Get a call's per-speaker transcript
    question: What did the agent and customer say during a call?
  - id: get-operator-queue
    intent: Get the operator priority queue
    question: Which calls are highest priority for operators?
  phrasing_ops: 19
  slug: amigo-operators-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Organization API from Amigo — 11 operation(s) for organization.
  name: Amigo Organization API
  phrasing_intents:
  - id: get-organization
    intent: Get an organization's details
    question: What are the details of a given organization?
  - id: create-organization
    intent: Create an organization
    question: How do I set up a new organization with its own tenant and logo?
  - id: modify-organization
    intent: Update an organization's logo or user dimensions
    question: Can I change the logo or user dimensions of an existing organization?
  - id: delete-organization
    intent: Delete an organization and its data
    question: How do I delete an organization and all of its data?
  - id: create-agent
    intent: Create an agent
    question: How do I create a new agent for my organization?
  - id: get-agents
    intent: List an organization's agents
    question: Which agents exist for my organization?
  - id: create-agent-version
    intent: Create a version of an agent
    question: How do I create a version of an existing agent?
  - id: delete-agent
    intent: Mark an agent as deprecated
    question: How do I stop new services from using an agent?
  phrasing_ops: 18
  slug: amigo-organization-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Pipeline API from Amigo — 10 operation(s) for pipeline.
  name: Amigo Pipeline API
  phrasing_intents:
  - id: get-pipeline-status
    intent: Check the pipeline dashboard
    question: Is the connector runner healthy and how many records are in Lakebase?
  - id: list-pipeline-sources
    intent: List data sources with health
    question: Which data sources are healthy and when did they last poll?
  - id: get-source-overview
    intent: Get a source's health and recent failures
    question: When did a data source last poll and how many recent failures has it had?
  - id: get-source-history
    intent: Get a source's sync history
    question: How many records has a data source synced over time?
  - id: list-source-events
    intent: List events for a data source
    question: What events have been ingested for a data source?
  - id: get-outbound-summary
    intent: Summarize outbound syncs per sink
    question: How many records have been synced, failed or are pending to each sink?
  - id: list-outbound-log
    intent: List the outbound sync log for a sink
    question: What went wrong in the outbound sync to a particular sink?
  - id: get-entity-resolution
    intent: Get entity resolution metrics
    question: How many same_as merge edges were written historically?
  phrasing_ops: 10
  slug: amigo-pipeline-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Prompt Logs API from Amigo — 1 operation(s) for prompt logs.
  name: Amigo Prompt Logs API
  phrasing_intents:
  - id: list-prompt-logs
    intent: List prompt logs for a workspace
    question: How do I see the full system prompt and LLM response for a conversation?
  phrasing_ops: 1
  slug: amigo-prompt-logs-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Recordings API from Amigo — 3 operation(s) for recordings.
  name: Amigo Recordings API
  phrasing_intents:
  - id: get-recording-urls
    intent: Get download paths for a recording
    question: Where can I download the inbound and outbound audio of a recorded call?
  - id: get-recording-metadata
    intent: Get a recording's duration and file sizes
    question: How long is a recorded call and what are its file sizes?
  - id: download-recording-file
    intent: Download an inbound, outbound or metadata recording file
    question: How do I download the inbound audio of a recorded call?
  phrasing_ops: 3
  slug: amigo-recordings-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Review Queue API from Amigo — 4 operation(s) for review queue.
  name: Amigo Review Queue API
  phrasing_intents:
  - id: list-external-write-proposals
    intent: List external write proposals
    question: Which external write proposals are waiting for review in my workspace?
  - id: get-external-write-proposal
    intent: Get an external write proposal
    question: What does a specific external write proposal contain?
  - id: approve-external-write-proposal
    intent: Approve an external write proposal
    question: How do I approve an external write proposal?
  - id: reject-external-write-proposal
    intent: Reject an external write proposal
    question: How do I reject an external write proposal?
  phrasing_ops: 4
  slug: amigo-review-queue-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Role API from Amigo — 5 operation(s) for role.
  name: Amigo Role API
  phrasing_intents:
  - id: create-temporary-permission-grant
    intent: Grant a user a temporary permission
    question: How do I give a user temporary access to a permission for a set time?
  - id: get-temporary-permission-grants
    intent: List temporary permission grants
    question: Which temporary permission grants are still valid for a user?
  - id: create-role
    intent: Create a role
    question: How do I create a new role with a set of permissions?
  - id: get_roles_v1__organization__role__get
    intent: List roles in an organization
    question: What roles exist in my organization?
  - id: modify-role
    intent: Modify a role
    question: How do I change the permissions on an existing role?
  - id: assign-role
    intent: Assign a role to a user
    question: How do I give a user a role?
  phrasing_ops: 6
  slug: amigo-role-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Role Grants API from Amigo — 2 operation(s) for role grants.
  name: Amigo Role Grants API
  phrasing_intents:
  - id: list-role-grants
    intent: List role grants in a workspace
    question: Which roles have been granted to which resources in my workspace?
  - id: create-role-grant
    intent: Grant a role on a resource
    question: How do I give a user a role on a specific resource?
  - id: get-role-grant
    intent: Get a role grant
    question: What role and access does a specific grant give?
  - id: supersede-role-grant
    intent: Supersede a role grant
    question: How do I revoke a role grant without deleting it?
  phrasing_ops: 4
  slug: amigo-role-grants-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Runs API from Amigo — 10 operation(s) for runs.
  name: Amigo Runs API
  phrasing_intents:
  - id: list_runs_v1__workspace_id__runs_get
    intent: List framework and conversation runs
    question: Which framework and conversation runs are running in my workspace?
  - id: runs_summary_v1__workspace_id__runs_summary_get
    intent: Summarize run counts
    question: How many framework and conversation runs does my workspace have?
  - id: get_run_v1__workspace_id__runs__run_id__get
    intent: Get a framework or conversational run
    question: How do I read the result of a framework run or voice conversation by its run id?
  - id: get_run_trajectory_v1__workspace_id__runs__run_id__trajectory_get
    intent: Get a framework run's step-by-step trajectory
    question: What perception, decision and tool steps did a framework run go through?
  - id: send_run_guidance_v1__workspace_id__runs__run_id__guidance_post
    intent: Send guidance to a live run
    question: How do I nudge the agent on a live run without taking over?
  - id: take_over_run_v1__workspace_id__runs__run_id__takeover_post
    intent: Take over a live run
    question: How do I take over a live conversation run as an operator?
  - id: hand_back_run_v1__workspace_id__runs__run_id__handback_post
    intent: Hand a taken-over run back to the agent
    question: How do I hand a run back to the agent after taking it over?
  - id: author_run_turn_v1__workspace_id__runs__run_id__authored_turn_post
    intent: Author a reply on a non-voice run
    question: How does an operator reply to a text or email conversation the caller took over?
  phrasing_ops: 10
  slug: amigo-runs-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Scheduling Rules API from Amigo — 2 operation(s) for scheduling rules.
  name: Amigo Scheduling Rules API
  phrasing_intents:
  - id: list-scheduling-rule-sets
    intent: List scheduling rule sets for a workspace
    question: Which scheduling rule sets exist for my workspace?
  - id: create-scheduling-rule-set
    intent: Create a scheduling rule set
    question: How do I add a new scheduling rule set for an agent kind?
  - id: get-scheduling-rule-set
    intent: Get a scheduling rule set
    question: How do I fetch one scheduling rule set by id?
  - id: update-scheduling-rule-set
    intent: Update a scheduling rule set
    question: Can I deactivate a scheduling rule set without deleting it?
  - id: delete-scheduling-rule-set
    intent: Delete a scheduling rule set
    question: How do I hard-delete a scheduling rule set?
  phrasing_ops: 5
  slug: amigo-scheduling-rules-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Self-Image API from Amigo — 2 operation(s) for self-image.
  name: Amigo Self-Image API
  phrasing_intents:
  - id: generate_brief_v1__workspace_id__entities__entity_id__brief_post
    intent: Generate an entity's Self-Image brief
    question: How do I generate a Self-Image brief for a patient or cohort?
  - id: get_latest_brief_v1__workspace_id__entities__entity_id__brief_get
    intent: Get an entity's Self-Image brief
    question: What does the Self-Image brief say about a patient, cohort or territory?
  - id: get_latest_workspace_brief_v1__workspace_id__brief_get
    intent: Get the workspace Self-Image brief
    question: What does the workspace-level Self-Image brief say?
  - id: generate_workspace_brief_v1__workspace_id__brief_post
    intent: Generate the workspace Self-Image brief
    question: How do I generate the workspace Self-Image brief?
  phrasing_ops: 4
  slug: amigo-self-image-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Sensorium API from Amigo — 2 operation(s) for sensorium.
  name: Amigo Sensorium API
  phrasing_intents:
  - id: get-sensorium-connector-health
    intent: Check per-source event health
    question: How healthy are the event sources feeding my workspace?
  - id: get-sensorium-loop-latency
    intent: Measure sense-to-act latency
    question: How long does it take for a sense to trigger an act in my workspace?
  phrasing_ops: 2
  slug: amigo-sensorium-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Service API from Amigo — 3 operation(s) for service.
  name: Amigo Service API
  phrasing_intents:
  - id: get-services
    intent: List an organization's services
    question: Which services exist in my organization?
  - id: create-service
    intent: Create a service
    question: How do I create a new service?
  - id: upsert-service-version-set
    intent: Create or replace a service version set
    question: How do I add a new version set to a service?
  - id: delete-service-version-set
    intent: Delete a service version set
    question: How do I remove a version set from a service?
  - id: update-service
    intent: Update a service
    question: How do I rename a service?
  phrasing_ops: 5
  slug: amigo-service-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Services API from Amigo — 5 operation(s) for services.
  name: Amigo Services API
  phrasing_intents:
  - id: create-service
    intent: Create a service linking an agent and HSM
    question: How do I create a service that connects an agent to an HSM?
  - id: list-services
    intent: List a workspace's services
    question: Which services are running in my workspace?
  - id: get-service
    intent: Get a service by ID
    question: What agent and HSM does a given service use?
  - id: update-service
    intent: Update a service's configuration
    question: How do I deactivate a service without deleting it?
  - id: delete-service
    intent: Delete a service
    question: How do I remove a service from my workspace?
  - id: upsert-service-version-set
    intent: Pin a version set on a service
    question: How do I pin a specific agent and LLM version to a service?
  - id: voice-turn
    intent: Send a voice note to a service
    question: Can I send an audio note to a service and get a spoken reply?
  - id: text-turn
    intent: Send a text message to a service
    question: How do I send a text message to a service's agent?
  phrasing_ops: 8
  slug: amigo-services-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Sessions API from Amigo — 4 operation(s) for sessions.
  name: Amigo Sessions API
  phrasing_intents:
  - id: list_active_sessions_v1__workspace_id__sessions_active_get
    intent: List active voice sessions
    question: Which voice sessions are active right now?
  - id: get_fleet_status_v1__workspace_id__sessions_fleet_status_get
    intent: Check Agones fleet capacity
    question: How many voice GameServers are ready and how much headroom is left?
  - id: inject_session_event_v1__workspace_id__sessions__call_sid__inject_post
    intent: Inject an event into a voice session
    question: How do I send an external event into an active voice session?
  - id: start_text_session_v1__workspace_id__sessions_start_post
    intent: Start a web text session with an entity
    question: How do I start a web text conversation with a world model entity?
  phrasing_ops: 4
  slug: amigo-sessions-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Settings API from Amigo — 9 operation(s) for settings.
  name: Amigo Settings API
  phrasing_intents:
  - id: get-retention-policy
    intent: Get a workspace's data retention policy
    question: How long does my workspace keep call recordings and transcripts before they're deleted?
  - id: update-retention-policy
    intent: Change a workspace's data retention policy
    question: Can I shorten how long call recordings are kept in my workspace?
  - id: get-gap-scanner-settings
    intent: Get a workspace's gap scanner settings
    question: Is the gap scanner enabled in my workspace?
  - id: update-gap-scanner-settings
    intent: Change a workspace's gap scanner settings
    question: Can I change how often the gap scanner runs in my workspace?
  - id: gap-scanner-preview
    intent: Preview gap detection without creating surfaces
    question: Can I see which fields are missing in my workspace without creating surfaces?
  - id: gap-scanner-scan
    intent: Trigger one gap scanner tick
    question: How do I create surfaces for gaps the gap scanner found?
  - id: get-metric-settings
    intent: Get a workspace's metric definitions
    question: What metrics are defined for my workspace?
  - id: update-metric-settings
    intent: Change a workspace's metric definitions
    question: Can I add a new metric to my workspace?
  phrasing_ops: 16
  slug: amigo-settings-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Simulation API from Amigo — 17 operation(s) for simulation.
  name: Amigo Simulation API
  phrasing_intents:
  - id: create-simulation-persona
    intent: Create a simulation persona
    question: How do I create a persona for a simulation?
  - id: get-simulation-personas
    intent: List simulation personas
    question: Which personas are available for simulation?
  - id: create-simulation-persona-version
    intent: Add a persona version
    question: How do I add a new version to a persona?
  - id: get-simulation-persona-versions
    intent: List versions of a persona
    question: What versions exist for a persona?
  - id: update-simulation-persona
    intent: Update a persona's tags
    question: Can I change a persona's tags?
  - id: delete-simulation-persona
    intent: Delete a persona
    question: How do I delete a persona?
  - id: get-simulation-scenario-versions
    intent: List versions of a scenario
    question: What versions exist for a scenario?
  - id: create-simulation-scenario-version
    intent: Add a scenario version
    question: How do I add a new version to a scenario?
  phrasing_ops: 28
  slug: amigo-simulation-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Simulations API from Amigo — 33 operation(s) for simulations.
  name: Amigo Simulations API
  phrasing_intents:
  - id: create-simulation-run
    intent: Run a coverage run on a service
    question: How do I kick off a coverage run for a service?
  - id: list-simulation-runs
    intent: List coverage runs for a service
    question: Which coverage runs have been run for a particular service?
  - id: get-simulation-runs-summary
    intent: Summarize coverage runs by status
    question: What is the total number of coverage runs and how many passed or failed?
  - id: list-simulation-suites
    intent: List simulation suites
    question: What reusable simulation suites exist in my workspace?
  - id: create-simulation-suite
    intent: Create a reusable simulation suite
    question: How do I save a set of cases as a reusable suite?
  - id: get-simulation-suite
    intent: Get a simulation suite
    question: What cases and tags are in a particular suite?
  - id: update-simulation-suite
    intent: Update a simulation suite
    question: Can I change the cases in an existing suite?
  - id: delete-simulation-suite
    intent: Delete a simulation suite
    question: How do I delete a simulation suite I no longer need?
  phrasing_ops: 42
  slug: amigo-simulations-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Skills API from Amigo — 4 operation(s) for skills.
  name: Amigo Skills API
  phrasing_intents:
  - id: create-skill
    intent: Create a companion agent skill
    question: How do I add a new companion agent skill to a workspace?
  - id: list-skills
    intent: List companion agent skills in a workspace
    question: Which companion agent skills are defined in my workspace?
  - id: get-skill
    intent: Get a companion agent skill
    question: What is the configuration of one companion agent skill?
  - id: update-skill
    intent: Update a companion agent skill
    question: How do I change the system prompt of an existing skill?
  - id: delete-skill
    intent: Delete a companion agent skill
    question: How do I remove a companion agent skill from a workspace?
  - id: get-skill-references
    intent: Find what references a skill
    question: Which HSMs or services use a particular skill?
  - id: test-skill
    intent: Test a skill in isolation
    question: Can I run a skill with a test input before it goes live?
  phrasing_ops: 7
  slug: amigo-skills-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Surface Patient API from Amigo — 10 operation(s) for surface patient.
  name: Amigo Surface Patient API
  phrasing_intents:
  - id: redirect-to-surface
    intent: Shorten a patient surface link
    question: How do I turn a long patient surface URL into a short clickable link?
  - id: lookup-surface-field
    intent: Autocomplete a form field
    question: How do I autocomplete a medication name in a patient form?
  - id: ocr-surface-extract
    intent: Extract data from an image
    question: How do I read text off an insurance card image?
  - id: render-surface
    intent: Render a patient-facing form
    question: How do I show a patient their form as HTML?
  - id: get-surface-spec
    intent: Get a patient form's spec
    question: What fields and branding does a patient form have?
  - id: get-surface-availability
    intent: Get appointment slots
    question: When are appointments available for a patient form?
  - id: book-surface-appointment
    intent: Book an appointment
    question: How do I book a patient into an appointment slot?
  - id: heal-surface-field
    intent: Auto-correct a form field
    question: Can an AI fix a misspelled medication name in a form?
  phrasing_ops: 10
  slug: amigo-surface-patient-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Surfaces API from Amigo — 8 operation(s) for surfaces.
  name: Amigo Surfaces API
  phrasing_intents:
  - id: create-surface
    intent: Create a data collection surface
    question: How do I create a new data collection surface for a patient?
  - id: list-surfaces
    intent: List data collection surfaces
    question: Which data collection surfaces exist in my workspace?
  - id: list-surface-review-queue
    intent: List surfaces waiting for review
    question: What surfaces are waiting for review in my workspace?
  - id: get-surface
    intent: Get a data collection surface
    question: What is the current status of a data collection surface?
  - id: update-surface
    intent: Update an existing data collection surface
    question: Can I change the fields or branding on a surface that is already created?
  - id: archive-surface
    intent: Archive a data collection surface
    question: How do I archive a data collection surface I no longer need?
  - id: approve-surface
    intent: Approve a surface for delivery
    question: How do I approve a surface so it can be delivered?
  - id: reject-surface
    intent: Reject a surface pending review
    question: How do I reject a surface that is not ready for delivery?
  phrasing_ops: 11
  slug: amigo-surfaces-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Tool API from Amigo — 10 operation(s) for tool.
  name: Amigo Tool API
  phrasing_intents:
  - id: get-tool-scaffold-release
    intent: Download the latest tool scaffold
    question: Where do I get the latest amigo_tool scaffold to start a new tool?
  - id: create-tool
    intent: Create a new tool
    question: How do I create a new tool with a description and tags?
  - id: get-tools
    intent: List tools in an organization
    question: Which tools exist in my organization?
  - id: deprecate-tool-version
    intent: Deprecate tool versions
    question: How do I deprecate specific versions of a tool?
  - id: deprecate-tool
    intent: Deprecate a whole tool
    question: How do I retire an entire tool and all its versions?
  - id: modify-tool
    intent: Update a tool's description or tags
    question: Can I change a tool's description or tags?
  - id: test-tool
    intent: Test a tool
    question: How do I run a dry run of a tool through the API?
  - id: modify-tool-envvars
    intent: Add, update or delete a tool's environment variables
    question: How do I add environment variables to a tool before publishing a version?
  phrasing_ops: 13
  slug: amigo-tool-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Tool Testing API from Amigo — 3 operation(s) for tool testing.
  name: Amigo Tool Testing API
  slug: amigo-tool-testing-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Traces API from Amigo — 1 operation(s) for traces.
  name: Amigo Traces API
  phrasing_intents:
  - id: export_traces_v1__workspace_id__traces_export_post
    intent: Export AI and voice traces as OTLP spans
    question: How do I export gen_ai.* and voice.* traces for a time window?
  phrasing_ops: 1
  slug: amigo-traces-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Triggers API from Amigo — 6 operation(s) for triggers.
  name: Amigo Triggers API
  phrasing_intents:
  - id: create-trigger
    intent: Create a trigger
    question: How do I create a trigger that runs an action when a world event happens?
  - id: list-triggers
    intent: List triggers in a workspace
    question: Which triggers are set up in my workspace?
  - id: get-trigger
    intent: Get a trigger
    question: What event type and action does a particular trigger use?
  - id: update-trigger
    intent: Update a trigger
    question: How do I change the event filter on an existing trigger?
  - id: delete-trigger
    intent: Delete a trigger
    question: How do I remove a trigger I no longer need?
  - id: pause-trigger
    intent: Pause a trigger
    question: How do I temporarily stop a trigger from running?
  - id: resume-trigger
    intent: Resume a paused trigger
    question: How do I turn a paused trigger back on?
  - id: fire-trigger
    intent: Fire a trigger manually now
    question: How do I run a trigger right away instead of waiting for its event?
  phrasing_ops: 9
  slug: amigo-triggers-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Use Cases API from Amigo — 4 operation(s) for use cases.
  name: Amigo Use Cases API
  phrasing_intents:
  - id: list-use-cases
    intent: List channel use cases
    question: Which channel use cases exist in my workspace?
  - id: list-owned-use-cases
    intent: List use cases a workspace owns
    question: Which use cases does this workspace own?
  - id: assign-use-case-ownership
    intent: Claim ownership of a use case
    question: How do I claim a use case for my workspace?
  - id: release-use-case-ownership
    intent: Release ownership of a use case
    question: How do I give up ownership of a use case?
  - id: get-use-case-ownership
    intent: Check whether a workspace owns a use case
    question: Does this workspace own a particular use case?
  - id: bind-use-case-to-service
    intent: Bind a use case to a platform service
    question: How do I route inbound events for a use case to a platform service?
  - id: unbind-use-case-from-service
    intent: Unbind a use case from its service
    question: How do I stop routing a use case's events to its service?
  - id: get-use-case-service-binding
    intent: Get a use case's service binding
    question: Which platform service is a use case bound to?
  phrasing_ops: 8
  slug: amigo-use-cases-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The User API from Amigo — 8 operation(s) for user.
  name: Amigo User API
  phrasing_intents:
  - id: create-invited-user
    intent: Invite a new user to an organization
    question: How do I invite a new teammate to my Amigo organization?
  - id: get-users
    intent: List all users in an organization
    question: Who are all the users in my organization?
  - id: sign-in-with-api-key
    intent: Issue a token for a user from an API key
    question: How can my script sign in to Amigo as a user using its API key?
  - id: sign-in-with-email
    intent: Send a magic sign-in link to a user
    question: How do I send a magic sign-in link to a teammate by email?
  - id: update-user-info
    intent: Update a user's profile and preferences
    question: Can I change a teammate's preferred language or time zone?
  - id: delete-user
    intent: Delete a user from the organization
    question: How do I remove a teammate from the organization?
  - id: get-user-model
    intent: Get a user's user models
    question: What user models are stored for a teammate?
  - id: get-memories
    intent: List a user's memories
    question: Can I read back the memories stored for a teammate?
  phrasing_ops: 10
  slug: amigo-user-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Voice Judge API from Amigo — 1 operation(s) for voice judge.
  name: Amigo Voice Judge API
  phrasing_intents:
  - id: list-voice-judge-recent
    intent: Get recent voice-judge scores for a service
    question: What did the voice judge score for my most recent calls?
  phrasing_ops: 1
  slug: amigo-voice-judge-api
- baseURL: https://api.amigo.ai
  baseurl_source: declared
  description: The Webhook Destination API from Amigo — 4 operation(s) for webhook destination.
  name: Amigo Webhook Destination API
  phrasing_intents:
  - id: create-webhook-destination
    intent: Create a webhook destination
    question: How do I start receiving webhook events at a URL?
  - id: get_webhook_destinations
    intent: List webhook destinations
    question: Which webhook URLs has my organization configured?
  - id: update-webhook-destination
    intent: Update a webhook destination
    question: Can I change how many times a webhook is retried?
  - id: delete-webhook-destination
    intent: Delete a webhook destination
    question: How do I stop receiving webhooks at a URL?
  - id: rotate-webhook-destination-secret
    intent: Rotate a webhook destination's secret
    question: How do I rotate the signing secret on a webhook destination?
  - id: get-webhook-deliveries
    intent: List deliveries to a webhook destination
    question: Did my webhook destination receive a particular event?
  phrasing_ops: 6
  slug: amigo-webhook-destination-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Workspace Data Queries API from Amigo — 3 operation(s) for workspace data queries.
  name: Amigo Workspace Data Queries API
  phrasing_intents:
  - id: list-workspace-data-queries
    intent: List a workspace's registered queries
    question: Which saved queries are registered in my workspace?
  - id: create-workspace-data-query
    intent: Create a registered query in a workspace
    question: How do I register a new SQL query in a workspace?
  - id: get-workspace-data-query
    intent: Get a registered query
    question: What SQL does a particular registered query contain?
  - id: update-workspace-data-query
    intent: Update a registered query
    question: Can I change the SQL of a registered query?
  - id: delete-workspace-data-query
    intent: Delete a registered query
    question: How do I remove a saved query from a workspace?
  - id: invoke-workspace-data-query
    intent: Run a registered query
    question: How do I execute a saved query against my workspace?
  phrasing_ops: 6
  slug: amigo-workspace-data-queries-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Workspace Tables API from Amigo — 3 operation(s) for workspace tables.
  name: Amigo Workspace Tables API
  phrasing_intents:
  - id: list-workspace-tables
    intent: List the tables in a workspace
    question: Which tables exist in my workspace?
  - id: create-workspace-table
    intent: Create a table in a workspace
    question: How do I create a new table in a workspace?
  - id: get-workspace-table
    intent: Get a workspace table
    question: What columns and indexes does a specific table have?
  - id: update-workspace-table
    intent: Update a workspace table
    question: Can I rename a table or change its indexes?
  - id: delete-workspace-table
    intent: Delete a workspace table
    question: How do I delete a table from a workspace?
  - id: execute-workspace-query
    intent: Run a SQL query against a workspace
    question: Can I run raw SQL against my workspace tables?
  phrasing_ops: 6
  slug: amigo-workspace-tables-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The Workspaces API from Amigo — 8 operation(s) for workspaces.
  name: Amigo Workspaces API
  phrasing_intents:
  - id: get-workspace
    intent: Get a workspace
    question: What are the details of a workspace?
  - id: update-workspace
    intent: Update a workspace
    question: Can I change a workspace's name or region?
  - id: list-workspaces
    intent: List workspaces
    question: Which workspaces can my API key access?
  - id: provision-workspace
    intent: Provision a workspace's resources
    question: How do I seed default integrations into a workspace?
  - id: archive-workspace
    intent: Archive a workspace
    question: Can I archive a workspace without losing its data?
  - id: check-environment-conversion
    intent: Check a workspace's environment conversion
    question: What warnings do I get converting a workspace to production?
  - id: convert-workspace-environment
    intent: Convert a workspace's environment
    question: How do I convert a workspace from staging to production?
  - id: get-test-caller-numbers
    intent: Get a workspace's test caller numbers
    question: Which phone numbers are treated as test callers?
  phrasing_ops: 11
  slug: amigo-workspaces-api
- baseURL: https://api.platform.amigo.ai
  baseurl_source: contract
  description: The World API from Amigo — 21 operation(s) for world.
  name: Amigo World API
  phrasing_intents:
  - id: world-dashboard
    intent: Open the World health dashboard
    question: How healthy is my World model right now?
  - id: list-entity-types
    intent: List entity types in World
    question: Which entity types exist in my World model?
  - id: list-event-types
    intent: List event types in World
    question: What kinds of events flow through my World model?
  - id: entity-stats
    intent: Get entity stats with sync breakdown
    question: How many entities are pending, synced or failed to sync?
  - id: connector-overview
    intent: See connected data sources and sync health
    question: Which data sources are connected to my World model?
  - id: connector-entities
    intent: List entities from a data source
    question: How do I list the entities pulled in from a specific data source?
  - id: connector-resources
    intent: Search FHIR resources from a connector
    question: How do I see Condition or MedicationRequest resources pulled from a specific FHIR connector?
  - id: source-breakdown
    intent: Break down entity counts by source system
    question: Which source system owns most of my entities?
  phrasing_ops: 23
  slug: amigo-world-api
artifact_total: 409
asyncapis:
- description: ''
  name: Amigo Classic Webhooks
  slug: amigo-classic-webhooks
collections:
- collection_type: postman
  name: Amigo Account API
  slug: postman-amigo-account-api
- collection_type: postman
  name: Amigo Account Admin API
  slug: postman-amigo-admin-api
- collection_type: postman
  name: Amigo Account Agent Definitions API
  slug: postman-amigo-agent-definitions-api
- collection_type: postman
  name: Amigo Account Agent Runs API
  slug: postman-amigo-agent-runs-api
- collection_type: postman
  name: Amigo Account Agents API
  slug: postman-amigo-agents-api
- collection_type: postman
  name: Amigo Account Analytics API
  slug: postman-amigo-analytics-api
- collection_type: postman
  name: Amigo Account API Keys API
  slug: postman-amigo-api-keys-api
- collection_type: postman
  name: Amigo Account Audit API
  slug: postman-amigo-audit-api
- collection_type: postman
  name: Amigo Account Auth API
  slug: postman-amigo-auth-api
- collection_type: postman
  name: Amigo Account Billing API
  slug: postman-amigo-billing-api
- collection_type: postman
  name: Amigo Account Calls API
  slug: postman-amigo-calls-api
- collection_type: postman
  name: Amigo Account Command Center API
  slug: postman-amigo-command-center-api
- collection_type: postman
  name: Amigo Account Compliance API
  slug: postman-amigo-compliance-api
- collection_type: postman
  name: Amigo Account Config API
  slug: postman-amigo-config-api
- collection_type: postman
  name: Amigo Account Context Graphs API
  slug: postman-amigo-context-graphs-api
- collection_type: postman
  name: Amigo Account Conversation API
  slug: postman-amigo-conversation-api
- collection_type: postman
  name: Amigo Account conversations API
  slug: postman-amigo-conversations-api
- collection_type: postman
  name: Amigo Account Dashboards API
  slug: postman-amigo-dashboards-api
- collection_type: postman
  name: Amigo Account Data Query API
  slug: postman-amigo-data-query-api
- collection_type: postman
  name: Amigo Account Data Sources API
  slug: postman-amigo-data-sources-api
- collection_type: postman
  name: Amigo Account Dynamic Behavior Set API
  slug: postman-amigo-dynamic-behavior-set-api
- collection_type: postman
  name: Amigo Account Entity Intelligence API
  slug: postman-amigo-entity-intelligence-api
- collection_type: postman
  name: Amigo Account Evaluations API
  slug: postman-amigo-evaluations-api
- collection_type: postman
  name: Amigo Account Events API
  slug: postman-amigo-events-api
- collection_type: postman
  name: Amigo Account External Integrations API
  slug: postman-amigo-external-integrations-api
- collection_type: postman
  name: Amigo Account External Role Assignments API
  slug: postman-amigo-external-role-assignments-api
- collection_type: postman
  name: Amigo Account External Roles API
  slug: postman-amigo-external-roles-api
- collection_type: postman
  name: Amigo Account FHIR API
  slug: postman-amigo-fhir-api
- collection_type: postman
  name: Amigo Account Form Templates API
  slug: postman-amigo-form-templates-api
- collection_type: postman
  name: Amigo Account Functions API
  slug: postman-amigo-functions-api
- collection_type: postman
  name: Amigo Account Insights API
  slug: postman-amigo-insights-api
- collection_type: postman
  name: Amigo Account Intake API
  slug: postman-amigo-intake-api
- collection_type: postman
  name: Amigo Account Intake Upload API
  slug: postman-amigo-intake-upload-api
- collection_type: postman
  name: Amigo Account Integrations API
  slug: postman-amigo-integrations-api
- collection_type: postman
  name: Amigo Account M42 API
  slug: postman-amigo-m42-api
- collection_type: postman
  name: Amigo Account Metering API
  slug: postman-amigo-metering-api
- collection_type: postman
  name: Amigo Account Metric API
  slug: postman-amigo-metric-api
- collection_type: postman
  name: Amigo Account Metrics API
  slug: postman-amigo-metrics-api
- collection_type: postman
  name: Amigo Account Network API
  slug: postman-amigo-network-api
- collection_type: postman
  name: Amigo Account Operators API
  slug: postman-amigo-operators-api
- collection_type: postman
  name: Amigo Account Organization API
  slug: postman-amigo-organization-api
- collection_type: postman
  name: Amigo Account Pipeline API
  slug: postman-amigo-pipeline-api
- collection_type: postman
  name: Amigo Account Prompt Logs API
  slug: postman-amigo-prompt-logs-api
- collection_type: postman
  name: Amigo Account Recordings API
  slug: postman-amigo-recordings-api
- collection_type: postman
  name: Amigo Account Review Queue API
  slug: postman-amigo-review-queue-api
- collection_type: postman
  name: Amigo Account Role API
  slug: postman-amigo-role-api
- collection_type: postman
  name: Amigo Account Role Grants API
  slug: postman-amigo-role-grants-api
- collection_type: postman
  name: Amigo Account Runs API
  slug: postman-amigo-runs-api
- collection_type: postman
  name: Amigo Account Scheduling Rules API
  slug: postman-amigo-scheduling-rules-api
- collection_type: postman
  name: Amigo Account Self-Image API
  slug: postman-amigo-self-image-api
- collection_type: postman
  name: Amigo Account Sensorium API
  slug: postman-amigo-sensorium-api
- collection_type: postman
  name: Amigo Account Service API
  slug: postman-amigo-service-api
- collection_type: postman
  name: Amigo Account Services API
  slug: postman-amigo-services-api
- collection_type: postman
  name: Amigo Account Sessions API
  slug: postman-amigo-sessions-api
- collection_type: postman
  name: Amigo Account Settings API
  slug: postman-amigo-settings-api
- collection_type: postman
  name: Amigo Account Simulation API
  slug: postman-amigo-simulation-api
- collection_type: postman
  name: Amigo Account Simulations API
  slug: postman-amigo-simulations-api
- collection_type: postman
  name: Amigo Account Skills API
  slug: postman-amigo-skills-api
- collection_type: postman
  name: Amigo Account Surface Patient API
  slug: postman-amigo-surface-patient-api
- collection_type: postman
  name: Amigo Account Surfaces API
  slug: postman-amigo-surfaces-api
- collection_type: postman
  name: Amigo Account Tool API
  slug: postman-amigo-tool-api
- collection_type: postman
  name: Amigo Account Tool Testing API
  slug: postman-amigo-tool-testing-api
- collection_type: postman
  name: Amigo Account Traces API
  slug: postman-amigo-traces-api
- collection_type: postman
  name: Amigo Account Triggers API
  slug: postman-amigo-triggers-api
- collection_type: postman
  name: Amigo Account Use Cases API
  slug: postman-amigo-use-cases-api
- collection_type: postman
  name: Amigo Account User API
  slug: postman-amigo-user-api
- collection_type: postman
  name: Amigo Account Voice Judge API
  slug: postman-amigo-voice-judge-api
- collection_type: postman
  name: Amigo Account Webhook Destination API
  slug: postman-amigo-webhook-destination-api
- collection_type: postman
  name: Amigo Account Workspace Data Queries API
  slug: postman-amigo-workspace-data-queries-api
- collection_type: postman
  name: Amigo Account Workspace Tables API
  slug: postman-amigo-workspace-tables-api
- collection_type: postman
  name: Amigo Account Workspaces API
  slug: postman-amigo-workspaces-api
- collection_type: postman
  name: Amigo Account World API
  slug: postman-amigo-world-api
- collection_type: open
  name: Amigo Account API
  slug: open-amigo-account-api
- collection_type: open
  name: Amigo Account Admin API
  slug: open-amigo-admin-api
- collection_type: open
  name: Amigo Account Agent Definitions API
  slug: open-amigo-agent-definitions-api
- collection_type: open
  name: Amigo Account Agent Runs API
  slug: open-amigo-agent-runs-api
- collection_type: open
  name: Amigo Account Agents API
  slug: open-amigo-agents-api
- collection_type: open
  name: Amigo Account Analytics API
  slug: open-amigo-analytics-api
- collection_type: open
  name: Amigo Account API Keys API
  slug: open-amigo-api-keys-api
- collection_type: open
  name: Amigo Account Audit API
  slug: open-amigo-audit-api
- collection_type: open
  name: Amigo Account Auth API
  slug: open-amigo-auth-api
- collection_type: open
  name: Amigo Account Billing API
  slug: open-amigo-billing-api
- collection_type: open
  name: Amigo Account Calls API
  slug: open-amigo-calls-api
- collection_type: open
  name: Amigo Account Command Center API
  slug: open-amigo-command-center-api
- collection_type: open
  name: Amigo Account Compliance API
  slug: open-amigo-compliance-api
- collection_type: open
  name: Amigo Account Config API
  slug: open-amigo-config-api
- collection_type: open
  name: Amigo Account Context Graphs API
  slug: open-amigo-context-graphs-api
- collection_type: open
  name: Amigo Account Conversation API
  slug: open-amigo-conversation-api
- collection_type: open
  name: Amigo Account conversations API
  slug: open-amigo-conversations-api
- collection_type: open
  name: Amigo Account Dashboards API
  slug: open-amigo-dashboards-api
- collection_type: open
  name: Amigo Account Data Query API
  slug: open-amigo-data-query-api
- collection_type: open
  name: Amigo Account Data Sources API
  slug: open-amigo-data-sources-api
- collection_type: open
  name: Amigo Account Dynamic Behavior Set API
  slug: open-amigo-dynamic-behavior-set-api
- collection_type: open
  name: Amigo Account Entity Intelligence API
  slug: open-amigo-entity-intelligence-api
- collection_type: open
  name: Amigo Account Evaluations API
  slug: open-amigo-evaluations-api
- collection_type: open
  name: Amigo Account Events API
  slug: open-amigo-events-api
- collection_type: open
  name: Amigo Account External Integrations API
  slug: open-amigo-external-integrations-api
- collection_type: open
  name: Amigo Account External Role Assignments API
  slug: open-amigo-external-role-assignments-api
- collection_type: open
  name: Amigo Account External Roles API
  slug: open-amigo-external-roles-api
- collection_type: open
  name: Amigo Account FHIR API
  slug: open-amigo-fhir-api
- collection_type: open
  name: Amigo Account Form Templates API
  slug: open-amigo-form-templates-api
- collection_type: open
  name: Amigo Account Functions API
  slug: open-amigo-functions-api
- collection_type: open
  name: Amigo Account Insights API
  slug: open-amigo-insights-api
- collection_type: open
  name: Amigo Account Intake API
  slug: open-amigo-intake-api
- collection_type: open
  name: Amigo Account Intake Upload API
  slug: open-amigo-intake-upload-api
- collection_type: open
  name: Amigo Account Integrations API
  slug: open-amigo-integrations-api
- collection_type: open
  name: Amigo Account M42 API
  slug: open-amigo-m42-api
- collection_type: open
  name: Amigo Account Metering API
  slug: open-amigo-metering-api
- collection_type: open
  name: Amigo Account Metric API
  slug: open-amigo-metric-api
- collection_type: open
  name: Amigo Account Metrics API
  slug: open-amigo-metrics-api
- collection_type: open
  name: Amigo Account Network API
  slug: open-amigo-network-api
- collection_type: open
  name: Amigo Account Operators API
  slug: open-amigo-operators-api
- collection_type: open
  name: Amigo Account Organization API
  slug: open-amigo-organization-api
- collection_type: open
  name: Amigo Account Pipeline API
  slug: open-amigo-pipeline-api
- collection_type: open
  name: Amigo Account Prompt Logs API
  slug: open-amigo-prompt-logs-api
- collection_type: open
  name: Amigo Account Recordings API
  slug: open-amigo-recordings-api
- collection_type: open
  name: Amigo Account Role API
  slug: open-amigo-role-api
- collection_type: open
  name: Amigo Account Role Grants API
  slug: open-amigo-role-grants-api
- collection_type: open
  name: Amigo Account Runs API
  slug: open-amigo-runs-api
- collection_type: open
  name: Amigo Account Scheduling Rules API
  slug: open-amigo-scheduling-rules-api
- collection_type: open
  name: Amigo Account Self-Image API
  slug: open-amigo-self-image-api
- collection_type: open
  name: Amigo Account Sensorium API
  slug: open-amigo-sensorium-api
- collection_type: open
  name: Amigo Account Service API
  slug: open-amigo-service-api
- collection_type: open
  name: Amigo Account Services API
  slug: open-amigo-services-api
- collection_type: open
  name: Amigo Account Sessions API
  slug: open-amigo-sessions-api
- collection_type: open
  name: Amigo Account Settings API
  slug: open-amigo-settings-api
- collection_type: open
  name: Amigo Account Simulation API
  slug: open-amigo-simulation-api
- collection_type: open
  name: Amigo Account Simulations API
  slug: open-amigo-simulations-api
- collection_type: open
  name: Amigo Account Skills API
  slug: open-amigo-skills-api
- collection_type: open
  name: Amigo Account Surface Patient API
  slug: open-amigo-surface-patient-api
- collection_type: open
  name: Amigo Account Surfaces API
  slug: open-amigo-surfaces-api
- collection_type: open
  name: Amigo Account Tool API
  slug: open-amigo-tool-api
- collection_type: open
  name: Amigo Account Tool Testing API
  slug: open-amigo-tool-testing-api
- collection_type: open
  name: Amigo Account Traces API
  slug: open-amigo-traces-api
- collection_type: open
  name: Amigo Account Triggers API
  slug: open-amigo-triggers-api
- collection_type: open
  name: Amigo Account Use Cases API
  slug: open-amigo-use-cases-api
- collection_type: open
  name: Amigo Account User API
  slug: open-amigo-user-api
- collection_type: open
  name: Amigo Account Voice Judge API
  slug: open-amigo-voice-judge-api
- collection_type: open
  name: Amigo Account Webhook Destination API
  slug: open-amigo-webhook-destination-api
- collection_type: open
  name: Amigo Account Workspace Data Queries API
  slug: open-amigo-workspace-data-queries-api
- collection_type: open
  name: Amigo Account Workspace Tables API
  slug: open-amigo-workspace-tables-api
- collection_type: open
  name: Amigo Account Workspaces API
  slug: open-amigo-workspaces-api
- collection_type: open
  name: Amigo Account World API
  slug: open-amigo-world-api
common:
- group: build
  href: https://artifacts.apis.io/amigo/integrations/amigo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amigo-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.concurrence.com/terms-of-service
- group: operate
  href: https://artifacts.apis.io/amigo/rate-limits/amigo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amigo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amigo/rules/amigo-rules.yml
  title: ''
  type: Spectral
  url: rules/amigo-rules.yml
- group: design
  href: https://artifacts.apis.io/amigo/json-ld/amigo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amigo-context.jsonld
- group: design
  href: https://artifacts.apis.io/amigo/vocabulary/amigo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amigo-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/amigo/changelog/amigo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amigo-changelog.yml
- group: operate
  href: https://artifacts.apis.io/amigo/lifecycle/amigo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amigo-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/amigo/hosts/amigo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amigo-hosts.yml
- group: other
  href: https://artifacts.apis.io/amigo/vendors/amigo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amigo-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.concurrence.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.concurrence.com/press
- group: company
  title: ''
  type: Website
  url: https://www.amigo.ai/
- group: other
  href: https://artifacts.apis.io/amigo/capabilities/amigo-capability-edges.yml
  title: Amigo Business Capability Map
  type: CapabilityMap
  url: capabilities/amigo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amigo/overlays/amigo-classic-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amigo-classic-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amigo/overview
- group: agent
  href: https://artifacts.apis.io/amigo/agentic-access/amigo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amigo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amigo/security/amigo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amigo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amigo/authentication/amigo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amigo-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.amigo.ai/developer-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amigo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.amigo.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.amigo.ai/developer-guide/getting-started
- group: company
  title: ''
  type: Blog
  url: https://amigo.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amigo-ai
- group: operate
  title: ''
  type: Support
  url: https://amigo.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://amigo.ai/book-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amigo.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amigo.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.amigo.ai
- group: auth
  title: ''
  type: Compliance
  url: https://docs.amigo.ai/operations-and-safety/compliance.md
- group: agent
  href: https://artifacts.apis.io/amigo/llms/amigo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amigo-llms.txt
- group: build
  href: https://artifacts.apis.io/amigo/packages/amigo-packages.yml
  title: ''
  type: Packages
  url: packages/amigo-packages.yml
- group: build
  href: https://artifacts.apis.io/amigo/packages/amigo-packages.yml
  title: ''
  type: SDKs
  url: packages/amigo-packages.yml
- group: build
  href: https://artifacts.apis.io/amigo/cli/amigo-cli.yml
  title: ''
  type: CLI
  url: cli/amigo-cli.yml
- group: agent
  href: https://artifacts.apis.io/amigo/mcp/amigo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amigo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amigo/well-known/amigo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amigo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amigo/scopes/amigo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/amigo-scopes.yml
- group: design
  href: https://artifacts.apis.io/amigo/conventions/amigo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amigo-conventions.yml
- group: design
  href: https://artifacts.apis.io/amigo/conventions/amigo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amigo-conventions.yml
- group: design
  href: https://artifacts.apis.io/amigo/errors/amigo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amigo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amigo/lifecycle/amigo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amigo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amigo/conformance/amigo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amigo-conformance.yml
- group: design
  href: https://artifacts.apis.io/amigo/data-model/amigo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amigo-data-model.yml
- group: start
  href: https://artifacts.apis.io/amigo/sandbox/amigo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amigo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/amigo/asyncapi/amigo-classic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/amigo-classic-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/amigo/security/amigo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amigo-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/amigo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/amigo/terms/amigo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amigo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amigo/privacy/amigo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amigo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amigo/compliance/amigo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amigo-compliance.yml
- group: other
  href: https://artifacts.apis.io/amigo/eligibility/amigo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amigo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amigo/ai-preferences/amigo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amigo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amigo/data-license/amigo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amigo-data-license.yml
created: '2026-07-17'
description: Amigo is a healthcare AI platform for building, training, and deploying clinical agents across voice and text channels. Built on an event-sourced data foundation that unifies messy healthcare data, it pairs a multi-channel reasoning engine with EHR/FHIR connectors, operator workflows, and a simulation-first "Digital Residency" training model. Amigo ships two public REST APIs — the Classic API (organization-scoped JWT, text-first digital-health apps) and the Platform API (workspace-scoped API keys and OAuth2, enterprise voice and healthcare operations) — plus official Python and TypeScript SDKs, the Agent Forge CLI, webhooks, and a workspace-scoped MCP server. Enterprise security is SOC 2 Type II, HIPAA, HITRUST, and GDPR aligned with multi-region data residency. Amigo is a General Catalyst AI portfolio company.
image: https://amigo.ai/images/og-image-1200x630.jpg
json_schemas:
- name: AccessReviewResponse
  property_count: 5
  slug: amigo-access-review-response
- name: AgentDefinitionDetail
  property_count: 5
  slug: amigo-agent-definition-detail
- name: AgentDefinitionListResponse
  property_count: 3
  slug: amigo-agent-definition-list-response
- name: AgentDefinitionVersionDetail
  property_count: 8
  slug: amigo-agent-definition-version-detail
- name: AgentResponse
  property_count: 7
  slug: amigo-agent-response
- name: AgentRunDetail
  property_count: 8
  slug: amigo-agent-run-detail
- name: AgentVersionResponse
  property_count: 13
  slug: amigo-agent-version-response
- name: AnalyticsDashboardResponse
  property_count: 7
  slug: amigo-analytics-dashboard-response
- name: AuditEventsListResponse
  property_count: 5
  slug: amigo-audit-events-list-response
- name: AuditExportListResponse
  property_count: 1
  slug: amigo-audit-export-list-response
- name: AuditExportRequest
  property_count: 5
  slug: amigo-audit-export-request
- name: AuditExportResponse
  property_count: 5
  slug: amigo-audit-export-response
- name: AuditSummaryResponse
  property_count: 4
  slug: amigo-audit-summary-response
- name: AuthInfoResponse
  property_count: 5
  slug: amigo-auth-info-response
- name: BillingDashboardResponse
  property_count: 8
  slug: amigo-billing-dashboard-response
- name: CallDetailResponse
  property_count: 47
  slug: amigo-call-detail-response
- name: CallEvalResultsResponse
  property_count: 2
  slug: amigo-call-eval-results-response
- name: CallIntelligenceDetail
  property_count: 17
  slug: amigo-call-intelligence-detail
- name: CallStatsResponse
  property_count: 7
  slug: amigo-call-stats-response
- name: ChatRequest
  property_count: 1
  slug: amigo-chat-request
- name: ClientConfigResponse
  property_count: 1
  slug: amigo-client-config-response
- name: ClusterForecastResponse
  property_count: 3
  slug: amigo-cluster-forecast-response
- name: CommandCenterResponse
  property_count: 9
  slug: amigo-command-center-response
- name: ComplianceDashboardResponse
  property_count: 7
  slug: amigo-compliance-dashboard-response
- name: ContextGraphResponse
  property_count: 8
  slug: amigo-context-graph-response
- name: ContextGraphVersionResponse
  property_count: 15
  slug: amigo-context-graph-version-response
- name: ConversationDetail
  property_count: 23
  slug: amigo-conversation-detail
- name: CreateAgentRunRequest
  property_count: 6
  slug: amigo-create-agent-run-request
- name: CreateAgentRunResponse
  property_count: 2
  slug: amigo-create-agent-run-response
- name: CreateAgentVersionRequest
  property_count: 7
  slug: amigo-create-agent-version-request
- name: CreateApiKeyRequest
  property_count: 4
  slug: amigo-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 8
  slug: amigo-create-api-key-response
- name: CreateContextGraphVersionRequest
  property_count: 9
  slug: amigo-create-context-graph-version-request
- name: CreateConversationRequest
  property_count: 7
  slug: amigo-create-conversation-request
- name: CreateCustomerRequest
  property_count: 6
  slug: amigo-create-customer-request
- name: CreateDashboardRequest
  property_count: 7
  slug: amigo-create-dashboard-request
- name: CreateDataSourceRequest
  property_count: 8
  slug: amigo-create-data-source-request
- name: CreateOperatorRequest
  property_count: 7
  slug: amigo-create-operator-request
- name: CreateOutboundCallRequest
  property_count: 13
  slug: amigo-create-outbound-call-request
- name: CreateProductionEvalDefinitionRequest
  property_count: 8
  slug: amigo-create-production-eval-definition-request
- name: CreateWorkspaceRequest
  property_count: 4
  slug: amigo-create-workspace-request
- name: DashboardDefinitionResponse
  property_count: 13
  slug: amigo-dashboard-definition-response
- name: DashboardExecuteResponse
  property_count: 2
  slug: amigo-dashboard-execute-response
- name: DashboardResponse
  property_count: 5
  slug: amigo-dashboard-response
- name: DataQualityResponse
  property_count: 8
  slug: amigo-data-quality-response
- name: DataQueryResponse
  property_count: 3
  slug: amigo-data-query-response
- name: DataSourceResponse
  property_count: 18
  slug: amigo-data-source-response
- name: DataSourceStatusResponse
  property_count: 10
  slug: amigo-data-source-status-response
- name: DataSourceSyncHistoryResponse
  property_count: 4
  slug: amigo-data-source-sync-history-response
- name: DatasetRow
  property_count: 7
  slug: amigo-dataset-row
- name: DatasetUpdateRunResponse
  property_count: 10
  slug: amigo-dataset-update-run-response
- name: DistrictMetricsResponse
  property_count: 3
  slug: amigo-district-metrics-response
- name: EgressIpsResponse
  property_count: 3
  slug: amigo-egress-ips-response
- name: EndpointResponse
  property_count: 14
  slug: amigo-endpoint-response
- name: EvalQualityResponse
  property_count: 3
  slug: amigo-eval-quality-response
- name: EventBreakdownResponse
  property_count: 6
  slug: amigo-event-breakdown-response
- name: ExecutePanelRequest
  property_count: 1
  slug: amigo-execute-panel-request
- name: ExternalIntegrationCredentialRequest
  property_count: 3
  slug: amigo-external-integration-credential-request
- name: ExternalIntegrationCredentialResponse
  property_count: 12
  slug: amigo-external-integration-credential-response
- name: ExternalIntegrationRequest
  property_count: 3
  slug: amigo-external-integration-request
- name: ExternalIntegrationResponse
  property_count: 10
  slug: amigo-external-integration-response
- name: ExternalIntegrationUpdateRequest
  property_count: 3
  slug: amigo-external-integration-update-request
- name: ExternalRoleAssignmentItem
  property_count: 13
  slug: amigo-external-role-assignment-item
- name: ExternalRoleItem
  property_count: 6
  slug: amigo-external-role-item
- name: FeatureDistributionResponse
  property_count: 6
  slug: amigo-feature-distribution-response
- name: FhirImportRequest
  property_count: 6
  slug: amigo-fhir-import-request
- name: FhirImportResponse
  property_count: 13
  slug: amigo-fhir-import-response
- name: FhirOrganizationListResponse
  property_count: 4
  slug: amigo-fhir-organization-list-response
- name: FhirResourceHistoryResponse
  property_count: 6
  slug: amigo-fhir-resource-history-response
- name: FhirStatusResponse
  property_count: 9
  slug: amigo-fhir-status-response
- name: FormTemplateListResponse
  property_count: 1
  slug: amigo-form-template-list-response
- name: FormTemplate
  property_count: 14
  slug: amigo-form-template-output
- name: FormTemplateUpdateRequest
  property_count: 1
  slug: amigo-form-template-update-request
- name: HarnessContext
  property_count: 9
  slug: amigo-harness-context
- name: HipaaReportResponse
  property_count: 9
  slug: amigo-hipaa-report-response
- name: IntakeFileRow
  property_count: 13
  slug: amigo-intake-file-row
- name: IntakeLinkResponse
  property_count: 13
  slug: amigo-intake-link-response
- name: IntakeSourceRow
  property_count: 9
  slug: amigo-intake-source-row
- name: InvokeRequest
  property_count: 1
  slug: amigo-invoke-request
- name: InvokeResponse
  property_count: 3
  slug: amigo-invoke-response
- name: JoinCallResponse
  property_count: 4
  slug: amigo-join-call-response
- name: LinkInfoResponse
  property_count: 4
  slug: amigo-link-info-response
- name: MeteringEmitRequest
  property_count: 7
  slug: amigo-metering-emit-request
- name: MeteringEmitResponse
  property_count: 2
  slug: amigo-metering-emit-response
- name: MetricCatalogResponse
  property_count: 1
  slug: amigo-metric-catalog-response
- name: MetricListResponse
  property_count: 1
  slug: amigo-metric-list-response
- name: NoteRollupResponse
  property_count: 8
  slug: amigo-note-rollup-response
- name: OperatorResponse
  property_count: 17
  slug: amigo-operator-response
- name: OutboundSinkSummary
  property_count: 7
  slug: amigo-outbound-sink-summary
- name: PaginatedResponse[AgentResponse]
  property_count: 4
  slug: amigo-paginated-response-agent-response
- name: PaginatedResponse[AgentVersionResponse]
  property_count: 4
  slug: amigo-paginated-response-agent-version-response
- name: PaginatedResponse[ApiKeyResponse]
  property_count: 4
  slug: amigo-paginated-response-api-key-response
- name: PaginatedResponse[ContextGraphResponse]
  property_count: 4
  slug: amigo-paginated-response-context-graph-response
- name: PaginatedResponse[ContextGraphVersionResponse]
  property_count: 4
  slug: amigo-paginated-response-context-graph-version-response
- name: PaginatedResponse[DashboardDefinitionResponse]
  property_count: 4
  slug: amigo-paginated-response-dashboard-definition-response
- name: PaginatedResponse[DataSourceResponse]
  property_count: 4
  slug: amigo-paginated-response-data-source-response
- name: PaginatedResponse[ExternalIntegrationResponse]
  property_count: 4
  slug: amigo-paginated-response-external-integration-response
- name: PaginatedResponse[MeterValueItem]
  property_count: 4
  slug: amigo-paginated-response-meter-value-item
- name: PaginatedResponse[ProductionEvalDefinition]
  property_count: 4
  slug: amigo-paginated-response-production-eval-definition
- name: PatientNoteResponse
  property_count: 6
  slug: amigo-patient-note-response
- name: PatientSummaryResponse
  property_count: 12
  slug: amigo-patient-summary-response
- name: PatientTopologyResponse
  property_count: 3
  slug: amigo-patient-topology-response
- name: PerformanceSummaryResponse
  property_count: 8
  slug: amigo-performance-summary-response
- name: PermissionCatalogResponse
  property_count: 2
  slug: amigo-permission-catalog-response
- name: PipelineStatusResponse
  property_count: 15
  slug: amigo-pipeline-status-response
- name: PlaybackTimeline
  property_count: 11
  slug: amigo-playback-timeline
- name: ProductionEvalDefinition
  property_count: 12
  slug: amigo-production-eval-definition
- name: RegisterAgentDefinitionRequest
  property_count: 2
  slug: amigo-register-agent-definition-request
- name: RegisterAgentDefinitionResponse
  property_count: 7
  slug: amigo-register-agent-definition-response
- name: RegisterSchemaRequest
  property_count: 7
  slug: amigo-register-schema-request
- name: RegisteredFunctionListResponse
  property_count: 2
  slug: amigo-registered-function-list-response
- name: RegisteredFunctionResponse
  property_count: 15
  slug: amigo-registered-function-response
- name: RegisteredFunction
  property_count: 10
  slug: amigo-registered-function
- name: ResolveTemplateRequest
  property_count: 1
  slug: amigo-resolve-template-request
- name: ResolveTemplateResponse
  property_count: 3
  slug: amigo-resolve-template-response
- name: RestIntegrationResponse
  property_count: 13
  slug: amigo-rest-integration-response
- name: ReviewMetrics
  property_count: 6
  slug: amigo-review-metrics
- name: RotateApiKeyRequest
  property_count: 1
  slug: amigo-rotate-api-key-request
- name: SchemaResponse
  property_count: 4
  slug: amigo-schema-response
- name: SessionResponse
  property_count: 2
  slug: amigo-session-response
- name: SourceListItem
  property_count: 9
  slug: amigo-source-list-item
- name: SourceOverviewResponse
  property_count: 15
  slug: amigo-source-overview-response
- name: SqlQueryRequest
  property_count: 1
  slug: amigo-sql-query-request
- name: SqlQueryResponse
  property_count: 3
  slug: amigo-sql-query-response
- name: Response
  property_count: 1
  slug: amigo-src-app-endpoints-admin-get-models-response
- name: Request
  property_count: 2
  slug: amigo-src-app-endpoints-admin-submit-sql-query-request
- name: SyncQueryResponse
  property_count: 4
  slug: amigo-src-app-endpoints-admin-submit-sql-query-response
- name: Request
  property_count: 5
  slug: amigo-src-app-endpoints-conversation-create-conversation-request
- name: src__app__endpoints__conversation__create_conversation__Response
  property_count: 0
  slug: amigo-src-app-endpoints-conversation-create-conversation-response
- name: Request
  property_count: 6
  slug: amigo-src-app-endpoints-conversation-generate-conversation-starter-request
- name: Response
  property_count: 3
  slug: amigo-src-app-endpoints-conversation-get-conversations-response
- name: Response
  property_count: 9
  slug: amigo-src-app-endpoints-conversation-get-interaction-insights-response
- name: Request
  property_count: 2
  slug: amigo-src-app-endpoints-conversation-modify-tags-of-conversation-request
- name: Request
  property_count: 4
  slug: amigo-src-app-endpoints-dynamic-behavior-set-create-dynamic-behavior-set-request
- name: Request
  property_count: 2
  slug: amigo-src-app-endpoints-dynamic-behavior-set-create-dynamic-behavior-set-version-request
- name: Response
  property_count: 3
  slug: amigo-src-app-endpoints-dynamic-behavior-set-get-dynamic-behavior-invocations-response
- name: Response
  property_count: 3
  slug: amigo-src-app-endpoints-dynamic-behavior-set-get-dynamic-behavior-set-versions-response
- name: Response
  property_count: 4
  slug: amigo-src-app-endpoints-dynamic-behavior-set-get-dynamic-behavior-sets-response
- name: Request
  property_count: 4
  slug: amigo-src-app-endpoints-dynamic-behavior-set-update-dynamic-behavior-set-request
- name: Request
  property_count: 5
  slug: amigo-src-app-endpoints-metric-create-metric-request
- name: Request
  property_count: 3
  slug: amigo-src-app-endpoints-metric-evaluate-metrics-request
- name: Response
  property_count: 4
  slug: amigo-src-app-endpoints-metric-get-metric-evaluation-results-response
- name: Response
  property_count: 3
  slug: amigo-src-app-endpoints-metric-get-metric-versions-response
- name: Response
  property_count: 4
  slug: amigo-src-app-endpoints-metric-get-metrics-response
- name: Request
  property_count: 3
  slug: amigo-src-app-endpoints-metric-update-metric-request
- name: Request
  property_count: 6
  slug: amigo-src-app-endpoints-organization-create-agent-version-request
- name: Request
  property_count: 3
  slug: amigo-src-app-endpoints-organization-create-api-key-request
- name: Request
  property_count: 7
  slug: amigo-src-app-endpoints-organization-create-organization-request
- name: Request
  property_count: 9
  slug: amigo-src-app-endpoints-organization-create-service-hierarchical-state-machine-version-request
- name: Response
  property_count: 4
  slug: amigo-src-app-endpoints-organization-get-organization-response
- name: Request
  property_count: 5
  slug: amigo-src-app-endpoints-organization-modify-organization-request
- name: ListResponse
  property_count: 3
  slug: amigo-src-routes-external-role-assignments-list-response
- name: CreateRequest
  property_count: 3
  slug: amigo-src-routes-external-roles-create-request
- name: ListResponse
  property_count: 3
  slug: amigo-src-routes-external-roles-list-response
- name: Request
  property_count: 13
  slug: amigo-src-routes-integrations-create-endpoint-request
- name: Request
  property_count: 8
  slug: amigo-src-routes-integrations-create-integration-request
- name: Request
  property_count: 12
  slug: amigo-src-routes-integrations-update-endpoint-request
- name: Request
  property_count: 7
  slug: amigo-src-routes-integrations-update-integration-request
- name: SuggestionsResponse
  property_count: 1
  slug: amigo-suggestions-response
- name: SwitchChannelRequest
  property_count: 6
  slug: amigo-switch-channel-request
- name: TestInvokeResponse
  property_count: 6
  slug: amigo-test-invoke-response
- name: TraceAnalysisResponse
  property_count: 17
  slug: amigo-trace-analysis-response
- name: TurnRequest
  property_count: 9
  slug: amigo-turn-request
- name: TurnResponse
  property_count: 6
  slug: amigo-turn-response
- name: TurnStreamEvent
  property_count: 0
  slug: amigo-turn-stream-event
- name: UpdateAgentRequest
  property_count: 2
  slug: amigo-update-agent-request
- name: UpdateConfigRequest
  property_count: 8
  slug: amigo-update-config-request
- name: UpdateCustomerRequest
  property_count: 6
  slug: amigo-update-customer-request
- name: UpdateDashboardRequest
  property_count: 7
  slug: amigo-update-dashboard-request
- name: UpdateDataSourceRequest
  property_count: 7
  slug: amigo-update-data-source-request
- name: UpdateOperatorRequest
  property_count: 8
  slug: amigo-update-operator-request
- name: UpdateProductionEvalDefinitionRequest
  property_count: 8
  slug: amigo-update-production-eval-definition-request
- name: UploadFileResponse
  property_count: 6
  slug: amigo-upload-file-response
- name: UpsertRequest
  property_count: 8
  slug: amigo-upsert-request
- name: UsageSummaryResponse
  property_count: 5
  slug: amigo-usage-summary-response
- name: UsageTrendPoint
  property_count: 6
  slug: amigo-usage-trend-point
- name: ValidateAgentDefinitionResponse
  property_count: 4
  slug: amigo-validate-agent-definition-response
- name: WorkspaceBenchmarks
  property_count: 8
  slug: amigo-workspace-benchmarks
- name: WorkspaceResponse
  property_count: 10
  slug: amigo-workspace-response
- name: WorkspaceSSEEvent
  property_count: 0
  slug: amigo-workspace-sseevent
jsonld:
- class_count: 120
  name: Amigo Context
  property_count: 389
  slug: amigo-context
layout: provider
mcp_servers:
- description: Workspace-scoped Model Context Protocol server built into the Amigo Platform API. Exposes world-model read tools to MCP clients and partner agents. Authenticated with a workspace-scoped API key plus a
  name: Amigo MCP Server
  slug: amigo-platform
modified: '2026-07-17'
name: Amigo
nav: Providers
network: true
overview: 'Amigo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 72 APIs, including Account API, Admin API, Agent Definitions API, and 69 more. Tagged areas include Company, Artificial Intelligence, Healthcare, AI Agents, and Voice.


  The Amigo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Amigo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 47 more developer resources.'
plans:
- name: Amigo Plans Pricing
  plan_count: 0
  slug: amigo-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Amigo Rate Limits
  slug: amigo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Amigo API Rules
  rule_count: 16
  severity_counts:
    error: 7
    hint: 0
    info: 4
    warn: 5
  slug: amigo-rules
scopes:
- name: Amigo Scopes
  scope_count: 53
  slug: amigo-scopes
  summary_line: 53 scopes
score:
  band: exemplar
  composite: 82.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 12.1
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 69.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 82.81
  coverage:
    artifact_dirs: 46
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 82.0
    discoverability: 76.7
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 82.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 15.3
      derived: 0
      marker_coverage: 15.3
      total: 72
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/amigo/amigo-2026-07-25T200104.png
security:
- kind: authentication
  name: Amigo Authentication
  slug: amigo-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Amigo Domain Security
  slug: amigo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Amigo Trust Center
  slug: amigo-trust-center
  summary_line: SOC 2 Type II, HIPAA, HITRUST, GDPR
skill_count: 3
skills:
- name: amigo-configure-webhooks
  slug: amigo-configure-webhooks
  url: https://artifacts.apis.io/amigo/skills/amigo-configure-webhooks.md
- name: amigo-place-outbound-call
  slug: amigo-place-outbound-call
  url: https://artifacts.apis.io/amigo/skills/amigo-place-outbound-call.md
- name: amigo-run-a-conversation
  slug: amigo-run-a-conversation
  url: https://artifacts.apis.io/amigo/skills/amigo-run-a-conversation.md
slug: amigo
tags:
- Company
- Artificial Intelligence
- Healthcare
- AI Agents
- Voice
- Clinical
- Conversational AI
- FHIR
- Electronic Health Records
- HIPAA
website: https://www.amigo.ai/
---
