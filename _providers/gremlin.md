---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 186
  human_in_the_loop: 32
  name: Gremlin Agentic Access
  operation_count: 404
  slug: gremlin-agentic-access
  summary_line: 404 operations · 186 acting · 32 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: List and modify all infrastructure and failure flag agents
  name: Gremlin Agents API
  phrasing_intents:
  - id: getAgentSummary
    intent: Summarize infrastructure and failure flag agents
    question: How many infrastructure and failure flag agents are running across my team?
  - id: getPaginatedAgents
    intent: List infrastructure and failure flag agents
    question: Which infrastructure and failure flag agents are registered in my team?
  phrasing_ops: 2
  slug: gremlin-agents-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, halt, and list attacks
  name: Gremlin Attacks API
  phrasing_intents:
  - id: active
    intent: List active attacks
    question: Which attacks are still running on my team right now?
  - id: activePaged
    intent: Page through active ad-hoc attacks
    question: How do I fetch the next page of active ad-hoc experiments?
  - id: addAnnotations
    intent: Add notes or metrics to an attack
    question: How do I annotate an attack with notes or link its metrics?
  - id: all
    intent: List all attacks
    question: What attacks has my team run, both active and completed?
  - id: createNewAttack
    intent: Start a new attack
    question: How do I start a new failure experiment with a configuration?
  - id: halt
    intent: Stop all active attacks at once
    question: How do I stop every active attack on my team in one call?
  - id: allAttacksInRange
    intent: List attacks in a time range
    question: Which attacks ran between two dates?
  - id: completed
    intent: List completed attacks
    question: What attacks has my team finished?
  phrasing_ops: 14
  slug: gremlin-attacks-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get metadata about the AWS IAM role creation for health checks
  name: Gremlin Aws.metadata API
  phrasing_intents:
  - id: getAutoscalingGroupsForAccount
    intent: List autoscaling groups in an AWS account
    question: Which autoscaling groups exist in my AWS account?
  - id: getAwsMetadataIamRole
    intent: Get the IAM policy for Gremlin to access AWS
    question: What IAM policy does Gremlin need to access my AWS account?
  - id: getLoadBalancersForAccount
    intent: List load balancers in an AWS account
    question: Which load balancers exist in my AWS account?
  phrasing_ops: 3
  slug: gremlin-aws-metadata-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: List and modify all clients
  name: Gremlin Clients API
  phrasing_intents:
  - id: activate
    intent: Activate a client
    question: How do I turn on a client so it can run chaos experiments?
  - id: active_2
    intent: List active clients in a team
    question: Which clients are currently active in my team?
  - id: all_2
    intent: List all clients in a team
    question: Can I see every client in my team, including idle ones?
  - id: getClientByIdentifier
    intent: Get a client by identifier
    question: How do I look up one client by its identifier?
  - id: revoke_1
    intent: Deactivate a client
    question: How do I stop a client from running experiments?
  phrasing_ops: 5
  slug: gremlin-clients-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Update company preferences, get all users or clients for a company, and get company details
  name: Gremlin Companies API
  phrasing_intents:
  - id: getZones
    intent: List network zones
    question: What network zones are configured for my company?
  - id: addZoneSetting
    intent: Create a network zone
    question: How do I add a new network zone for chaos experiments?
  - id: create_1
    intent: Create a company and team
    question: How do I create a new company and team from an invite code?
  - id: getClaimAliasesForCompany
    intent: List SAML claim aliases
    question: What SAML claim aliases are set up for my company?
  - id: createAlias
    intent: Create a SAML claim alias
    question: How do I map a SAML attribute to a company role?
  - id: getUsersForCompany
    intent: List users in a company
    question: Who are the users in my company?
  - id: createUserFromInvite
    intent: Accept an invite and create a user
    question: How do I accept an invite and create a user account?
  - id: getClaimAlias
    intent: Get a SAML claim alias
    question: What roles does one SAML claim alias map to?
  phrasing_ops: 40
  slug: gremlin-companies-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get all active containers
  name: Gremlin Containers API
  phrasing_intents:
  - id: all_5
    intent: List active containers
    question: Which containers are currently active in my team?
  - id: getContainer
    intent: Get an active container
    question: How do I look up one active container by its ID?
  - id: getLabelKeys
    intent: List label keys seen on containers
    question: What label keys have been observed across my team's containers?
  phrasing_ops: 3
  slug: gremlin-containers-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Read Datadog items
  name: Gremlin Datadog API
  phrasing_intents:
  - id: getMonitor
    intent: Get a Datadog monitor
    question: Can I fetch one Datadog monitor by its ID?
  - id: searchMonitors
    intent: Search Datadog monitors
    question: Which Datadog monitors exist in an integration?
  phrasing_ops: 2
  slug: gremlin-datadog-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get and list disaster recovery test reports
  name: Gremlin Disaster Recovery Test Reports API
  phrasing_intents:
  - id: getLargeScaleTest
    intent: Get a disaster recovery test report
    question: What did my disaster recovery test find?
  - id: getLargeScaleTestPDF
    intent: Download a DR test report as PDF
    question: Can I download a disaster recovery test report as a PDF?
  - id: getLargeScaleTests
    intent: List disaster recovery test reports
    question: Which disaster recovery tests have been run?
  phrasing_ops: 3
  slug: gremlin-disaster-recovery-test-reports-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, get, list, run, and complete disaster recovery tests
  name: Gremlin Disaster Recovery Tests API
  phrasing_intents:
  - id: completeLargeScaleTest
    intent: Mark a DR test as completed
    question: How do I mark a disaster recovery test as completed and get its report?
  - id: createLargeScaleTest
    intent: Create a disaster recovery test
    question: How do I create a disaster recovery test for a reliability test?
  - id: getLargeScaleTest_1
    intent: Get a disaster recovery test
    question: What services and status checks does a disaster recovery test include?
  - id: updateLargeScaleTest
    intent: Update a disaster recovery test
    question: How do I change the scenario or status checks on an existing DR test?
  - id: deleteLargeScaleTest
    intent: Delete a disaster recovery test
    question: How do I delete a disaster recovery test?
  - id: getActiveLargeScaleTests
    intent: List active disaster recovery tests
    question: Which disaster recovery tests are currently active?
  - id: getDraftLargeScaleTests
    intent: List draft disaster recovery tests
    question: What disaster recovery tests are still in draft?
  - id: haltAllServiceRuns
    intent: Halt all scenario runs in a DR test
    question: How do I stop every service run in a disaster recovery test?
  phrasing_ops: 10
  slug: gremlin-disaster-recovery-tests-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: The executions API from Gremlin — 1 operation(s) for executions.
  name: Gremlin Executions API
  phrasing_intents:
  - id: forAttack
    intent: List executions of an attack
    question: Which executions ran as part of a particular attack?
  phrasing_ops: 1
  slug: gremlin-executions-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Used for managing authentication for Status Checks and Load Generators
  name: Gremlin External Integrations API
  phrasing_intents:
  - id: get_4
    intent: List external integrations of a type
    question: Which external integrations of a given type does my team have?
  - id: revoke
    intent: Delete an external integration
    question: How do I remove an external integration from my team?
  - id: getLoadGeneratorIntegrations
    intent: List load generator integrations
    question: What load generator integrations does my team have?
  - id: updateLoadGeneratorIntegration
    intent: Update a load generator integration
    question: How do I change the URL or headers of a load generator integration?
  - id: createLoadGeneratorIntegration
    intent: Create a load generator integration
    question: How do I add a load generator integration for my team?
  - id: removeLoadGeneratorIntegration
    intent: Remove a load generator integration
    question: How do I delete a load generator integration?
  - id: getLoadGeneratorIntegrationsDelegate
    intent: List load generator integrations (delegate)
    question: Can a delegate read my load generator integrations?
  - id: updateLoadGeneratorIntegrationDelegate
    intent: Update a load generator integration (delegate)
    question: Can a delegate update a load generator integration?
  phrasing_ops: 16
  slug: gremlin-external-integrations-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get, list, and protect applications
  name: Gremlin Failure Flags.apps API
  phrasing_intents:
  - id: getApplicationForNameAndTeam
    intent: Get a failure flag app
    question: How do I look up one failure flag app by name?
  - id: getApplicationsForTeam
    intent: List failure flag apps
    question: Which failure flag apps exist for my team?
  - id: protectApplication
    intent: Protect a failure flag app
    question: How do I protect a failure flag app so it can't be removed?
  - id: unprotectApplication
    intent: Unprotect a failure flag app
    question: How do I unprotect a failure flag app?
  phrasing_ops: 4
  slug: gremlin-failure-flags-apps-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get, list, and protect experiments
  name: Gremlin Failure Flags.experiments API
  phrasing_intents:
  - id: allRunsForExperiment
    intent: List runs of a failure flag experiment
    question: What runs have been run for a failure flag experiment?
  - id: getExperimentsForTeam
    intent: List failure flag experiments for a team
    question: Which failure flag experiments does my team have?
  - id: createExperiment
    intent: Create a failure flag experiment
    question: How do I create a failure flag experiment that targets a specific app flag?
  - id: getExperimentForTeamAndId
    intent: Get a failure flag experiment
    question: What are the details of one failure flag experiment?
  - id: deleteExperiment
    intent: Delete a failure flag experiment
    question: How do I delete a failure flag experiment?
  - id: getActiveExperimentsForTeam
    intent: List active failure flag experiments
    question: Which failure flag experiments are currently running?
  - id: getCompletedExperimentsForTeam
    intent: List completed failure flag experiments
    question: What failure flag experiments has my team finished?
  - id: getExperimentRunDetailsForIdAndStartTime
    intent: Get a run of a failure flag experiment
    question: What happened during a specific run of a flag experiment?
  phrasing_ops: 12
  slug: gremlin-failure-flags-experiments-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get, list, and protect failure flags
  name: Gremlin Failure Flags.flags API
  phrasing_intents:
  - id: getFailureFlagForTeamAndName
    intent: Get a failure flag
    question: Is a particular failure flag turned on for my team?
  - id: getFailureFlagsForTeam
    intent: List failure flags for a team
    question: Which failure flags are active for my team?
  - id: protectFailureFlag
    intent: Protect a failure flag
    question: How do I protect a failure flag so it can't be changed by mistake?
  - id: unprotectFailureFlag
    intent: Unprotect a failure flag
    question: Can I unprotect a failure flag and let it be changed again?
  phrasing_ops: 4
  slug: gremlin-failure-flags-flags-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, update and run GameDays
  name: Gremlin Gamedays API
  phrasing_intents:
  - id: getGameDaysForTeam
    intent: List a team's GameDays
    question: Which GameDays have my team run?
  - id: createGameDayPlan
    intent: Create a GameDay plan
    question: How do I create a GameDay for my team?
  - id: delete_1
    intent: Remove an image from a GameDay
    question: How do I delete an image attached to a GameDay?
  - id: put_1
    intent: Upload an image to a GameDay
    question: How do I attach a screenshot to a GameDay?
  - id: export
    intent: Download a GameDay summary as PDF
    question: Can I export a GameDay's summary as a PDF?
  - id: getGameDay
    intent: Get a GameDay's details
    question: What are the details of a GameDay?
  - id: updateGameDay
    intent: Update a GameDay plan
    question: How do I change the goal or participants of a GameDay?
  - id: getGameDayDelegate
    intent: Get a GameDay's details with credentials masked
    question: Can I view a GameDay's details without seeing the status-check credentials?
  phrasing_ops: 14
  slug: gremlin-gamedays-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Fetch setup instructions for configuring a Google Cloud integration.
  name: Gremlin Google Cloud.integration API
  phrasing_intents:
  - id: getMetadata
    intent: Get the GCP integration setup details
    question: What do I need to configure in my GCP project to connect it to Gremlin?
  phrasing_ops: 1
  slug: gremlin-google-cloud-integration-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: List resources Gremlin has discovered through a configured integration.
  name: Gremlin Google Cloud.integration.resources API
  phrasing_intents:
  - id: all_1
    intent: List resources discovered through a GCP integration
    question: Which resources did Gremlin discover in my GCP project through an integration?
  phrasing_ops: 1
  slug: gremlin-google-cloud-integration-resources-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get Grafana alerts
  name: Gremlin Grafana API
  phrasing_intents:
  - id: alerts
    intent: List Grafana alerts
    question: Which Grafana alerts are set up for my team?
  - id: alertsDelegate
    intent: List Grafana alerts without sending the token
    question: Can I list Grafana alerts without passing my saved Grafana token?
  - id: dashboards
    intent: List Grafana dashboards
    question: Which Grafana dashboards are configured for my team?
  - id: dashboardsDelegate
    intent: List Grafana dashboards without sending the token
    question: Can I list Grafana dashboards without passing my saved Grafana token?
  - id: rules
    intent: List Grafana alert rules
    question: Which Grafana alert rules are configured for my team?
  - id: rulesDelegate
    intent: List Grafana alert rules without sending the token
    question: Can I list Grafana alert rules without passing my saved Grafana token?
  - id: searchMonitors_1
    intent: Search Grafana alert monitors
    question: How do I find Grafana alert monitors for an integration?
  phrasing_ops: 7
  slug: gremlin-grafana-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Halt impacts across the Gremlin platform
  name: Gremlin Halts API
  phrasing_intents:
  - id: haltAll
    intent: Idempotently halt all active impacts
    question: How do I stop every active impact across the platform at once?
  phrasing_ops: 1
  slug: gremlin-halts-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, read, update, delete health checks as well as test health check endpoint and evaluation configuration
  name: Gremlin health checks API
  slug: gremlin-health-checks-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Manage images for different entities
  name: Gremlin Images API
  phrasing_intents:
  - id: get_5
    intent: Get a failure image
    question: How do I fetch a failure image by name?
  - id: delete_2
    intent: Delete a failure image
    question: How do I delete a failure image?
  - id: getWithParent
    intent: Get an image under a Scenario or Gameday
    question: How do I get a failure image attached to a Scenario or Gameday?
  phrasing_ops: 3
  slug: gremlin-images-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Handle client integrations
  name: Gremlin Integration Clients API
  phrasing_intents:
  - id: activate_1
    intent: Activate a private network integration client
    question: How do I activate a private network integration client so it can target hosts?
  - id: active_3
    intent: List active private network integration clients
    question: Which private network integration clients are currently active?
  - id: all_3
    intent: List all private network integration clients
    question: Can I see every private network integration client, active or idle?
  - id: matchesTags
    intent: Find private network integration clients by tag
    question: Which private network integration clients match a given set of tags?
  - id: revoke_2
    intent: Deactivate a private network integration client
    question: How do I deactivate a private network integration client so it can no longer target hosts?
  phrasing_ops: 5
  slug: gremlin-integration-clients-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Used for interacting with the Private Network Integration
  name: Gremlin Integration Invocations API
  phrasing_intents:
  - id: list_1
    intent: List private network webhook invocations
    question: Which private network invocations have been sent to my integrations?
  - id: createInvocation
    intent: Invoke a webhook endpoint
    question: How do I send a test webhook to an endpoint configuration?
  - id: listDelegate_1
    intent: List recent private network delegate invocations
    question: How do I see the latest delegate invocations that went through my private network?
  - id: createInvocationDelegate
    intent: Invoke a webhook endpoint (redacted headers)
    question: How do I invoke a webhook endpoint without sending request headers?
  - id: testEndpointConfiguration
    intent: Test an endpoint configuration
    question: How do I test whether an endpoint configuration works?
  - id: testEvaluationConfiguration
    intent: Test an evaluation configuration
    question: How do I test whether an evaluation configuration succeeds?
  phrasing_ops: 6
  slug: gremlin-integration-invocations-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, read Jira tickets
  name: Gremlin Jira API
  phrasing_intents:
  - id: issuesForGremlinEntityIds
    intent: List Jira issues for entities
    question: Which Jira issues are linked to my Gremlin entities?
  - id: issue
    intent: Create a Jira issue
    question: How do I open a Jira issue from a Gremlin entity?
  - id: issueCount
    intent: Count Jira issues for entities
    question: How many Jira issues are linked to my entities?
  - id: issueMeta
    intent: Get fields needed to create issues
    question: Which fields are required to create a Jira issue?
  - id: issuesForGremlinEntityIdOfType
    intent: List Jira issues of a type for an entity
    question: Which Jira issues of a given type are linked to one entity?
  - id: labels
    intent: List Jira issue labels
    question: Which labels exist on my Jira instance?
  - id: priorities
    intent: List Jira issue priorities
    question: Which priority values can I set on Jira issues?
  - id: projectById
    intent: Get a Jira project
    question: What are the details of a Jira project?
  phrasing_ops: 10
  slug: gremlin-jira-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, halt, and list Kubernetes attacks
  name: Gremlin Kubernetes.attacks API
  phrasing_intents:
  - id: attack
    intent: Get a Kubernetes attack
    question: How do I look up one Kubernetes attack by its GUID?
  - id: attacks
    intent: List Kubernetes attacks
    question: Which Kubernetes attacks have been run?
  - id: createAttack
    intent: Create a Kubernetes attack (legacy)
    question: How do I create a Kubernetes attack with the legacy endpoint?
  - id: halt_2
    intent: Halt one Kubernetes attack
    question: How do I stop a single Kubernetes attack?
  - id: haltAll_1
    intent: Halt all Kubernetes attacks
    question: How do I stop every active Kubernetes attack at once?
  phrasing_ops: 5
  slug: gremlin-kubernetes-attacks-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get information on attackable kubernetes targets
  name: Gremlin Kubernetes.targets API
  phrasing_intents:
  - id: kinds
    intent: List Kubernetes object types I can target
    question: Which Kubernetes object types can I inject failures into?
  - id: targets
    intent: List attackable Kubernetes targets
    question: Which Kubernetes targets can I attack?
  - id: targetsBySelector
    intent: Find Kubernetes targets matching a label selector
    question: How do I find Kubernetes targets matching a label selector?
  phrasing_ops: 3
  slug: gremlin-kubernetes-targets-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, read, update, and delete LoadGenerators
  name: Gremlin Load Generators API
  phrasing_intents:
  - id: createLoadGenerator
    intent: Create a load generator on a service
    question: How do I create a load generator that starts and stops load with webhooks?
  - id: createLoadGeneratorDelegate
    intent: Create a load generator, refusing another host's credentials
    question: Can I create a load generator that refuses webhooks from another host's credentials?
  - id: getLoadGenerators
    intent: Get a load generator by id
    question: What type and webhook settings does a load generator have?
  - id: updateLoadGenerator
    intent: Update a load generator
    question: How do I change a load generator's name or active state?
  - id: deleteLoadGenerator
    intent: Delete a load generator
    question: How do I remove a load generator from a service?
  - id: getLoadGeneratorDelegate
    intent: Get a load generator with credentials redacted
    question: Can I fetch a load generator's webhook settings without exposing its credentials?
  - id: updateLoadGeneratorDelegate
    intent: Update a load generator's settings
    question: How do I rename a load generator or deactivate it?
  phrasing_ops: 7
  slug: gremlin-load-generators-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get metadata about the Gremlin commands.
  name: Gremlin Metadata API
  phrasing_intents:
  - id: metadata
    intent: Get metadata about Gremlin commands
    question: What does the Gremlin command metadata endpoint return?
  phrasing_ops: 1
  slug: gremlin-metadata-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Metrics for charting purposes
  name: Gremlin Metrics API
  phrasing_intents:
  - id: getMetricsForAttack
    intent: Get metrics for an attack
    question: How did a specific attack perform across my team?
  - id: getMetricsForScenarioRun
    intent: Get metrics for a scenario run
    question: What metrics did a particular scenario run produce?
  phrasing_ops: 2
  slug: gremlin-metrics-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Read New Relic items
  name: Gremlin Newrelic API
  phrasing_intents:
  - id: incident
    intent: Get a New Relic incident
    question: How do I look up a New Relic incident by its ID?
  phrasing_ops: 1
  slug: gremlin-newrelic-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Manage company level integrations with Slack/Datadog
  name: Gremlin Notification Integrations API
  phrasing_intents:
  - id: get_2
    intent: Get a company notification integration
    question: What webhook URL and teams does my company's Slack integration use?
  - id: put
    intent: Set a company notification integration
    question: How do I point my company's Slack integration at a new webhook URL?
  - id: delete
    intent: Delete a company notification integration
    question: How do I remove a notification integration from my company?
  - id: getDelegate
    intent: Get a company integration without credentials
    question: Can I see which teams a notification integration sends to without exposing its API key?
  - id: list
    intent: List company notification integrations
    question: Which notification integrations are set up for my company?
  - id: listDelegate
    intent: List company integrations with credentials redacted
    question: Can I get a list of my company's integrations without seeing their API keys?
  phrasing_ops: 6
  slug: gremlin-notification-integrations-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: View and modify a team's notification settings
  name: Gremlin Notification Settings API
  phrasing_intents:
  - id: getNotificationSettings
    intent: Get team notification settings
    question: What notification settings does my team currently have?
  - id: putNotificationSettings
    intent: Update a team's notification settings
    question: How do I change which subjects a team is notified about?
  phrasing_ops: 2
  slug: gremlin-notification-settings-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get Pagerduty services and incidents
  name: Gremlin Pagerduty API
  phrasing_intents:
  - id: incidentsForService
    intent: List PagerDuty incidents for a service
    question: Which PagerDuty incidents are open for a particular service?
  - id: services
    intent: List PagerDuty services
    question: What PagerDuty services exist in my team?
  phrasing_ops: 2
  slug: gremlin-pagerduty-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get a list of supported infrastructure providers and supported services by provider
  name: Gremlin Providers API
  phrasing_intents:
  - id: aws
    intent: List AWS services available for chaos
    question: Which AWS services can I target with Gremlin chaos experiments?
  - id: getAllProviders
    intent: List supported services across all providers
    question: Which services does every infrastructure provider support?
  - id: getProvider
    intent: List supported services for one provider
    question: Which services does a specific provider support?
  - id: providers
    intent: List supported infrastructure providers
    question: Which infrastructure providers does Gremlin support?
  phrasing_ops: 4
  slug: gremlin-providers-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: API to access resources for reliability management
  name: Gremlin Reliability Management API
  phrasing_intents:
  - id: getServiceDetails
    intent: Get a service's reliability score
    question: What is the reliability score for a service?
  phrasing_ops: 1
  slug: gremlin-reliability-management-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Retrieve reliability report for a given service
  name: Gremlin Reliability Report API
  phrasing_intents:
  - id: getReliabilityResults
    intent: Get a service's reliability report
    question: How reliable has a service been over a given date?
  phrasing_ops: 1
  slug: gremlin-reliability-report-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get and run reliability tests
  name: Gremlin Reliability Tests API
  phrasing_intents:
  - id: getActiveReliabilityTests
    intent: List active reliability tests
    question: Which reliability tests are currently running?
  - id: getActiveReliabilityTestsDelegate
    intent: List active reliability test runs (masked)
    question: Can I see active reliability test runs without status-check credentials?
  - id: getAllReliabilityRuns
    intent: List all reliability test runs
    question: What reliability test runs have been run across the team?
  - id: getAllReliabilityRunsDelegate
    intent: List all reliability test runs (masked)
    question: Can I list all reliability runs without exposing status-check credentials?
  - id: getAllReliabilityRunsForReliabilityTest
    intent: List runs of one reliability test
    question: What runs were run for a specific reliability test?
  - id: runReliabilityTestForService
    intent: Run a reliability test on a service
    question: How do I trigger a reliability test on a specific service?
  - id: getAllReliabilityRunsForReliabilityTestDelegate
    intent: List runs of one test (masked)
    question: Can I see the runs of a reliability test without status-check credentials?
  - id: runReliabilityTestForServiceDelegate
    intent: Run a reliability test on a service (masked)
    question: Can I run a reliability test on a service without exposing status-check credentials?
  phrasing_ops: 18
  slug: gremlin-reliability-tests-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get users, clients, and attacks summaries
  name: Gremlin Reports API
  phrasing_intents:
  - id: attackSummary
    intent: Get the attacks summary for a time period
    question: How many attacks did my team experience in a given period?
  - id: clientSummary
    intent: Get the client summary for a time period
    question: What does the client summary report cover for a time range?
  - id: companySummary
    intent: Get the company summary for a month
    question: What does the company summary look like for a given month?
  - id: companySummaryPdf
    intent: Get the company summary PDF for a time frame
    question: Can I download a PDF of the company summary for a time range?
  - id: getCompanyReliabilityManagementReport
    intent: Get the company reliability management report
    question: What does the company reliability management report show?
  - id: getCompanyReliabilityManagementReport_1
    intent: Get the company reliability management report by service
    question: Which services have the worst reliability trends?
  - id: getCompanyReliabilityManagementReportGrouped
    intent: Group a company's reliability report
    question: How do I break a company's reliability management report down by team?
  - id: getCompanyRiskInventory
    intent: Get the company risk inventory
    question: What risks does my company have across all services?
  phrasing_ops: 25
  slug: gremlin-reports-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Endpoints for receiving access and event logs
  name: Gremlin Reports.security API
  phrasing_intents:
  - id: accessSummary
    intent: Get the security access summary
    question: How many security access events happened in my company last month?
  - id: eventSummary
    intent: Get the experiment summary
    question: What experiments ran in my company last quarter?
  - id: eventSummaryDelegate
    intent: Get a security experiment summary
    question: What was the security experiment summary for our company over a time period?
  phrasing_ops: 3
  slug: gremlin-reports-security-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: List and modify roles
  name: Gremlin Roles API
  phrasing_intents:
  - id: getRolesAndPrivileges
    intent: List all roles and privileges
    question: What roles and privileges exist at the team and company level?
  - id: createCustomRole
    intent: Create a custom role
    question: How do I create a custom role with specific privileges?
  - id: getRole
    intent: Get a custom role
    question: What privileges does a particular custom role have?
  - id: deleteCustomRole
    intent: Delete a custom role
    question: How do I delete a custom role I no longer use?
  - id: updateCustomRole
    intent: Update a custom role
    question: Can I change the privileges of an existing custom role?
  phrasing_ops: 5
  slug: gremlin-roles-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, update, run, halt, and list scenarios
  name: Gremlin Scenarios API
  phrasing_intents:
  - id: deleteImage
    intent: Delete an image from a scenario run
    question: How do I remove an image attached to a scenario run?
  - id: addImage
    intent: Upload an image to a scenario run
    question: How do I attach a screenshot or diagram to a scenario run?
  - id: archive
    intent: Archive a scenario
    question: How do I archive a scenario I no longer run?
  - id: getRunnable
    intent: List scenarios I can run
    question: Which scenarios are ready for me to run right now?
  - id: createNewScenario
    intent: Create a new scenario from a graph
    question: How do I create a new chaos engineering scenario from a scenario graph?
  - id: getRunnableDelegate
    intent: List runnable scenarios (masked credentials)
    question: Can I get a list of scenarios I can run without seeing the status-check credentials?
  - id: createNewScenarioDelegate
    intent: Create a scenario, masking status-check credentials
    question: How do I create a scenario without exposing the status-check credentials?
  - id: getScenariosSharedWithTeam
    intent: List scenarios shared with my team
    question: Which scenarios have been shared with my team?
  phrasing_ops: 45
  slug: gremlin-scenarios-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get/List recommended scenarios
  name: Gremlin Scenarios.recommended API
  phrasing_intents:
  - id: getActive
    intent: List recommended scenarios
    question: Which failure scenarios does Gremlin recommend for my team?
  - id: getRecommendedScenario
    intent: Get a recommended scenario
    question: What does a specific recommended scenario include?
  - id: getRecommendedScenarioFromStaticEndpointName
    intent: Get a recommended scenario by static endpoint name
    question: Can I find a recommended scenario by its static endpoint name?
  phrasing_ops: 3
  slug: gremlin-scenarios-recommended-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get, create, and delete schedules
  name: Gremlin Schedules API
  phrasing_intents:
  - id: getAttackSchedules
    intent: List active experiment schedules
    question: Which attack schedules are running right now?
  - id: createAttackSchedule
    intent: Schedule a new experiment
    question: How do I schedule a new failure experiment?
  - id: createAttackScheduleLegacy
    intent: Schedule an experiment on the legacy endpoint
    question: Is there still a legacy endpoint for scheduling experiments?
  - id: getScenarioSchedules_1
    intent: List scenario schedules
    question: Which scenario schedules are configured?
  - id: createScenarioSchedule
    intent: Schedule a scenario
    question: How do I schedule a scenario to run?
  - id: getSingleAttackSchedule
    intent: Get an attack schedule
    question: What target and trigger does a specific experiment schedule use?
  - id: deleteAttackSchedule
    intent: Delete an attack schedule
    question: How do I stop an experiment schedule permanently?
  - id: getSingleAttackScheduleLegacy
    intent: Get an attack schedule via the legacy endpoint
    question: Is there still a legacy endpoint for fetching an experiment schedule?
  phrasing_ops: 18
  slug: gremlin-schedules-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Overview of a service, including all activity that impacts a service
  name: Gremlin Service Overview API
  phrasing_intents:
  - id: getActiveForService
    intent: See active fault injection for a service
    question: Is fault injection currently active on a service?
  phrasing_ops: 1
  slug: gremlin-service-overview-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get metrics about intelligent health check target for a service
  name: Gremlin Services API
  phrasing_intents:
  - id: getMetrics
    intent: Get health check metrics for an AWS resource
    question: How has a particular AWS resource performed in health checks for my service?
  - id: getActiveDependencies
    intent: List a service's active dependencies
    question: Which dependencies are currently active for a service?
  - id: defineDependency
    intent: Manually define a dependency for a service
    question: How do I add a dependency to a service that Gremlin didn't discover?
  - id: deleteAllDiscoveredDependencies
    intent: Clear all discovered dependencies for a service
    question: How do I wipe every discovered dependency from a service?
  - id: getIgnoredDependencies
    intent: List a service's ignored dependencies
    question: Which dependencies has Gremlin ignored for a service?
  - id: deleteAllIgnoredDependencies
    intent: Clear all ignored dependencies for a service
    question: How do I remove every ignored dependency from a service?
  - id: deleteDependency
    intent: Mark an active dependency as ignored
    question: How do I ignore a dependency that's currently active?
  - id: updateDependency
    intent: Rename or reflag a dependency
    question: Can I rename a dependency or change its single point of failure flag?
  phrasing_ops: 32
  slug: gremlin-services-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, Retrieve, Update, and Delete endpoints for Teams
  name: Gremlin Teams API
  phrasing_intents:
  - id: getProfile
    intent: Get a team's profile
    question: What does my team's profile currently say about our experience and goal?
  - id: putProfile
    intent: Update a team's profile
    question: How do I update a team's experience and goal fields?
  - id: getProfilePrompt
    intent: Get a team's profile prompt
    question: What prompt does the team's profile use to generate its description?
  - id: combinedKubernetes
    intent: Generate a Kubernetes install manifest
    question: How do I get a Kubernetes manifest to install the team's agent?
  - id: delete_3
    intent: Delete a team
    question: How do I delete a team I no longer use?
  - id: update_1
    intent: Rename or reconfigure a team
    question: How do I rename a team or change its default role?
  - id: downloadClientConfig
    intent: Download the client config for a team
    question: How do I get a config file for authenticating the client against a team?
  - id: downloadHelmValues
    intent: Download a Helm values file for a team
    question: How do I get a Helm values file tailored to a team?
  phrasing_ops: 11
  slug: gremlin-teams-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create custom test suites
  name: Gremlin Test Suites API
  phrasing_intents:
  - id: getAllTestSuites
    intent: List reliability test suites
    question: Which reliability test suites exist for my company?
  - id: createTestSuite
    intent: Create a reliability test suite
    question: How do I create a test suite that runs on specific scenarios?
  - id: getTestSuite
    intent: Get a reliability test suite
    question: What scenarios does a particular test suite contain?
  - id: deleteTestSuite
    intent: Delete a test suite
    question: How do I delete a test suite I no longer run?
  - id: updateTestSuite
    intent: Update a test suite
    question: Can I change the scenarios in an existing test suite?
  - id: getRisks
    intent: List risks available to test suites
    question: Which risks can I add to a test suite?
  phrasing_ops: 6
  slug: gremlin-test-suites-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get users (all or active) and activate, deactivate, update, and invite users.
  name: Gremlin Users API
  phrasing_intents:
  - id: active_4
    intent: List active users in a team
    question: Which users in my team have active accounts?
  - id: activePaginated
    intent: Paginate active users in a team
    question: Can I page through the active users of a team?
  - id: all_4
    intent: List all users in a team
    question: Who are all the users in my team?
  - id: addUserToTeam
    intent: Add an existing user to a team
    question: How do I add a user who already has an account to a team?
  - id: allPaginated
    intent: Paginate all users in a team
    question: Can I page through every user on a team?
  - id: getSelf
    intent: Get my own user profile
    question: What role and name does the signed-in user have?
  - id: rbacUpdateSelf
    intent: Update my own user profile
    question: How do I change my own first or last name?
  - id: invite_1
    intent: Invite a user to the company
    question: How do I invite a new person to join the company?
  phrasing_ops: 14
  slug: gremlin-users-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Endpoints for non-MFA user auth
  name: Gremlin Users.auth API
  phrasing_intents:
  - id: auth_1
    intent: Log a user in to Gremlin
    question: How do I sign a user into Gremlin with their email and password?
  - id: invalidate
    intent: End the current user session
    question: How do I log the current user out of Gremlin?
  - id: companyAffiliationsEmail
    intent: Email a user's company affiliations
    question: How do I send a user their active company affiliations by email?
  - id: passwordReset
    intent: Send a password reset email
    question: How do I send a password reset link to a user?
  - id: passwordReset_1
    intent: Change a user's password directly
    question: How do I change a user's password without sending a reset email?
  - id: passwordUpdate
    intent: Set a user's password from a reset code
    question: How do I set a new password using a reset code?
  - id: samlFailures
    intent: View SAML authentication failures
    question: Which SAML logins have failed for my company?
  - id: samlMetadata
    intent: Get SAML Service Provider metadata
    question: Where do I get the SAML metadata for my company?
  phrasing_ops: 8
  slug: gremlin-users-auth-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Endpoints for multi-factor user auth (MFA) and for managing MFA providers and secrets
  name: Gremlin Users.auth.mfa API
  phrasing_intents:
  - id: auth
    intent: Log in with MFA
    question: How do I sign in to Gremlin with a one-time code?
  - id: disable
    intent: Turn off MFA for a user
    question: How do I remove MFA from a user's account?
  - id: enable
    intent: Generate and enable MFA for a user
    question: How do I set up multi-factor authentication for a user?
  - id: forceDisable
    intent: Force-disable MFA for a user
    question: How do I force-disable MFA for a user as an admin?
  - id: getInfo
    intent: Check MFA status for the signed-in user
    question: Is multi-factor authentication enabled for the user I'm signed in as?
  - id: isEnabled
    intent: Check MFA status for a user
    question: Is multi-factor authentication turned on for a specific user?
  - id: validate
    intent: Validate an MFA token
    question: How do I verify a one-time MFA code?
  phrasing_ops: 7
  slug: gremlin-users-auth-mfa-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, read, update, and delete webhooks
  name: Gremlin Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are set up for my team?
  - id: createWebhook_1
    intent: Create a webhook
    question: How do I send a notification to a URL when an attack happens?
  - id: getWebhookById
    intent: Get a webhook
    question: What URI and events does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URI or events of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: getWebhookByIdDelegate
    intent: Get a webhook without its headers
    question: Can I see a webhook's configuration without its request headers?
  - id: updateWebhookDelegate
    intent: Update a webhook, redacting its headers
    question: Can I change a webhook's URI but not its saved headers?
  - id: getWebhooksDelegate
    intent: List webhooks without their headers
    question: Can I list all webhooks without seeing their request headers?
  phrasing_ops: 8
  slug: gremlin-webhooks-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: OAuth callback endpoints
  name: Gremlin OAUTH API
  phrasing_intents:
  - id: oAuthCallback
    intent: Complete the OAuth login with a code
    question: How does a user finish the OAuth login when the provider sends me a code?
  - id: oAuthLogin
    intent: Start an OAuth login for a company
    question: How do I start logging in a company through OAuth?
  phrasing_ops: 2
  slug: gremlin-oauth-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Get and update team preferences. Generate new and delete old client certificates
  name: Gremlin Teams Legacy API
  phrasing_intents:
  - id: downloadClientCredentials
    intent: Download the team's client certificate and secret
    question: Where do I get the PEM certificate and secret for my Gremlin team?
  - id: addNewCertificate
    intent: Rotate the team's client certificate
    question: How do I rotate the client certificate for my team?
  - id: replaceCertificate
    intent: Replace the team's client certificate and secret
    question: How do I replace the current client certificate and secret with a fresh pair?
  - id: info
    intent: List all teams in the organization
    question: Which teams exist in my organization?
  - id: create_2
    intent: Create a new team
    question: How do I create a new team with a given name?
  - id: info_1
    intent: Get a team by identifier
    question: What are the details of one specific team?
  - id: invalidateOldCertificate
    intent: Delete the old client certificate
    question: How do I remove the old client certificate after a rotation?
  - id: secretReset
    intent: Reset the team's client secret
    question: How do I reset the secret for my team without changing the certificate?
  phrasing_ops: 8
  slug: gremlin-teams-legacy-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: API to access a service's test series runs (the playlist of RM tests run against a service, e.g. baseline runs)
  name: Gremlin Test Series Runs API
  phrasing_intents:
  - id: getActiveTestSeriesRun
    intent: Get the active test series run for a service
    question: Which test series run is currently active for my service?
  - id: getTestSeriesRun
    intent: Get one test series run
    question: What happened in a specific test series run?
  - id: haltTestSeriesRun
    intent: Halt a test series run
    question: How do I stop a test series run that's in progress?
  - id: getTestSeriesRuns
    intent: List a service's test series runs
    question: What test series runs have been run against a service?
  - id: startCustomTestSeriesRun
    intent: Start a test series run from explicit tests
    question: How do I run a custom list of (test, dependency) pairings as a test series?
  - id: startTestSeriesRun
    intent: Start a test series run from the baseline
    question: How do I start a test series run that runs all RM tests in my suite?
  phrasing_ops: 6
  slug: gremlin-test-series-runs-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Configure the Technical Program Manager for the caller's team
  name: Gremlin Tpm API
  phrasing_intents:
  - id: getCommitments
    intent: List TPM commitments
    question: What TPM commitments does my team have?
  - id: createCommitment
    intent: Create a TPM commitment
    question: How do I add a new commitment to our TPM program?
  - id: getConfig
    intent: Get the TPM program config
    question: What goals and settings does our TPM program use?
  - id: updateConfig
    intent: Update the TPM program config
    question: How do I change the goals or report period of our TPM program?
  - id: createConfig
    intent: Create the TPM program config
    question: How do I set up a new TPM program for our team?
  - id: dismissCommitment
    intent: Dismiss a TPM commitment
    question: How do I dismiss a commitment from our TPM program?
  - id: updateCommitment
    intent: Update a TPM commitment
    question: Can I change the text or deadline of an existing commitment?
  - id: generate
    intent: Generate a TPM report
    question: How do I generate a new TPM report?
  phrasing_ops: 11
  slug: gremlin-tpm-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Create, delete, activate, deactivate and list apikeys
  name: Gremlin API Keys API
  phrasing_intents:
  - id: activate_2
    intent: Un-revoke an API key
    question: How do I reactivate an API key that was revoked?
  - id: listAll
    intent: List all API keys
    question: Which API keys exist in my account?
  - id: createNew
    intent: Create an API key
    question: How do I generate a new API key?
  - id: expiration
    intent: Set an expiration on an API key
    question: How do I make an existing API key expire on a certain date?
  - id: listActive
    intent: List active API keys
    question: Which API keys are currently active?
  - id: listAllForCompany
    intent: List all API keys for the company
    question: Can I see every API key across the whole company?
  - id: revoke_3
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  phrasing_ops: 7
  slug: gremlin-api-keys-api
