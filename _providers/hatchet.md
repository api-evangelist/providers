---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 1
  name: Hatchet Agentic Access
  operation_count: 141
  slug: hatchet-agentic-access
  summary_line: 141 operations · 59 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The API Token API from Hatchet — 2 operation(s) for api token.
  name: Hatchet API Token API
  phrasing_intents:
  - id: api-token:create
    intent: Create an API token for a tenant
    question: How do I generate a new API key for a tenant?
  - id: api-token:list
    intent: List a tenant's API tokens
    question: Which API tokens exist for my tenant?
  - id: api-token:update:revoke
    intent: Revoke an API token
    question: How do I invalidate an API token?
  phrasing_ops: 3
  slug: hatchet-api-token-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The CEL API from Hatchet — 1 operation(s) for cel.
  name: Hatchet CEL API
  phrasing_intents:
  - id: v1-cel:debug
    intent: Evaluate a CEL expression against input
    question: How do I test a CEL expression against my workflow input?
  phrasing_ops: 1
  slug: hatchet-cel-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Durable Tasks API from Hatchet — 1 operation(s) for durable tasks.
  name: Hatchet Durable Tasks API
  phrasing_intents:
  - id: v1-durable-task:event-log:list
    intent: List a durable task's event log
    question: What happened in a durable task's execution, step by step?
  phrasing_ops: 1
  slug: hatchet-durable-tasks-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Event API from Hatchet — 11 operation(s) for event.
  name: Hatchet Event API
  phrasing_intents:
  - id: v1-event:list
    intent: List events in the stable API
    question: How do I list events in the stable Hatchet API?
  - id: v1-event:get
    intent: Get a stable event by id
    question: How do I fetch one event from the stable API?
  - id: v1:event-key:list
    intent: List event keys in the stable API
    question: Which event keys exist in the stable Hatchet API?
  - id: event:list
    intent: List events in the legacy API
    question: How do I list events in the legacy Hatchet API?
  - id: event:create
    intent: Create an event
    question: How do I send a new event to Hatchet?
  - id: event:create:bulk
    intent: Bulk create events
    question: How do I send many events in one request?
  - id: event:update:replay
    intent: Replay events
    question: How do I replay a list of events?
  - id: event:update:cancel
    intent: Cancel runs for events
    question: How do I cancel all runs of certain events?
  phrasing_ops: 12
  slug: hatchet-event-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Feature Flags API from Hatchet — 1 operation(s) for feature flags.
  name: Hatchet Feature Flags API
  phrasing_intents:
  - id: tenant:feature-flag:evaluate
    intent: Evaluate a feature flag for a tenant
    question: Is a particular feature enabled for a tenant?
  phrasing_ops: 1
  slug: hatchet-feature-flags-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Filter API from Hatchet — 2 operation(s) for filter.
  name: Hatchet Filter API
  phrasing_intents:
  - id: v1-filter:list
    intent: List a tenant's filters
    question: Which filters are configured for my tenant?
  - id: v1-filter:create
    intent: Create a filter
    question: How do I add a filter that only matches certain workflow runs?
  - id: v1-filter:get
    intent: Get a filter
    question: What expression does a specific filter use?
  - id: v1-filter:delete
    intent: Delete a filter
    question: How do I remove a filter I no longer need?
  - id: v1-filter:update
    intent: Update a filter
    question: Can I change the expression of an existing filter?
  phrasing_ops: 5
  slug: hatchet-filter-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Github API from Hatchet — 1 operation(s) for github.
  name: Hatchet Github API
  phrasing_intents:
  - id: sns:update
    intent: Send a GitHub event to a tenant
    question: How do I forward a GitHub webhook event to a tenant?
  phrasing_ops: 1
  slug: hatchet-github-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Log API from Hatchet — 3 operation(s) for log.
  name: Hatchet Log API
  phrasing_intents:
  - id: v1-log-line:list
    intent: List a task's log lines
    question: Can I see the logs for a single task?
  - id: v1-tenant-log-line:list
    intent: List a tenant's log lines
    question: Can I see all the logs for a tenant?
  - id: v1-tenant-log-line:get:point-metrics
    intent: Break down a tenant's logs by minute
    question: Can I get a minute-by-minute breakdown of a tenant's log volume?
  phrasing_ops: 3
  slug: hatchet-log-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Metadata API from Hatchet — 3 operation(s) for metadata.
  name: Hatchet Metadata API
  phrasing_intents:
  - id: metadata:get
    intent: Get Hatchet instance metadata
    question: What version and build is my Hatchet instance running?
  - id: cloudMetadata::get
    intent: Get Hatchet Cloud metadata
    question: What metadata does the Hatchet Cloud instance expose?
  - id: metadata:list:integrations
    intent: List integrations
    question: Which integrations are available to connect to?
  phrasing_ops: 3
  slug: hatchet-metadata-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Monitoring API from Hatchet — 1 operation(s) for monitoring.
  name: Hatchet Monitoring API
  phrasing_intents:
  - id: monitoring:post:runProbe
    intent: Run a health probe on the instance
    question: How do I check whether my Hatchet instance is up?
  phrasing_ops: 1
  slug: hatchet-monitoring-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Observability API from Hatchet — 1 operation(s) for observability.
  name: Hatchet Observability API
  phrasing_intents:
  - id: v1-observability:get-trace
    intent: Get the OpenTelemetry trace of a run
    question: How do I see the OpenTelemetry trace for a workflow run?
  phrasing_ops: 1
  slug: hatchet-observability-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Rate Limits API from Hatchet — 1 operation(s) for rate limits.
  name: Hatchet Rate Limits API
  phrasing_intents:
  - id: rate-limit:list
    intent: List a tenant's rate limits
    question: What rate limits are set for my tenant?
  - id: rate-limit:delete
    intent: Delete a tenant rate limit
    question: How do I remove a rate limit from a tenant?
  phrasing_ops: 2
  slug: hatchet-rate-limits-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Slack API from Hatchet — 2 operation(s) for slack.
  name: Hatchet Slack API
  phrasing_intents:
  - id: slack-webhook:list
    intent: List Slack webhooks
    question: Which Slack webhooks are configured for my tenant?
  - id: slack-webhook:delete
    intent: Delete a Slack webhook
    question: How do I remove a Slack webhook?
  phrasing_ops: 2
  slug: hatchet-slack-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The SNS API from Hatchet — 2 operation(s) for sns.
  name: Hatchet SNS API
  phrasing_intents:
  - id: sns:list
    intent: List SNS integrations
    question: Which SNS integrations exist for my tenant?
  - id: sns:create
    intent: Create an SNS integration
    question: How do I send event notifications to an SNS topic?
  - id: sns:delete
    intent: Delete an SNS integration
    question: Can I remove an SNS integration?
  phrasing_ops: 3
  slug: hatchet-sns-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Step Run API from Hatchet — 7 operation(s) for step run.
  name: Hatchet Step Run API
  phrasing_intents:
  - id: step-run:list:events
    intent: List events for a step run
    question: What happened inside a particular step run?
  - id: workflow-run:list:step-run-events
    intent: List events across all step runs of a workflow run
    question: Can I stream the step run events of a whole workflow run?
  - id: step-run:list:archives
    intent: List archives for a step run
    question: Where are the archives of a step run?
  - id: step-run:get
    intent: Get a step run
    question: What is the status of a step run?
  - id: step-run:update:rerun
    intent: Rerun a step run
    question: Can I rerun a step run with new input?
  - id: step-run:update:cancel
    intent: Attempt to cancel a step run
    question: Can I cancel a step run that is still running?
  - id: step-run:get:schema
    intent: Get the schema of a step run
    question: What input schema does a step run expect?
  phrasing_ops: 7
  slug: hatchet-step-run-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Task API from Hatchet — 8 operation(s) for task.
  name: Hatchet Task API
  phrasing_intents:
  - id: v1-task:get
    intent: Get a task by id
    question: How do I look up one task's status by its id?
  - id: v1-task-event:list
    intent: List events for a task
    question: What happened during a task's execution?
  - id: v1-task:cancel
    intent: Cancel tasks by external ID
    question: How do I cancel tasks that are still running?
  - id: v1-task:replay
    intent: Replay tasks
    question: How do I replay tasks that failed?
  - id: v1-task:restore
    intent: Restore an evicted durable task
    question: How do I bring back a durable task that was evicted?
  - id: v1-dag:list:tasks
    intent: List tasks for DAGs
    question: Which tasks belong to a given DAG?
  - id: v1-task:list:status-metrics
    intent: Get task run status metrics
    question: How many tasks succeeded, failed or are still running?
  - id: v1-task:get:point-metrics
    intent: Get minute-by-minute task metrics
    question: How did task runs perform minute by minute?
  phrasing_ops: 8
  slug: hatchet-task-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Tenant API from Hatchet — 15 operation(s) for tenant.
  name: Hatchet Tenant API
  phrasing_intents:
  - id: alert-email-group:create
    intent: Create a tenant alert email group
    question: How do I add a new group of emails that gets alerted?
  - id: alert-email-group:list
    intent: List a tenant's alert email groups
    question: Which email groups are set up to receive tenant alerts?
  - id: tenant-resource-policy:get
    intent: Get a tenant's resource policy
    question: What resource limits apply to my tenant?
  - id: alert-email-group:update
    intent: Update a tenant alert email group
    question: Can I change the emails in an existing alert group?
  - id: alert-email-group:delete
    intent: Delete a tenant alert email group
    question: How do I remove an alert email group?
  - id: user:list:tenant-invites
    intent: List tenant invites for the current user
    question: Which tenant invites have I received?
  - id: tenant-invite:accept
    intent: Accept a tenant invite
    question: How do I accept an invite to join a tenant?
  - id: tenant-invite:reject
    intent: Reject a tenant invite
    question: Can I decline an invite to a tenant?
  phrasing_ops: 20
  slug: hatchet-tenant-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Tenants API from Hatchet — 2 operation(s) for tenants.
  name: Hatchet Tenants API
  phrasing_intents:
  - id: tenant-invite:update
    intent: Change a tenant invite's role
    question: Can I change the role a new tenant gets when they accept an invite?
  - id: tenant-invite:delete
    intent: Revoke a tenant invite
    question: How do I withdraw an invite sent to a new tenant?
  - id: webhook:list
    intent: List a tenant's webhook workers
    question: Which webhook workers are configured for my tenant?
  - id: webhook:create
    intent: Create a webhook for a tenant
    question: How do I send tenant events to my own webhook URL?
  phrasing_ops: 4
  slug: hatchet-tenants-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The User API from Hatchet — 12 operation(s) for user.
  name: Hatchet User API
  phrasing_intents:
  - id: user:update:login
    intent: Log in a user with email and password
    question: How do I sign a user into Hatchet with their email and password?
  - id: user:update:google-oauth-start
    intent: Start Google OAuth login
    question: How do I begin the Google OAuth login flow for a user?
  - id: user:update:google-oauth-callback
    intent: Complete the Google OAuth login
    question: How do I finish the Google OAuth login after the user accepts?
  - id: user:update:github-oauth-start
    intent: Start GitHub OAuth login
    question: How do I begin the GitHub OAuth login flow?
  - id: user:update:github-oauth-callback
    intent: Complete the GitHub OAuth login
    question: How do I finish the GitHub OAuth login after the user accepts?
  - id: user:update:slack-oauth-start
    intent: Start Slack OAuth login for a tenant
    question: How do I begin the Slack OAuth login flow for a tenant?
  - id: user:update:slack-oauth-callback
    intent: Complete the Slack OAuth login
    question: How do I finish the Slack OAuth login after the user accepts?
  - id: user:get:current
    intent: Get the current logged-in user
    question: Who is the user currently logged in to Hatchet?
  phrasing_ops: 12
  slug: hatchet-user-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Version API from Hatchet — 1 operation(s) for version.
  name: Hatchet Version API
  phrasing_intents:
  - id: info:get:version
    intent: Get the running server version
    question: Which version of the Hatchet server is currently running?
  phrasing_ops: 1
  slug: hatchet-version-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Webhook API from Hatchet — 2 operation(s) for webhook.
  name: Hatchet Webhook API
  phrasing_intents:
  - id: v1-webhook:list
    intent: List a tenant's webhooks
    question: Which webhooks are configured for my tenant?
  - id: v1-webhook:create
    intent: Create a webhook
    question: How do I register a webhook URL for my tenant?
  - id: v1-webhook:get
    intent: Get a webhook
    question: What are the settings of one webhook?
  - id: v1-webhook:delete
    intent: Delete a webhook
    question: How do I remove a webhook?
  - id: v1-webhook:receive
    intent: Post a message to a webhook
    question: How do I send an event payload into a webhook?
  - id: v1-webhook:update
    intent: Update a webhook
    question: How do I change the event key expression on a webhook?
  phrasing_ops: 6
  slug: hatchet-webhook-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Webhook Workers API from Hatchet — 2 operation(s) for webhook workers.
  name: Hatchet Webhook Workers API
  phrasing_intents:
  - id: webhook:delete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: webhook-requests:list
    intent: List requests sent to a webhook
    question: Which requests has a webhook received?
  phrasing_ops: 2
  slug: hatchet-webhook-workers-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Worker API from Hatchet — 2 operation(s) for worker.
  name: Hatchet Worker API
  phrasing_intents:
  - id: worker:list
    intent: List a tenant's workers
    question: Which workers are running in my tenant?
  - id: worker:update
    intent: Pause or resume a worker
    question: How do I pause a worker so it stops accepting new runs?
  - id: worker:get
    intent: Get a worker
    question: What is the current status of a worker?
  phrasing_ops: 3
  slug: hatchet-worker-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Workflow API from Hatchet — 16 operation(s) for workflow.
  name: Hatchet Workflow API
  phrasing_intents:
  - id: tenant:get:queue-metrics
    intent: Get workflow queue metrics for a tenant
    question: How many workflow runs are queued for my tenant right now?
  - id: workflow:list
    intent: List workflows in a tenant
    question: Which workflows are defined in my tenant?
  - id: workflow-scheduled:list
    intent: List scheduled workflow runs
    question: What workflow runs are scheduled to run soon?
  - id: workflow-scheduled:get
    intent: Get a scheduled workflow run
    question: What are the details of one scheduled workflow run?
  - id: workflow-scheduled:delete
    intent: Cancel a scheduled workflow run
    question: How do I cancel a scheduled workflow run?
  - id: workflow-scheduled:update
    intent: Reschedule a scheduled workflow run
    question: How do I reschedule a workflow run that's already scheduled?
  - id: workflow-scheduled:bulk-delete
    intent: Cancel several scheduled workflow runs at once
    question: Can I cancel a batch of scheduled workflow runs in one call?
  - id: workflow-scheduled:bulk-update
    intent: Reschedule many scheduled workflow runs at once
    question: Can I reschedule a batch of scheduled workflow runs in one call?
  phrasing_ops: 22
  slug: hatchet-workflow-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Workflow Run API from Hatchet — 6 operation(s) for workflow run.
  name: Hatchet Workflow Run API
  phrasing_intents:
  - id: scheduled-workflow-run:create
    intent: Schedule a workflow run for a tenant
    question: How do I schedule a workflow run for a specific tenant?
  - id: cron-workflow-trigger:create
    intent: Create a cron job trigger for a workflow
    question: How do I create a recurring cron job that triggers a workflow?
  - id: workflow-run:cancel
    intent: Cancel a batch of workflow runs
    question: How do I cancel several workflow runs at once?
  - id: workflow-run:create
    intent: Trigger a workflow run
    question: How do I kick off a new run of a workflow?
  - id: workflow-run:update:replay
    intent: Replay workflow runs
    question: How do I replay a list of workflow runs?
  - id: workflow-run:get:input
    intent: Get a workflow run's input
    question: What input was passed to a particular workflow run?
  phrasing_ops: 6
  slug: hatchet-workflow-run-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Workflow Runs API from Hatchet — 9 operation(s) for workflow runs.
  name: Hatchet Workflow Runs API
  phrasing_intents:
  - id: v1-workflow-run:list
    intent: List workflow runs
    question: Which workflow runs did my tenant's workflows produce since a date?
  - id: v1-workflow-run:display-names:list
    intent: Get display names for workflow runs
    question: How do I get readable names for a batch of workflow runs?
  - id: v1-workflow-run:external-ids:list
    intent: List external IDs of workflow runs
    question: Can I get just the external IDs of workflow runs matching a status?
  - id: v1-workflow-run:create
    intent: Trigger a new workflow run
    question: How do I kick off a workflow run with an input?
  - id: v1-durable-task:branch
    intent: Branch a durable task
    question: How do I replay a durable task from a specific node?
  - id: v1-workflow-run:get
    intent: Get a workflow run's details
    question: What are the metadata and status of a workflow run?
  - id: v1-workflow-run:get-status
    intent: Get a workflow run's status
    question: Is a workflow run still running or has it failed?
  - id: v1-workflow-run:task-events:list
    intent: List task events of a workflow run
    question: What happened in each task of a workflow run?
  phrasing_ops: 9
  slug: hatchet-workflow-runs-api
