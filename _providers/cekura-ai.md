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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 195
  human_in_the_loop: 2
  name: Cekura Agentic Access
  operation_count: 302
  slug: cekura-ai-agentic-access
  summary_line: 302 operations · 195 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The AI Agents API from Cekura — 1 operation(s) for ai agents.
  name: Cekura AI Agents API
  phrasing_intents:
  - id: aiagents-update
    intent: Replace an AI voice agent
    question: How do I overwrite every field of an AI voice agent in one request?
  - id: aiagents-partial-update
    intent: Partially update an AI voice agent
    question: Can I change just one field of an AI voice agent without resending the rest?
  phrasing_ops: 2
  slug: cekura-ai-ai-agents-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The Call Logs API from Cekura — 2 operation(s) for call logs.
  name: Cekura Call Logs API
  phrasing_intents:
  - id: call-logs-mark-metric-vote-create_2
    intent: Vote on a metric evaluation in a call log (v1)
    question: How do I thumbs-up or thumbs-down a metric evaluation on a call log?
  - id: call-logs-mark-metric-vote-create_3
    intent: Vote on a metric evaluation in a call log (v2)
    question: Can I record a thumbs-up or thumbs-down vote on a call log metric with the v2 API?
  phrasing_ops: 2
  slug: cekura-ai-call-logs-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The dashboards API from Cekura — 9 operation(s) for dashboards.
  name: Cekura Dashboards API
  phrasing_intents:
  - id: dashboards-list
    intent: List analytics dashboards
    question: Which analytics dashboards do I have access to?
  - id: dashboards-create
    intent: Create an analytics dashboard
    question: How do I create a dashboard to track agent performance?
  - id: dashboards-retrieve
    intent: Get an analytics dashboard
    question: What filters and widgets are on a particular dashboard?
  - id: dashboards-partial-update
    intent: Update an analytics dashboard
    question: Can I change the filters on an existing dashboard?
  - id: dashboards-destroy
    intent: Delete an analytics dashboard
    question: How do I delete a dashboard and all its widgets?
  - id: dashboards-bulk-widgets
    intent: Bulk edit dashboard widgets
    question: Can I create, update and delete several dashboard widgets in one request?
  - id: dashboards-duplicate
    intent: Duplicate an analytics dashboard
    question: How do I copy a dashboard to start a new one?
  - id: dashboards-widgets-list
    intent: List dashboard widgets
    question: Which widgets are on a dashboard?
  phrasing_ops: 15
  slug: cekura-ai-dashboards-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Evaluators API from Cekura — 34 operation(s) for evaluators.
  name: Cekura Evaluators API
  phrasing_intents:
  - id: scenarios-bulk-update_2
    intent: Bulk update many evaluators
    question: How do I attach a metric to a batch of evaluators at once?
  - id: scenarios-bulk-delete_2
    intent: Bulk delete evaluators
    question: Can I delete several evaluators in one request?
  - id: scenarios-json-schema_2
    intent: Get the test suite JSON schema
    question: What does a test suite spec file need to look like?
  - id: scenarios-run-voice_2
    intent: Run evaluators over a phone call
    question: How do I run evaluators against my agent by dialing a phone number?
  - id: scenarios-run-api-chat_2
    intent: Drive a chat evaluator run turn by turn
    question: Can I drive a chat conversation against my agent turn by turn over REST?
  - id: scenarios-run-chirp_2
    intent: Run evaluators against a raw-PCM WebSocket agent
    question: How do I test an agent that speaks raw PCM over a WebSocket?
  - id: scenarios-run-elevenlabs_2
    intent: Run evaluators against an ElevenLabs Conversational agent
    question: How do I test an ElevenLabs Conversational AI agent?
  - id: scenarios-run-email_2
    intent: Run evaluators against an email agent
    question: How do I test an agent that replies by email?
  phrasing_ops: 34
  slug: cekura-ai-evaluators-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The Metrics API from Cekura — 2 operation(s) for metrics.
  name: Cekura Metrics API
  phrasing_intents:
  - id: metrics-list
    intent: List quality metrics
    question: Which quality metrics are defined for my agent?
  - id: metrics-create
    intent: Create a quality metric
    question: How do I define a new metric to score calls?
  - id: metrics-retrieve
    intent: Retrieve a quality metric
    question: What evaluation type and prompt does a metric use?
  - id: metrics-partial-update
    intent: Update a quality metric
    question: How do I change the prompt or evaluation type of an existing metric?
  phrasing_ops: 4
  slug: cekura-ai-metrics-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The Observability API from Cekura — 47 operation(s) for observability.
  name: Cekura Observability API
  phrasing_intents:
  - id: observe-create
    intent: Ingest a production call for evaluation
    question: How do I send a production call transcript and recording to Cekura for evaluation?
  - id: agent-improvement-sessions-list
    intent: List agent improvement sessions
    question: Which agent improvement sessions have been created for my agent?
  - id: agent-improvement-sessions-create
    intent: Create an agent improvement session
    question: How do I create an agent improvement session from call logs?
  - id: agent-improvement-sessions-retrieve
    intent: Get an agent improvement session
    question: What is the current status of an agent improvement session?
  - id: alerts-list
    intent: List project alerts
    question: Which alerts are configured in my project?
  - id: alerts-create
    intent: Create an alert on a metric
    question: How do I create an alert that fires when a metric crosses a threshold?
  - id: alerts-retrieve
    intent: Get an alert's full config
    question: What source, threshold and notifications does an alert currently have?
  - id: alerts-partial-update
    intent: Tune, reroute or disable an alert
    question: How do I quiet a noisy alert by switching its preset to conservative?
  phrasing_ops: 55
  slug: cekura-ai-observability-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The Results API from Cekura — 17 operation(s) for results.
  name: Cekura Results API
  phrasing_intents:
  - id: bulk-delete-results
    intent: Soft-delete test results (v1)
    question: How do I soft-delete several test results in one v1 call?
  - id: bulk-evaluate-result-metrics
    intent: Re-evaluate metrics across results (v1)
    question: How do I re-score failed runs against a metric across many results in v1?
  - id: results-ask-about-failures-create_2
    intent: Ask about failures (v1)
    question: How do I ask a question about test failures for a result using the v1 endpoint?
  - id: create-shareable-link-token_2
    intent: Generate a shareable link for a result (v1)
    question: How do I generate a shareable link for a test result with v1?
  - id: delete-runs_2
    intent: Delete runs from a result (v1)
    question: How do I remove specific runs from a result using the v1 endpoint?
  - id: end-calls_2
    intent: End all calls in a result (v1)
    question: How do I end every call in a result with the v1 endpoint?
  - id: bulk-delete-results_2
    intent: Soft-delete test results (v2)
    question: How do I soft-delete several test results in one v2 call?
  - id: bulk-evaluate-result-metrics_2
    intent: Re-run metrics on many results
    question: Can I re-evaluate metrics against all runs of several test results at once?
  phrasing_ops: 17
  slug: cekura-ai-results-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The Runs API from Cekura — 7 operation(s) for runs.
  name: Cekura Runs API
  phrasing_intents:
  - id: runs-api-chat_2
    intent: Send a turn in an API chat run
    question: How does my agent reply to the simulated user in an API chat run?
  - id: runs-api-chat-turn_2
    intent: Poll an API chat turn
    question: Has the simulated user replied to my turn yet?
  - id: runs-api-chat-end_2
    intent: End an API chat run
    question: How do I end an API chat run from the test framework?
  - id: end-call_2
    intent: End a single call (v1)
    question: How do I end a single call with the v1 test framework?
  - id: runs-mark-metric-vote-create_2
    intent: Vote on a metric in a run (v1)
    question: How do I thumbs-up or thumbs-down a metric evaluation for a v1 run?
  - id: end-call_3
    intent: End a single call (v2)
    question: How do I end a single call with the v2 test framework?
  - id: runs-mark-metric-vote-create_3
    intent: Vote on a metric in a run
    question: How do I thumbs-up a metric evaluation on a run?
  phrasing_ops: 7
  slug: cekura-ai-runs-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The Scenarios API from Cekura — 6 operation(s) for scenarios.
  name: Cekura Scenarios API
  phrasing_intents:
  - id: scenario-improvement-sessions-list
    intent: List scenario improvement sessions
    question: What AI-assisted refinement runs have been run on my scenarios?
  - id: scenarios-create_2
    intent: Create a test scenario (v1)
    question: How do I create a test scenario that simulates a caller for my agent?
  - id: scenarios-partial-update_2
    intent: Update a test scenario (v1)
    question: How do I change the expected outcome prompt on a v1 test scenario?
  - id: scenarios-create_3
    intent: Create a test scenario (v2)
    question: How do I create a test scenario with the v2 endpoint?
  - id: scenarios-partial-update_3
    intent: Update a test scenario (v2)
    question: How do I change the first message a v2 test scenario starts with?
  - id: scenarios-duplicate-create_3
    intent: Copy test scenarios to a folder
    question: How do I copy existing test scenarios into a folder?
  phrasing_ops: 6
  slug: cekura-ai-scenarios-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The Schedules API from Cekura — 2 operation(s) for schedules.
  name: Cekura Schedules API
  phrasing_intents:
  - id: cron-jobs-create_2
    intent: Schedule recurring evaluator runs
    question: How do I run my agent's evaluators every day at a set time?
  - id: cron-jobs-list_2
    intent: List recurring evaluator jobs
    question: Which recurring evaluator jobs are scheduled for my agent?
  - id: cron-jobs-retrieve_2
    intent: Get a recurring job
    question: What schedule and scenarios does one recurring job use?
  - id: cron-jobs-partial-update_2
    intent: Change a recurring job
    question: Can I change the schedule of an existing recurring job?
  - id: cron-jobs-destroy_2
    intent: Delete a recurring job
    question: How do I stop a recurring job from running?
  phrasing_ops: 5
  slug: cekura-ai-schedules-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The slack API from Cekura — 1 operation(s) for slack.
  name: Cekura Slack API
  phrasing_intents:
  - id: slack-slack-workspaces-list
    intent: List Slack workspaces connected to a project
    question: Which Slack workspaces are connected to my project?
  phrasing_ops: 1
  slug: cekura-ai-slack-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The test_framework API from Cekura — 128 operation(s) for test_framework.
  name: Cekura Test Framework API
  slug: cekura-ai-test-framework-api
