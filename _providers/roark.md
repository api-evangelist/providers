---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 105
  human_in_the_loop: 2
  name: Roark Agentic Access
  operation_count: 191
  slug: roark-agentic-access
  summary_line: 191 operations · 105 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Agent API from Roark — 10 operation(s) for agent.
  name: Roark Agent API
  phrasing_intents:
  - id: getV1AgentByAgentIdPrompts
    intent: List an agent's prompt lineages
    question: Which prompt lineages exist for my agent?
  - id: putV1AgentByAgentIdPrompts
    intent: Set an agent's API-managed prompt
    question: Can I set an API-managed prompt on my agent?
  - id: getV1AgentByAgentIdPromptsByPromptIdVersions
    intent: List one prompt's version history
    question: What versions has one of my agent's prompts gone through?
  - id: getV1AgentByAgentIdVersions
    intent: List an agent's published versions
    question: Which published versions of my agent exist?
  - id: getV1AgentByAgentIdVersionsByVersionId
    intent: Get one agent version
    question: What settings does a specific agent version have?
  - id: postV1AgentByAgentIdVersionsByVersionIdRollback
    intent: Roll an agent back to a version
    question: Can I roll my agent back to an older version?
  - id: getV1AgentByAgentIdDraft
    intent: Get an agent's open draft
    question: What is my agent's open draft doing right now?
  - id: postV1AgentByAgentIdDraft
    intent: Start a new agent draft
    question: Can I open a new draft on my agent?
  phrasing_ops: 17
  slug: roark-agent-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Agent Config API from Roark — 5 operation(s) for agent config.
  name: Roark Agent Config API
  phrasing_intents:
  - id: postV1Agent-configByKeyResolve
    intent: Resolve a session's agent config
    question: How does an agent fetch its config when a session starts?
  - id: getV1Agent-config
    intent: List managed agent configs
    question: Which agent configs are managed in this project?
  - id: getV1Agent-configByKey
    intent: Get one managed agent config
    question: What does a specific managed config contain?
  - id: putV1Agent-configByKey
    intent: Write a new config revision
    question: How do I add a new revision to a config channel?
  - id: postV1Agent-configByKeyPromote
    intent: Promote staging to production
    question: How do I make the staging config the production one?
  - id: deleteV1Agent-configByKeyStaging
    intent: Discard the staging config
    question: How do I clear the staging revision of a config?
  phrasing_ops: 6
  slug: roark-agent-config-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Agent Endpoint API from Roark — 2 operation(s) for agent endpoint.
  name: Roark Agent Endpoint API
  phrasing_intents:
  - id: getV1AgentEndpoint
    intent: List agent phone endpoints
    question: Which phone numbers are set up as agent endpoints for my project?
  - id: postV1AgentEndpoint
    intent: Add a phone endpoint for an agent
    question: How do I add a phone number so agents can call it?
  - id: getV1AgentEndpointByEndpointId
    intent: Get an agent endpoint
    question: What number and direction does a specific agent endpoint have?
  - id: putV1AgentEndpointByEndpointId
    intent: Update an agent endpoint
    question: Can I change the environment an agent endpoint runs in?
  phrasing_ops: 4
  slug: roark-agent-endpoint-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Analytics API from Roark — 2 operation(s) for analytics.
  name: Roark Analytics API
  phrasing_intents:
  - id: getV1AnalyticsSchema
    intent: Read the analytics schema
    question: What metrics, filters and breakdowns can I use in analytics queries?
  - id: postV1AnalyticsQuery
    intent: Run an analytics query
    question: How do I get conversation counts over a time range?
  phrasing_ops: 2
  slug: roark-analytics-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Autoimprove API from Roark — 7 operation(s) for autoimprove.
  name: Roark Autoimprove API
  phrasing_intents:
  - id: getV1AutoimproveJob
    intent: List Autoimprove jobs
    question: Which Autoimprove jobs have run on my agent?
  - id: postV1AutoimproveJob
    intent: Start an Autoimprove job
    question: How do I get Roark to improve my agent toward a metric?
  - id: getV1AutoimproveJobByJobId
    intent: Get an Autoimprove job
    question: What did Roark do in a particular Autoimprove job?
  - id: postV1AutoimproveJobByJobIdGuidance
    intent: Send guidance to a running Autoimprove job
    question: Can I steer Roark mid-job with a note?
  - id: postV1AutoimproveJobByJobIdAnswer
    intent: Answer a question Roark asked
    question: What do I do when an Autoimprove job asks a question?
  - id: postV1AutoimproveJobByJobIdCancel
    intent: Cancel an Autoimprove job
    question: Can I stop an Autoimprove job that is still running?
  - id: postV1AutoimproveJobByJobIdPromote
    intent: Promote a verified Autoimprove job to production
    question: How do I apply verified changes from an Autoimprove job to production?
  - id: postV1AutoimproveJobByJobIdDismiss
    intent: Dismiss a verified Autoimprove job
    question: Can I discard an Autoimprove job without promoting it?
  phrasing_ops: 8
  slug: roark-autoimprove-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Benchmark API from Roark — 6 operation(s) for benchmark.
  name: Roark Benchmark API
  phrasing_intents:
  - id: getV1BenchmarkSuite
    intent: List benchmark suites with results
    question: Which benchmark suites have published results?
  - id: getV1BenchmarkMetric
    intent: List metrics a suite version published
    question: Which metrics did a particular suite version publish?
  - id: getV1BenchmarkLeaderboard
    intent: Get a benchmark leaderboard
    question: What is the leaderboard for a suite version?
  - id: getV1BenchmarkTargetByTargetKeyScore-sample
    intent: List score samples behind a target
    question: Why is a target's aggregate score what it is?
  - id: getV1BenchmarkTargetByTargetKeyHistory
    intent: List a target's published generations
    question: Has this model regressed over its published generations?
  - id: getV1BenchmarkTargetByTargetKey
    intent: Get a benchmark target's published numbers
    question: What are the published aggregate numbers for a target?
  phrasing_ops: 6
  slug: roark-benchmark-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Call API from Roark — 9 operation(s) for call.
  name: Roark Call API
  phrasing_intents:
  - id: getV1Call
    intent: List calls in a project
    question: Which calls have been processed in my Roark Analytics project?
  - id: postV1Call
    intent: Create a call with recording and agents
    question: How do I import a call recording along with its transcript and agents?
  - id: getV1CallByCallId
    intent: Get a call by ID
    question: What details are stored for one call?
  - id: deleteV1CallByCallId
    intent: Delete a call
    question: How do I delete a call and its analysis?
  - id: postV1CallBatch-delete
    intent: Delete calls in bulk
    question: Can I delete many calls in one request?
  - id: getV1CallByCallIdSentiment-run
    intent: List a call's sentiment runs
    question: What emotional tone did a call have according to sentiment runs?
  - id: getV1CallByCallIdMetrics
    intent: Get a call's metrics
    question: What metrics were computed for a call?
  - id: getV1CallByCallIdTranscript
    intent: Get a call's transcript
    question: Can I fetch the transcript of a call?
  phrasing_ops: 11
  slug: roark-call-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Chat API from Roark — 4 operation(s) for chat.
  name: Roark Chat API
  phrasing_intents:
  - id: getV1Chat
    intent: List chats in a project
    question: Which chats have been recorded in my Roark Analytics project?
  - id: postV1Chat
    intent: Record a chat with messages and tools
    question: How do I record a chat session with its messages and tool invocations?
  - id: getV1ChatById
    intent: Get a chat
    question: What are the details of a specific chat?
  - id: getV1ChatByIdTranscript
    intent: Get a chat's transcript
    question: What did the agents and customers actually say in a chat?
  - id: getV1ChatByIdMetrics
    intent: Get a chat's metrics
    question: What metrics were computed for a chat?
  phrasing_ops: 5
  slug: roark-chat-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The CLI Auth API from Roark — 1 operation(s) for cli auth.
  name: Roark CLI Auth API
  phrasing_intents:
  - id: postV1CliAuthToken
    intent: Exchange a CLI auth code for an API key
    question: How do I turn a CLI authorization code into an API key?
  phrasing_ops: 1
  slug: roark-cli-auth-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Config API from Roark — 2 operation(s) for config.
  name: Roark Config API
  phrasing_intents:
  - id: postV1ConfigDiff
    intent: Preview changes a config bundle would make
    question: What would change if I applied this config bundle without writing anything?
  - id: postV1ConfigApply
    intent: Apply a config-as-code bundle
    question: How do I reconcile my Roark config with a config-as-code bundle?
  phrasing_ops: 2
  slug: roark-config-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Customer Flow API from Roark — 5 operation(s) for customer flow.
  name: Roark Customer Flow API
  phrasing_intents:
  - id: getV1Customer-flow
    intent: List customer flows
    question: Which customer flows have been set up for agent testing?
  - id: postV1Customer-flow
    intent: Create a customer flow
    question: How do I create a new customer flow for agent testing?
  - id: getV1Customer-flowByFlowId
    intent: Get a customer flow
    question: What are the happy path and edge cases of a customer flow?
  - id: putV1Customer-flowByFlowId
    intent: Update a customer flow
    question: How do I change the branching mode of an existing customer flow?
  - id: deleteV1Customer-flowByFlowId
    intent: Delete a customer flow
    question: How do I delete a customer flow?
  - id: putV1Customer-flowByFlowIdGraph
    intent: Replace a scripted flow's steps
    question: How do I change the conversation graph of a scripted flow?
  - id: putV1Customer-flowByFlowIdHappy-path
    intent: Update a flow's happy path
    question: How do I change the persona or environment of a flow's happy path?
  - id: postV1Customer-flowByFlowIdDuplicate
    intent: Duplicate a customer flow
    question: How do I copy a customer flow into my own project?
  phrasing_ops: 8
  slug: roark-customer-flow-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Customer Flow Edge Case API from Roark — 3 operation(s) for customer flow edge case.
  name: Roark Customer Flow Edge Case API
  phrasing_intents:
  - id: postV1Customer-flowByFlowIdEdge-case
    intent: Add an edge case to a flow
    question: How do I add a variant to a scripted flow that handles a rare user path?
  - id: putV1Customer-flowByFlowIdEdge-caseByEdgeCaseId
    intent: Update an edge case
    question: Can I change the persona or environment an edge case runs as?
  - id: deleteV1Customer-flowByFlowIdEdge-caseByEdgeCaseId
    intent: Remove an edge case
    question: How do I delete a variant from a scripted flow?
  - id: postV1Customer-flowByFlowIdEdge-caseByEdgeCaseIdPromote
    intent: Promote an edge case to the happy path
    question: How do I make a rare user path the flow's happy path?
  phrasing_ops: 4
  slug: roark-customer-flow-edge-case-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Dashboard API from Roark — 6 operation(s) for dashboard.
  name: Roark Dashboard API
  phrasing_intents:
  - id: getV1Dashboard
    intent: List dashboards
    question: Which dashboards exist in my Roark Analytics project?
  - id: postV1Dashboard
    intent: Create a dashboard with widgets
    question: How do I build a new dashboard from analytics queries?
  - id: getV1DashboardByDashboardId
    intent: Get a dashboard's widgets
    question: What widgets are on a particular dashboard?
  - id: putV1DashboardByDashboardId
    intent: Update a dashboard
    question: How do I change the time range or filters on an existing dashboard?
  - id: deleteV1DashboardByDashboardId
    intent: Delete a dashboard
    question: How do I delete a dashboard and its widgets?
  - id: getV1DashboardByDashboardIdData
    intent: Run all widgets on a dashboard
    question: How do I get the live data behind every widget on a dashboard?
  - id: postV1DashboardByDashboardIdWidget
    intent: Add a widget to a dashboard
    question: How do I add a chart widget to the top of a dashboard?
  - id: putV1DashboardByDashboardIdWidgetByWidgetId
    intent: Replace a dashboard widget
    question: How do I change the measures or filters of one widget on a dashboard?
  phrasing_ops: 10
  slug: roark-dashboard-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Roark — 1 operation(s) for health.
  name: Roark Health API
  phrasing_intents:
  - id: getHealth
    intent: Check API and dependency health
    question: Is the Roark API up right now?
  phrasing_ops: 1
  slug: roark-health-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The HTTP Request Definition API from Roark — 2 operation(s) for http request definition.
  name: Roark HTTP Request Definition API
  phrasing_intents:
  - id: getV1Http-request-definition
    intent: List HTTP request definitions
    question: Which HTTP request definitions are set up in my Roark project?
  - id: postV1Http-request-definition
    intent: Create an HTTP request definition
    question: How do I define a new HTTP request that my agent can send?
  - id: getV1Http-request-definitionByDefinitionId
    intent: Get an HTTP request definition
    question: What URL and method does a specific HTTP request definition use?
  - id: putV1Http-request-definitionByDefinitionId
    intent: Update an HTTP request definition
    question: Can I change the URL or body of an existing HTTP request definition?
  phrasing_ops: 4
  slug: roark-http-request-definition-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Issue API from Roark — 2 operation(s) for issue.
  name: Roark Issue API
  phrasing_intents:
  - id: getV1Issue
    intent: List issues
    question: What issues have been logged in my Roark project?
  - id: postV1Issue
    intent: Open an issue from the API
    question: How do I open a new issue through the API?
  - id: getV1IssueByIssueId
    intent: Get an issue with its evidence
    question: Can I see the evidence rows attached to a specific issue?
  phrasing_ops: 3
  slug: roark-issue-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Knowledge Base API from Roark — 2 operation(s) for knowledge base.
  name: Roark Knowledge Base API
  phrasing_intents:
  - id: getV1Knowledge-base
    intent: List knowledge bases
    question: Which knowledge bases exist in my Roark Analytics project?
  - id: postV1Knowledge-base
    intent: Create a knowledge base
    question: How do I add a new knowledge base to my project?
  - id: getV1Knowledge-baseById
    intent: Get a knowledge base
    question: What metadata is stored for one knowledge base?
  phrasing_ops: 3
  slug: roark-knowledge-base-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Me API from Roark — 3 operation(s) for me.
  name: Roark Me API
  phrasing_intents:
  - id: getV1Me
    intent: Describe my own credential
    question: What scope and permissions does the credential I'm using have?
  - id: getV1MeApi-keys
    intent: List my personal credentials
    question: Which personal API keys have I created?
  - id: postV1MeApi-keys
    intent: Create a personal API key
    question: How do I mint a new API key that acts as me?
  - id: deleteV1MeApi-keysById
    intent: Revoke one of my personal credentials
    question: How do I revoke a personal API key I no longer need?
  phrasing_ops: 4
  slug: roark-me-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Metric API from Roark — 5 operation(s) for metric.
  name: Roark Metric API
  phrasing_intents:
  - id: getV1MetricDefinitions
    intent: List metric definitions
    question: Which metrics are available in my Roark project?
  - id: postV1MetricDefinitions
    intent: Create a custom metric definition
    question: How do I create a custom metric that scores responses with an LLM?
  - id: getV1MetricDefinitionsByIdOrSlug
    intent: Get a metric definition
    question: What calculation type and scope does a particular metric have?
  - id: putV1MetricDefinitionsByIdOrSlug
    intent: Update a custom metric definition
    question: Can I rename a custom metric definition?
  - id: deleteV1MetricDefinitionsByIdOrSlug
    intent: Delete a custom metric definition
    question: How do I archive a custom metric I no longer use?
  - id: postV1MetricDefinitionsByIdOrSlugThresholds
    intent: Create a threshold on a metric
    question: How do I create a boolean threshold that fires when a metric crosses a value?
  - id: getV1MetricDefinitionsByIdOrSlugVariants
    intent: List a metric's variants
    question: What variants of a metric does my organization have?
  - id: postV1MetricDefinitionsByIdOrSlugVariants
    intent: Create a metric variant
    question: How do I add a new configuration of a metric for my organization?
  phrasing_ops: 11
  slug: roark-metric-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Metric Collection Job API from Roark — 5 operation(s) for metric collection job.
  name: Roark Metric Collection Job API
  phrasing_intents:
  - id: getV1MetricCollection-jobs
    intent: List metric collection jobs
    question: Which metric collection jobs have run in my project?
  - id: postV1MetricCollection-jobs
    intent: Collect metrics over calls or chats
    question: How do I score a batch of calls with my metric policy?
  - id: getV1MetricCollection-jobsByJobId
    intent: Get a metric collection job's progress
    question: How far along is a metric collection job?
  - id: postV1MetricCollection-jobsByJobIdRetry
    intent: Retry a failed metric collection job
    question: How do I re-run a metric collection job that failed?
  - id: postV1MetricCollection-jobsByJobIdCancel
    intent: Cancel a running metric collection job
    question: How do I stop a metric collection job that is still running?
  - id: getV1MetricCollection-jobsByJobIdMetric-values
    intent: Get the metric values a job produced
    question: What metric values did a collection job actually produce?
  phrasing_ops: 6
  slug: roark-metric-collection-job-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Metric Policy API from Roark — 2 operation(s) for metric policy.
  name: Roark Metric Policy API
  phrasing_intents:
  - id: getV1MetricPolicies
    intent: List metric policies
    question: Which metrics does my project collect, and under what conditions?
  - id: postV1MetricPolicies
    intent: Create a metric policy
    question: How do I start collecting metrics for a new modality?
  - id: getV1MetricPoliciesByPolicyId
    intent: Get a metric policy
    question: What conditions and metrics does one policy use?
  - id: putV1MetricPoliciesByPolicyId
    intent: Update a metric policy
    question: Can I change the conditions on an existing policy?
  - id: deleteV1MetricPoliciesByPolicyId
    intent: Delete a metric policy
    question: How do I stop collecting metrics for a modality?
  phrasing_ops: 5
  slug: roark-metric-policy-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Organization Project API Key API from Roark — 2 operation(s) for organization project api key.
  name: Roark Organization Project API Key API
  phrasing_intents:
  - id: getV1OrgProjectByProjectIdApi-key
    intent: List a project's API keys
    question: Which API keys exist for a Roark project?
  - id: postV1OrgProjectByProjectIdApi-key
    intent: Generate a project API key
    question: How do I mint a new API key scoped to one project?
  - id: deleteV1OrgProjectByProjectIdApi-keyByKeyId
    intent: Revoke a project API key
    question: How do I deactivate a project-scoped API key?
  phrasing_ops: 3
  slug: roark-organization-project-api-key-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Organization Project API from Roark — 2 operation(s) for organization project.
  name: Roark Organization Project API
  phrasing_intents:
  - id: getV1OrgProject
    intent: List projects in my organization
    question: Which projects exist in the organization my API key belongs to?
  - id: postV1OrgProject
    intent: Create a project
    question: How do I create a new project with the default dashboard and alerts?
  - id: getV1OrgProjectByProjectId
    intent: Get a project
    question: What are the details of one project in my organization?
  - id: putV1OrgProjectByProjectId
    intent: Rename, redescribe or reclassify a project
    question: How do I rename an existing project?
  - id: deleteV1OrgProjectByProjectId
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: roark-organization-project-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Organization Project Member API from Roark — 2 operation(s) for organization project member.
  name: Roark Organization Project Member API
  phrasing_intents:
  - id: getV1OrgProjectByProjectIdMember
    intent: List members of a project
    question: Who are the active and pending members of a project?
  - id: postV1OrgProjectByProjectIdMember
    intent: Invite a user to a project
    question: How do I invite someone to a project by email?
  - id: putV1OrgProjectByProjectIdMemberByMemberId
    intent: Change a project member's role
    question: Can I promote or demote an existing project member?
  - id: deleteV1OrgProjectByProjectIdMemberByMemberId
    intent: Remove a member from a project
    question: How do I remove someone from a project?
  phrasing_ops: 4
  slug: roark-organization-project-member-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Phone Number API from Roark — 4 operation(s) for phone number.
  name: Roark Phone Number API
  phrasing_intents:
  - id: getV1Phone-number
    intent: List phone numbers
    question: Which phone numbers does my project own?
  - id: postV1Phone-number
    intent: Buy a phone number
    question: Can I get a new phone number for our project?
  - id: getV1Phone-numberAvailable
    intent: Search available phone numbers
    question: What phone numbers are still available for purchase?
  - id: getV1Phone-numberAllowance
    intent: Check the phone number allowance
    question: How many free phone numbers does my organization get?
  - id: putV1Phone-numberByPhoneNumberId
    intent: Relabel or reassign a number
    question: Can I change the name on a phone number?
  - id: deleteV1Phone-numberByPhoneNumberId
    intent: Release a phone number
    question: How do I give a phone number back to the carrier?
  phrasing_ops: 6
  slug: roark-phone-number-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Project API from Roark — 1 operation(s) for project.
  name: Roark Project API
  phrasing_intents:
  - id: getV1Projects
    intent: List projects I can access
    question: Which Roark Analytics projects can I act on with my API key?
  phrasing_ops: 1
  slug: roark-project-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Prospect Simulation API from Roark — 3 operation(s) for prospect simulation.
  name: Roark Prospect Simulation API
  phrasing_intents:
  - id: postV1PublicProspect-simRun
    intent: Run a free prospect simulation
    question: How do I run a canned scenario against a phone number?
  - id: getV1PublicProspect-simReportByToken
    intent: Read a prospect simulation teaser report
    question: Is my prospect simulation ready?
  - id: getV1PublicProspect-simReportByTokenObserver-url
    intent: Watch a prospect simulation live
    question: Can I watch a prospect call live?
  phrasing_ops: 3
  slug: roark-prospect-simulation-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Simulation API from Roark — 10 operation(s) for simulation.
  name: Roark Simulation API
  phrasing_intents:
  - id: postV1SimulationRun
    intent: Run a simulation plan
    question: How do I run a built-in simulation template?
  - id: postV1SimulationRun-group
    intent: Group runs into a run group
    question: How do I combine several runs into one group report?
  - id: getV1SimulationRun-group
    intent: List simulation run groups
    question: Which simulation run groups have been run in my project?
  - id: getV1SimulationRun-groupByGroupId
    intent: Get a run group and its report
    question: What runs are in a particular run group?
  - id: deleteV1SimulationRun-groupByGroupId
    intent: Delete a run group
    question: How do I delete a run group without touching its runs?
  - id: postV1SimulationRun-groupByGroupIdReport
    intent: Regenerate a run group report
    question: How do I refresh the combined report of a run group?
  - id: getV1SimulationGroup
    intent: List saved simulation groups
    question: Which saved simulation groups exist in my project?
  - id: postV1SimulationGroup
    intent: Save a simulation group
    question: How do I save a set of plans to run together?
  phrasing_ops: 17
  slug: roark-simulation-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Simulation Environment API from Roark — 2 operation(s) for simulation environment.
  name: Roark Simulation Environment API
  phrasing_intents:
  - id: getV1SimulationEnvironment
    intent: List simulation environments
    question: Which noise environments can I use for customer flow variants?
  - id: postV1SimulationEnvironment
    intent: Create a simulation environment
    question: How do I add a custom noise bed for my customer flow variants?
  - id: getV1SimulationEnvironmentByEnvironmentId
    intent: Get a simulation environment
    question: What noise bed and volume does a specific environment use?
  - id: putV1SimulationEnvironmentByEnvironmentId
    intent: Update a simulation environment
    question: How do I change the noise level of an environment I already made?
  - id: deleteV1SimulationEnvironmentByEnvironmentId
    intent: Delete a simulation environment
    question: How do I remove a simulation environment I no longer use?
  phrasing_ops: 5
  slug: roark-simulation-environment-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Simulation Job API from Roark — 3 operation(s) for simulation job.
  name: Roark Simulation Job API
  phrasing_intents:
  - id: getV1SimulationJobLookup
    intent: Look up a simulation by phone number
    question: Which simulation job was a given Roark phone number used in?
  - id: getV1SimulationJobByJobId
    intent: Get a simulation job by ID
    question: How do I fetch one simulation run by its ID?
  - id: getV1SimulationJobByJobIdTool-mock
    intent: List mocked tool invocations in a simulation
    question: What did the agent try to call and how was each tool mocked during a simulation?
  phrasing_ops: 3
  slug: roark-simulation-job-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Simulation Persona API from Roark — 2 operation(s) for simulation persona.
  name: Roark Simulation Persona API
  phrasing_intents:
  - id: getV1Persona
    intent: List personas
    question: Which personas exist in my Roark Analytics project?
  - id: postV1Persona
    intent: Create a persona
    question: How do I create a persona that speaks a given language with a specific accent?
  - id: getV1PersonaByPersonaId
    intent: Get a persona
    question: What language and accent does a particular persona have?
  - id: putV1PersonaByPersonaId
    intent: Update a persona
    question: How do I change the accent or gender of an existing persona?
  - id: deleteV1PersonaByPersonaId
    intent: Delete a persona
    question: How do I hide a persona from new simulations?
  phrasing_ops: 5
  slug: roark-simulation-persona-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Simulation Run Plan API from Roark — 2 operation(s) for simulation run plan.
  name: Roark Simulation Run Plan API
  phrasing_intents:
  - id: getV1SimulationPlan
    intent: List simulation run plans
    question: Which simulation run plans have I saved?
  - id: postV1SimulationPlan
    intent: Create a reusable simulation run plan
    question: How do I save a reusable run plan for simulations?
  - id: putV1SimulationPlanByPlanId
    intent: Update a simulation run plan
    question: How do I change the number of iterations in an existing run plan?
  - id: deleteV1SimulationPlanByPlanId
    intent: Delete a simulation run plan
    question: How do I remove a simulation run plan I no longer need?
  - id: getV1SimulationPlanByPlanId
    intent: Get a simulation run plan
    question: What settings does a particular run plan use?
  phrasing_ops: 5
  slug: roark-simulation-run-plan-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Simulation Run Plan Job API from Roark — 7 operation(s) for simulation run plan job.
  name: Roark Simulation Run Plan Job API
  phrasing_intents:
  - id: getV1SimulationPlanJobs
    intent: List simulation run plan jobs
    question: Which simulation run plan jobs are still in progress?
  - id: getV1SimulationPlanJobByJobId
    intent: Get a simulation plan job
    question: What calls were run in a particular simulation plan job?
  - id: postV1SimulationPlanJobByJobIdCancel
    intent: Cancel a simulation plan job
    question: How do I stop a simulation run that is still running?
  - id: postV1SimulationPlanByPlanIdJob
    intent: Run a simulation plan
    question: How do I run a simulation run plan?
  - id: getV1SimulationPlanJobByJobIdResults
    intent: Get simulation run results
    question: What was the verdict and score of a simulation run?
  - id: postV1SimulationPlanJobByJobIdDebrief
    intent: Generate a simulation run debrief
    question: How do I get the executive summary and failure themes for a simulation run?
  - id: getV1SimulationPlanJobByJobIdCost
    intent: Get simulation run cost
    question: How much did a simulation run cost?
  phrasing_ops: 7
  slug: roark-simulation-run-plan-job-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Simulation Template API from Roark — 1 operation(s) for simulation template.
  name: Roark Simulation Template API
  phrasing_intents:
  - id: getV1SimulationTemplate
    intent: List built-in simulation templates
    question: What built-in simulations come with Roark Analytics?
  phrasing_ops: 1
  slug: roark-simulation-template-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Usage API from Roark — 1 operation(s) for usage.
  name: Roark Usage API
  phrasing_intents:
  - id: getV1Usage
    intent: Report usage and cost by project
    question: How much has each of my projects cost this month?
  phrasing_ops: 1
  slug: roark-usage-api
