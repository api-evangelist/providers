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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 2
  name: Latitude Agentic Access
  operation_count: 139
  slug: latitude-so-agentic-access
  summary_line: 139 operations · 58 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Account API from Latitude — 2 operation(s) for account.
  name: Latitude Account API
  phrasing_intents:
  - id: bootstrapAccount
    intent: Create a temporary account
    question: How do I get a temporary organization and project to test Latitude with?
  - id: getAccount
    intent: Get my account snapshot
    question: Which organization am I scoped to?
  phrasing_ops: 2
  slug: latitude-so-account-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Agent Score API from Latitude — 3 operation(s) for agent score.
  name: Latitude Agent Score API
  phrasing_intents:
  - id: listAgentScoreHistory
    intent: List Agent Score history
    question: How has my project's Agent Score trended over the last 90 days?
  - id: getAgentScoreCauses
    intent: Get today's Agent Score causes
    question: What are the top reasons my Agent Score dropped today?
  - id: getAgentScore
    intent: Get today's Agent Score
    question: What is my project's Agent Score today?
  phrasing_ops: 3
  slug: latitude-so-agent-score-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Analytics API from Latitude — 1 operation(s) for analytics.
  name: Latitude Analytics API
  phrasing_intents:
  - id: queryAnalytics
    intent: Run an analytics query over project data
    question: How do I compute a metric over my traces broken down by a dimension?
  phrasing_ops: 1
  slug: latitude-so-analytics-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Annotations API from Latitude — 2 operation(s) for annotations.
  name: Latitude Annotations API
  phrasing_intents:
  - id: createAnnotation
    intent: Score a trace with a reviewer annotation
    question: How do I mark a trace as passing or failing with a score?
  - id: getAnnotation
    intent: Get an API-created annotation
    question: What score and feedback does a specific annotation hold?
  - id: updateAnnotation
    intent: Change an existing annotation
    question: Can I change the score on an annotation I already created?
  - id: deleteAnnotation
    intent: Delete an API-created annotation
    question: How do I remove an annotation I added by mistake?
  phrasing_ops: 4
  slug: latitude-so-annotations-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The API Keys API from Latitude — 2 operation(s) for api keys.
  name: Latitude API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Generate an API key
    question: How do I generate a new API key?
  - id: listApiKeys
    intent: List API keys
    question: Which API keys exist in my organization?
  - id: getApiKey
    intent: Retrieve an API key's token
    question: How do I get the full token of an API key I already have?
  - id: updateApiKey
    intent: Rename an API key
    question: Can I rename an existing API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I revoke an API key that leaked?
  phrasing_ops: 5
  slug: latitude-so-api-keys-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Datasets API from Latitude — 10 operation(s) for datasets.
  name: Latitude Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List a project's datasets
    question: Which datasets exist in my project?
  - id: createDataset
    intent: Create an empty dataset
    question: How do I create a new empty dataset in a project?
  - id: getDataset
    intent: Get a dataset
    question: What are the details of one dataset in my project?
  - id: updateDataset
    intent: Rename or redescribe a dataset
    question: Can I rename a dataset after creating it?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset from my project?
  - id: listDatasetRows
    intent: List a dataset's rows
    question: What rows are in a dataset?
  - id: insertDatasetRows
    intent: Add rows to a dataset
    question: How do I append new rows to a dataset?
  - id: deleteDatasetRows
    intent: Delete rows from a dataset
    question: How do I remove rows from a dataset?
  phrasing_ops: 17
  slug: latitude-so-datasets-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Experiments API from Latitude — 2 operation(s) for experiments.
  name: Latitude Experiments API
  phrasing_intents:
  - id: listExperiments
    intent: List experiments in a project
    question: Which A/B experiments are running in my project?
  - id: createExperiment
    intent: Create an experiment
    question: How do I create a new A/B experiment?
  - id: getExperiment
    intent: Get an experiment's results
    question: What are the per-variant metrics and deltas for an experiment?
  - id: updateExperiment
    intent: Rename or change an experiment
    question: Can I rename an experiment?
  - id: deleteExperiment
    intent: Delete an experiment
    question: How do I delete an experiment?
  phrasing_ops: 5
  slug: latitude-so-experiments-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Latitude — 1 operation(s) for health.
  name: Latitude Health API
  phrasing_intents:
  - id: health.get
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: latitude-so-health-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Imports API from Latitude — 4 operation(s) for imports.
  name: Latitude Imports API
  phrasing_intents:
  - id: listImports
    intent: List imports from observability platforms
    question: Which observability imports have I configured in a project?
  - id: createImport
    intent: Import historical traces from another observability platform
    question: How do I bring my old traces from another observability platform into Latitude?
  - id: getImport
    intent: Get an import and its run history
    question: Did my import finish, and what did it bring in?
  - id: cancelImport
    intent: Cancel an import that hasn't finished
    question: Can I stop an import that is still running?
  - id: retryImport
    intent: Retry a failed, cancelled or capped import
    question: How do I retry an import that failed or was capped?
  phrasing_ops: 5
  slug: latitude-so-imports-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Incidents API from Latitude — 2 operation(s) for incidents.
  name: Latitude Incidents API
  phrasing_intents:
  - id: listIncidents
    intent: List incidents in a project
    question: What incidents have happened in my project over the last 7 days?
  - id: resolveIncident
    intent: Resolve an incident
    question: How do I close an incident that's been resolved?
  phrasing_ops: 2
  slug: latitude-so-incidents-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Members API from Latitude — 2 operation(s) for members.
  name: Latitude Members API
  phrasing_intents:
  - id: listMembers
    intent: List members of my organization
    question: Who are the active members of my organization?
  - id: inviteMember
    intent: Invite a new member to my organization
    question: How do I invite a teammate to join my organization?
  - id: getMember
    intent: Get one member of my organization
    question: What role does a specific team member hold?
  - id: updateMember
    intent: Change a member's role
    question: Can I change a team member's role?
  - id: removeMember
    intent: Remove a member from my organization
    question: How do I remove a teammate from my organization?
  phrasing_ops: 5
  slug: latitude-so-members-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Memory API from Latitude — 8 operation(s) for memory.
  name: Latitude Memory API
  phrasing_intents:
  - id: listMemoryStores
    intent: List memory stores in a project
    question: Which memory stores exist in my project?
  - id: getMemoryStore
    intent: Get a memory store's snapshot
    question: What records are in a memory store right now?
  - id: getMemoryStoreDiff
    intent: Diff a memory store between two times
    question: How did a memory store change between two points in time?
  - id: listMemoryStoreUsers
    intent: List users who accessed a memory store
    question: Who has read or written to a memory store?
  - id: getMemoryRecord
    intent: Get a memory record and its version history
    question: What does a memory record contain, and who changed it?
  - id: getMemoryRecordChange
    intent: Diff one change to a memory record
    question: What changed in a record between two versions?
  - id: listMemoryRecordReads
    intent: List reads of a memory record
    question: Who searched for a memory record and how many tokens did they get back?
  - id: listMemoryRecordUsers
    intent: List users who accessed a memory record
    question: Who has read or written to a specific memory record?
  phrasing_ops: 8
  slug: latitude-so-memory-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Monitors API from Latitude — 6 operation(s) for monitors.
  name: Latitude Monitors API
  phrasing_intents:
  - id: listMonitors
    intent: List monitors in a project
    question: Which monitors are set up in my project?
  - id: createMonitor
    intent: Create a monitor
    question: How do I create a monitor with one rule?
  - id: listMonitorsForTarget
    intent: List monitors matching a target
    question: Which monitors cover a particular target type?
  - id: getMonitor
    intent: Get a monitor
    question: What are the details of one monitor?
  - id: updateMonitor
    intent: Update a monitor's metadata and severity
    question: Can I rename a monitor or change its severity?
  - id: deleteMonitor
    intent: Delete a monitor
    question: Can I delete a monitor?
  - id: listMonitorIncidents
    intent: List incidents opened by a monitor
    question: Which incidents has a monitor opened?
  - id: muteMonitor
    intent: Mute a monitor's notifications
    question: How do I stop a monitor from sending notifications?
  phrasing_ops: 9
  slug: latitude-so-monitors-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The OAuth Keys API from Latitude — 2 operation(s) for oauth keys.
  name: Latitude OAuth Keys API
  phrasing_intents:
  - id: listOAuthKeys
    intent: List OAuth keys
    question: Which OAuth keys are connected to my organization?
  - id: getOAuthKey
    intent: Get an OAuth key
    question: How do I look up one OAuth key by id?
  - id: revokeOAuthKey
    intent: Revoke an OAuth key
    question: How do I cut off a client's access by revoking its OAuth key?
  phrasing_ops: 3
  slug: latitude-so-oauth-keys-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Projects API from Latitude — 3 operation(s) for projects.
  name: Latitude Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a new project
    question: How do I create a new project for a team?
  - id: listProjects
    intent: List projects in the organization
    question: Which projects exist in my organization?
  - id: getProject
    intent: Get a project by slug
    question: What are the settings of one project?
  - id: updateProject
    intent: Update a project's name or settings
    question: Can I rename a project without changing its slug?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project I no longer use?
  - id: getProjectUsage
    intent: Get a project's credit usage
    question: How many credits has one project used this billing period?
  phrasing_ops: 6
  slug: latitude-so-projects-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Saved Searches API from Latitude — 3 operation(s) for saved searches.
  name: Latitude Saved Searches API
  phrasing_intents:
  - id: listSavedSearches
    intent: List saved searches in a project
    question: What saved searches exist in my project?
  - id: createSavedSearch
    intent: Create a saved search
    question: How do I save a search for later?
  - id: getSavedSearch
    intent: Get a saved search
    question: What query does a saved search run?
  - id: updateSavedSearch
    intent: Update a saved search
    question: Can I change the query of a saved search?
  - id: deleteSavedSearch
    intent: Delete a saved search
    question: How do I remove a saved search?
  - id: listSavedSearchTraces
    intent: List traces matching a saved search
    question: Which traces match a saved search?
  phrasing_ops: 6
  slug: latitude-so-saved-searches-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Scores API from Latitude — 1 operation(s) for scores.
  name: Latitude Scores API
  phrasing_intents:
  - id: createScore
    intent: Score a target trace
    question: How do I score a target trace in a project?
  phrasing_ops: 1
  slug: latitude-so-scores-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Sessions API from Latitude — 9 operation(s) for sessions.
  name: Latitude Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List sessions in a project
    question: How do I see all the conversations recorded in my project?
  - id: getSessionAnalytics
    intent: Get session analytics for a project
    question: How many sessions did my project have over the last week?
  - id: getSession
    intent: Get a session's conversation
    question: How do I read the full conversation of one session?
  - id: getSessionAssessment
    intent: Assess a session's outcome and reliability
    question: Why did a particular session fail, and how reliable was it?
  - id: listSessionTraces
    intent: List the traces in a session
    question: Which traces make up a session?
  - id: listSessionSignals
    intent: List signals in a session
    question: What signals happened during a session?
  - id: getSessionSignal
    intent: Get one signal in a session
    question: What evidence does a specific signal in a session have?
  - id: getSessionMemory
    intent: Get a session's memory footprint
    question: How many tokens did a session read, add and remove from memory?
  phrasing_ops: 9
  slug: latitude-so-sessions-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Signals API from Latitude — 15 operation(s) for signals.
  name: Latitude Signals API
  phrasing_intents:
  - id: listSignals
    intent: List signals in a project
    question: Which signals are active in my project right now?
  - id: createSignal
    intent: Create a user-defined signal
    question: How do I define my own signal to detect a problem in my traces?
  - id: updateSignal
    intent: Update a signal's name, description or filters
    question: Can I change the name or description of an existing signal?
  - id: deleteSignal
    intent: Delete a signal
    question: How do I delete a signal I no longer need?
  - id: getSignal
    intent: Get a signal's full history
    question: What is the full history of one signal, including its score evidence and lifecycle states?
  - id: getSignalAnalytics
    intent: Get project signal analytics
    question: How many signals are ongoing, new or escalating in my project?
  - id: getSignalTrend
    intent: Get a signal's occurrence histogram
    question: How has one signal's occurrence changed over time?
  - id: listSignalTraces
    intent: List traces that triggered a signal
    question: Which distinct traces triggered a particular signal?
  phrasing_ops: 18
  slug: latitude-so-signals-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Spans API from Latitude — 1 operation(s) for spans.
  name: Latitude Spans API
  phrasing_intents:
  - id: querySpans
    intent: Query spans across traces
    question: How do I find the slowest spans in a project?
  phrasing_ops: 1
  slug: latitude-so-spans-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Tools API from Latitude — 8 operation(s) for tools.
  name: Latitude Tools API
  phrasing_intents:
  - id: listTools
    intent: List tools with usage metrics
    question: Which tools are defined and called in my project over a time range?
  - id: getToolCallHistogram
    intent: Get a tool call histogram
    question: How are calls to a tool distributed over time?
  - id: getToolParameters
    intent: See common input keys and values for a tool
    question: What input keys and values does a tool most often receive?
  - id: getToolContext
    intent: Break down a tool's usage by dimension
    question: Where is a tool used, broken down by model, provider or tag?
  - id: getToolCoOccurrence
    intent: Find tools called with a given tool
    question: Which tools are called in the same traces as a given tool?
  - id: getToolErrors
    intent: Break down a tool's error outputs
    question: What are the most common error outputs of a tool?
  - id: listToolCalls
    intent: List recent calls to a tool
    question: What did recent calls to a tool look like, with payloads previewed?
  - id: getTool
    intent: Get a tool's definition and usage metrics
    question: What does the latest definition of a tool look like?
  phrasing_ops: 8
  slug: latitude-so-tools-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Traces API from Latitude — 10 operation(s) for traces.
  name: Latitude Traces API
  phrasing_intents:
  - id: listTraces
    intent: List traces in a project
    question: How do I find traces in my project that failed or took a long time?
  - id: getTraceAnalytics
    intent: Get trace analytics for a time range
    question: What's the average latency of my project's traces over the last week?
  - id: getTrace
    intent: Get a trace by id
    question: How do I see the full conversation of one trace?
  - id: listTraceSpans
    intent: List all spans of a trace
    question: Which spans made up a particular trace?
  - id: getTraceSpan
    intent: Get one span of a trace
    question: How do I read the full conversation of a single span?
  - id: listTraceAnnotations
    intent: List annotations on a trace
    question: Who annotated a trace and what did they write?
  - id: getTraceAnnotation
    intent: Get one annotation on a trace
    question: What did a specific annotator write on a trace?
  - id: getTraceMemory
    intent: Get a trace's memory footprint
    question: How many tokens did a trace read, add and remove from memory?
  phrasing_ops: 10
  slug: latitude-so-traces-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Usage API from Latitude — 1 operation(s) for usage.
  name: Latitude Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get credit usage by product and project
    question: How much of my organization's credit is used this billing period?
  phrasing_ops: 1
  slug: latitude-so-usage-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  description: The Users API from Latitude — 8 operation(s) for users.
  name: Latitude Users API
  phrasing_intents:
  - id: listUsers
    intent: List end-users with usage metrics
    question: Which of my end-users have the most traces, sessions and token usage?
  - id: getUsersOverview
    intent: Get project-wide end-user aggregates
    question: How many unique and new end-users did my project have in the last 30 days?
  - id: getUserActivity
    intent: Get one end-user's per-bucket activity
    question: How has a particular end-user been active over time?
  - id: getUserUsage
    intent: Break down one user's usage by dimension
    question: Which models or providers does a given end-user call most?
  - id: listUserSignals
    intent: List signals on one end-user's traces
    question: What signals occurred on the traces of a specific end-user?
  - id: listUserBehaviours
    intent: List behaviour clusters for one end-user
    question: Which behaviour clusters have been observed on a particular end-user's sessions?
  - id: listUserMemoryStores
    intent: List memory stores an end-user accessed
    question: Which memory stores has a given end-user read or written?
  - id: getUser
    intent: Get one end-user's lifetime profile
    question: What are the lifetime trace, session, token and cost totals for a single end-user?
  phrasing_ops: 8
  slug: latitude-so-users-api