- baseURL: https://api.cekura.ai
  baseurl_source: declared
  description: The user API from Cekura — 8 operation(s) for user.
  name: Cekura User API
  phrasing_intents:
  - id: user-api-key-create
    intent: Create a project-level API key
    question: How do I get an API key to authenticate calls to Cekura?
  - id: user-organizations-list
    intent: List organizations I belong to
    question: Which organizations can I access?
  - id: audit-logs-list
    intent: List audit logs for an organization
    question: Who changed what in my organization recently?
  - id: projects-list_2
    intent: List projects
    question: What projects exist in my organization?
  - id: projects-create_2
    intent: Create a project
    question: How do I create a new project for my agents?
  - id: projects-retrieve_2
    intent: Get a project's settings
    question: What settings and members does a project have?
  - id: projects-partial-update_2
    intent: Update a project
    question: How do I change a project's webhook or sampling rate?
  - id: projects-destroy_2
    intent: Delete a project
    question: Can I delete a project and everything in it?
  phrasing_ops: 11
  slug: cekura-ai-user-api
artifact_total: 69
asyncapis:
- description: ''
  name: Cekura Ai Webhooks
  slug: cekura-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cekura-ai/capabilities/cekura-ai-capability-edges.yml
  title: Cekura Business Capability Map
  type: CapabilityMap
  url: capabilities/cekura-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cekura-ai/agentic-access/cekura-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cekura-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cekura-ai/plans/cekura-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cekura-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cekura-ai/rules/cekura-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cekura-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cekura-ai/json-ld/cekura-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cekura-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cekura-ai/vocabulary/cekura-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cekura-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cekura-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cekura-ai/asyncapi/cekura-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cekura-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cekura-ai/data-model/cekura-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cekura-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cekura-ai/changelog/cekura-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cekura-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cekura-ai/authentication/cekura-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cekura-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/cekura-ai/errors/cekura-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cekura-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cekura-ai/conformance/cekura-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cekura-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cekura-ai/llms/cekura-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cekura-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/cekura-ai/a2a/cekura-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cekura-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cekura-ai/mcp/cekura-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cekura-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cekura-ai/well-known/cekura-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cekura-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cekura-ai/hosts/cekura-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cekura-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cekura-ai/vendors/cekura-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cekura-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.cekura.ai/sign-up
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cekura.ai/changelog
- group: auth
  href: https://artifacts.apis.io/cekura-ai/security/cekura-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cekura-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cekura.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.cekura.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cekura.ai/documentation/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cekura.ai/documentation/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cekura.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.cekura.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.cekura.ai/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cekura-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cekura.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cekura.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cekura.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cekura-ai/terms/cekura-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cekura-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cekura-ai/privacy/cekura-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cekura-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cekura-ai/eligibility/cekura-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cekura-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cekura-ai/ai-preferences/cekura-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cekura-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cekura-ai/data-license/cekura-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cekura-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cekura-ai/cekura-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cekura.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cekura.ai/.well-known/skills/index.json