- baseURL: https://api.gremlin.com/v1
  baseurl_source: declared
  description: Used for sharing agent assets (eg. K8s Namespaces) between teams
  name: Gremlin Shared assets API
  phrasing_intents:
  - id: approveAccess
    intent: Approve one sharing request
    question: How do I approve a single request to share an asset I own?
  - id: approveAccessRequests
    intent: Approve several sharing requests
    question: Can I approve multiple incoming sharing requests at once?
  - id: deleteAccessRequests
    intent: Delete outgoing sharing requests
    question: Can I withdraw a sharing request I made to an asset I don't control?
  - id: deleteRequest
    intent: Withdraw a sharing request
    question: How do I withdraw a sharing request I sent to an asset?
  - id: denyAccess
    intent: Deny one sharing request
    question: How do I deny an incoming request to share an asset I own?
  - id: denyAccessRequests
    intent: Deny sharing requests to your resources
    question: How do I revoke someone's request to share a resource I own?
  - id: listAssetsSharedWithMe
    intent: List assets shared with my team
    question: Which assets has my team been shared?
  - id: listAvailableAssetsWithRequests
    intent: List shareable assets and requests
    question: What assets can my team share, and what requests exist?
  phrasing_ops: 13
  slug: gremlin-shared-assets-api
artifact_total: 121
collections:
- collection_type: open
  name: Gremlin agents API
  slug: open-gremlin-agents-api