- baseURL: https://api.latitude.so
  baseurl_source: declared
  conformant_ops: 1
  description: The Well-known API from Latitude — 1 operation(s) for well-known.
  name: Latitude Well Known API
  phrasing_intents:
  - id: wellKnown.oauthProtectedResource
    intent: Get the OAuth protected resource document
    question: Which OAuth authorization server issues tokens for this API?
  phrasing_ops: 1
  slug: latitude-so-well-known-api
artifact_total: 103
asyncapis:
- description: ''
  name: Latitude So Webhooks
  slug: latitude-so-webhooks
common:
- group: other
  href: https://artifacts.apis.io/latitude-so/capabilities/latitude-so-capability-edges.yml
  title: Latitude Business Capability Map
  type: CapabilityMap
  url: capabilities/latitude-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/latitude-so/agentic-access/latitude-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/latitude-so-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/latitude-so/plans/latitude-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/latitude-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/rules/latitude-so-rules.yml
  title: ''
  type: Spectral
  url: rules/latitude-so-rules.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/json-ld/latitude-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/latitude-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/latitude-so/vocabulary/latitude-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/latitude-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/latitude-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/asyncapi/latitude-so-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/latitude-so-webhooks.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/data-model/latitude-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/latitude-so-data-model.yml
- group: start
  href: https://artifacts.apis.io/latitude-so/sandbox/latitude-so-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/latitude-so-sandbox.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/errors/latitude-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/latitude-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/latitude-so/conformance/latitude-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latitude-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/latitude-so/llms/latitude-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latitude-so-llms.txt