created: '2026-10-28'
description: Cekura provides automated quality assurance for voice AI and chat AI agents. Their platform lets developers test, monitor, and continuously improve voice agents by simulating real production calls, identifying issues, and suggesting fixes. Features include benchmark comparisons across leading platforms, detailed metric labs, observability tracing, and integrations with partners like LiveKit, Cisco, and ElevenLabs. Cekura aims to accelerate agent deployment, ensuring reliability and performance before going live.
finops:
- has_sources: true
  method: derived
  name: Cekura Finops
  primary_unit: ''
  service_category: ''
  slug: cekura-ai-finops
  template: true
image: https://www.cekura.ai/og_image.png
json_schemas:
- name: AgentImprovementSession
  property_count: 52
  slug: cekura-ai-agent-improvement-session
- name: AIAgentV2
  property_count: 21
  slug: cekura-ai-aiagent-v2
- name: AlertDetail
  property_count: 18
  slug: cekura-ai-alert-detail
- name: ApiChatFinishResponse
  property_count: 3
  slug: cekura-ai-api-chat-finish-response
- name: ApiChatFinish
  property_count: 1
  slug: cekura-ai-api-chat-finish
- name: ApiChatTurnPollResponse
  property_count: 7
  slug: cekura-ai-api-chat-turn-poll-response