- collection_type: open
  name: Gremlin agents apikeys API
  slug: open-gremlin-apikeys-api
- collection_type: open
  name: Gremlin agents attacks API
  slug: open-gremlin-attacks-api
- collection_type: open
  name: Gremlin agents aws.metadata API
  slug: open-gremlin-aws-metadata-api
- collection_type: open
  name: Gremlin agents clients API
  slug: open-gremlin-clients-api
- collection_type: open
  name: Gremlin agents companies API
  slug: open-gremlin-companies-api
- collection_type: open
  name: Gremlin agents containers API
  slug: open-gremlin-containers-api
- collection_type: open
  name: Gremlin agents datadog API
  slug: open-gremlin-datadog-api
- collection_type: open
  name: Gremlin agents disaster-recovery-test-reports API
  slug: open-gremlin-disaster-recovery-test-reports-api
- collection_type: open
  name: Gremlin agents disaster-recovery-tests API
  slug: open-gremlin-disaster-recovery-tests-api
- collection_type: open
  name: Gremlin agents executions API
  slug: open-gremlin-executions-api
- collection_type: open
  name: Gremlin agents external-integrations API
  slug: open-gremlin-external-integrations-api
- collection_type: open
  name: Gremlin agents failure-flags.apps API
  slug: open-gremlin-failure-flags-apps-api