- group: other
  href: https://artifacts.apis.io/latitude-so/a2a/latitude-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/latitude-so-a2a.yml
- group: agent
  href: https://artifacts.apis.io/latitude-so/well-known/latitude-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latitude-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/hosts/latitude-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latitude-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/vendors/latitude-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latitude-so-vendors.yml
- group: build
  href: https://artifacts.apis.io/latitude-so/packages/latitude-so-packages.yml
  title: ''
  type: SDKs
  url: packages/latitude-so-packages.yml
- group: build
  href: https://artifacts.apis.io/latitude-so/packages/latitude-so-packages.yml
  title: ''
  type: Packages
  url: packages/latitude-so-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latitude.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latitude.so/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://latitude.so/pricing
- group: start
  title: ''
  type: Login
  url: https://console.latitude.so/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://latitude.so/changelog
- group: company
  title: ''
  type: Blog
  url: https://latitude.so/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.latitude.so/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.latitude.so/
- group: docs
  title: ''
  type: APIReference
  url: https://api.latitude.so/docs
- group: auth
  href: https://artifacts.apis.io/latitude-so/authentication/latitude-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/latitude-so-authentication.yml
- group: auth
  href: https://artifacts.apis.io/latitude-so/security/latitude-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latitude-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latitude.so/
- group: commercial
  href: https://artifacts.apis.io/latitude-so/terms/latitude-so-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latitude-so-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/privacy/latitude-so-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latitude-so-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latitude-so/eligibility/latitude-so-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latitude-so-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/latitude-so/ai-preferences/latitude-so-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/latitude-so-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://latitude.so/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.latitude.so/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.latitude.so/.well-known/skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://docs.latitude.so/mcp
  - status: 200
    url: https://latitude.so/
  reason: no-developer-program
  state: none