- name: ApiChatTurn
  property_count: 4
  slug: cekura-ai-api-chat-turn
- name: ApiChatTurnSubmitResponse
  property_count: 4
  slug: cekura-ai-api-chat-turn-submit-response
- name: BulkWidgetDataRequest
  property_count: 2
  slug: cekura-ai-bulk-widget-data-request
- name: CallLogDetail
  property_count: 33
  slug: cekura-ai-call-log-detail
- name: CallLogList
  property_count: 23
  slug: cekura-ai-call-log-list
- name: CreateCallLog
  property_count: 20
  slug: cekura-ai-create-call-log
- name: CronJob
  property_count: 22
  slug: cekura-ai-cron-job
- name: Dashboard
  property_count: 10
  slug: cekura-ai-dashboard
- name: MarkMetricVoteCallLogResponse
  property_count: 1
  slug: cekura-ai-mark-metric-vote-call-log-response
- name: MarkMetricVote
  property_count: 4
  slug: cekura-ai-mark-metric-vote
- name: MetricDetailSerializerV2
  property_count: 43
  slug: cekura-ai-metric-detail-serializer-v2
- name: MetricEditSerializerV2
  property_count: 52
  slug: cekura-ai-metric-edit-serializer-v2
- name: MetricListSerializerV2
  property_count: 45
  slug: cekura-ai-metric-list-serializer-v2
- name: Organization
  property_count: 61
  slug: cekura-ai-organization
- name: PatchedDashboard
  property_count: 10
  slug: cekura-ai-patched-dashboard
- name: PatchedMetricEditSerializerV2
  property_count: 52
  slug: cekura-ai-patched-metric-edit-serializer-v2
- name: PatchedProject
  property_count: 69
  slug: cekura-ai-patched-project