- baseURL: https://api.hatchet-cloud.run
  baseurl_source: declared
  description: The Health Check API from Hatchet, for health check.
  name: Hatchet Health Check API
  phrasing_intents:
  - id: readiness:get
    intent: Check readiness of the Hatchet server
    question: Is the Hatchet server ready to accept workflow runs?
  - id: liveness:get
    intent: Check liveness of the Hatchet server
    question: Is the Hatchet server process running?
  phrasing_ops: 2
  slug: hatchet-health-check-api
artifact_total: 186
asyncapis:
- description: ''
  name: Hatchet Webhooks
  slug: hatchet-webhooks
collections:
- collection_type: postman
  name: Hatchet API Token API
  slug: postman-hatchet-api-token-api
- collection_type: postman
  name: Hatchet API Token CEL API
  slug: postman-hatchet-cel-api
- collection_type: postman
  name: Hatchet API Token Durable Tasks API
  slug: postman-hatchet-durable-tasks-api
- collection_type: postman
  name: Hatchet API Token Event API
  slug: postman-hatchet-event-api
- collection_type: postman
  name: Hatchet API Token Feature Flags API
  slug: postman-hatchet-feature-flags-api
- collection_type: postman
  name: Hatchet API Token Filter API
  slug: postman-hatchet-filter-api