created: '2026-10-18'
description: Latitude provides an AI agent observability and monitoring platform that helps developers track, debug, and improve the performance of AI-powered agents. The service offers real‑time telemetry, tracing, cost analysis, and tool‑call insights across multiple environments. It includes a developer portal, comprehensive documentation, pricing plans, and community resources such as Slack and GitHub integrations, enabling teams to build self‑healing, observable AI agents.
finops:
- has_sources: true
  method: derived
  name: Latitude Finops
  primary_unit: ''
  service_category: ''
  slug: latitude-so-finops
  template: true
image: https://latitude.so/images/og-image.png
json_schemas:
- name: AccountResponse
  property_count: 3
  slug: latitude-so-account-response
- name: ActiveMember
  property_count: 9
  slug: latitude-so-active-member
- name: AgentScoreCauses
  property_count: 2
  slug: latitude-so-agent-score-causes
- name: AgentScoreHistory
  property_count: 1
  slug: latitude-so-agent-score-history
- name: AnalyticsQuery
  property_count: 0
  slug: latitude-so-analytics-query
- name: Annotation
  property_count: 23
  slug: latitude-so-annotation
- name: ApiKeyList
  property_count: 1
  slug: latitude-so-api-key-list
- name: ApiKey
  property_count: 11
  slug: latitude-so-api-key