- baseURL: https://api.roark.ai
  baseurl_source: declared
  description: The Webhook API from Roark — 2 operation(s) for webhook.
  name: Roark Webhook API
  phrasing_intents:
  - id: getV1Webhook
    intent: List webhook subscriptions
    question: Which events am I subscribed to for webhooks?
  - id: postV1Webhook
    intent: Create a webhook
    question: How do I start receiving notifications when events happen?
  - id: getV1WebhookByWebhookId
    intent: Get a webhook and its subscriptions
    question: What events does a specific webhook subscribe to?
  - id: deleteV1WebhookByWebhookId
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 4
  slug: roark-webhook-api
artifact_total: 116
asyncapis:
- description: ''
  name: Roark Webhooks
  slug: roark-webhooks
common:
- group: other
  href: https://artifacts.apis.io/roark/capabilities/roark-capability-edges.yml
  title: Roark Business Capability Map
  type: CapabilityMap
  url: capabilities/roark-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roark/agentic-access/roark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roark-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/roark/plans/roark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roark-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roark/rules/roark-rules.yml
  title: ''
  type: Spectral
  url: rules/roark-rules.yml
- group: design
  href: https://artifacts.apis.io/roark/json-ld/roark-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roark-context.jsonld
- group: design
  href: https://artifacts.apis.io/roark/vocabulary/roark-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roark-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/roark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/roark/asyncapi/roark-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/roark-webhooks.yml