- collection_type: open
  name: Gremlin agents failure-flags.experiments API
  slug: open-gremlin-failure-flags-experiments-api
- collection_type: open
  name: Gremlin agents failure-flags.flags API
  slug: open-gremlin-failure-flags-flags-api
- collection_type: open
  name: Gremlin agents gamedays API
  slug: open-gremlin-gamedays-api
- collection_type: open
  name: Gremlin agents google-cloud.integration API
  slug: open-gremlin-google-cloud-integration-api
- collection_type: open
  name: Gremlin agents google-cloud.integration.resources API
  slug: open-gremlin-google-cloud-integration-resources-api
- collection_type: open
  name: Gremlin agents grafana API
  slug: open-gremlin-grafana-api
- collection_type: open
  name: Gremlin agents halts API
  slug: open-gremlin-halts-api
- collection_type: open
  name: Gremlin agents health checks API
  slug: open-gremlin-health-checks-api
- collection_type: open
  name: Gremlin agents images API
  slug: open-gremlin-images-api
- collection_type: open
  name: Gremlin agents integration-clients API
  slug: open-gremlin-integration-clients-api
- collection_type: open
  name: Gremlin agents integration-invocations API
  slug: open-gremlin-integration-invocations-api
- collection_type: open
  name: Gremlin agents jira API
  slug: open-gremlin-jira-api