- name: BootstrapAccountBody
  property_count: 3
  slug: latitude-so-bootstrap-account-body
- name: BootstrapAccountResponse
  property_count: 6
  slug: latitude-so-bootstrap-account-response
- name: CreateAnnotationBody
  property_count: 7
  slug: latitude-so-create-annotation-body
- name: CreateApiKeyBody
  property_count: 3
  slug: latitude-so-create-api-key-body
- name: CreateExperimentBody
  property_count: 3
  slug: latitude-so-create-experiment-body
- name: CreateImportBody
  property_count: 7
  slug: latitude-so-create-import-body
- name: CreateMonitorBody
  property_count: 0
  slug: latitude-so-create-monitor-body
- name: CreateProjectBody
  property_count: 1
  slug: latitude-so-create-project-body
- name: CreateSavedSearchBody
  property_count: 3
  slug: latitude-so-create-saved-search-body
- name: CreateSignalBody
  property_count: 5
  slug: latitude-so-create-signal-body
- name: CurrentAgentScore
  property_count: 3
  slug: latitude-so-current-agent-score
- name: DatasetColumn
  property_count: 4
  slug: latitude-so-dataset-column
- name: Dataset
  property_count: 10
  slug: latitude-so-dataset
- name: ExperimentComparison
  property_count: 2
  slug: latitude-so-experiment-comparison
