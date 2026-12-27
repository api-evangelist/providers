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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 3
  name: Render Agentic Access
  operation_count: 196
  slug: render-agentic-access
  summary_line: 196 operations · 99 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Audit Logs](https://render.com/docs/audit-logs) allow you to retrieve audit logs for workspaces and organizations. These logs provide a trail of actions and changes made to your resources.'
  name: Render Audit Logs API
  phrasing_intents:
  - id: list-owner-audit-logs
    intent: List audit logs for a workspace
    question: Who changed settings in my workspace recently?
  - id: list-organization-audit-logs
    intent: List audit logs for an organization
    question: What has my organization been doing in Render?
  phrasing_ops: 2
  slug: render-audit-logs-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Blueprints](https://render.com/docs/infrastructure-as-code) allow you to define your resources in a `render.yaml` file and automatically sync changes to your Render services. The API gives control ov'
  name: Render Blueprints API
  phrasing_intents:
  - id: list-blueprints
    intent: List blueprints across workspaces
    question: Which blueprints exist across my workspaces?
  - id: validate-blueprint
    intent: Validate a render.yaml file
    question: Can I check a render.yaml file for syntax errors before creating anything?
  - id: retrieve-blueprint
    intent: Get a blueprint
    question: What does a particular blueprint contain?
  - id: update-blueprint
    intent: Rename or rename a blueprint
    question: Can I rename a blueprint?
  - id: disconnect-blueprint
    intent: Stop syncing a blueprint
    question: How do I stop a blueprint from syncing my render.yaml file?
  - id: list-blueprint-syncs
    intent: List syncs for a blueprint
    question: When did a blueprint last sync?
  phrasing_ops: 6
  slug: render-blueprints-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Custom Domains](https://render.com/docs/custom-domains) allow you to associate domain names with your Render services.'
  name: Render Custom Domains API
  phrasing_intents:
  - id: list-custom-domains
    intent: List a service's custom domains
    question: Which custom domains are attached to my service?
  - id: create-custom-domain
    intent: Add a custom domain to a service
    question: How do I point my own domain at a Render service?
  - id: retrieve-custom-domain
    intent: Get a custom domain on a service
    question: What are the details of one custom domain on my service?
  - id: delete-custom-domain
    intent: Remove a custom domain from a service
    question: How do I stop a custom domain from pointing at my service?
  - id: refresh-custom-domain
    intent: Verify a custom domain's DNS
    question: How do I recheck that my custom domain's DNS is correct?
  phrasing_ops: 5
  slug: render-custom-domains-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Deploys](https://render.com/docs/deploys) are the process of updating your service with new code or configuration. These endpoints allow you to retrieve data on the deploys of your services as well a'
  name: Render Deploys API
  phrasing_intents:
  - id: list-deploys
    intent: List deploys for a service
    question: Which deploys have failed on my service?
  - id: create-deploy
    intent: Trigger a new deploy
    question: How do I deploy a specific Git commit?
  - id: retrieve-deploy
    intent: Get a deploy's details
    question: What are the details of a specific deploy?
  - id: cancel-deploy
    intent: Cancel an in-progress deploy
    question: Can I stop a deploy that is still in progress?
  - id: rollback-deploy
    intent: Roll back to a previous deploy
    question: How do I undo a bad deploy?
  phrasing_ops: 5
  slug: render-deploys-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Disks](https://render.com/docs/disks) allow you to attach persistent storage to your services.'
  name: Render Disks API
  phrasing_intents:
  - id: list-disks
    intent: List persistent disks
    question: Which persistent disks do I have attached to my services?
  - id: add-disk
    intent: Attach a persistent disk to a service
    question: How do I add a persistent disk to a web service or worker?
  - id: retrieve-disk
    intent: Get a persistent disk
    question: What size and mount path does a particular persistent disk have?
  - id: update-disk
    intent: Resize or rename a persistent disk
    question: Can I resize a persistent disk I already attached?
  - id: delete-disk
    intent: Delete a persistent disk
    question: What happens to a service's data when I delete its persistent disk?
  - id: list-snapshots
    intent: List snapshots of a persistent disk
    question: What point-in-time snapshots exist for my persistent disk?
  - id: restore-snapshot
    intent: Restore a persistent disk from a snapshot
    question: Can I restore a persistent disk to an earlier snapshot?
  phrasing_ops: 7
  slug: render-disks-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: Collections of environment variables and secret files that can be shared between multiple services
  name: Render Environment Groups API
  phrasing_intents:
  - id: list-env-groups
    intent: List environment variable groups
    question: Which environment groups hold my shared variables?
  - id: create-env-group
    intent: Create an environment variable group
    question: How do I group shared variables for several services?
  - id: retrieve-env-group
    intent: Get an environment group
    question: What variables and secret files are in a given environment group?
  - id: update-env-group
    intent: Rename an environment group
    question: Can I rename an existing environment group?
  - id: delete-env-group
    intent: Delete an environment group
    question: How do I remove an environment group and everything in it?
  - id: link-service-to-env-group
    intent: Link a service to an environment group
    question: How do I give a service access to an environment group's variables?
  - id: unlink-service-from-env-group
    intent: Unlink a service from an environment group
    question: How do I stop a service from reading an environment group?
  - id: retrieve-env-group-env-var
    intent: Get an environment variable from a group
    question: What value does a specific variable hold in an environment group?
  phrasing_ops: 13
  slug: render-environment-groups-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: View events for a service, postgres or key value
  name: Render Events API
  phrasing_intents:
  - id: retrieve-event
    intent: Get one event
    question: What happened in a particular event?
  phrasing_ops: 1
  slug: render-events-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Key Value](https://render.com/docs/key-value) allows you to interact with your Render Key Value instances.'
  name: Render Key Value API
  phrasing_intents:
  - id: list-key-value
    intent: List Key Value instances
    question: Which Redis Key Value instances do I have?
  - id: create-key-value
    intent: Create a Key Value instance
    question: How do I create a Redis Key Value instance?
  - id: retrieve-key-value
    intent: Get a Key Value instance
    question: What plan and region is a Key Value instance on?
  - id: update-key-value
    intent: Update a Key Value instance
    question: Can I change the plan of an existing Key Value instance?
  - id: delete-key-value
    intent: Delete a Key Value instance
    question: How do I delete a Key Value instance?
  - id: retrieve-key-value-connection-info
    intent: Get connection info for a Key Value instance
    question: Where do I get the connection string for a Key Value instance?
  - id: suspend-key-value
    intent: Suspend a Key Value instance
    question: How do I pause a Key Value instance?
  - id: resume-key-value
    intent: Resume a suspended Key Value instance
    question: How do I bring a suspended Key Value instance back online?
  phrasing_ops: 8
  slug: render-key-value-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Logs](https://render.com/docs/logging) allow you to retrieve logs for your services, Postgres databases, and redis instances. You can query for logs or subscribe to logs in real-time via a websocket.'
  name: Render Logs API
  phrasing_intents:
  - id: list-logs
    intent: Stream logs for a resource
    question: How do I see the logs for one of my servers in real time?
  - id: subscribe-logs
    intent: Subscribe to real-time logs for my services
    question: How do I listen to my services' logs as they happen over a websocket?
  - id: list-logs-values
    intent: List values for a log label
    question: Which values have been seen for a particular log label?
  - id: get-owner-log-stream
    intent: Get a workspace's log stream
    question: Where are all the logs for my workspace being sent?
  - id: update-owner-log-stream
    intent: Set a workspace's log stream endpoint
    question: How do I send all of my workspace's logs to a destination?
  - id: delete-owner-log-stream
    intent: Remove a workspace's log stream
    question: How do I stop streaming my workspace's logs?
  - id: list-resource-log-streams
    intent: List log stream overrides for resources
    question: Which resources override the workspace's default log stream?
  - id: get-resource-log-stream
    intent: Get a resource's log stream override
    question: Which log stream is a particular server using over the workspace default?
  phrasing_ops: 10
  slug: render-logs-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: The `Maintenance` endpoints allow you to retrieve the latest maintenance runs for your Render services. You can also reschedule maintenance or trigger it to start immediately.
  name: Render Maintenance API
  phrasing_intents:
  - id: list-maintenance
    intent: List maintenance runs
    question: Which maintenance runs are scheduled or recent for my resources?
  - id: retrieve-maintenance
    intent: Get a maintenance run
    question: Has a particular maintenance run started yet?
  - id: update-maintenance
    intent: Reschedule a maintenance run
    question: Can I move up the start time of a scheduled maintenance run?
  - id: trigger-maintenance
    intent: Start a scheduled maintenance run now
    question: Can I kick off a scheduled maintenance run before its scheduled time?
  phrasing_ops: 4
  slug: render-maintenance-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: The `Metrics` endpoints allow you to retrieve metrics for your services, Postgres databases, and redis instances.
  name: Render Metrics API
  phrasing_intents:
  - id: getOwnerMetricsStream
    intent: Get a workspace's metrics stream
    question: Which metrics provider and URL is my workspace streaming to?
  - id: upsertOwnerMetricsStream
    intent: Set a workspace's metrics stream
    question: How do I send my workspace's metrics to a third-party provider?
  - id: deleteOwnerMetricsStream
    intent: Delete a workspace's metrics stream
    question: How do I stop streaming a workspace's metrics?
  - id: get-cpu
    intent: Get CPU usage for resources
    question: What is the CPU usage of my services over the last hour?
  - id: get-cpu-limit
    intent: Get CPU limits for resources
    question: What is the CPU limit on my services?
  - id: get-cpu-target
    intent: Get CPU targets for resources
    question: What CPU target is set on my services?
  - id: get-memory
    intent: Get memory usage of my services
    question: How much memory is my service using right now?
  - id: get-memory-limit
    intent: Get memory limits for resources
    question: What is the memory limit on my services?
  phrasing_ops: 23
  slug: render-metrics-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Notification Settings](https://render.com/docs/notifications) allow you to configure which notifications you want to recieve, and where you will receive them.'
  name: Render Notification Settings API
  phrasing_intents:
  - id: retrieve-owner-notification-settings
    intent: Get an owner's notification settings
    question: How do I see which notifications an owner receives?
  - id: patch-owner-notification-settings
    intent: Update an owner's notification settings
    question: How do I stop a workspace owner from getting email notifications?
  - id: list-notification-overrides
    intent: List notification overrides across workspaces
    question: Which services have notification overrides set across my workspaces?
  - id: retrieve-service-notification-overrides
    intent: Get a service's notification override
    question: What notification override is set for a particular service?
  - id: patch-service-notification-overrides
    intent: Update a service's notification override
    question: How do I stop a service from sending preview notifications?
  phrasing_ops: 5
  slug: render-notification-settings-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[One-off jobs](https://render.com/docs/one-off-jobs) are standalone tasks that run to completion using the most recent successful build of an existing service.'
  name: Render One-Off Jobs API
  phrasing_intents:
  - id: list-job
    intent: List one-off jobs on a service
    question: What one-off jobs have run on my service?
  - id: post-job
    intent: Run a one-off job on a service
    question: How do I run a one-off command on a service?
  - id: retrieve-job
    intent: Get a one-off job's details
    question: What are the details of a specific one-off job?
  - id: cancel-job
    intent: Cancel a running one-off job
    question: How do I stop a one-off job that's still running?
  phrasing_ops: 4
  slug: render-one-off-jobs-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Postgres](https://render.com/docs/postgresql) endpoints enable you to interact with your Render Postgres databases. You can manage databases, exports, recoveries, and failovers.'
  name: Render Postgres API
  phrasing_intents:
  - id: list-postgres
    intent: List Postgres databases
    question: Which Postgres databases do I have?
  - id: create-postgres
    intent: Create a Postgres database
    question: How do I spin up a new Postgres database?
  - id: retrieve-postgres
    intent: Get a Postgres database
    question: What are the details of one Postgres database?
  - id: update-postgres
    intent: Update a Postgres database
    question: Can I change the plan or disk size of an existing Postgres database?
  - id: delete-postgres
    intent: Delete a Postgres database
    question: How do I delete a Postgres database?
  - id: retrieve-postgres-connection-info
    intent: Get a Postgres database's connection info
    question: Where do I find the connection details for a Postgres database?
  - id: retrieve-postgres-recovery-info
    intent: Check point-in-time recovery for Postgres
    question: Is point-in-time recovery available for my Postgres database?
  - id: recover-postgres
    intent: Restore a Postgres database to a point in time
    question: Can I restore a Postgres database to a specific time?
  phrasing_ops: 17
  slug: render-postgres-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: Collections of services and other resources organized by environment (staging, production, etc.)
  name: Render Projects & Environments API
  phrasing_intents:
  - id: list-projects
    intent: List my Render projects
    question: Which Render projects do I own?
  - id: create-project
    intent: Create a new project
    question: How do I create a new project with its own environments?
  - id: retrieve-project
    intent: Get a project
    question: What are the details of one project?
  - id: update-project
    intent: Rename or update a project
    question: Can I rename a project?
  - id: delete-project
    intent: Delete a project
    question: How do I delete a project?
  - id: create-environment
    intent: Create an environment in a project
    question: How do I create a new environment inside a project?
  - id: list-environments
    intent: List environments of a project
    question: Which environments exist in one of my projects?
  - id: retrieve-environment
    intent: Get an environment
    question: What are the details of one environment?
  phrasing_ops: 12
  slug: render-projects-environments-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Redis](https://render.com/docs/redis) allows you to interact with your Render Redis instances. This API is deprecated in favor of the Key Value API.'
  name: Render Redis (Deprecated) API
  phrasing_intents:
  - id: list-redis
    intent: List Redis instances
    question: Which Redis instances do I have?
  - id: create-redis
    intent: Create a Redis instance
    question: How do I spin up a Redis instance?
  - id: retrieve-redis
    intent: Get a Redis instance
    question: What plan and region is my Redis instance on?
  - id: update-redis
    intent: Update a Redis instance
    question: Can I change the plan of an existing Redis instance?
  - id: delete-redis
    intent: Delete a Redis instance
    question: How do I delete a Redis instance?
  - id: retrieve-redis-connection-info
    intent: Get a Redis instance's connection info
    question: Where do I find the connection details for my Redis instance?
  phrasing_ops: 6
  slug: render-redis-deprecated-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Registry Credentials](https://render.com/docs/deploying-an-image#credentials-for-private-images) allows you to manage credentials for private Docker images.'
  name: Render Registry Credentials API
  phrasing_intents:
  - id: list-registry-credentials
    intent: List registry credentials
    question: Which Docker registry credentials have I stored for private image pulls?
  - id: create-registry-credential
    intent: Create a registry credential
    question: How do I add a Docker Hub credential so my services can pull private images?
  - id: retrieve-registry-credential
    intent: Get a registry credential
    question: What registry and username does a credential ID belong to?
  - id: update-registry-credential
    intent: Update a registry credential
    question: Do I need to redeploy services after changing a registry credential?
  - id: delete-registry-credential
    intent: Delete a registry credential
    question: How do I remove a Docker credential I no longer use?
  phrasing_ops: 5
  slug: render-registry-credentials-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Services](https://render.com/docs/service-types) allow you to manage your web services, private services, background workers, cron jobs, and static sites.'
  name: Render Services API
  phrasing_intents:
  - id: list-services
    intent: List my Render services
    question: Which web services and databases do I have running on Render?
  - id: create-service
    intent: Create a new service
    question: How do I deploy a new web service from a Git repo?
  - id: retrieve-service
    intent: Get a service's details
    question: What type and configuration does a particular service have?
  - id: update-service
    intent: Update a service's configuration
    question: How do I change the branch a service builds from?
  - id: delete-service
    intent: Delete a service
    question: Can I permanently delete a service I no longer use?
  - id: purge-cache
    intent: Purge a web service's cache
    question: How do I clear the cache on a web service?
  - id: get-env-vars-for-service
    intent: List a service's environment variables
    question: What environment variables are set on a service?
  - id: update-env-vars-for-service
    intent: Replace a service's environment variables
    question: How do I overwrite all environment variables on a service?
  phrasing_ops: 25
  slug: render-services-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Cron Jobs](https://render.com/docs/cronjobs) allow you to interact with runs of your cron jobs.'
  name: Render Services - Cron Jobs API
  phrasing_intents:
  - id: run-cron-job
    intent: Trigger a cron job run
    question: How do I kick off a cron job right now instead of waiting for its schedule?
  - id: cancel-cron-job-run
    intent: Cancel a running cron job
    question: How do I stop a cron job that is currently running?
  phrasing_ops: 2
  slug: render-services-cron-jobs-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: Use HTTP headers to inject response headers in static site responses. You can also use wildcards like /path/* to add headers to responses for all matching request paths.
  name: Render Services - Headers API
  phrasing_intents:
  - id: list-headers
    intent: List a service's response header rules
    question: Which response headers are set on my service?
  - id: add-headers
    intent: Add a response header rule to a service
    question: How do I add a custom response header to a service?
  - id: update-headers
    intent: Replace a service's response header rules
    question: How do I overwrite all response headers on a service?
  - id: delete-header
    intent: Delete a response header rule
    question: How do I remove a single response header from a service?
  phrasing_ops: 4
  slug: render-services-headers-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: Add Redirect or Rewrite Rules to modify requests to your site without writing code. You can use URL parameters to capture path segments, and wildcards to redirect everything under a given path.
  name: Render Services - Routes API
  phrasing_intents:
  - id: list-routes
    intent: List a service's redirect and rewrite rules
    question: What redirects and rewrites does my service currently have?
  - id: add-route
    intent: Add a redirect or rewrite rule to a service
    question: How do I add a new redirect or rewrite to my service?
  - id: patch-route
    intent: Change a redirect or rewrite rule's priority
    question: How do I move a rewrite rule to a different priority on my Render service?
  - id: put-routes
    intent: Replace a service's redirect and rewrite rules
    question: How do I overwrite all redirects and rewrites on a service at once?
  - id: delete-route
    intent: Remove a redirect or rewrite rule
    question: How do I remove a redirect or rewrite rule from a service?
  phrasing_ops: 5
  slug: render-services-routes-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: The `User` endpoints allow you to retrieve information about the authenticated user
  name: Render Users API
  phrasing_intents:
  - id: get-user
    intent: Get the authenticated user
    question: Which Render user does my API key belong to?
  phrasing_ops: 1
  slug: render-users-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: '[Webhooks](https://render.com/docs/webhooks) allows you to manage your Render webhook configuration.'
  name: Render Webhooks API
  phrasing_intents:
  - id: create-webhook
    intent: Create a webhook
    question: How do I send a webhook to a URL every time my service deploys?
  - id: list-webhooks
    intent: List webhooks
    question: Which webhooks are configured on my Render account?
  - id: retrieve-webhook
    intent: Get a webhook
    question: What URL and events does a specific webhook send to?
  - id: update-webhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing by deleting it?
  - id: list-webhook-events
    intent: List events sent to a webhook
    question: Did my webhook actually receive any events?
  phrasing_ops: 6
  slug: render-webhooks-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: Run and manage tasks as part of [Render Workflows](https://render.com/docs/workflows). Workflows are in public beta.
  name: Render Workflow Tasks (Beta) API
  phrasing_intents:
  - id: listTasks
    intent: List workflow tasks
    question: Which workflow tasks are defined in my Render account?
  - id: getTask
    intent: Get a workflow task
    question: What does a specific workflow task definition contain?
  - id: listTaskRuns
    intent: List workflow task runs
    question: Which workflow tasks have run in my account?
  - id: createTask
    intent: Run a workflow task
    question: How do I kick off a workflow task with input data?
  - id: streamTaskRunsEvents
    intent: Stream events for task runs
    question: Can I watch the events of several task runs in real time?
  - id: getTaskRun
    intent: Get a workflow task run
    question: What happened in a specific workflow task run?
  - id: cancelTaskRun
    intent: Cancel a running task run
    question: How do I stop a workflow task run that is still running?
  phrasing_ops: 7
  slug: render-workflow-tasks-beta-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: Create and manage [Render Workflows](https://render.com/docs/workflows) services. Workflows are in public beta.
  name: Render Workflows (Beta) API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflow services
    question: Which workflow services do I have?
  - id: createWorkflow
    intent: Create a workflow service
    question: How do I create a new workflow service?
  - id: getWorkflow
    intent: Retrieve a workflow service
    question: How do I see the configuration of one workflow?
  - id: updateWorkflow
    intent: Update a workflow service
    question: Can I change the run command of an existing workflow?
  - id: deleteWorkflow
    intent: Delete a workflow service
    question: How do I delete a workflow service?
  - id: listWorkflowVersions
    intent: List versions of a workflow
    question: What versions have been deployed for a workflow?
  - id: createWorkflowVersion
    intent: Deploy a new version of a workflow
    question: How do I deploy a new version of a workflow?
  - id: getWorkflowVersion
    intent: Retrieve a workflow version
    question: How do I inspect one deployed version of a workflow?
  phrasing_ops: 8
  slug: render-workflows-beta-api
- baseURL: https://api.render.com/v1
  baseurl_source: declared
  description: The `Workspaces` endpoints supply more information about the workspaces that your API key has access to. This category was previously called `Owners`, as reflected by endpoint paths.
  name: Render Workspaces API
  phrasing_intents:
  - id: update-workspace-member
    intent: Change a workspace member's role
    question: How do I promote a teammate to admin in a workspace?
  - id: remove-workspace-member
    intent: Remove a user from a workspace
    question: How do I take a collaborator off a team workspace?
  - id: list-owners
    intent: List workspaces I have access to
    question: Which workspaces does my API key have access to?
  - id: retrieve-owner
    intent: Get a workspace's details
    question: What are the details of a workspace?
  - id: retrieve-owner-members
    intent: List the members of a workspace
    question: Who are the members of a workspace?
  phrasing_ops: 5
  slug: render-workspaces-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Agent API from Render, for agent.
  name: Render Agent API
  phrasing_intents:
  - id: searchRenderDocs
    intent: Search the Render documentation
    question: How do I find a specific topic in the Render documentation?
  phrasing_ops: 1
  slug: render-agent-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Articles.md API from Render, for articles.md.
  name: Render Articles.md API
  phrasing_intents:
  - id: getArticlesMarkdownIndex
    intent: Get the articles index as markdown
    question: Where can I get a markdown list of all Render articles?
  phrasing_ops: 1
  slug: render-articles-md-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Blog.md API from Render, for blog.md.
  name: Render Blog.md API
  phrasing_intents:
  - id: getBlogMarkdownIndex
    intent: Get the blog index as markdown
    question: Where can I get the Render blog posts as markdown?
  phrasing_ops: 1
  slug: render-blog-md-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Docs API from Render, for docs.
  name: Render Docs API
  phrasing_intents:
  - id: getDocsPageMarkdown
    intent: Get a single docs page as Markdown
    question: How do I get one documentation page as Markdown?
  - id: getDocsTopicBundle
    intent: Get a documentation topic bundle as Markdown
    question: How do I get all the documentation articles for a topic as one Markdown bundle?
  phrasing_ops: 2
  slug: render-docs-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Llms Full.txt API from Render, for llms full.txt.
  name: Render Llms Full.txt API
  phrasing_intents:
  - id: getLlmsFull
    intent: Download the full LLM docs corpus
    question: Where can I get every LLM documentation Render ships in one file?
  phrasing_ops: 1
  slug: render-llms-full-txt-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Llms.txt API from Render, for llms.txt.
  name: Render Llms.txt API
  phrasing_intents:
  - id: getLlmsIndex
    intent: Get the list of available LLMs
    question: Which large language models does Render offer?
  phrasing_ops: 1
  slug: render-llms-txt-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Openapi.json API from Render, for openapi.json.
  name: Render Openapi.json API
  phrasing_intents:
  - id: getOpenApiSpec
    intent: Fetch this API's OpenAPI document
    question: Where can I download the OpenAPI spec for this API?
  phrasing_ops: 1
  slug: render-openapi-json-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The Status API from Render, for status.
  name: Render Status API
  phrasing_intents:
  - id: getApiStatus
    intent: Check the discovery API health
    question: Is the public discovery API up and responding?
  phrasing_ops: 1
  slug: render-status-api
- baseURL: https://render.com
  baseurl_source: declared
  description: The .well Known API from Render, for .well known.
  name: Render .well Known API
  phrasing_intents:
  - id: getMcpDiscovery
    intent: Get MCP server discovery metadata
    question: Where are the authentication details for my hosted MCP server?
  - id: getMcpServerCard
    intent: Get the MCP server card
    question: What authentication does the MCP server require?
  - id: getWebMcpManifest
    intent: Get the WebMCP manifest
    question: Where is the WebMCP manifest?
  - id: getAgentsDirectory
    intent: List the agent directory
    question: Which agents are available through Render?
  - id: getAgentSkillsDiscoveryIndex
    intent: Get the agent skills index
    question: What agent skills are discoverable?
  - id: getApiCatalog
    intent: Get the API catalog
    question: What APIs does Render publish?
  phrasing_ops: 6
  slug: render-well-known-api
- description: Renders a URL or HTML string in headless Chrome and returns a PDF (POST /v1/pdf) or an image (POST /v1/screenshot). Auth is an x-api-key header (a Gumroad licence key; public demo key allows 3 request
  name: PageSnap PDF and Screenshot API
  provenance: marketplace-listing
  slug: pagesnap-pdf-and-screenshot-api
artifact_total: 297
asyncapis:
- description: AsyncAPI 2.6 description of Render's outbound webhook surface. Render delivers event notifications by issuing HTTP POST requests with a JSON body to a subscriber URL configured in the Render dashboard
  name: Render Webhooks
  slug: render-webhooks-asyncapi
collections:
- collection_type: postman
  name: Render Public Audit Logs API
  slug: postman-render-audit-logs-api
- collection_type: postman
  name: Render Public Audit Logs Blueprints API
  slug: postman-render-blueprints-api
- collection_type: postman
  name: Render Public Audit Logs Custom Domains API
  slug: postman-render-custom-domains-api
- collection_type: postman
  name: Render Public Audit Logs Deploys API
  slug: postman-render-deploys-api
- collection_type: postman
  name: Render Public Audit Logs Disks API
  slug: postman-render-disks-api
- collection_type: postman
  name: Render Public Audit Logs Environment Groups API
  slug: postman-render-environment-groups-api
- collection_type: postman
  name: Render Public Audit Logs Events API
  slug: postman-render-events-api
- collection_type: postman
  name: Render Public Audit Logs Key Value API
  slug: postman-render-key-value-api
- collection_type: postman
  name: Render Public Audit Logs API
  slug: postman-render-logs-api
- collection_type: postman
  name: Render Public Audit Logs Maintenance API
  slug: postman-render-maintenance-api
- collection_type: postman
  name: Render Public Audit Logs Metrics API
  slug: postman-render-metrics-api
- collection_type: postman
  name: Render Public Audit Logs Notification Settings API
  slug: postman-render-notification-settings-api
- collection_type: postman
  name: Render Public Audit Logs One-Off Jobs API
  slug: postman-render-one-off-jobs-api
- collection_type: postman
  name: Render Public Audit Logs Postgres API
  slug: postman-render-postgres-api
- collection_type: postman
  name: Render Public Audit Logs Projects & Environments API
  slug: postman-render-projects-environments-api
- collection_type: postman
  name: Render Public Audit Logs Redis (Deprecated) API
  slug: postman-render-redis-deprecated-api
- collection_type: postman
  name: Render Public Audit Logs Registry Credentials API
  slug: postman-render-registry-credentials-api
- collection_type: postman
  name: Render Public Audit Logs Services API
  slug: postman-render-services-api
- collection_type: postman
  name: Render Public Audit Logs Services - Cron Jobs API
  slug: postman-render-services-cron-jobs-api
- collection_type: postman
  name: Render Public Audit Logs Services - Headers API
  slug: postman-render-services-headers-api
- collection_type: postman
  name: Render Public Audit Logs Services - Routes API
  slug: postman-render-services-routes-api
- collection_type: postman
  name: Render Public Audit Logs Users API
  slug: postman-render-users-api
- collection_type: postman
  name: Render Public Audit Logs Webhooks API
  slug: postman-render-webhooks-api
- collection_type: postman
  name: Render Public Audit Logs Workflow Tasks (Beta) API
  slug: postman-render-workflow-tasks-beta-api
- collection_type: postman
  name: Render Public Audit Logs Workflows (Beta) API
  slug: postman-render-workflows-beta-api
- collection_type: postman
  name: Render Public Audit Logs Workspaces API
  slug: postman-render-workspaces-api
- collection_type: open
  name: Render Public Audit Logs API
  slug: open-render-audit-logs-api
- collection_type: open
  name: Render Public Audit Logs Blueprints API
  slug: open-render-blueprints-api
- collection_type: open
  name: Render Public Audit Logs Custom Domains API
  slug: open-render-custom-domains-api
- collection_type: open
  name: Render Public Audit Logs Deploys API
  slug: open-render-deploys-api
- collection_type: open
  name: Render Public Audit Logs Disks API
  slug: open-render-disks-api
- collection_type: open
  name: Render Public Audit Logs Environment Groups API
  slug: open-render-environment-groups-api
- collection_type: open
  name: Render Public Audit Logs Events API
  slug: open-render-events-api
- collection_type: open
  name: Render Public Audit Logs Key Value API
  slug: open-render-key-value-api
- collection_type: open
  name: Render Public Audit Logs API
  slug: open-render-logs-api
- collection_type: open
  name: Render Public Audit Logs Maintenance API
  slug: open-render-maintenance-api
- collection_type: open
  name: Render Public Audit Logs Metrics API
  slug: open-render-metrics-api
- collection_type: open
  name: Render Public Audit Logs Notification Settings API
  slug: open-render-notification-settings-api
- collection_type: open
  name: Render Public Audit Logs One-Off Jobs API
  slug: open-render-one-off-jobs-api
- collection_type: open
  name: Render Public Audit Logs Postgres API
  slug: open-render-postgres-api
- collection_type: open
  name: Render Public Audit Logs Projects & Environments API
  slug: open-render-projects-environments-api
- collection_type: open
  name: Render Public Audit Logs Redis (Deprecated) API
  slug: open-render-redis-deprecated-api
- collection_type: open
  name: Render Public Audit Logs Registry Credentials API
  slug: open-render-registry-credentials-api
- collection_type: open
  name: Render Public Audit Logs Services API
  slug: open-render-services-api
- collection_type: open
  name: Render Public Audit Logs Services - Cron Jobs API
  slug: open-render-services-cron-jobs-api
- collection_type: open
  name: Render Public Audit Logs Services - Headers API
  slug: open-render-services-headers-api
- collection_type: open
  name: Render Public Audit Logs Services - Routes API
  slug: open-render-services-routes-api
- collection_type: open
  name: Render Public Audit Logs Users API
  slug: open-render-users-api
- collection_type: open
  name: Render Public Audit Logs Webhooks API
  slug: open-render-webhooks-api
- collection_type: open
  name: Render Public Audit Logs Workflow Tasks (Beta) API
  slug: open-render-workflow-tasks-beta-api
- collection_type: open
  name: Render Public Audit Logs Workflows (Beta) API
  slug: open-render-workflows-beta-api
- collection_type: open
  name: Render Public Audit Logs Workspaces API
  slug: open-render-workspaces-api
- collection_type: open
  name: Render Public API
  slug: open-render
common:
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.render.com/register
- group: design
  href: https://artifacts.apis.io/render/rules/render-rules.yml
  title: ''
  type: Spectral
  url: rules/render-rules.yml
- group: design
  href: https://artifacts.apis.io/render/rules/render-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/render-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/render/rules/render-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/render-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/render/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/render/asyncapi/render-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/render-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/render/data-model/render-data-model.yml
  title: ''
  type: DataModel
  url: data-model/render-data-model.yml
- group: operate
  href: https://artifacts.apis.io/render/changelog/render-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/render-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://render.com/security
- group: design
  href: https://artifacts.apis.io/render/errors/render-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/render-problem-types.yml
- group: design
  href: https://artifacts.apis.io/render/conformance/render-conformance.yml
  title: ''
  type: Conformance
  url: conformance/render-conformance.yml
- group: agent
  href: https://artifacts.apis.io/render/llms/render-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/render-llms.txt
- group: agent
  href: https://artifacts.apis.io/render/well-known/render-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/render-well-known.yml
- group: other
  href: https://artifacts.apis.io/render/hosts/render-hosts.yml
  title: ''
  type: Hosts
  url: hosts/render-hosts.yml
- group: build
  href: https://artifacts.apis.io/render/integrations/render-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/render-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/render/vendors/render-vendors.yml
  title: ''
  type: Vendors
  url: vendors/render-vendors.yml
- group: build
  href: https://artifacts.apis.io/render/packages/render-packages.yml
  title: ''
  type: SDKs
  url: packages/render-packages.yml
- group: build
  href: https://artifacts.apis.io/render/packages/render-packages.yml
  title: ''
  type: Packages
  url: packages/render-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://render.com/terms
- group: auth
  title: ''
  type: Security
  url: https://render.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://render.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://render.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://render.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://render.com/docs/metrics-streams
- group: commercial
  href: https://artifacts.apis.io/render/plans/render-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/render-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/render/rate-limits/render-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/render-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/render/finops/render-finops.yml
  title: ''
  type: FinOps
  url: finops/render-finops.yml
- group: other
  href: https://artifacts.apis.io/render/capabilities/render-capability-edges.yml
  title: Render Business Capability Map
  type: CapabilityMap
  url: capabilities/render-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/render/overview
- group: agent
  href: https://artifacts.apis.io/render/agentic-access/render-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/render-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/render/security/render-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/render-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/render/security/render-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/render-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/render/security/render-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/render-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/render/authentication/render-authentication.yml
  title: ''
  type: Authentication
  url: authentication/render-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/renderco
- group: company
  title: Render
  type: Website
  url: https://render.com
- group: docs
  title: Render Documentation
  type: Documentation
  url: https://render.com/docs
- group: docs
  title: Render API Documentation
  type: Documentation
  url: https://render.com/docs/api
- group: start
  title: Render Dashboard
  type: Portal
  url: https://dashboard.render.com
- group: operate
  title: Render Community
  type: Forums
  url: https://community.render.com
- group: commercial
  title: Render Pricing
  type: Pricing
  url: https://render.com/pricing
- group: operate
  title: Render Status
  type: StatusPage
  url: https://status.render.com
- group: build
  title: Render GitHub
  type: GitHubOrganization
  url: https://github.com/renderinc
- group: company
  title: Render Blog
  type: Blog
  url: https://render.com/blog
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://render.com/blog/announcing-render-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://api-docs.render.com/llms.txt
- group: other
  href: https://artifacts.apis.io/render/compliance/render-compliance.yml
  title: ''
  type: Attestations
  url: compliance/render-compliance.yml
created: '2026-03-16'
description: Render is a cloud platform for building and running applications and websites with automatic Git-based deployments. It provides managed infrastructure for web services, static sites, background workers, cron jobs, private services, PostgreSQL databases, Redis/Key-Value stores, and persistent disks. The Render API enables programmatic control of all platform resources including service deployments, scaling, environment configuration, custom domains, blueprints, logging, metrics, and workflow automation.
examples:
- key_count: 4
  name: Render Create Service Example
  slug: render-create-service-example
- key_count: 6
  name: Render Get Bandwidth Sources Example
  slug: render-get-bandwidth-sources-example
- key_count: 6
  name: Render Streamtaskrunsevents Example
  slug: render-streamtaskrunsevents-example
- key_count: 4
  name: Render Trigger Deploy Example
  slug: render-trigger-deploy-example
- key_count: 6
  name: Render Update Workspace Member Example
  slug: render-update-workspace-member-example
features:
- 'Free instance: 512 MB RAM, 0.1 vCPU, auto-sleep'
- 'Starter $7/mo: 512 MB, 0.5 vCPU, always-on'
- 'Standard $25/mo: 2 GB, 1 vCPU'
- 'Pro $85/mo: 4 GB, 2 vCPU'
- 'Pro Plus $175/mo: 8 GB, 4 vCPU'
- 'Pro Max $225/mo: 16 GB, 4 vCPU'
- 'Pro Ultra $450/mo: 32 GB, 8 vCPU'
- 'Professional Workspace: $19/user/mo for team collaboration'
- Per-second billing prorated
- Web Services, Background Workers, Cron Jobs, Static Sites
- Managed Postgres and Redis Key Value Store
- Private Services for internal-only
- REST API at api.render.com
- Default 400 req/min rate limit
- Bearer token auth (per-user API tokens)
- GitHub/GitLab/Bitbucket auto-deploy
finops:
- has_sources: true
  method: derived
  name: Render Finops
  primary_unit: instance
  service_category: ''
  slug: render-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/render.png
json_schemas:
- name: addUpdateEnvVarInput
  property_count: 0
  slug: render-addupdateenvvarinput
- name: ApiStatus
  property_count: 2
  slug: render-api-status
- name: auditLog
  property_count: 6
  slug: render-auditlog
- name: auditLogActor
  property_count: 3
  slug: render-auditlogactor
- name: auditLogWithCursor
  property_count: 2
  slug: render-auditlogwithcursor
- name: autoDeploy
  property_count: 0
  slug: render-autodeploy
- name: autoDeployTrigger
  property_count: 0
  slug: render-autodeploytrigger
- name: backgroundWorkerDetails
  property_count: 14
  slug: render-backgroundworkerdetails
- name: backgroundWorkerDetailsPATCH
  property_count: 7
  slug: render-backgroundworkerdetailspatch
- name: backgroundWorkerDetailsPOST
  property_count: 12
  slug: render-backgroundworkerdetailspost
- name: blueprintWithCursor
  property_count: 2
  slug: render-blueprintwithcursor
- name: buildFilter
  property_count: 2
  slug: render-buildfilter
- name: buildPlan
  property_count: 0
  slug: render-buildplan
- name: cache
  property_count: 1
  slug: render-cache
- name: cidrBlockAndDescription
  property_count: 2
  slug: render-cidrblockanddescription
- name: cronJobDetails
  property_count: 8
  slug: render-cronjobdetails
- name: cronJobDetailsPATCH
  property_count: 4
  slug: render-cronjobdetailspatch
- name: cronJobDetailsPOST
  property_count: 6
  slug: render-cronjobdetailspost
- name: cronJobRun
  property_count: 6
  slug: render-cronjobrun
- name: cursor
  property_count: 0
  slug: render-cursor
- name: customDomain
  property_count: 8
  slug: render-customdomain
- name: customDomainWithCursor
  property_count: 2
  slug: render-customdomainwithcursor
- name: databaseRole
  property_count: 0
  slug: render-databaserole
- name: databaseStatus
  property_count: 0
  slug: render-databasestatus
- name: Render Deploy
  property_count: 7
  slug: render-deploy
- name: deployList
  property_count: 0
  slug: render-deploylist
- name: DeployMode
  property_count: 0
  slug: render-deploymode
- name: deployStatus
  property_count: 0
  slug: render-deploystatus
- name: deployWithCursor
  property_count: 2
  slug: render-deploywithcursor
- name: diskSnapshot
  property_count: 3
  slug: render-disksnapshot
- name: diskWithCursor
  property_count: 2
  slug: render-diskwithcursor
- name: dockerDetails
  property_count: 5
  slug: render-dockerdetails
- name: dockerDetailsPATCH
  property_count: 4
  slug: render-dockerdetailspatch
- name: dockerDetailsPOST
  property_count: 4
  slug: render-dockerdetailspost
- name: DocsSearchResult
  property_count: 5
  slug: render-docs-search-result
- name: envGroup
  property_count: 2
  slug: render-envgroup
- name: envGroupLink
  property_count: 3
  slug: render-envgrouplink
- name: envGroupMeta
  property_count: 7
  slug: render-envgroupmeta
- name: envGroupPATCHInput
  property_count: 1
  slug: render-envgrouppatchinput
- name: envGroupPOSTInput
  property_count: 6
  slug: render-envgrouppostinput
- name: environment
  property_count: 10
  slug: render-environment
- name: environmentPATCHInput
  property_count: 4
  slug: render-environmentpatchinput
- name: environmentPOSTInput
  property_count: 5
  slug: render-environmentpostinput
- name: environmentResourcesPOSTInput
  property_count: 1
  slug: render-environmentresourcespostinput
- name: environmentWithCursor
  property_count: 2
  slug: render-environmentwithcursor
- name: envSpecificDetails
  property_count: 0
  slug: render-envspecificdetails
- name: envSpecificDetailsPATCH
  property_count: 0
  slug: render-envspecificdetailspatch
- name: envSpecificDetailsPOST
  property_count: 0
  slug: render-envspecificdetailspost
- name: envVar
  property_count: 2
  slug: render-envvar
- name: envVarGenerateValue
  property_count: 1
  slug: render-envvargeneratevalue
- name: envVarInput
  property_count: 0
  slug: render-envvarinput
- name: envVarInputArray
  property_count: 0
  slug: render-envvarinputarray
- name: envVarKeyGenerateValue
  property_count: 2
  slug: render-envvarkeygeneratevalue
- name: envVarKeyValue
  property_count: 2
  slug: render-envvarkeyvalue
- name: envVarValue
  property_count: 1
  slug: render-envvarvalue
- name: envVarWithCursor
  property_count: 2
  slug: render-envvarwithcursor
- name: error
  property_count: 2
  slug: render-error
- name: header
  property_count: 4
  slug: render-header
- name: headerInput
  property_count: 3
  slug: render-headerinput
- name: headerWithCursor
  property_count: 2
  slug: render-headerwithcursor
- name: image
  property_count: 3
  slug: render-image
- name: instanceId
  property_count: 0
  slug: render-instanceid
- name: jobWithCursor
  property_count: 2
  slug: render-jobwithcursor
- name: keyValue
  property_count: 13
  slug: render-keyvalue
- name: keyValueConnectionInfo
  property_count: 3
  slug: render-keyvalueconnectioninfo
- name: keyValueDetail
  property_count: 13
  slug: render-keyvaluedetail
- name: keyValueOptions
  property_count: 1
  slug: render-keyvalueoptions
- name: keyValuePATCHInput
  property_count: 4
  slug: render-keyvaluepatchinput
- name: keyValuePlan
  property_count: 0
  slug: render-keyvalueplan
- name: keyValuePOSTInput
  property_count: 7
  slug: render-keyvaluepostinput
- name: keyValueWithCursor
  property_count: 2
  slug: render-keyvaluewithcursor
- name: maintenanceMode
  property_count: 2
  slug: render-maintenancemode
- name: maxmemoryPolicy
  property_count: 0
  slug: render-maxmemorypolicy
- name: maxShutdownDelaySeconds
  property_count: 0
  slug: render-maxshutdowndelayseconds
- name: nativeEnvironmentDetails
  property_count: 3
  slug: render-nativeenvironmentdetails
- name: nativeEnvironmentDetailsPATCH
  property_count: 2
  slug: render-nativeenvironmentdetailspatch
- name: nativeEnvironmentDetailsPOST
  property_count: 2
  slug: render-nativeenvironmentdetailspost
- name: networkIsolationEnabled
  property_count: 0
  slug: render-networkisolationenabled
- name: notificationOverrideWithCursor
  property_count: 2
  slug: render-notificationoverridewithcursor
- name: notifySetting
  property_count: 0
  slug: render-notifysetting
- name: owner
  property_count: 6
  slug: render-owner
- name: ownerWithCursor
  property_count: 2
  slug: render-ownerwithcursor
- name: paidPlan
  property_count: 0
  slug: render-paidplan
- name: plan
  property_count: 0
  slug: render-plan
- name: postgres
  property_count: 23
  slug: render-postgres
- name: postgresConnectionInfo
  property_count: 4
  slug: render-postgresconnectioninfo
- name: postgresDetail
  property_count: 25
  slug: render-postgresdetail
- name: postgresParameterOverrides
  property_count: 0
  slug: render-postgresparameteroverrides
- name: postgresPATCHInput
  property_count: 10
  slug: render-postgrespatchinput
- name: postgresPOSTInput
  property_count: 16
  slug: render-postgrespostinput
- name: postgresVersion
  property_count: 0
  slug: render-postgresversion
- name: postgresWithCursor
  property_count: 2
  slug: render-postgreswithcursor
- name: previewInput
  property_count: 3
  slug: render-previewinput
- name: previews
  property_count: 1
  slug: render-previews
- name: privateServiceDetails
  property_count: 16
  slug: render-privateservicedetails
- name: privateServiceDetailsPATCH
  property_count: 7
  slug: render-privateservicedetailspatch
- name: privateServiceDetailsPOST
  property_count: 12
  slug: render-privateservicedetailspost
- name: project
  property_count: 6
  slug: render-project
- name: projectPATCHInput
  property_count: 1
  slug: render-projectpatchinput
- name: projectPOSTEnvironmentInput
  property_count: 4
  slug: render-projectpostenvironmentinput
- name: projectPOSTInput
  property_count: 3
  slug: render-projectpostinput
- name: projectWithCursor
  property_count: 2
  slug: render-projectwithcursor
- name: protectedStatus
  property_count: 0
  slug: render-protectedstatus
- name: pullRequestPreviewsEnabled
  property_count: 0
  slug: render-pullrequestpreviewsenabled
- name: readReplica
  property_count: 3
  slug: render-readreplica
- name: readReplicaInput
  property_count: 2
  slug: render-readreplicainput
- name: readReplicas
  property_count: 0
  slug: render-readreplicas
- name: readReplicasInput
  property_count: 0
  slug: render-readreplicasinput
- name: redis
  property_count: 13
  slug: render-redis
- name: redisConnectionInfo
  property_count: 3
  slug: render-redisconnectioninfo
- name: redisDetail
  property_count: 13
  slug: render-redisdetail
- name: redisOptions
  property_count: 1
  slug: render-redisoptions
- name: redisPATCHInput
  property_count: 4
  slug: render-redispatchinput
- name: redisPlan
  property_count: 0
  slug: render-redisplan
- name: redisPOSTInput
  property_count: 7
  slug: render-redispostinput
- name: redisWithCursor
  property_count: 2
  slug: render-rediswithcursor
- name: region
  property_count: 0
  slug: render-region
- name: registryCredential
  property_count: 5
  slug: render-registrycredential
- name: registryCredentialRegistry
  property_count: 0
  slug: render-registrycredentialregistry
- name: registryCredentialSummary
  property_count: 2
  slug: render-registrycredentialsummary
- name: renderSubdomainPolicy
  property_count: 0
  slug: render-rendersubdomainpolicy
- name: resource
  property_count: 2
  slug: render-resource
- name: route
  property_count: 5
  slug: render-route
- name: routePatch
  property_count: 1
  slug: render-routepatch
- name: routePost
  property_count: 4
  slug: render-routepost
- name: routePut
  property_count: 3
  slug: render-routeput
- name: routeType
  property_count: 0
  slug: render-routetype
- name: routeWithCursor
  property_count: 2
  slug: render-routewithcursor
- name: secretFile
  property_count: 2
  slug: render-secretfile
- name: secretFileInput
  property_count: 2
  slug: render-secretfileinput
- name: secretFileWithCursor
  property_count: 2
  slug: render-secretfilewithcursor
- name: serverPort
  property_count: 2
  slug: render-serverport
- name: Render Service
  property_count: 18
  slug: render-service
- name: serviceAndDeploy
  property_count: 2
  slug: render-serviceanddeploy
- name: serviceDisk
  property_count: 3
  slug: render-servicedisk
- name: serviceEnv
  property_count: 0
  slug: render-serviceenv
- name: serviceEventWithCursor
  property_count: 1
  slug: render-serviceeventwithcursor
- name: serviceInstance
  property_count: 2
  slug: render-serviceinstance
- name: serviceList
  property_count: 0
  slug: render-servicelist
- name: servicePATCH
  property_count: 8
  slug: render-servicepatch
- name: servicePOST
  property_count: 13
  slug: render-servicepost
- name: serviceRuntime
  property_count: 0
  slug: render-serviceruntime
- name: serviceType
  property_count: 0
  slug: render-servicetype
- name: serviceTypeShort
  property_count: 0
  slug: render-servicetypeshort
- name: serviceWithCursor
  property_count: 2
  slug: render-servicewithcursor
- name: snapshotRestorePOST
  property_count: 2
  slug: render-snapshotrestorepost
- name: sshAddress
  property_count: 0
  slug: render-sshaddress
- name: staticSiteDetails
  property_count: 9
  slug: render-staticsitedetails
- name: staticSiteDetailsPATCH
  property_count: 6
  slug: render-staticsitedetailspatch
- name: staticSiteDetailsPOST
  property_count: 8
  slug: render-staticsitedetailspost
- name: suspenderType
  property_count: 0
  slug: render-suspendertype
- name: syncWithCursor
  property_count: 2
  slug: render-syncwithcursor
- name: taskRunWithCursor
  property_count: 2
  slug: render-taskrunwithcursor
- name: taskWithCursor
  property_count: 2
  slug: render-taskwithcursor
- name: teamMember
  property_count: 6
  slug: render-teammember
- name: teamMemberRole
  property_count: 0
  slug: render-teammemberrole
- name: teamMembers
  property_count: 0
  slug: render-teammembers
- name: user
  property_count: 2
  slug: render-user
- name: webhookEventWithCursor
  property_count: 2
  slug: render-webhookeventwithcursor
- name: webhookWithCursor
  property_count: 2
  slug: render-webhookwithcursor
- name: webServiceDetails
  property_count: 21
  slug: render-webservicedetails
- name: webServiceDetailsPATCH
  property_count: 12
  slug: render-webservicedetailspatch
- name: webServiceDetailsPOST
  property_count: 16
  slug: render-webservicedetailspost
- name: workflowVersionWithCursor
  property_count: 2
  slug: render-workflowversionwithcursor
- name: workflowWithCursor
  property_count: 2
  slug: render-workflowwithcursor
json_structures:
- name: Render Service Structure
  property_count: 0
  slug: render-service-structure
- name: Render Structure
  property_count: 0
  slug: render-structure
jsonld:
- class_count: 31
  name: Render Context
  property_count: 4
  slug: render-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.render.com over HTTP.
  name: Render MCP Server
  slug: render
modified: '2026-05-30'
name: Render
nav: Providers
network: true
overview: 'Render publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Audit Logs API, Blueprints API, Custom Domains API, and 33 more. Tagged areas include Cloud, Platform, Deployment, Infrastructure, and DevOps.


  The Render catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Render''s developer surface includes signup flow, changelog, getting-started guide, authentication, documentation, developer portal, pricing, and 40 more developer resources.'
plans:
- name: Render Plans Pricing
  plan_count: 13
  slug: render-plans-pricing
- name: Render Price Estimates
  plan_count: 0
  slug: render-price-estimates
random_paper: 0
rate_limits:
- limit_count: 3
  name: Render Rate Limits
  slug: render-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Render — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: render-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Render — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: render-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Render API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 3
  slug: render-rules
score:
  band: exemplar
  composite: 74.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 69.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.96
  coverage:
    artifact_dirs: 43
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 45.5
    contract_quality: 75.9
    developer_ergonomics: 63.3
    discoverability: 76.7
    operational_transparency: 57.1
  previous_composite: 74.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.7
      total: 35
    mcp: first-party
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/render/render-2026-08-17T083315.png
security:
- kind: authentication
  name: Render Authentication
  slug: render-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Render Domain Security
  slug: render-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Render Vulnerability Disclosure
  slug: render-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Render Trust Center
  slug: render-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: render-create-and-configure-service
  slug: render-create-and-configure-service
  url: https://artifacts.apis.io/render/skills/render-create-and-configure-service.md
- name: render-run-and-monitor-task
  slug: render-run-and-monitor-task
  url: https://artifacts.apis.io/render/skills/render-run-and-monitor-task.md
- name: render-trigger-and-cancel-cron-job
  slug: render-trigger-and-cancel-cron-job
  url: https://artifacts.apis.io/render/skills/render-trigger-and-cancel-cron-job.md
- name: render-webhook-management
  slug: render-webhook-management
  url: https://artifacts.apis.io/render/skills/render-webhook-management.md
slug: render
tags:
- Cloud
- Platform
- Deployment
- Infrastructure
- DevOps
- Web Services
- Database
- Hosting
website: https://render.com
---