- collection_type: postman
  name: Hatchet API Token Github API
  slug: postman-hatchet-github-api
- collection_type: postman
  name: Hatchet API Token Healthcheck API
  slug: postman-hatchet-healthcheck-api
- collection_type: postman
  name: Hatchet API Token Log API
  slug: postman-hatchet-log-api
- collection_type: postman
  name: Hatchet API Token Metadata API
  slug: postman-hatchet-metadata-api
- collection_type: postman
  name: Hatchet API Token Monitoring API
  slug: postman-hatchet-monitoring-api
- collection_type: postman
  name: Hatchet API Token Observability API
  slug: postman-hatchet-observability-api
- collection_type: postman
  name: Hatchet API Token Rate Limits API
  slug: postman-hatchet-rate-limits-api
- collection_type: postman
  name: Hatchet API Token Slack API
  slug: postman-hatchet-slack-api
- collection_type: postman
  name: Hatchet API Token SNS API
  slug: postman-hatchet-sns-api
- collection_type: postman
  name: Hatchet API Token Step Run API
  slug: postman-hatchet-step-run-api
- collection_type: postman
  name: Hatchet API Token Task API
  slug: postman-hatchet-task-api
- collection_type: postman
  name: Hatchet API Token Tenant API
  slug: postman-hatchet-tenant-api