- collection_type: open
  name: Gremlin agents kubernetes.attacks API
  slug: open-gremlin-kubernetes-attacks-api
- collection_type: open
  name: Gremlin agents kubernetes.targets API
  slug: open-gremlin-kubernetes-targets-api
- collection_type: open
  name: Gremlin agents load-generators API
  slug: open-gremlin-load-generators-api
- collection_type: open
  name: Gremlin agents metadata API
  slug: open-gremlin-metadata-api
- collection_type: open
  name: Gremlin agents metrics API
  slug: open-gremlin-metrics-api
- collection_type: open
  name: Gremlin agents newrelic API
  slug: open-gremlin-newrelic-api
- collection_type: open
  name: Gremlin agents Notification Integrations API
  slug: open-gremlin-notification-integrations-api
- collection_type: open
  name: Gremlin agents notification-settings API
  slug: open-gremlin-notification-settings-api
- collection_type: open
  name: Gremlin agents oauth API
  slug: open-gremlin-oauth-api
- collection_type: open
  name: Gremlin agents orgs API
  slug: open-gremlin-orgs-api
- collection_type: open
  name: Gremlin agents pagerduty API
  slug: open-gremlin-pagerduty-api
- collection_type: open
  name: Gremlin agents providers API
  slug: open-gremlin-providers-api