- group: design
  href: https://artifacts.apis.io/roark/data-model/roark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roark-data-model.yml
- group: operate
  href: https://artifacts.apis.io/roark/changelog/roark-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roark-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://roark.ai/security
- group: auth
  href: https://artifacts.apis.io/roark/authentication/roark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roark-authentication.yml
- group: design
  href: https://artifacts.apis.io/roark/errors/roark-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roark-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roark/conformance/roark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roark-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roark/llms/roark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roark-llms.txt
- group: other
  href: https://artifacts.apis.io/roark/a2a/roark-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/roark-a2a.yml
- group: other
  href: https://artifacts.apis.io/roark/hosts/roark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roark-hosts.yml
- group: other
  href: https://artifacts.apis.io/roark/vendors/roark-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roark-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://changelog.roark.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roark.ai
- group: auth
  title: ''
  type: Security
  url: https://roark.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platform.roark.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/roarkhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.roark.ai/changelog
- group: auth
  href: https://artifacts.apis.io/roark/security/roark-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/roark-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/roark/security/roark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roark.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.roark.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.roark.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.roark.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.roark.ai/documentation/getting-started/introduction
- group: company
  title: ''
  type: Blog
  url: https://roark.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://roark.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://roark.ai/signup
- group: commercial
  href: https://artifacts.apis.io/roark/terms/roark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roark/privacy/roark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roark/compliance/roark-compliance.yml
  title: ''
  type: Attestations
  url: compliance/roark-compliance.yml