- name: Experiment
  property_count: 9
  slug: latitude-so-experiment
- name: ExportDatasetRowsBody
  property_count: 2
  slug: latitude-so-export-dataset-rows-body
- name: ExportDatasetRowsReadyResponse
  property_count: 5
  slug: latitude-so-export-dataset-rows-ready-response
- name: HealthResponse
  property_count: 2
  slug: latitude-so-health-response
- name: ImportDetail
  property_count: 14
  slug: latitude-so-import-detail
- name: Import
  property_count: 13
  slug: latitude-so-import
- name: Incident
  property_count: 10
  slug: latitude-so-incident
- name: InsertDatasetRowsBody
  property_count: 1
  slug: latitude-so-insert-dataset-rows-body
- name: InviteMemberBody
  property_count: 2
  slug: latitude-so-invite-member-body
- name: InvitedMember
  property_count: 11
  slug: latitude-so-invited-member
- name: ListImportsResponse
  property_count: 1
  slug: latitude-so-list-imports-response
- name: ListIncidentsResponse
  property_count: 1
  slug: latitude-so-list-incidents-response
- name: ListMonitorsForTargetBody
  property_count: 2
  slug: latitude-so-list-monitors-for-target-body
- name: MemberList
  property_count: 1
  slug: latitude-so-member-list
- name: MemoryRecordChangeDiff
  property_count: 4
  slug: latitude-so-memory-record-change-diff
- name: MemoryRecordDetail
  property_count: 3
  slug: latitude-so-memory-record-detail
- name: MemoryRecordUsers
  property_count: 1
  slug: latitude-so-memory-record-users
- name: MemoryStoreDiff
  property_count: 5
  slug: latitude-so-memory-store-diff
- name: MemoryStoreSnapshot
  property_count: 1
  slug: latitude-so-memory-store-snapshot
- name: Monitor
  property_count: 13
  slug: latitude-so-monitor