- collection_type: postman
  name: Hatchet API Token Tenants API
  slug: postman-hatchet-tenants-api
- collection_type: postman
  name: Hatchet API Token User API
  slug: postman-hatchet-user-api
- collection_type: postman
  name: Hatchet API Token Version API
  slug: postman-hatchet-version-api
- collection_type: postman
  name: Hatchet API Token Webhook API
  slug: postman-hatchet-webhook-api
- collection_type: postman
  name: Hatchet API Token Webhook Workers API
  slug: postman-hatchet-webhook-workers-api
- collection_type: postman
  name: Hatchet API Token Worker API
  slug: postman-hatchet-worker-api
- collection_type: postman
  name: Hatchet API Token Workflow API
  slug: postman-hatchet-workflow-api
- collection_type: postman
  name: Hatchet API Token Workflow Run API
  slug: postman-hatchet-workflow-run-api
- collection_type: postman
  name: Hatchet API Token Workflow Runs API
  slug: postman-hatchet-workflow-runs-api
- collection_type: open
  name: Hatchet API Token API
  slug: open-hatchet-api-token-api
- collection_type: open
  name: Hatchet API Token CEL API
  slug: open-hatchet-cel-api
- collection_type: open
  name: Hatchet API Token Durable Tasks API
  slug: open-hatchet-durable-tasks-api