- collection_type: open
  name: Gremlin agents reliability-management API
  slug: open-gremlin-reliability-management-api
- collection_type: open
  name: Gremlin agents reliability-report API
  slug: open-gremlin-reliability-report-api
- collection_type: open
  name: Gremlin agents reliability-tests API
  slug: open-gremlin-reliability-tests-api
- collection_type: open
  name: Gremlin agents reports API
  slug: open-gremlin-reports-api
- collection_type: open
  name: Gremlin agents reports.security API
  slug: open-gremlin-reports-security-api
- collection_type: open
  name: Gremlin agents roles API
  slug: open-gremlin-roles-api
- collection_type: open
  name: Gremlin agents scenarios API
  slug: open-gremlin-scenarios-api
- collection_type: open
  name: Gremlin agents scenarios.recommended API
  slug: open-gremlin-scenarios-recommended-api
- collection_type: open
  name: Gremlin agents schedules API
  slug: open-gremlin-schedules-api
- collection_type: open
  name: Gremlin agents service-overview API
  slug: open-gremlin-service-overview-api
- collection_type: open
  name: Gremlin agents services API
  slug: open-gremlin-services-api
- collection_type: open
  name: Gremlin agents sharedAssets API
  slug: open-gremlin-sharedassets-api
- collection_type: open
  name: Gremlin agents teams API
  slug: open-gremlin-teams-api