- group: other
  href: https://artifacts.apis.io/roark/eligibility/roark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roark/ai-preferences/roark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roark-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/roarkhq/mcp-roark-analytics
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/roarkhq/cli-roark-analytics
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.roark.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.roark.ai/.well-known/skills/index.json
created: '2026-10-29'
description: Roark provides a platform for voice AI testing, evaluation, and continuous improvement. Their services include simulation testing, post‑call analysis, human review, and self‑improvement loops for voice agents across industries such as healthcare, finance, insurance, and retail. Roark helps organizations ensure production‑grade voice AI performance by offering load testing, health checks, benchmarking, and detailed analytics, enabling rapid iteration and reliable deployment of conversational agents.
finops:
- has_sources: true
  method: derived
  name: Roark Finops
  primary_unit: ''
  service_category: ''
  slug: roark-finops
  template: true
image: https://roark.ai/og.png
json_schemas:
- name: AddFlowEdgeCaseInput
  property_count: 8
  slug: roark-add-flow-edge-case-input
- name: AgentEndpointDetailResponse
  property_count: 10
  slug: roark-agent-endpoint-detail-response
- name: AgentVersionResponse
  property_count: 50
  slug: roark-agent-version-response
- name: AnalyticsQuery
  property_count: 8
  slug: roark-analytics-query