- collection_type: open
  name: Hatchet API Token Event API
  slug: open-hatchet-event-api
- collection_type: open
  name: Hatchet API Token Feature Flags API
  slug: open-hatchet-feature-flags-api
- collection_type: open
  name: Hatchet API Token Filter API
  slug: open-hatchet-filter-api
- collection_type: open
  name: Hatchet API Token Github API
  slug: open-hatchet-github-api
- collection_type: open
  name: Hatchet API Token Healthcheck API
  slug: open-hatchet-healthcheck-api
- collection_type: open
  name: Hatchet API Token Log API
  slug: open-hatchet-log-api
- collection_type: open
  name: Hatchet API Token Metadata API
  slug: open-hatchet-metadata-api
- collection_type: open
  name: Hatchet API Token Monitoring API
  slug: open-hatchet-monitoring-api
- collection_type: open
  name: Hatchet API Token Observability API
  slug: open-hatchet-observability-api
- collection_type: open
  name: Hatchet API Token Rate Limits API
  slug: open-hatchet-rate-limits-api
- collection_type: open
  name: Hatchet API Token Slack API
  slug: open-hatchet-slack-api
- collection_type: open
  name: Hatchet API Token SNS API
  slug: open-hatchet-sns-api
- collection_type: open
  name: Hatchet API Token Step Run API
  slug: open-hatchet-step-run-api
- collection_type: open
  name: Hatchet API Token Task API
  slug: open-hatchet-task-api
- collection_type: open
  name: Hatchet API Token Tenant API
  slug: open-hatchet-tenant-api
- collection_type: open
  name: Hatchet API Token Tenants API
  slug: open-hatchet-tenants-api
- collection_type: open
  name: Hatchet API Token User API
  slug: open-hatchet-user-api
- collection_type: open
  name: Hatchet API Token Version API
  slug: open-hatchet-version-api
- collection_type: open
  name: Hatchet API Token Webhook API
  slug: open-hatchet-webhook-api
- collection_type: open
  name: Hatchet API Token Webhook Workers API
  slug: open-hatchet-webhook-workers-api
- collection_type: open
  name: Hatchet API Token Worker API
  slug: open-hatchet-worker-api
- collection_type: open
  name: Hatchet API Token Workflow API
  slug: open-hatchet-workflow-api
- collection_type: open
  name: Hatchet API Token Workflow Run API
  slug: open-hatchet-workflow-run-api
- collection_type: open
  name: Hatchet API Token Workflow Runs API
  slug: open-hatchet-workflow-runs-api
- collection_type: open
  name: Hatchet API
  slug: open-hatchet
common:
- group: design
  href: https://artifacts.apis.io/hatchet/rules/hatchet-rules.yml
  title: ''
  type: Spectral
  url: rules/hatchet-rules.yml
- group: design
  href: https://artifacts.apis.io/hatchet/rules/hatchet-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hatchet-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/hatchet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hatchet/asyncapi/hatchet-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hatchet-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hatchet/data-model/hatchet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hatchet-data-model.yml
- group: design
  href: https://artifacts.apis.io/hatchet/errors/hatchet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hatchet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hatchet/conformance/hatchet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hatchet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hatchet/llms/hatchet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hatchet-llms.txt
- group: other
  href: https://artifacts.apis.io/hatchet/hosts/hatchet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hatchet-hosts.yml
- group: build
  href: https://artifacts.apis.io/hatchet/integrations/hatchet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hatchet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hatchet/vendors/hatchet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hatchet-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://hatchet.run/announcement/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hatchet.run/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hatchet.run/policies/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hatchet.run/v1/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://pkg.go.dev/github.com/hatchet-dev/hatchet/sdks/go
- group: operate
  href: https://artifacts.apis.io/hatchet/rate-limits/hatchet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hatchet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hatchet/finops/hatchet-finops.yml
  title: ''
  type: FinOps
  url: finops/hatchet-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://hatchet.run/rss.xml
- group: other
  href: https://artifacts.apis.io/hatchet/capabilities/hatchet-capability-edges.yml
  title: Hatchet Business Capability Map
  type: CapabilityMap
  url: capabilities/hatchet-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/hatchet-dev/hatchet/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/hatchet-dev/hatchet/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/hatchet-dev/hatchet/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/hatchet-dev/hatchet/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/hatchet-dev/hatchet/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hatchet/overview