- collection_type: open
  name: Gremlin agents test-suites API
  slug: open-gremlin-test-suites-api
- collection_type: open
  name: Gremlin agents users API
  slug: open-gremlin-users-api
- collection_type: open
  name: Gremlin agents users.auth API
  slug: open-gremlin-users-auth-api
- collection_type: open
  name: Gremlin agents users.auth.mfa API
  slug: open-gremlin-users-auth-mfa-api
- collection_type: open
  name: Gremlin agents webhooks API
  slug: open-gremlin-webhooks-api
- collection_type: open
  name: Gremlin API
  slug: open-gremlin
common:
- group: operate
  href: https://artifacts.apis.io/gremlin/rate-limits/gremlin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gremlin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gremlin/finops/gremlin-finops.yml
  title: ''
  type: FinOps
  url: finops/gremlin-finops.yml
- group: commercial
  href: https://artifacts.apis.io/gremlin/plans/gremlin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gremlin-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.gremlin.com/
- group: other
  href: https://artifacts.apis.io/gremlin/capabilities/gremlin-capability-edges.yml
  title: Gremlin Business Capability Map
  type: CapabilityMap
  url: capabilities/gremlin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gremlin/agentic-access/gremlin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gremlin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gremlin/security/gremlin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gremlin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gremlin/security/gremlin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gremlin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gremlin/security/gremlin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gremlin-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gremlin