- name: AnalyticsResult
  property_count: 6
  slug: roark-analytics-result
- name: AnalyticsSchema
  property_count: 8
  slug: roark-analytics-schema
- name: AppendToolInvocationsRequest
  property_count: 2
  slug: roark-append-tool-invocations-request
- name: AppendToolInvocationsResponse
  property_count: 5
  slug: roark-append-tool-invocations-response
- name: AutoimproveJobDetail
  property_count: 28
  slug: roark-autoimprove-job-detail
- name: AutoimproveJob
  property_count: 27
  slug: roark-autoimprove-job
- name: AutoimproveTextInput
  property_count: 1
  slug: roark-autoimprove-text-input
- name: BenchmarkGeneration
  property_count: 10
  slug: roark-benchmark-generation
- name: BenchmarkLeaderboardRow
  property_count: 2
  slug: roark-benchmark-leaderboard-row
- name: BenchmarkMetric
  property_count: 5
  slug: roark-benchmark-metric
- name: BenchmarkScoreSample
  property_count: 6
  slug: roark-benchmark-score-sample
- name: BenchmarkSuite
  property_count: 4
  slug: roark-benchmark-suite
- name: BenchmarkTarget
  property_count: 10
  slug: roark-benchmark-target
- name: CallCost
  property_count: 6
  slug: roark-call-cost