- group: agent
  href: https://artifacts.apis.io/hatchet/agentic-access/hatchet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hatchet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hatchet/security/hatchet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hatchet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hatchet/authentication/hatchet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hatchet-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hatchet.run/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hatchet.run/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.hatchet.run/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://hatchet.run/pricing
- group: commercial
  href: https://artifacts.apis.io/hatchet/plans/hatchet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hatchet-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://hatchet.run/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hatchet-dev
- group: build
  title: hatchet-dev/hatchet (engine + API + dashboard)
  type: GitHubRepository
  url: https://github.com/hatchet-dev/hatchet
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/hatchet-dev/hatchet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hatchet-run
- group: build
  title: hatchet CLI installer (curl | bash)
  type: CLI
  url: https://install.hatchet.run/install.sh
- group: build
  title: Homebrew Tap
  type: Tools
  url: https://github.com/hatchet-dev/homebrew-hatchet
- group: build
  title: Helm Chart (production self-hosting)
  type: Tools
  url: https://github.com/hatchet-dev/hatchet-charts
- group: build
  title: Terraform Provider for Hatchet Cloud
  type: Tools
  url: https://github.com/hatchet-dev/terraform-provider-hatchet
- group: build
  title: pgoutbox (transactional outbox for pgx)
  type: Tools
  url: https://github.com/hatchet-dev/pgoutbox
- group: build
  title: s3-batch-object-store (batched S3 fetch utility)
  type: Tools
  url: https://github.com/hatchet-dev/s3-batch-object-store
- group: build
  title: buffered (Go buffered writes library)
  type: Tools
  url: https://github.com/hatchet-dev/buffered
- group: build
  title: timediff (human-readable relative time)
  type: Tools
  url: https://github.com/hatchet-dev/timediff
- group: learn
  title: Deploying Workers on Infrastructure (Terraform)
  type: Tutorials
  url: https://github.com/hatchet-dev/hatchet-infra-examples
- group: design
  href: https://artifacts.apis.io/hatchet/rules/hatchet-rules.yml
  title: ''
  type: SpectralRules
  url: rules/hatchet-rules.yml
- group: design
  href: https://artifacts.apis.io/hatchet/vocabulary/hatchet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hatchet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hatchet/json-ld/hatchet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hatchet-context.jsonld
- group: auth
  title: SOC 2 Type II (platform) + HIPAA (Scale and above)
  type: Compliance
  url: https://hatchet.run/pricing
- group: other
  href: https://artifacts.apis.io/hatchet/compliance/hatchet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hatchet-compliance.yml
created: '2026-03-27'
description: Hatchet is an open-source distributed task queue and workflow orchestration engine for background jobs, AI agents, and durable workflows. It is Postgres-backed, MIT-licensed, and ships with first-class SDKs for Python, TypeScript, Go, and Ruby plus a managed offering (Hatchet Cloud) and a self-hostable engine (Docker Compose, Hatchet Lite, Helm chart). The platform separates the orchestration engine from worker execution so workers can run on the operator's own infrastructure (Kubernetes, ECS, Render, Railway, Porter, or any container platform).
examples:
- key_count: 3
  name: Rate Limit Upsert Example
  slug: rate-limit-upsert-example
- key_count: 3
  name: V1 Event Create Example
  slug: v1-event-create-example
- key_count: 2
  name: V1 Filter Create Example
  slug: v1-filter-create-example
- key_count: 2
  name: V1 Log Line List Example
  slug: v1-log-line-list-example
- key_count: 3
  name: V1 Task Cancel Example
  slug: v1-task-cancel-example
- key_count: 11
  name: V1 Task Get Example
  slug: v1-task-get-example
- key_count: 3
  name: V1 Task Replay Example
  slug: v1-task-replay-example
- key_count: 3
  name: V1 Workflow Run Trigger Example
  slug: v1-workflow-run-trigger-example
- key_count: 3
  name: Webhook Worker Create Example
  slug: webhook-worker-create-example
- key_count: 2
  name: Worker List Example
  slug: worker-list-example
features:
- description: Task and workflow state is persisted to Postgres so executions survive worker restarts, network partitions, and engine upgrades.
  name: Durable Execution
- description: Sub-20ms task start times with intelligent assignment rules.
  name: Low-Latency Scheduling
- description: Native language SDKs for Python, TypeScript, Go, and Ruby; tasks are versionable, testable functions.
  name: Code-First SDKs
- description: The orchestration engine and workers are decoupled; workers run on the customer's own infrastructure.
  name: Engine / Worker Separation
- description: Hatchet's only hard dependency is PostgreSQL; RabbitMQ is optional for higher-throughput deployments.
  name: Postgres-Backed
- description: Engine-level rate-limit primitive throttles task execution by named key, scope, and window — independent of HTTP rate limits.
  name: First-Class Rate Limits
- description: Common Expression Language filters bind incoming events to workflows with payload predicates.
  name: CEL Event Filters
- description: One-shot scheduled runs and recurring cron-triggered workflows are first-class engine resources.
  name: Scheduled and Cron Workflows
- description: External HTTPS endpoints can be registered as workers; the engine delivers task runs as signed webhook requests.
  name: Webhook Workers