- name: OAuthKeyList
  property_count: 1
  slug: latitude-so-oauth-key-list
- name: OAuthKey
  property_count: 10
  slug: latitude-so-oauth-key
- name: PaginatedExperiments
  property_count: 3
  slug: latitude-so-paginated-experiments
- name: PaginatedMemoryStores
  property_count: 3
  slug: latitude-so-paginated-memory-stores
- name: PaginatedMonitorIncidents
  property_count: 3
  slug: latitude-so-paginated-monitor-incidents
- name: PaginatedMonitors
  property_count: 3
  slug: latitude-so-paginated-monitors
- name: PaginatedProjects
  property_count: 3
  slug: latitude-so-paginated-projects
- name: PaginatedSavedSearches
  property_count: 3
  slug: latitude-so-paginated-saved-searches
- name: Project
  property_count: 10
  slug: latitude-so-project
- name: ProjectUsageResponse
  property_count: 6
  slug: latitude-so-project-usage-response
- name: RetryImportBody
  property_count: 1
  slug: latitude-so-retry-import-body
- name: SavedSearch
  property_count: 10
  slug: latitude-so-saved-search
- name: SessionDetail
  property_count: 35
  slug: latitude-so-session-detail
- name: SignalDetail
  property_count: 24
  slug: latitude-so-signal-detail
- name: SpanDetail
  property_count: 58
  slug: latitude-so-span-detail
- name: TraceDetail
  property_count: 31
  slug: latitude-so-trace-detail
- name: UpdateAnnotationBody
  property_count: 3
  slug: latitude-so-update-annotation-body
- name: UpdateApiKeyBody
  property_count: 1
  slug: latitude-so-update-api-key-body
- name: UpdateDatasetRowBody
  property_count: 5
  slug: latitude-so-update-dataset-row-body
- name: UpdateExperimentBody
  property_count: 3
  slug: latitude-so-update-experiment-body
- name: UpdateMemberRoleBody
  property_count: 1
  slug: latitude-so-update-member-role-body
- name: UpdateMonitorBody
  property_count: 3
  slug: latitude-so-update-monitor-body
- name: UpdateProjectBody
  property_count: 3
  slug: latitude-so-update-project-body
- name: UpdateSavedSearchBody
  property_count: 3
  slug: latitude-so-update-saved-search-body
jsonld:
- class_count: 120
  name: Latitude So Context
  property_count: 266
  slug: latitude-so-context
layout: provider
modified: '2026-10-18'
name: Latitude
nav: Providers
network: true
overview: 'Latitude publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Agent Score API, Analytics API, and 22 more. Tagged areas include Company, Artificial Intelligence, Observability, Monitoring, and Platform.


  The Latitude catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Latitude''s developer surface includes sandbox, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 31 more developer resources.'
plans:
- name: Latitude Plans Pricing
  plan_count: 2
  slug: latitude-so-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Latitude API Rules
  rule_count: 63
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 19
  slug: latitude-so-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.85
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 76.2
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/latitude-so/latitude-so-2026-11-03T134705.png
security:
- kind: authentication
  name: Latitude Authentication
  slug: latitude-so-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Latitude Domain Security
  slug: latitude-so-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: latitude-so-account-setup
  slug: latitude-so-account-setup
  url: https://artifacts.apis.io/latitude-so/skills/latitude-so-account-setup.md
- name: latitude-so-create-monitor
  slug: latitude-so-create-monitor
  url: https://artifacts.apis.io/latitude-so/skills/latitude-so-create-monitor.md
- name: latitude-so-import-workflow
  slug: latitude-so-import-workflow
  url: https://artifacts.apis.io/latitude-so/skills/latitude-so-import-workflow.md
- name: latitude-so-retrieve-session-details
  slug: latitude-so-retrieve-session-details
  url: https://artifacts.apis.io/latitude-so/skills/latitude-so-retrieve-session-details.md
slug: latitude-so
tags:
- Company
- Artificial Intelligence
- Observability
- Monitoring
- Platform
- Agents
website: https://latitude.so/
---