- name: CallCreate
  property_count: 16
  slug: roark-call-create
- name: ChatCreate
  property_count: 11
  slug: roark-chat-create
- name: ConfigApplyResponse
  property_count: 2
  slug: roark-config-apply-response
- name: ConfigBundle
  property_count: 2
  slug: roark-config-bundle
- name: ConfigDiffResponse
  property_count: 2
  slug: roark-config-diff-response
- name: CreateAgentEndpointInput
  property_count: 6
  slug: roark-create-agent-endpoint-input
- name: CreateAutoimproveJobInput
  property_count: 9
  slug: roark-create-autoimprove-job-input
- name: CreateCustomerFlowInput
  property_count: 0
  slug: roark-create-customer-flow-input
- name: CreateHttpRequestDefinitionInput
  property_count: 6
  slug: roark-create-http-request-definition-input
- name: CreateIssueInput
  property_count: 4
  slug: roark-create-issue-input
- name: CreateMyApiKeyInput
  property_count: 5
  slug: roark-create-my-api-key-input
- name: CreateMyApiKeyResponse
  property_count: 11
  slug: roark-create-my-api-key-response
- name: DashboardInput
  property_count: 6
  slug: roark-dashboard-input
- name: Dashboard
  property_count: 10
  slug: roark-dashboard