- description: Workflows and tasks emit OTel traces; the engine exposes a trace lookup endpoint.
  name: OpenTelemetry Tracing
- description: Failed or cancelled tasks can be replayed with the same input or restored to the run queue.
  name: Replays and Restores
- description: Tenants isolate workflows, tasks, workers, and tokens; quotas and throughput are scoped per tenant.
  name: Multi-Tenant
- description: Built-in web dashboard for inspecting runs, replaying tasks, and managing tenants.
  name: Dashboard
- description: Alerts can be dispatched to Slack channels or AWS SNS topics for ops escalation.
  name: Slack and SNS Alerting
- description: Engine, API, SDKs, dashboard, and Helm chart are all MIT-licensed.
  name: MIT-Licensed
finops:
- has_sources: true
  method: derived
  name: Hatchet Finops
  primary_unit: runs/events
  service_category: ''
  slug: hatchet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hatchet.png
integrations:
- description: The durability substrate; Hatchet ships with managed migrations and is happy on RDS, Cloud SQL, Neon, Supabase, or self-hosted Postgres.
  name: PostgreSQL
- description: Optional message bus for inter-service communication and high-throughput real-time updates.
  name: RabbitMQ
- description: Official Helm chart at hatchet-dev/hatchet-charts for production self-hosting.
  name: Kubernetes
- description: Hatchet Lite single-image deployment plus a production Docker Compose stack.
  name: Docker
- description: ECS-friendly worker deployment patterns and first-class SNS alerting.
  name: AWS (ECS, SNS)
- description: Native Slack alerting integration for run failures and SLA breaches.
  name: Slack
- description: GitHub OAuth login for the dashboard plus repo-linked workflow source.
  name: GitHub
- description: Engine and SDKs emit OTel traces; the API exposes trace lookup.
  name: OpenTelemetry
- description: Official Terraform provider for managing Hatchet Cloud resources as code.
  name: Terraform
- description: brew install via the hatchet-dev/homebrew-hatchet tap.
  name: Homebrew
- description: Documented quickstart for combining Hatchet Python SDK with FastAPI services.
  name: FastAPI
- description: Multiple Next.js starter templates wire Hatchet into App Router and Pages Router projects.
  name: Next.js
- description: Hatchet's durable-execution model is a natural substrate for orchestrating Anthropic Claude tool calls and multi-step agents; the hatchet-typescript-deep-research and hatchet-typescript-code-agent reference patterns illustrate the integration shape.
  name: Anthropic
json_schemas:
- name: APIToken
  property_count: 3
  slug: hatchet-api-token
- name: APIErrors
  property_count: 1
  slug: hatchet-apierrors
- name: APIMeta
  property_count: 8
  slug: hatchet-apimeta
- name: CreateSNSIntegrationRequest
  property_count: 1
  slug: hatchet-create-snsintegration-request
- name: FeatureFlagEvaluationResult
  property_count: 1
  slug: hatchet-feature-flag-evaluation-result
- name: ListAPIMetaIntegration
  property_count: 0
  slug: hatchet-list-apimeta-integration
- name: ListSlackWebhooks
  property_count: 2
  slug: hatchet-list-slack-webhooks
- name: ListSNSIntegrations
  property_count: 2
  slug: hatchet-list-snsintegrations
- name: OtelSpanList
  property_count: 3
  slug: hatchet-otel-span-list
- name: RateLimit
  property_count: 6
  slug: hatchet-rate-limit
- name: SNSIntegration
  property_count: 4
  slug: hatchet-snsintegration
- name: TenantInvite
  property_count: 6
  slug: hatchet-tenant-invite
- name: Tenant
  property_count: 9
  slug: hatchet-tenant
- name: UpdateTenantInviteRequest
  property_count: 1
  slug: hatchet-update-tenant-invite-request
- name: V1CELDebugRequest
  property_count: 4
  slug: hatchet-v1-celdebug-request
- name: V1CELDebugResponse
  property_count: 3
  slug: hatchet-v1-celdebug-response
- name: V1DurableEventLogList
  property_count: 0
  slug: hatchet-v1-durable-event-log-list
- name: V1Event
  property_count: 11
  slug: hatchet-v1-event
- name: V1Filter
  property_count: 7
  slug: hatchet-v1-filter
- name: V1LogLine
  property_count: 8
  slug: hatchet-v1-log-line
- name: V1TaskEvent
  property_count: 11
  slug: hatchet-v1-task-event
- name: V1TaskSummary
  property_count: 30
  slug: hatchet-v1-task
- name: V1Webhook
  property_count: 9
  slug: hatchet-v1-webhook
- name: V1WorkflowRun
  property_count: 15
  slug: hatchet-v1-workflow-run
- name: WebhookWorkerCreateRequest
  property_count: 3
  slug: hatchet-webhook-worker-create-request
- name: WebhookWorkerCreated
  property_count: 4
  slug: hatchet-webhook-worker-created
- name: WebhookWorkerListResponse
  property_count: 2
  slug: hatchet-webhook-worker-list-response
- name: WebhookWorkerRequestListResponse
  property_count: 1
  slug: hatchet-webhook-worker-request-list-response