- group: start
  title: ''
  type: Portal
  url: https://www.gremlin.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gremlin.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gremlin.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://www.gremlin.com/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gremlin.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gremlin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gremlin.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.gremlin.com/support
- group: build
  title: ''
  type: Integrations
  url: https://www.gremlin.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://www.gremlin.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.gremlin.com/blog
- group: commercial
  href: https://artifacts.apis.io/gremlin/terms/gremlin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gremlin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gremlin/privacy/gremlin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gremlin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gremlin/compliance/gremlin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gremlin-compliance.yml
- group: other
  href: https://artifacts.apis.io/gremlin/eligibility/gremlin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gremlin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gremlin/data-license/gremlin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gremlin-data-license.yml
created: '2025-01-01'
description: Gremlin is a chaos engineering platform that helps teams build more resilient systems by running controlled failure experiments. It provides tools to simulate infrastructure failures, network issues, and resource exhaustion to identify and fix weaknesses before they cause real outages.
finops:
- has_sources: true
  method: derived
  name: Gremlin Finops
  primary_unit: ''
  service_category: ''
  slug: gremlin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gremlin.png
layout: provider
modified: '2026-05-19'
name: Gremlin
nav: Providers
network: true
overview: 'Gremlin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Agents API, Attacks API, Aws.metadata API, and 54 more. Tagged areas include Chaos Engineering, Infrastructure Testing, Reliability, and Site Reliability Engineering.


  The Gremlin catalog on APIs.io includes 1 Spectral governance ruleset.


  Gremlin''s developer surface includes developer portal, documentation, getting-started guide, authentication, pricing, support, engineering blog, and 19 more developer resources.'
plans:
- name: Gremlin Plans Pricing
  plan_count: 3
  slug: gremlin-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Gremlin Rate Limits
  slug: gremlin-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 4
  extends: []
  name: Gremlin API Rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: gremlin-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 46.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.48
  coverage:
    artifact_dirs: 28
    catalog_earned: 54.9
    catalog_earned_first_party: 12.0
    catalog_gap: 60.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 7.6
    contract_quality: 54.5
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 57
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
    score: 11.1
screenshot: https://apis.io/screenshots/gremlin/gremlin-2026-06-20T182400.png
security:
- kind: domain-security
  name: Gremlin Domain Security
  slug: gremlin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gremlin Vulnerability Disclosure
  slug: gremlin-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gremlin Trust Center
  slug: gremlin-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: gremlin
tags:
- Chaos Engineering
- Infrastructure Testing
- Reliability
- Site Reliability Engineering
website: https://www.gremlin.com/
---