- name: DuplicateCustomerFlowInput
  property_count: 2
  slug: roark-duplicate-customer-flow-input
- name: FlowVariant
  property_count: 0
  slug: roark-flow-variant
- name: GetCustomerFlowsResponse
  property_count: 2
  slug: roark-get-customer-flows-response
- name: GetSimulationPlanJobResponse
  property_count: 11
  slug: roark-get-simulation-plan-job-response
- name: HealthResponse
  property_count: 3
  slug: roark-health-response
- name: HttpRequestDefinitionCreateResponse
  property_count: 12
  slug: roark-http-request-definition-create-response
- name: HttpRequestDefinitionResponse
  property_count: 11
  slug: roark-http-request-definition-response
- name: Issue
  property_count: 18
  slug: roark-issue
- name: ListAgentVersionsResponse
  property_count: 2
  slug: roark-list-agent-versions-response
- name: ManagedAgentConfigDetail
  property_count: 8
  slug: roark-managed-agent-config-detail
- name: ManagedAgentConfig
  property_count: 7
  slug: roark-managed-agent-config
- name: MeApiKeyListResponse
  property_count: 1
  slug: roark-me-api-key-list-response
- name: MeApiKeyRevokeResponse
  property_count: 2
  slug: roark-me-api-key-revoke-response