- name: Worker
  property_count: 16
  slug: hatchet-worker
- name: Workflow
  property_count: 8
  slug: hatchet-workflow
json_structures:
- name: Hatchet Api Token Structure
  property_count: 0
  slug: hatchet-api-token-structure
- name: Hatchet Rate Limit Structure
  property_count: 0
  slug: hatchet-rate-limit-structure
- name: Hatchet Tenant Structure
  property_count: 0
  slug: hatchet-tenant-structure
- name: Hatchet V1 Event Structure
  property_count: 0
  slug: hatchet-v1-event-structure
- name: Hatchet V1 Filter Structure
  property_count: 0
  slug: hatchet-v1-filter-structure
- name: Hatchet V1 Log Line Structure
  property_count: 0
  slug: hatchet-v1-log-line-structure
- name: Hatchet V1 Task Event Structure
  property_count: 0
  slug: hatchet-v1-task-event-structure
- name: Hatchet V1 Task Structure
  property_count: 0
  slug: hatchet-v1-task-structure
- name: Hatchet V1 Webhook Structure
  property_count: 0
  slug: hatchet-v1-webhook-structure
- name: Hatchet V1 Workflow Run Structure
  property_count: 0
  slug: hatchet-v1-workflow-run-structure
- name: Hatchet Worker Structure
  property_count: 0
  slug: hatchet-worker-structure
- name: Hatchet Workflow Structure
  property_count: 0
  slug: hatchet-workflow-structure
jsonld:
- class_count: 34
  name: Hatchet Context
  property_count: 15
  slug: hatchet-context
layout: provider
modified: '2026-10-06'
name: Hatchet
nav: Providers
network: true
overview: 'Hatchet publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including API Token API, CEL API, Durable Tasks API, and 24 more. Tagged areas include Task Queue, Workflow Engine, Durable Execution, Background Tasks, and AI Agents.


  The Hatchet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Hatchet''s developer surface includes getting-started guide, API reference, authentication, documentation, pricing, engineering blog, CLI, and 46 more developer resources.'
plans:
- name: Hatchet Plans Pricing
  plan_count: 2
  slug: hatchet-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: Hatchet Rate Limits
  slug: hatchet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hatchet — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: hatchet-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Hatchet API Rules
  rule_count: 13
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 8
  slug: hatchet-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: base
      contribution: 2.07
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.86
  coverage:
    artifact_dirs: 42
    catalog_earned: 80.0
    catalog_earned_first_party: 8.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 45.5
    contract_quality: 76.0
    developer_ergonomics: 74.9
    discoverability: 73.2
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 85.0
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hatchet/hatchet-2026-06-20T182616.png
security:
- kind: authentication
  name: Hatchet Authentication
  slug: hatchet-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hatchet Domain Security
  slug: hatchet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: hatchet-list-and-view-workflow-runs
  slug: hatchet-list-and-view-workflow-runs
  url: https://artifacts.apis.io/hatchet/skills/hatchet-list-and-view-workflow-runs.md
- name: hatchet-task-cancel
  slug: hatchet-task-cancel
  url: https://artifacts.apis.io/hatchet/skills/hatchet-task-cancel.md
- name: hatchet-trigger-and-monitor-workflow-run
  slug: hatchet-trigger-and-monitor-workflow-run
  url: https://artifacts.apis.io/hatchet/skills/hatchet-trigger-and-monitor-workflow-run.md
slug: hatchet
solutions:
- description: Fully managed orchestration engine on Hatchet's infrastructure with tier-included task-run allowances and SOC 2 / HIPAA controls.
  name: Hatchet Cloud
- description: MIT-licensed engine, API, dashboard, and Helm chart for running Hatchet on the operator's own infrastructure.
  name: Self-Hosted (Open Source)
- description: Single-image bundled deployment of engine, API, and dashboard for development, testing, and low-throughput production.
  name: Hatchet Lite
- description: Enterprise tier deploys the Hatchet engine inside the customer's own VPC while remaining managed by Hatchet.
  name: Bring-Your-Own-Cloud (Enterprise)
tags:
- Task Queue
- Workflow Engine
- Durable Execution
- Background Tasks
- AI Agents
- Orchestration
- PostgreSQL
- Open Source
use_cases:
- description: Manage tool calls, conversation state, timeouts, and checkpointing for production AI agents.
  name: AI Agent Orchestration
- description: Classic distributed task-queue use case — replace Celery, Sidekiq, BullMQ, or RQ with durable equivalents.
  name: Background Jobs
- description: Multi-step pipelines with retries, conditional branching, and exactly-once semantics.
  name: Durable Workflows
- description: Keep vector databases, knowledge graphs, and search indexes up-to-date as upstream sources change.
  name: Ingestion and Indexing
- description: Fan out to thousands of workers for batch processing and embarrassingly parallel workloads.
  name: Massive Parallelization
- description: Workloads where retries, checkpointing, and replay are non-negotiable (payments, billing, compliance).
  name: Mission-Critical Workloads
- description: Use events + CEL filters to route external signals into the right workflows without bespoke routing code.
  name: Event-Driven Architectures
website: https://hatchet.run/
---