- name: PatchedSchemaPostAIAgentV2
  property_count: 21
  slug: cekura-ai-patched-schema-post-aiagent-v2
- name: PatchedSchemaPostCronJob
  property_count: 11
  slug: cekura-ai-patched-schema-post-cron-job
- name: PatchedUpdateCallLog
  property_count: 12
  slug: cekura-ai-patched-update-call-log
- name: PatchedWidget
  property_count: 16
  slug: cekura-ai-patched-widget
- name: Project
  property_count: 69
  slug: cekura-ai-project
- name: ResultDetailV2
  property_count: 41
  slug: cekura-ai-result-detail-v2
- name: ScenarioList
  property_count: 26
  slug: cekura-ai-scenario-list
- name: Scenario
  property_count: 33
  slug: cekura-ai-scenario
- name: ScenarioSerializerV2
  property_count: 33
  slug: cekura-ai-scenario-serializer-v2
- name: SchemaCombinedResultsReport
  property_count: 16
  slug: cekura-ai-schema-combined-results-report
- name: SchemaPostAIAgentV2
  property_count: 21
  slug: cekura-ai-schema-post-aiagent-v2
- name: SchemaPostCronJob
  property_count: 11
  slug: cekura-ai-schema-post-cron-job
- name: SchemaPostRunScenariosChirp
  property_count: 20
  slug: cekura-ai-schema-post-run-scenarios-chirp
- name: SchemaPostRunScenariosElevenLabs
  property_count: 21
  slug: cekura-ai-schema-post-run-scenarios-eleven-labs
- name: SchemaPostRunScenariosSip
  property_count: 20
  slug: cekura-ai-schema-post-run-scenarios-sip
- name: SchemaScenario
  property_count: 33
  slug: cekura-ai-schema-scenario
- name: SlackWorkspace
  property_count: 8
  slug: cekura-ai-slack-workspace
- name: WidgetDataResponse
  property_count: 10
  slug: cekura-ai-widget-data-response
- name: Widget
  property_count: 16
  slug: cekura-ai-widget
jsonld:
- class_count: 120
  name: Cekura Ai Context
  property_count: 458
  slug: cekura-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cekura.ai.
  name: Cekura MCP Server
  slug: cekura-ai-mcp-yml
modified: '2026-10-28'
name: Cekura
nav: Providers
network: true
overview: 'Cekura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including AI Agents API, Call Logs API, Dashboards API, and 10 more. Tagged areas include Company, Voice AI, QA, Testing, and Benchmarking.


  The Cekura catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cekura''s developer surface includes changelog, authentication, signup flow, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: Cekura Plans Pricing
  plan_count: 3
  slug: cekura-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Cekura API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: cekura-ai-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.04
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cekura-ai/cekura-ai-2026-11-03T123554.png
security:
- kind: authentication
  name: Cekura Authentication
  slug: cekura-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cekura Domain Security
  slug: cekura-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: cekura-ai-call-logs-mark-metric-vote
  slug: cekura-ai-call-logs-mark-metric-vote
  url: https://artifacts.apis.io/cekura-ai/skills/cekura-ai-call-logs-mark-metric-vote.md
- name: cekura-ai-create-and-update-scenario
  slug: cekura-ai-create-and-update-scenario
  url: https://artifacts.apis.io/cekura-ai/skills/cekura-ai-create-and-update-scenario.md
- name: cekura-ai-create-project-and-enable-personalities
  slug: cekura-ai-create-project-and-enable-personalities
  url: https://artifacts.apis.io/cekura-ai/skills/cekura-ai-create-project-and-enable-personalities.md
- name: cekura-ai-queue-failure-analysis
  slug: cekura-ai-queue-failure-analysis
  url: https://artifacts.apis.io/cekura-ai/skills/cekura-ai-queue-failure-analysis.md
- name: cekura-ai-run-chat
  slug: cekura-ai-run-chat
  url: https://artifacts.apis.io/cekura-ai/skills/cekura-ai-run-chat.md
slug: cekura-ai
tags:
- Company
- Voice AI
- QA
- Testing
- Benchmarking
website: https://cekura.ai
---