- name: MeResponse
  property_count: 6
  slug: roark-me-response
- name: MetricCollectionJobMetricValuesResponse
  property_count: 0
  slug: roark-metric-collection-job-metric-values-response
- name: PublishAgentDraftInput
  property_count: 2
  slug: roark-publish-agent-draft-input
- name: ReplaceFlowStepsResponse
  property_count: 5
  slug: roark-replace-flow-steps-response
- name: ResolveManagedConfigRequest
  property_count: 2
  slug: roark-resolve-managed-config-request
- name: ResolveManagedConfigResponse
  property_count: 5
  slug: roark-resolve-managed-config-response
- name: RollbackAgentVersionInput
  property_count: 2
  slug: roark-rollback-agent-version-input
- name: SetAgentPromptResponse
  property_count: 3
  slug: roark-set-agent-prompt-response
- name: SimulationJobResponse
  property_count: 20
  slug: roark-simulation-job-response
- name: Threshold metric
  property_count: 17
  slug: roark-threshold-metric-response
- name: UpdateAgentDraftInput
  property_count: 2
  slug: roark-update-agent-draft-input
- name: UpdateAgentEndpointInput
  property_count: 3
  slug: roark-update-agent-endpoint-input
- name: UpdateCallPropertiesRequest
  property_count: 2
  slug: roark-update-call-properties-request
- name: UpdateCallPropertiesResponse
  property_count: 6
  slug: roark-update-call-properties-response
- name: UpdateCustomerFlowInput
  property_count: 7
  slug: roark-update-customer-flow-input
- name: UpdateDashboardInput
  property_count: 6
  slug: roark-update-dashboard-input
- name: UpdateFlowVariantInput
  property_count: 8
  slug: roark-update-flow-variant-input
- name: UpdateHttpRequestDefinitionInput
  property_count: 5
  slug: roark-update-http-request-definition-input
- name: UpdateMetricDefinitionInput
  property_count: 26
  slug: roark-update-metric-definition-input
- name: UpdateMetricVariantInput
  property_count: 8
  slug: roark-update-metric-variant-input
- name: WriteManagedConfigRequest
  property_count: 4
  slug: roark-write-managed-config-request
jsonld:
- class_count: 120
  name: Roark Context
  property_count: 325
  slug: roark-context
layout: provider
modified: '2026-10-29'
name: Roark
nav: Providers
network: true
overview: 'Roark publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Agent API, Agent Config API, Agent Endpoint API, and 33 more. Tagged areas include Company, Voice AI, Testing, Evaluation, and Benchmarking.


  The Roark catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Roark''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Roark Plans Pricing
  plan_count: 3
  slug: roark-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Roark API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 1
  slug: roark-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 17.9
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.26
  coverage:
    artifact_dirs: 40
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/roark/roark-2026-11-03T142344.png
security:
- kind: authentication
  name: Roark Authentication
  slug: roark-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Roark Domain Security
  slug: roark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Roark Trust Center
  slug: roark-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 5
skills:
- name: roark-analytics-query
  slug: roark-analytics-query
  url: https://artifacts.apis.io/roark/skills/roark-analytics-query.md
- name: roark-create-and-list-projects
  slug: roark-create-and-list-projects
  url: https://artifacts.apis.io/roark/skills/roark-create-and-list-projects.md
- name: roark-create-and-retrieve-customer-flow
  slug: roark-create-and-retrieve-customer-flow
  url: https://artifacts.apis.io/roark/skills/roark-create-and-retrieve-customer-flow.md
- name: health-check
  slug: roark-health-check
  url: https://artifacts.apis.io/roark/skills/roark-health-check.md
- name: roark-webhook-create-and-manage
  slug: roark-webhook-create-and-manage
  url: https://artifacts.apis.io/roark/skills/roark-webhook-create-and-manage.md
slug: roark
tags:
- Company
- Voice AI
- Testing
- Evaluation
- Benchmarking
website: https://roark.ai
---
