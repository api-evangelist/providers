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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 927
  human_in_the_loop: 11
  name: PostHog Agentic Access
  operation_count: 1567
  slug: posthog-agentic-access
  summary_line: 1567 operations · 927 acting · 11 human-in-the-loop
api_count: 3
apis:
- description: The PostHog Capture API allows developers to send events, identify users, and set user or group properties from any server or client. It is the primary ingestion endpoint for sending analytics data to
  name: PostHog Capture API
  slug: capture-api
- description: The PostHog Query API provides programmatic access to run HogQL queries against your PostHog data. HogQL is PostHog's SQL-like query language that enables custom analytics queries, funnel analysis, re
  name: PostHog Query API
  slug: query-api
- description: The PostHog Persons API allows developers to retrieve, search, and manage person profiles in PostHog. It supports listing persons with filters, retrieving individual person details, viewing associated
  name: PostHog Persons API
  slug: persons-api
- description: The PostHog Feature Flags API enables developers to create, manage, and evaluate feature flags programmatically. It supports boolean and multivariate flags, percentage-based rollouts, user targeting w
  name: PostHog Feature Flags API
  slug: feature-flags-api
- description: The PostHog Experiments API provides programmatic management of A/B tests and experiments. It supports creating experiments with control and test variants, defining goal metrics, launching and stoppin
  name: PostHog Experiments API
  slug: experiments-api
- description: The PostHog Insights API allows developers to create, retrieve, and manage saved insights such as trends, funnels, retention charts, paths, and lifecycle analyses. It provides programmatic access to t
  name: PostHog Insights API
  slug: insights-api
- description: The PostHog Cohorts API enables developers to create and manage cohorts, which are groups of users defined by shared properties or behavioral patterns. Cohorts can be used for targeting feature flags,
  name: PostHog Cohorts API
  slug: cohorts-api
- description: 'The PostHog Annotations API allows developers to create and manage annotations that mark significant events on PostHog charts and dashboards. Annotations provide context for data changes by recording '
  name: PostHog Annotations API
  slug: annotations-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The actions API from PostHog — 4 operation(s) for actions.
  name: PostHog Actions API
  phrasing_intents:
  - id: actions_list
    intent: List project actions
    question: Which actions are set up in my project?
  - id: actions_create
    intent: Create an action
    question: How do I create a new action that fires when a user completes a purchase?
  - id: actions_retrieve
    intent: Get an action
    question: What steps and Slack settings does a particular action have?
  - id: actions_update
    intent: Replace an action's steps
    question: How do I overwrite an action's steps in one call?
  - id: actions_partial_update
    intent: Change an action's tags or Slack settings
    question: How do I add a tag to an action without resending all its steps?
  - id: actions_destroy
    intent: Delete an action (hard)
    question: Can I hard delete an action instead of marking it deleted?
  - id: actions_references_list
    intent: Find where an action is used
    question: Which events or insights use a particular action?
  - id: actions_bulk_update_tags_create
    intent: Add, remove or replace tags on actions
    question: How do I tag many actions at once?
  phrasing_ops: 8
  slug: posthog-actions-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The activity_logs API from PostHog — 1 operation(s) for activity_logs.
  name: PostHog Activity Logs API
  phrasing_intents:
  - id: activity_log_list
    intent: List activity log entries
    question: Who changed a feature flag or insight recently?
  phrasing_ops: 1
  slug: posthog-activity-logs-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The alerts API from PostHog — 6 operation(s) for alerts.
  name: PostHog Alerts API
  phrasing_intents:
  - id: alerts_list
    intent: List project alerts
    question: How do I list the alerts in a project?
  - id: alerts_create
    intent: Create a project alert
    question: How do I create an alert on a project that watches an insight?
  - id: alerts_retrieve
    intent: Get a project alert
    question: How do I look up one alert in a project?
  - id: alerts_update
    intent: Replace a project alert
    question: How do I fully replace an alert on a project?
  - id: alerts_partial_update
    intent: Update a project alert
    question: How do I change the threshold of an insight alert?
  - id: alerts_destroy
    intent: Delete a project alert
    question: How do I delete an alert from a project?
  - id: alerts_simulate_create
    intent: Simulate a detector on a project insight
    question: How do I test a detector on an insight's data in a project?
  - id: environments_alerts_list
    intent: List legacy environment alerts
    question: How do I list the alerts configured in a legacy environment?
  phrasing_ops: 14
  slug: posthog-alerts-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The batch_exports API from PostHog — 40 operation(s) for batch_exports.
  name: PostHog Batch Exports API
  phrasing_intents:
  - id: batch_exports_list
    intent: List batch exports in a project
    question: Which batch exports are set up in my project?
  - id: batch_exports_create
    intent: Create a batch export to a destination
    question: How do I export my events to an external warehouse on a schedule?
  - id: batch_exports_backfills_list
    intent: List backfills for a batch export
    question: Which backfills have been run for a scheduled batch export?
  - id: batch_exports_backfills_create
    intent: Backfill a batch export
    question: How do I backfill a batch export with a start and end date?
  - id: batch_exports_backfills_retrieve
    intent: Get a batch export backfill
    question: What progress and status does a backfill have?
  - id: batch_exports_backfills_cancel_create
    intent: Cancel a batch export backfill
    question: How do I stop a batch export backfill that's running?
  - id: batch_exports_runs_list
    intent: List runs of a batch export
    question: When did a batch export last run and did it succeed?
  - id: batch_exports_runs_retrieve
    intent: Get a batch export run
    question: Did a specific batch export run succeed?
  phrasing_ops: 54
  slug: posthog-batch-exports-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The code-invites API from PostHog — 2 operation(s) for code-invites.
  name: PostHog Code Invites API
  phrasing_intents:
  - id: code_invites_check_access_retrieve
    intent: Check access to PostHog Code
    question: Do I have access to PostHog Code?
  - id: code_invites_redeem_create
    intent: Redeem a PostHog Code invite
    question: How do I redeem a code invite to get access to PostHog Code?
  phrasing_ops: 2
  slug: posthog-code-invites-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The conversations API from PostHog — 14 operation(s) for conversations.
  name: PostHog Conversations API
  phrasing_intents:
  - id: conversations_tickets_list
    intent: List conversation tickets
    question: Which conversation tickets are open right now?
  - id: conversations_tickets_create
    intent: Create a conversation ticket
    question: How do I create a new support ticket from an email or chat message?
  - id: conversations_tickets_retrieve
    intent: Get a conversation ticket and mark it read
    question: What's in a specific conversation ticket and who last replied?
  - id: conversations_tickets_update
    intent: Update a conversation ticket
    question: How do I change the assignee on a conversation ticket?
  - id: conversations_tickets_partial_update
    intent: Change a conversation ticket's fields
    question: How do I change just the priority or assignee of a ticket?
  - id: conversations_tickets_destroy
    intent: Delete a conversation ticket
    question: How do I delete a conversation ticket?
  - id: conversations_tickets_bulk_update_tags_create
    intent: Add, remove or set tags on many tickets
    question: How do I tag many conversation tickets at once?
  - id: conversations_tickets_unread_count_retrieve
    intent: Count unread conversation tickets
    question: How many conversation tickets are unread by my team?
  phrasing_ops: 13
  slug: posthog-conversations-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The core API from PostHog — 182 operation(s) for core.
  name: PostHog Core API
  slug: posthog-core-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The customer_analytics API from PostHog — 2 operation(s) for customer_analytics.
  name: PostHog Customer Analytics API
  phrasing_intents:
  - id: groups_types_metrics_list
    intent: List usage metrics for a group type
    question: What usage metrics are defined for a group type in my project?
  - id: groups_types_metrics_create
    intent: Create a usage metric for a group type
    question: How do I define a new usage metric for a group type?
  - id: groups_types_metrics_retrieve
    intent: Get a group usage metric
    question: How do I look up one usage metric for a group type?
  - id: groups_types_metrics_update
    intent: Replace a group usage metric
    question: How do I overwrite a group usage metric's filters and name?
  - id: groups_types_metrics_partial_update
    intent: Edit a group usage metric
    question: Can I change just the display format of a group usage metric?
  - id: groups_types_metrics_destroy
    intent: Remove a group usage metric
    question: How do I delete a usage metric tracked per group type?
  phrasing_ops: 6
  slug: posthog-customer-analytics-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The customer_journeys API from PostHog — 2 operation(s) for customer_journeys.
  name: PostHog Customer Journeys API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdCustomerJourneys
    intent: List customer journeys
    question: Which customer journeys are set up in my project?
  - id: postApiEnvironmentsByProjectIdCustomerJourneys
    intent: Create a customer journey
    question: How do I create a journey that tracks a user's path through my product?
  - id: getApiEnvironmentsByProjectIdCustomerJourneysById
    intent: Get a customer journey
    question: What insight and name does a specific customer journey have?
  - id: putApiEnvironmentsByProjectIdCustomerJourneysById
    intent: Replace a customer journey
    question: How do I overwrite a customer journey's insight and name?
  - id: patchApiEnvironmentsByProjectIdCustomerJourneysById
    intent: Rename or edit a customer journey
    question: Can I rename a customer journey without resending its insight?
  - id: deleteApiEnvironmentsByProjectIdCustomerJourneysById
    intent: Delete a customer journey
    question: Can I delete a customer journey I no longer track?
  phrasing_ops: 6
  slug: posthog-customer-journeys-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The customer_profile_configs API from PostHog — 2 operation(s) for customer_profile_configs.
  name: PostHog Customer Profile Configs API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdCustomerProfileConfigs
    intent: List customer profile configs
    question: Which customer profile configs are set up for my project?
  - id: postApiEnvironmentsByProjectIdCustomerProfileConfigs
    intent: Create a customer profile config
    question: How do I add a new customer profile config for a person or group?
  - id: getApiEnvironmentsByProjectIdCustomerProfileConfigsById
    intent: Get a customer profile config
    question: What scope and sidebar does a specific customer profile config have?
  - id: putApiEnvironmentsByProjectIdCustomerProfileConfigsById
    intent: Replace a customer profile config
    question: How do I overwrite a customer profile config entirely?
  - id: patchApiEnvironmentsByProjectIdCustomerProfileConfigsById
    intent: Edit a customer profile config
    question: Can I change just the sidebar of a customer profile config?
  - id: deleteApiEnvironmentsByProjectIdCustomerProfileConfigsById
    intent: Delete the customer profile config
    question: How do I delete a customer profile config?
  phrasing_ops: 6
  slug: posthog-customer-profile-configs-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The dashboards API from PostHog — 40 operation(s) for dashboards.
  name: PostHog Dashboards API
  phrasing_intents:
  - id: environments_dashboards_collaborators_list
    intent: List collaborators on an environment dashboard
    question: Who has access to a dashboard in an environment?
  - id: environments_dashboards_collaborators_create
    intent: Invite a collaborator to an environment dashboard
    question: How do I share an environment dashboard with a teammate?
  - id: environments_dashboards_collaborators_destroy
    intent: Remove a collaborator from an environment dashboard
    question: How do I revoke someone's access to an environment dashboard?
  - id: environments_data_color_themes_list
    intent: List data color themes in an environment
    question: What data color themes exist in an environment?
  - id: environments_data_color_themes_create
    intent: Create a data color theme in an environment
    question: How do I define a new data color theme for an environment?
  - id: environments_data_color_themes_retrieve
    intent: Get an environment data color theme
    question: What colors does a specific environment data theme use?
  - id: environments_data_color_themes_update
    intent: Replace an environment data color theme
    question: How do I overwrite an environment data theme's colors?
  - id: environments_data_color_themes_partial_update
    intent: Update a dashboard color theme in an environment
    question: How do I change the colors of an environment's dashboard theme?
  phrasing_ops: 18
  slug: posthog-dashboards-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The data_warehouse API from PostHog — 110 operation(s) for data_warehouse.
  name: PostHog Data Warehouse API
  slug: posthog-data-warehouse-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The desktop_recordings API from PostHog — 3 operation(s) for desktop_recordings.
  name: PostHog Desktop Recordings API
  phrasing_intents:
  - id: desktop_recordings_list
    intent: List desktop meeting recordings
    question: Which desktop recordings have been captured in my project?
  - id: desktop_recordings_create
    intent: Start a desktop recording and get an upload token
    question: How do I start a desktop recording and get the upload token for the desktop SDK?
  - id: desktop_recordings_retrieve
    intent: Get a desktop recording
    question: What are the details of one desktop recording?
  - id: desktop_recordings_update
    intent: Replace a desktop recording's transcript
    question: How do I overwrite a desktop recording's transcript and summary?
  - id: desktop_recordings_partial_update
    intent: Update a desktop recording's status or notes
    question: Can I change just the status of a desktop recording?
  - id: desktop_recordings_destroy
    intent: Delete a desktop recording
    question: How do I delete a desktop recording?
  - id: desktop_recordings_append_segments_create
    intent: Append transcript segments to a recording
    question: How do I stream transcript segments into a desktop recording in real time?
  phrasing_ops: 7
  slug: posthog-desktop-recordings-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The early_access_features API from PostHog — 2 operation(s) for early_access_features.
  name: PostHog Early Access Features API
  phrasing_intents:
  - id: early_access_feature_list
    intent: List early access features
    question: Which features are in early access for my project?
  - id: early_access_feature_create
    intent: Create an early access feature
    question: How do I add a new feature to early access?
  - id: early_access_feature_retrieve
    intent: Get an early access feature
    question: What stage is a particular early access feature in?
  - id: early_access_feature_update
    intent: Replace an early access feature
    question: How do I fully replace an early access feature's details?
  - id: early_access_feature_partial_update
    intent: Change an early access feature's stage
    question: Can I move an early access feature to a new stage without resending everything?
  - id: early_access_feature_destroy
    intent: Delete an early access feature
    question: How do I remove an early access feature from a project?
  phrasing_ops: 6
  slug: posthog-early-access-features-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The endpoints API from PostHog — 16 operation(s) for endpoints.
  name: PostHog Endpoints API
  phrasing_intents:
  - id: endpoints_list
    intent: List endpoints in a project
    question: Which endpoints exist in my project?
  - id: endpoints_create
    intent: Create an endpoint in a project
    question: How do I create a new endpoint in a project?
  - id: endpoints_retrieve
    intent: Get a project endpoint
    question: What does a materialized project endpoint return?
  - id: endpoints_update
    intent: Replace an endpoint in a project
    question: How do I overwrite an endpoint's query in a project?
  - id: endpoints_partial_update
    intent: Patch an endpoint in a project
    question: Can I change just the description of an endpoint in a project?
  - id: endpoints_destroy
    intent: Delete an endpoint in a project
    question: How do I delete an endpoint from a project?
  - id: endpoints_materialization_preview_create
    intent: Preview an endpoint's materialization transform
    question: How would a project endpoint look once its materialization is built?
  - id: endpoints_materialization_status_retrieve
    intent: Check whether an endpoint has been materialized
    question: Has my custom endpoint finished materializing?
  phrasing_ops: 26
  slug: posthog-endpoints-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The environments API from PostHog — 15 operation(s) for environments.
  name: PostHog Environments API
  phrasing_intents:
  - id: environments_list
    intent: List environments in a project
    question: What environments exist in my PostHog project?
  - id: environments_create
    intent: Create an environment in a project
    question: How do I add a new environment to a project?
  - id: environments_retrieve
    intent: Get an environment in a project
    question: What are the settings of one environment in my project?
  - id: environments_update
    intent: Replace an environment's settings
    question: How do I overwrite all settings of an environment?
  - id: environments_partial_update
    intent: Change some settings of an environment
    question: How do I turn on session recording for just one environment?
  - id: environments_destroy
    intent: Delete an environment from a project
    question: How do I remove an environment from a project?
  - id: environments_activity_retrieve
    intent: Get an environment's activity log
    question: What has happened in a particular environment recently?
  - id: environments_add_product_intent_partial_update
    intent: Add a product intent to an environment
    question: How do I add a product intent to a team's environment?
  phrasing_ops: 23
  slug: posthog-environments-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The error_tracking API from PostHog — 56 operation(s) for error_tracking.
  name: PostHog Error Tracking API
  phrasing_intents:
  - id: error_tracking_releases_list
    intent: List error tracking releases
    question: Which app releases are tracked for errors?
  - id: error_tracking_releases_create
    intent: Create an error tracking release
    question: How do I add a new release to error tracking?
  - id: error_tracking_releases_retrieve
    intent: Get an error tracking release
    question: How do I see one error tracking release?
  - id: error_tracking_releases_update
    intent: Replace an error tracking release
    question: How do I fully replace a release's version and hash?
  - id: error_tracking_releases_partial_update
    intent: Update an error tracking release
    question: How do I add metadata to an error tracking release?
  - id: error_tracking_releases_destroy
    intent: Delete an error tracking release
    question: Can I delete an error tracking release?
  - id: error_tracking_releases_hash_retrieve
    intent: Find an error tracking release by its hash
    question: Which release does a given source map hash belong to?
  - id: error_tracking_symbol_sets_list
    intent: List error symbol sets
    question: Which symbol sets are loaded for error tracking?
  phrasing_ops: 90
  slug: posthog-error-tracking-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The event_filter API from PostHog — 3 operation(s) for event_filter.
  name: PostHog Event Filter API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdEventFilter
    intent: Get the event filter config
    question: What event filter is my team using?
  - id: postApiEnvironmentsByProjectIdEventFilter
    intent: Create or update the event filter
    question: How do I drop events that match a condition?
  - id: getApiEnvironmentsByProjectIdEventFilterMetrics
    intent: Get event filter time-series metrics
    question: How many events has my event filter dropped over time?
  - id: getApiEnvironmentsByProjectIdEventFilterMetricsTotals
    intent: Get aggregate event filter metric totals
    question: What are the total counts for my event filter, summed up rather than over time?
  phrasing_ops: 4
  slug: posthog-event-filter-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The event_schemas API from PostHog — 2 operation(s) for event_schemas.
  name: PostHog Event Schemas API
  phrasing_intents:
  - id: event_schemas_list
    intent: List event schemas in a project
    question: What event schemas are defined in my project?
  - id: event_schemas_create
    intent: Create an event schema
    question: How do I define a new event schema for my project?
  - id: event_schemas_update
    intent: Replace an event schema
    question: How do I overwrite an event schema completely?
  - id: event_schemas_partial_update
    intent: Update an event schema partially
    question: Can I change just the definition of an existing event schema?
  - id: event_schemas_destroy
    intent: Delete an event schema
    question: How do I remove an event schema from my project?
  phrasing_ops: 5
  slug: posthog-event-schemas-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The events API from PostHog — 6 operation(s) for events.
  name: PostHog Events API
  phrasing_intents:
  - id: events_list
    intent: List events in a project
    question: How do I list events for a project using the projects endpoint?
  - id: events_retrieve
    intent: Get an event in a project
    question: How do I fetch one event by ID in a project?
  - id: events_values_retrieve
    intent: Get event values in a project
    question: How do I get the distinct values of an event property in a project?
  - id: environments_events_list
    intent: List events in an environment (deprecated)
    question: Can I still list events in an environment with the deprecated environment endpoint?
  - id: environments_events_retrieve
    intent: Get an event in an environment (deprecated)
    question: Can I fetch a single event by ID in an environment with the deprecated endpoint?
  - id: environments_events_values_retrieve
    intent: Get event values in an environment (deprecated)
    question: Can I still get distinct values for an event property in an environment?
  phrasing_ops: 6
  slug: posthog-events-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The experiment_holdouts API from PostHog — 2 operation(s) for experiment_holdouts.
  name: PostHog Experiment Holdouts API
  phrasing_intents:
  - id: experiment_holdouts_list
    intent: List holdout groups in an experiment
    question: Which users are held out of an A/B test?
  - id: experiment_holdouts_create
    intent: Create an experiment holdout
    question: How do I add a new holdout group to an experiment?
  - id: experiment_holdouts_retrieve
    intent: Get an experiment holdout
    question: What filters does a specific holdout use?
  - id: experiment_holdouts_update
    intent: Replace an experiment holdout
    question: How do I overwrite an existing holdout group?
  - id: experiment_holdouts_partial_update
    intent: Rename or edit an experiment holdout
    question: How do I change which users a holdout group includes?
  - id: experiment_holdouts_destroy
    intent: Delete an experiment holdout
    question: How do I remove a holdout group from an experiment?
  phrasing_ops: 6
  slug: posthog-experiment-holdouts-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The experiment_saved_metrics API from PostHog — 2 operation(s) for experiment_saved_metrics.
  name: PostHog Experiment Saved Metrics API
  phrasing_intents:
  - id: experiment_saved_metrics_list
    intent: List saved metrics for experiments
    question: Which saved metrics are available for my experiments?
  - id: experiment_saved_metrics_create
    intent: Create a saved metric for experiments
    question: How do I save a custom metric for use in experiments?
  - id: experiment_saved_metrics_retrieve
    intent: Get one saved metric for experiments
    question: What query does a particular saved metric use?
  - id: experiment_saved_metrics_update
    intent: Replace a saved metric for experiments
    question: How do I overwrite an experiment saved metric with a new query?
  - id: experiment_saved_metrics_partial_update
    intent: Edit fields of a saved metric
    question: Can I change just the description of an experiment saved metric?
  - id: experiment_saved_metrics_destroy
    intent: Delete a saved metric for experiments
    question: How do I remove a saved metric from my experiments?
  phrasing_ops: 6
  slug: posthog-experiment-saved-metrics-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The experiments API from PostHog — 18 operation(s) for experiments.
  name: PostHog Experiments API
  phrasing_intents:
  - id: experiments_list
    intent: List experiments in a project
    question: Which A/B experiments are running in my project?
  - id: experiments_create
    intent: Create a new experiment
    question: How do I set up a new A/B experiment with a feature flag?
  - id: experiments_retrieve
    intent: Get an experiment's status and results
    question: What is the current status of a specific experiment?
  - id: experiments_update
    intent: Replace an experiment's configuration
    question: How do I change an experiment's metrics or variants in one full update?
  - id: experiments_partial_update
    intent: Change an experiment's name or description
    question: How do I rename an experiment?
  - id: experiments_destroy
    intent: Delete an experiment (hard delete not allowed)
    question: Can I hard delete an experiment?
  - id: experiments_archive_create
    intent: Archive an ended experiment
    question: How do I archive an experiment that has ended?
  - id: experiments_copy_to_project_create
    intent: Copy an experiment to another team's project
    question: How do I copy an experiment into a different team's project?
  phrasing_ops: 22
  slug: posthog-experiments-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The feature_flags API from PostHog — 19 operation(s) for feature_flags.
  name: PostHog Feature Flags API
  phrasing_intents:
  - id: feature_flags_list
    intent: List feature flags
    question: Which feature flags are active in my project?
  - id: feature_flags_create
    intent: Create a feature flag
    question: How do I create a feature flag that targets specific users?
  - id: feature_flags_retrieve
    intent: Get a feature flag
    question: What filters and status does a specific feature flag have?
  - id: feature_flags_update
    intent: Replace a feature flag
    question: How do I overwrite a feature flag's filters and evaluation contexts?
  - id: feature_flags_partial_update
    intent: Update a feature flag
    question: Can I deactivate a feature flag without replacing it?
  - id: feature_flags_destroy
    intent: Delete a feature flag
    question: How do I delete a feature flag?
  - id: feature_flags_activity_retrieve
    intent: Get a flag's activity log
    question: Who changed a feature flag and when?
  - id: feature_flags_create_static_cohort_for_flag_create
    intent: Create a cohort from a flag
    question: How do I create a static cohort from a flag's filters?
  phrasing_ops: 23
  slug: posthog-feature-flags-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The file_system_shortcut API from PostHog — 6 operation(s) for file_system_shortcut.
  name: PostHog File System Shortcut API
  phrasing_intents:
  - id: file_system_shortcut_list
    intent: List file system shortcuts in a project
    question: How do I see the file system shortcuts in a project?
  - id: file_system_shortcut_create
    intent: Create a file system shortcut in a project
    question: How do I add a file system shortcut to a project?
  - id: file_system_shortcut_retrieve
    intent: Get a file system shortcut in a project
    question: How do I read one file system shortcut in a project?
  - id: file_system_shortcut_update
    intent: Update a file system shortcut
    question: Can I change the path of a file system shortcut?
  - id: file_system_shortcut_partial_update
    intent: Change a file system shortcut in a project
    question: How do I change just the path of a shortcut in a project?
  - id: file_system_shortcut_destroy
    intent: Delete a file system shortcut in a project
    question: How do I remove a file system shortcut from a project?
  - id: file_system_shortcut_reorder_create
    intent: Reorder shortcuts in a project
    question: How do I change the display order of shortcuts in a project?
  - id: environments_file_system_shortcut_list
    intent: List file system shortcuts in an environment
    question: How do I see the file system shortcuts in an environment?
  phrasing_ops: 14
  slug: posthog-file-system-shortcut-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The flag_value API from PostHog — 1 operation(s) for flag_value.
  name: PostHog Flag Value API
  phrasing_intents:
  - id: flag_value_values_retrieve
    intent: List possible values for a feature flag
    question: What values can a feature flag take?
  phrasing_ops: 1
  slug: posthog-flag-value-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The groups_types API from PostHog — 7 operation(s) for groups_types.
  name: PostHog Groups Types API
  phrasing_intents:
  - id: groups_types_list
    intent: List group types
    question: Which group types are defined in my project?
  - id: groups_types_destroy
    intent: Delete a group type
    question: How do I remove a group type from my project?
  - id: groups_types_create_detail_dashboard_update
    intent: Create a group type with a detail dashboard
    question: How do I create a group type and set its detail dashboard at the same time?
  - id: groups_types_set_default_columns_update
    intent: Set default columns for a group type
    question: How do I change which columns show by default for a group type?
  - id: groups_types_update_metadata_partial_update
    intent: Update a group type's metadata
    question: How do I rename a group type's singular or plural name?
  phrasing_ops: 5
  slug: posthog-groups-types-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The health_issues API from PostHog — 4 operation(s) for health_issues.
  name: PostHog Health Issues API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdHealthIssues
    intent: List health issues in a project
    question: What health issues are flagged in my project?
  - id: getApiEnvironmentsByProjectIdHealthIssuesById
    intent: Get one health issue
    question: What is the status of a specific health issue?
  - id: patchApiEnvironmentsByProjectIdHealthIssuesById
    intent: Change a health issue's status or severity
    question: Can I mark a health issue as resolved without replacing its payload?
  - id: postApiEnvironmentsByProjectIdHealthIssuesByIdResolve
    intent: Resolve a health issue with a payload
    question: How do I close a health issue and record why?
  - id: getApiEnvironmentsByProjectIdHealthIssuesSummary
    intent: Get a health issue summary for a project
    question: How many health issues of each severity does my project have?
  phrasing_ops: 5
  slug: posthog-health-issues-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The heatmap_screenshots API from PostHog — 2 operation(s) for heatmap_screenshots.
  name: PostHog Heatmap Screenshots API
  phrasing_intents:
  - id: heatmap_screenshots_content_retrieve
    intent: Get a heatmap screenshot
    question: How do I download a saved heatmap screenshot by its ID?
  - id: environments_heatmap_screenshots_content_retrieve
    intent: Get a heatmap screenshot (legacy path)
    question: How do I download a saved heatmap screenshot using the legacy environment path?
  phrasing_ops: 2
  slug: posthog-heatmap-screenshots-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The hog_function_templates API from PostHog — 3 operation(s) for hog_function_templates.
  name: PostHog Hog Function Templates API
  phrasing_intents:
  - id: hog_function_templates_list
    intent: List project Hog function templates
    question: What Hog function templates are available in my project?
  - id: hog_function_templates_retrieve
    intent: Get one Hog function template
    question: Can I look up a single Hog function template by its ID?
  - id: public_hog_function_templates_list
    intent: List public Hog function templates
    question: Which public Hog function templates can I use across projects?
  phrasing_ops: 3
  slug: posthog-hog-function-templates-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The hog_functions API from PostHog — 20 operation(s) for hog_functions.
  name: PostHog Hog Functions API
  phrasing_intents:
  - id: hog_functions_list
    intent: List Hog functions in a project
    question: What Hog functions exist in my project?
  - id: hog_functions_create
    intent: Create a Hog function in a project
    question: How do I add a Hog function to a project?
  - id: hog_functions_retrieve
    intent: Get a Hog function in a project
    question: What filters and mappings does a Hog function in my project have?
  - id: hog_functions_update
    intent: Replace a Hog function in a project
    question: How do I overwrite an existing Hog function in a project?
  - id: hog_functions_partial_update
    intent: Update a Hog function in a project
    question: How do I disable just one Hog function in a project?
  - id: hog_functions_destroy
    intent: Delete a Hog function in a project
    question: Can I hard delete a Hog function from a project?
  - id: hog_functions_enable_backfills_create
    intent: Enable backfills for a Hog function
    question: How do I turn on backfilling for a Hog function that already has events?
  - id: hog_functions_invocations_create
    intent: Test a Hog function with a sample event
    question: Can I test a Hog function against a sample event before it runs on live events?
  phrasing_ops: 28
  slug: posthog-hog-functions-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The insights API from PostHog — 36 operation(s) for insights.
  name: PostHog Insights API
  phrasing_intents:
  - id: insights_thresholds_list
    intent: List thresholds on an insight
    question: Which thresholds are set on a saved insight?
  - id: insights_thresholds_retrieve
    intent: Get one threshold on an insight
    question: How do I fetch a single threshold on an insight?
  - id: environments_insights_thresholds_list
    intent: List thresholds on an insight (legacy)
    question: How do I see the thresholds set on an insight in the legacy environments path?
  - id: environments_insights_thresholds_retrieve
    intent: Get one threshold on an insight (legacy)
    question: How do I fetch a single threshold on an insight using the legacy environments path?
  phrasing_ops: 4
  slug: posthog-insights-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The integrations API from PostHog — 52 operation(s) for integrations.
  name: PostHog Integrations API
  phrasing_intents:
  - id: integrations_list
    intent: List integrations in a project
    question: Which integrations are connected to my project?
  - id: integrations_create
    intent: Create an integration
    question: How do I connect a ClickUp workspace to my project?
  - id: integrations_retrieve
    intent: Get an integration in a project
    question: What are the settings of a specific integration in my project?
  - id: integrations_destroy
    intent: Delete an integration from a project
    question: Can I remove an integration from a project?
  - id: integrations_channels_retrieve
    intent: List channels an integration posts to
    question: Which channels does an integration post to?
  - id: integrations_clickup_lists_retrieve
    intent: List ClickUp lists
    question: Which ClickUp lists can I send issues to from PostHog?
  - id: integrations_clickup_spaces_retrieve
    intent: List ClickUp spaces an integration can post to
    question: Which ClickUp spaces can an integration post to?
  - id: integrations_clickup_workspaces_retrieve
    intent: List ClickUp workspaces
    question: What ClickUp workspaces can an integration send issues to?
  phrasing_ops: 54
  slug: posthog-integrations-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The js-snippet API from PostHog — 2 operation(s) for js-snippet.
  name: PostHog Js Snippet API
  phrasing_intents:
  - id: js_snippet_resolve_retrieve
    intent: Preview what a JS snippet pin resolves to
    question: How do I see what the current JS snippet would resolve to without saving it?
  - id: js_snippet_version_retrieve
    intent: Get the current JS snippet version pin
    question: Which version pin is my team's JS snippet currently on?
  - id: js_snippet_version_partial_update
    intent: Change the JS snippet version pin
    question: How do I roll the team's JS snippet pin to a different version?
  phrasing_ops: 3
  slug: posthog-js-snippet-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The lineage API from PostHog — 1 operation(s) for lineage.
  name: PostHog Lineage API
  phrasing_intents:
  - id: lineage_get_upstream_retrieve
    intent: Get upstream lineage for a project
    question: Which sources feed a given project?
  phrasing_ops: 1
  slug: posthog-lineage-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The live_debugger_breakpoints API from PostHog — 4 operation(s) for live_debugger_breakpoints.
  name: PostHog Live Debugger Breakpoints API
  phrasing_intents:
  - id: live_debugger_breakpoints_list
    intent: List live debugger breakpoints
    question: Which breakpoints are set for live debugging in my project?
  - id: live_debugger_breakpoints_create
    intent: Set a live debugging breakpoint
    question: How do I pause execution at a specific line of code in live debugging?
  - id: live_debugger_breakpoints_retrieve
    intent: Get a live debugging breakpoint
    question: What line and condition does a particular live breakpoint have?
  - id: live_debugger_breakpoints_update
    intent: Replace a live debugging breakpoint
    question: How do I overwrite a live breakpoint's condition or line number?
  - id: live_debugger_breakpoints_partial_update
    intent: Change a live debugging breakpoint
    question: Can I disable a live debugging breakpoint without deleting it?
  - id: live_debugger_breakpoints_destroy
    intent: Delete a live debugging breakpoint
    question: How do I remove a live debugging breakpoint?
  - id: live_debugger_breakpoints_active_retrieve
    intent: Get active live debugging breakpoints
    question: Which breakpoints are currently active in my project?
  - id: live_debugger_breakpoints_breakpoint_hits_retrieve
    intent: List live debugging breakpoint hits
    question: Where have my live debugging breakpoints been hit?
  phrasing_ops: 8
  slug: posthog-live-debugger-breakpoints-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The LLM Analytics API from PostHog — 58 operation(s) for llm analytics.
  name: PostHog LLM Analytics API
  slug: posthog-llm-analytics-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The logs API from PostHog — 43 operation(s) for logs.
  name: PostHog Logs API
  phrasing_intents:
  - id: logs_alerts_list
    intent: List log alerts in a project
    question: Which log alerts are set up in my project?
  - id: logs_alerts_create
    intent: Create a log alert
    question: How do I create a log alert that fires when error logs exceed a count?
  - id: logs_alerts_retrieve
    intent: Get a logs alert configuration
    question: How do I view one logs alert's filter and threshold?
  - id: logs_alerts_update
    intent: Replace a log alert
    question: How do I change a log alert's filters and threshold?
  - id: logs_alerts_partial_update
    intent: Update a logs alert
    question: Can I change the severity filters on a logs alert?
  - id: logs_alerts_destroy
    intent: Delete a logs alert configuration
    question: How do I permanently remove a logs alert?
  - id: logs_alerts_destinations_create
    intent: Add a notification destination to a logs alert
    question: How do I get a logs alert to post to a Slack channel?
  - id: logs_alerts_destinations_delete_create
    intent: Delete a logs alert destination
    question: How do I stop a logs alert from notifying a destination?
  phrasing_ops: 63
  slug: posthog-logs-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The managed_viewsets API from PostHog — 1 operation(s) for managed_viewsets.
  name: PostHog Managed Viewsets API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdManagedViewsetsByKind
    intent: List views in a managed viewset
    question: Which views are included in a managed viewset of a given kind?
  - id: putApiEnvironmentsByProjectIdManagedViewsetsByKind
    intent: Enable or disable a managed viewset
    question: How do I turn a managed viewset on or off for my project?
  phrasing_ops: 2
  slug: posthog-managed-viewsets-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The max API from PostHog — 7 operation(s) for max.
  name: PostHog Max API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdConversations
    intent: List conversations in a project
    question: What conversations exist in my PostHog project?
  - id: postApiEnvironmentsByProjectIdConversations
    intent: Start or stream a conversation
    question: How do I start a new conversation with the AI agent?
  - id: getApiEnvironmentsByProjectIdConversationsByConversation
    intent: Get a conversation
    question: What messages are in a particular conversation?
  - id: postApiEnvironmentsByProjectIdConversationsByConversationAppendMessage
    intent: Append a message without processing
    question: How do I add a message to a conversation without triggering AI processing?
  - id: patchApiEnvironmentsByProjectIdConversationsByConversationCancel
    intent: Cancel a conversation's partial update
    question: How do I cancel a conversation that is still being processed?
  - id: getApiEnvironmentsByProjectIdConversationsByConversationQueue
    intent: Get a conversation's queue
    question: What is in the queue of a conversation?
  - id: postApiEnvironmentsByProjectIdConversationsByConversationQueue
    intent: Queue a conversation
    question: How do I queue a conversation so it can be processed later?
  - id: patchApiEnvironmentsByProjectIdConversationsByConversationQueueByQueueId
    intent: Update a queued item
    question: How do I change the status of a queued item?
  phrasing_ops: 10
  slug: posthog-max-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The max_tools API from PostHog — 1 operation(s) for max_tools.
  name: PostHog Max Tools API
  phrasing_intents:
  - id: postApiEnvironmentsByProjectIdMaxToolsCreateAndQueryInsight
    intent: Create and query an insight with MAX tools
    question: How do I build a funnel or retention insight with MAX tools?
  phrasing_ops: 1
  slug: posthog-max-tools-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The mcp_store API from PostHog — 10 operation(s) for mcp_store.
  name: PostHog MCP Store API
  phrasing_intents:
  - id: mcp_server_installations_list
    intent: List MCP server installations
    question: Which MCP server installations are connected to my PostHog project?
  - id: mcp_server_installations_create
    intent: Install an MCP server template
    question: How do I install an MCP server template into my project?
  - id: mcp_server_installations_retrieve
    intent: Get an MCP server installation
    question: What template and proxy URL does a specific MCP server installation use?
  - id: mcp_server_installations_update
    intent: Replace an MCP server installation
    question: Can I overwrite an MCP server installation's full record?
  - id: mcp_server_installations_partial_update
    intent: Enable or disable an MCP server installation
    question: Can I turn an MCP server installation on or off without resending it?
  - id: mcp_server_installations_destroy
    intent: Remove an MCP server installation
    question: How do I disconnect and remove an MCP server installation?
  - id: mcp_server_installations_proxy_create
    intent: Proxy an MCP server installation
    question: Can I proxy an MCP server installation through a different URL?
  - id: mcp_server_installations_tools_retrieve
    intent: List an MCP server installation's tools
    question: Which tools does an MCP server installation expose?
  phrasing_ops: 14
  slug: posthog-mcp-store-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The mcp_tools API from PostHog — 1 operation(s) for mcp_tools.
  name: PostHog MCP Tools API
  phrasing_intents:
  - id: postApiEnvironmentsByProjectIdMcpToolsByToolName
    intent: Invoke an MCP tool directly
    question: Can my MCP caller invoke a Max AI tool without a full LangChain conversation?
  phrasing_ops: 1
  slug: posthog-mcp-tools-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The notebooks API from PostHog — 16 operation(s) for notebooks.
  name: PostHog Notebooks API
  phrasing_intents:
  - id: notebooks_list
    intent: List notebooks in a project
    question: Which notebooks exist in my project?
  - id: notebooks_create
    intent: Create a notebook
    question: How do I create a new notebook?
  - id: notebooks_retrieve
    intent: Get a notebook
    question: How do I read the content of a notebook?
  - id: notebooks_update
    intent: Replace a notebook's content
    question: How do I overwrite a notebook's content completely?
  - id: notebooks_partial_update
    intent: Edit a notebook's title or content
    question: How do I rename a notebook?
  - id: notebooks_destroy
    intent: Delete a notebook
    question: How do I delete a notebook?
  - id: notebooks_activity_retrieve
    intent: Get a notebook's edit history
    question: Who edited a notebook and when?
  - id: notebooks_collab_save_create
    intent: Save collaborative edits to a notebook
    question: How do I save collaborative edits to a notebook?
  phrasing_ops: 20
  slug: posthog-notebooks-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The object_media_previews API from PostHog — 3 operation(s) for object_media_previews.
  name: PostHog Object Media Previews API
  phrasing_intents:
  - id: object_media_previews_list
    intent: List object media previews
    question: Which media previews are available for an object in my project?
  - id: object_media_previews_create
    intent: Create an object media preview
    question: How do I add a media preview for an object?
  - id: object_media_previews_retrieve
    intent: Get an object media preview
    question: What media preview is stored for an object?
  - id: object_media_previews_update
    intent: Replace an object media preview
    question: How do I overwrite an object media preview completely?
  - id: object_media_previews_partial_update
    intent: Update an object media preview
    question: Can I change just the metadata on an object media preview?
  - id: object_media_previews_destroy
    intent: Delete an object media preview
    question: How can I remove an object media preview from a project?
  - id: object_media_previews_preferred_for_event_retrieve
    intent: Get the preferred media preview for an event
    question: Which media preview is shown for an event definition?
  phrasing_ops: 7
  slug: posthog-object-media-previews-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The organizations API from PostHog — 5 operation(s) for organizations.
  name: PostHog Organizations API
  phrasing_intents:
  - id: org_organizations_integrations_list
    intent: List organization-level integrations
    question: Which integrations are connected to my whole organization?
  - id: org_organizations_integrations_retrieve
    intent: Get an organization integration
    question: How do I look up one organization-level integration?
  - id: org_organization_integrations_destroy
    intent: Disconnect an organization integration
    question: How do I disconnect an integration from my whole organization?
  - id: integrations_environment_mapping_partial_update
    intent: Map environments for an organization integration
    question: How do I map which environments an organization integration covers?
  phrasing_ops: 4
  slug: posthog-organizations-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The persisted_folder API from PostHog — 4 operation(s) for persisted_folder.
  name: PostHog Persisted Folder API
  phrasing_intents:
  - id: environments_persisted_folder_list
    intent: List persisted folders in an environment
    question: Which folders are pinned in an older environment?
  - id: environments_persisted_folder_create
    intent: Create a persisted folder in an environment
    question: How do I add a pinned folder to an environment?
  - id: environments_persisted_folder_retrieve
    intent: Get a persisted folder in an environment
    question: What type and path does a persisted folder in an environment have?
  - id: environments_persisted_folder_update
    intent: Replace a persisted folder in an environment
    question: Can I overwrite an existing persisted folder's type and path in an environment?
  - id: environments_persisted_folder_partial_update
    intent: Change a persisted folder in an environment
    question: Can I change just the path of a folder in an environment?
  - id: environments_persisted_folder_destroy
    intent: Delete a persisted folder in an environment
    question: How do I remove a folder from an environment?
  - id: persisted_folder_list
    intent: List persisted folders in a project
    question: Which folders are pinned in my project?
  - id: persisted_folder_create
    intent: Create a persisted folder in a project
    question: How do I add a pinned folder to a project?
  phrasing_ops: 12
  slug: posthog-persisted-folder-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The persons API from PostHog — 40 operation(s) for persons.
  name: PostHog Persons API
  phrasing_intents:
  - id: persons_list
    intent: List people in a project
    question: Who are the people in my project?
  - id: persons_retrieve
    intent: Get a person's details
    question: What properties does a specific person have?
  - id: persons_update
    intent: Replace a person's properties
    question: How do I overwrite a person's properties with a new set?
  - id: persons_partial_update
    intent: Update some properties of a person
    question: Can I change just one property on a person without resending the rest?
  - id: persons_activity_retrieve
    intent: Get a person's activity timeline
    question: What has a specific person been doing in my project?
  - id: persons_delete_property_create
    intent: Delete a property from a person
    question: How do I remove a property from a person's profile?
  - id: persons_properties_timeline_retrieve
    intent: Get a person's property timeline
    question: When were a person's properties set or changed?
  - id: persons_split_create
    intent: Split a person into a new person
    question: How do I split a person into two separate profiles?
  phrasing_ops: 48
  slug: posthog-persons-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The platform_features API from PostHog — 26 operation(s) for platform_features.
  name: PostHog Platform Features API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdApprovalPolicies
    intent: List approval policies
    question: Which approval policies are set up for my project?
  - id: postApiEnvironmentsByProjectIdApprovalPolicies
    intent: Create an approval policy
    question: How do I require approval before changing a feature flag?
  - id: getApiEnvironmentsByProjectIdApprovalPoliciesById
    intent: Get an approval policy
    question: What conditions does a specific approval policy require?
  - id: putApiEnvironmentsByProjectIdApprovalPoliciesById
    intent: Replace an approval policy
    question: How do I overwrite an existing approval policy with new conditions?
  - id: patchApiEnvironmentsByProjectIdApprovalPoliciesById
    intent: Change some fields of an approval policy
    question: Can I disable an approval policy without deleting it?
  - id: deleteApiEnvironmentsByProjectIdApprovalPoliciesById
    intent: Delete an approval policy
    question: Can I delete an approval policy in a project?
  - id: getApiEnvironmentsByProjectIdChangeRequests
    intent: List change requests
    question: Which change requests are waiting for approval in my project?
  - id: getApiEnvironmentsByProjectIdChangeRequestsById
    intent: Get a change request
    question: What does a specific change request ask for and who requested it?
  phrasing_ops: 27
  slug: posthog-platform-features-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The plugin_configs API from PostHog — 2 operation(s) for plugin_configs.
  name: PostHog Plugin Configs API
  phrasing_intents:
  - id: plugin_configs_logs_list
    intent: List logs for a plugin configuration
    question: Can I see the execution logs of a specific plugin configuration?
  - id: environments_plugin_configs_logs_list
    intent: List logs for a plugin config (legacy path)
    question: How do I read the logs of a plugin config using the legacy environments path?
  phrasing_ops: 2
  slug: posthog-plugin-configs-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The product_analytics API from PostHog — 32 operation(s) for product_analytics.
  name: PostHog Product Analytics API
  phrasing_intents:
  - id: environments_elements_list
    intent: List elements captured on a page
    question: Which page elements have been captured in my PostHog project?
  - id: environments_elements_create
    intent: Capture a new page element
    question: How do I capture a new button or link on my site for analysis?
  - id: environments_elements_retrieve
    intent: Get a captured page element
    question: What attributes does a specific captured element have?
  - id: environments_elements_update
    intent: Replace a captured page element
    question: How do I overwrite a captured element's attributes?
  - id: environments_elements_partial_update
    intent: Change some attributes of a captured element
    question: Can I change just the text or class of a captured element?
  - id: environments_elements_destroy
    intent: Delete a captured page element
    question: How do I remove a captured element I no longer want?
  - id: environments_elements_stats_retrieve
    intent: Get statistics about captured elements
    question: How many times has each captured element been clicked?
  - id: environments_elements_values_retrieve
    intent: Get the values captured for elements
    question: What values have been captured for each captured element?
  phrasing_ops: 50
  slug: posthog-product-analytics-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The product_tours API from PostHog — 7 operation(s) for product_tours.
  name: PostHog Product Tours API
  phrasing_intents:
  - id: product_tours_list
    intent: List product tours
    question: Which onboarding tours are set up in my project?
  - id: product_tours_create
    intent: Create a product tour
    question: How do I create a new onboarding tour?
  - id: product_tours_retrieve
    intent: Get a product tour
    question: What steps and content does a specific product tour have?
  - id: product_tours_update
    intent: Replace a product tour's content
    question: How do I overwrite a product tour's steps with new content?
  - id: product_tours_partial_update
    intent: Edit a product tour's settings
    question: Can I turn off auto-launch on a product tour without resending the whole content?
  - id: product_tours_destroy
    intent: Delete a product tour
    question: How do I delete an onboarding tour I no longer need?
  - id: product_tours_discard_draft_destroy
    intent: Discard a product tour's draft
    question: How do I throw away the draft of a product tour I'm editing?
  - id: product_tours_draft_partial_update
    intent: Save a product tour's draft
    question: Can I save a draft of a product tour without triggering side effects?
  phrasing_ops: 11
  slug: posthog-product-tours-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The query API from PostHog — 14 operation(s) for query.
  name: PostHog Query API
  phrasing_intents:
  - id: query_create
    intent: Run a HogQL query in a project
    question: How do I run a HogQL query against a project?
  - id: query_retrieve
    intent: Get a query result in a project
    question: How do I fetch the results of a query I ran in a project?
  - id: query_destroy
    intent: Cancel a query in a project
    question: How do I cancel a query I started in a project?
  - id: query_log_retrieve
    intent: Get a query log in a project
    question: Where do I see the log for a query I ran in a project?
  - id: query_create_with_kind
    intent: Run a query of a given kind in a project
    question: How do I run a query of a specific kind in a project?
  - id: query_check_auth_for_async_create
    intent: Check auth for async queries in a project
    question: How do I check whether I'm allowed to run async queries in a project?
  - id: query_draft_sql_retrieve
    intent: Get the draft SQL for a project query
    question: What SQL does the query builder draft for a project query?
  - id: query_upgrade_create
    intent: Upgrade a project query without running it
    question: How do I upgrade a project query to the latest version without running it?
  phrasing_ops: 16
  slug: posthog-query-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The replay API from PostHog — 13 operation(s) for replay.
  name: PostHog Replay API
  phrasing_intents:
  - id: session_recording_playlists_list
    intent: List session recording playlists
    question: Which saved filter views of recordings exist in my project?
  - id: session_recording_playlists_create
    intent: Create a session recording playlist
    question: Can I create a saved filter view of recordings in my project?
  - id: session_recording_playlists_retrieve
    intent: Get a session recording playlist
    question: Can I fetch one saved filter view of recordings in my project?
  - id: session_recording_playlists_update
    intent: Replace a session recording playlist
    question: Can I overwrite a saved filter view in my project with a full request body?
  - id: session_recording_playlists_partial_update
    intent: Update a session recording playlist
    question: Can I rename a session recording playlist?
  - id: session_recording_playlists_destroy
    intent: Delete a session recording playlist
    question: Can I delete a playlist in my project with a DELETE request?
  - id: session_recording_playlists_recordings_retrieve
    intent: List recordings in a session recording playlist
    question: Which recordings are in a particular session recording playlist?
  - id: session_recording_playlists_recordings_create
    intent: Add a session recording to a playlist
    question: How do I add a session recording to a session recording playlist?
  phrasing_ops: 29
  slug: posthog-replay-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The reverse_proxy API from PostHog — 3 operation(s) for reverse_proxy.
  name: PostHog Reverse Proxy API
  phrasing_intents:
  - id: proxy_records_list
    intent: List managed reverse proxies
    question: Which custom domains are managed by my reverse proxy?
  - id: proxy_records_create
    intent: Create a managed reverse proxy
    question: How do I proxy my custom domain through PostHog?
  - id: proxy_records_retrieve
    intent: Get a reverse proxy's details
    question: What domain and CNAME does a specific reverse proxy use?
  - id: proxy_records_destroy
    intent: Delete a reverse proxy
    question: How do I remove a custom domain from my reverse proxy?
  - id: proxy_records_retry_create
    intent: Retry provisioning a failed reverse proxy
    question: Can I retry provisioning a reverse proxy that failed?
  phrasing_ops: 5
  slug: posthog-reverse-proxy-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The sandbox-environments API from PostHog — 2 operation(s) for sandbox-environments.
  name: PostHog Sandbox Environments API
  slug: posthog-sandbox-environments-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The saved API from PostHog — 6 operation(s) for saved.
  name: PostHog Saved API
  phrasing_intents:
  - id: saved_list
    intent: List saved items in a project
    question: Which saved items are in my project?
  - id: saved_create
    intent: Save a screenshot or recording in a project
    question: How do I save a screenshot or recording to a project?
  - id: saved_retrieve
    intent: Get a saved item in a project
    question: Can I fetch one saved item from a project by its short ID?
  - id: saved_partial_update
    intent: Update a saved item in a project
    question: Can I rename a saved item in a project?
  - id: saved_destroy
    intent: Delete a saved item in a project
    question: Can I hard delete a saved item from a project?
  - id: saved_regenerate_create
    intent: Regenerate a saved item in a project
    question: How do I regenerate a screenshot or recording in a project?
  - id: environments_saved_list
    intent: List saved items in an environment
    question: Which saved screenshots or recordings are stored in an environment?
  - id: environments_saved_create
    intent: Save a screenshot or recording in an environment
    question: How do I save a screenshot or recording to an environment?
  phrasing_ops: 12
  slug: posthog-saved-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The schema_property_groups API from PostHog — 2 operation(s) for schema_property_groups.
  name: PostHog Schema Property Groups API
  phrasing_intents:
  - id: schema_property_groups_list
    intent: List schema property groups
    question: Which property groups are defined for my schema?
  - id: schema_property_groups_create
    intent: Create a schema property group
    question: How do I group several events together under one property group?
  - id: schema_property_groups_retrieve
    intent: Get a schema property group
    question: What events and properties does a given property group cover?
  - id: schema_property_groups_update
    intent: Replace a schema property group
    question: How do I overwrite a property group's events and description?
  - id: schema_property_groups_partial_update
    intent: Rename or change a property group
    question: Can I rename a property group or change which events use it?
  - id: schema_property_groups_destroy
    intent: Delete a schema property group
    question: How do I remove a property group from my schema?
  phrasing_ops: 6
  slug: posthog-schema-property-groups-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The sdk_doctor API from PostHog — 1 operation(s) for sdk_doctor.
  name: PostHog SDK Doctor API
  phrasing_intents:
  - id: sdk_doctor_report_retrieve
    intent: Get a project's SDK health report
    question: Are my PostHog SDKs up to date?
  phrasing_ops: 1
  slug: posthog-sdk-doctor-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The session_group_summaries API from PostHog — 2 operation(s) for session_group_summaries.
  name: PostHog Session Group Summaries API
  phrasing_intents:
  - id: session_group_summaries_list
    intent: List session group summaries
    question: Which session replay summaries have been saved for my project?
  - id: session_group_summaries_create
    intent: Save a session group summary
    question: How do I save a summary of several session replays?
  - id: session_group_summaries_retrieve
    intent: Get a session group summary
    question: What does one session group summary contain?
  - id: session_group_summaries_update
    intent: Replace a session group summary
    question: How do I overwrite a session group summary entirely?
  - id: session_group_summaries_partial_update
    intent: Edit fields of a session group summary
    question: Can I change just the title of a session group summary?
  - id: session_group_summaries_destroy
    intent: Delete a session group summary
    question: How do I delete a saved session group summary?
  phrasing_ops: 6
  slug: posthog-session-group-summaries-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The session_summaries API from PostHog — 3 operation(s) for session_summaries.
  name: PostHog Session Summaries API
  phrasing_intents:
  - id: retrieve_session_summaries_config
    intent: Get the session replay summary config
    question: What product context is set for session replay summaries?
  - id: update_session_summaries_config
    intent: Change the session replay summary config
    question: How do I change the product context used in session summaries?
  - id: create_session_summaries
    intent: Summarize a batch of session recordings
    question: How do I get AI summaries for a batch of session recordings?
  phrasing_ops: 3
  slug: posthog-session-summaries-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The sessions API from PostHog — 4 operation(s) for sessions.
  name: PostHog Sessions API
  phrasing_intents:
  - id: sessions_property_definitions_retrieve
    intent: List session property definitions
    question: Which session properties are available for my project?
  - id: sessions_values_retrieve
    intent: List session values
    question: How do I see the session values recorded for my project?
  - id: environments_sessions_property_definitions_retrieve
    intent: List session property definitions (legacy endpoint)
    question: Can I still use the legacy /api/environments endpoint to list session property definitions?
  - id: environments_sessions_values_retrieve
    intent: List session values (legacy endpoint)
    question: Can I still fetch session values through the legacy environments endpoint?
  phrasing_ops: 4
  slug: posthog-sessions-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The signals API from PostHog — 6 operation(s) for signals.
  name: PostHog Signals API
  phrasing_intents:
  - id: signals_processing_list
    intent: Check the signals processing pipeline state
    question: Is the signals processing pipeline paused right now?
  - id: signals_processing_pause_update
    intent: Pause the signals processing pipeline
    question: How do I pause signals processing until a certain time?
  - id: signals_processing_pause_destroy
    intent: Remove the signals processing pause
    question: How do I resume signals processing immediately?
  - id: signals_reports_list
    intent: List signals reports
    question: Which signals reports have been generated for my product?
  - id: signals_reports_retrieve
    intent: Get one signals report
    question: What does a specific signals report contain?
  - id: signals_source_configs_list
    intent: List signals source configurations
    question: Which source products feed signals into my project?
  - id: signals_source_configs_create
    intent: Add a signals source configuration
    question: How do I connect a new source product to signals?
  - id: signals_source_configs_retrieve
    intent: Get one signals source configuration
    question: What type and status does a signals source config have?
  phrasing_ops: 11
  slug: posthog-signals-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The surveys API from PostHog — 14 operation(s) for surveys.
  name: PostHog Surveys API
  phrasing_intents:
  - id: surveys_list
    intent: List surveys in a project
    question: Which surveys are set up in my PostHog project?
  - id: surveys_create
    intent: Create a survey
    question: How do I create a new survey that shows as a popover?
  - id: surveys_retrieve
    intent: Get a survey
    question: What questions and conditions does a particular survey have?
  - id: surveys_update
    intent: Replace a survey's questions and conditions
    question: How do I replace all the questions and conditions on an existing survey?
  - id: surveys_partial_update
    intent: Update a survey's name or questions
    question: Can I rename a survey without resending all its questions?
  - id: surveys_destroy
    intent: Delete a survey
    question: How do I delete a survey I no longer need?
  - id: surveys_activity_retrieve
    intent: Get a survey's activity log
    question: What has happened with a survey recently?
  - id: surveys_archived_response_uuids_retrieve
    intent: List UUIDs of archived survey responses
    question: Which survey responses were archived, so I can filter them out in HogQL?
  phrasing_ops: 18
  slug: posthog-surveys-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The taggers API from PostHog — 3 operation(s) for taggers.
  name: PostHog Taggers API
  phrasing_intents:
  - id: taggers_list
    intent: List taggers in an environment
    question: Which taggers are configured in my PostHog environment?
  - id: taggers_create
    intent: Create a tagger
    question: How do I create a new tagger to tag events?
  - id: taggers_retrieve
    intent: Get a tagger
    question: What conditions and config does a specific tagger have?
  - id: taggers_update
    intent: Replace a tagger's configuration
    question: How do I overwrite a tagger's whole configuration?
  - id: taggers_partial_update
    intent: Update a tagger's fields
    question: Can I disable a tagger without replacing its config?
  - id: taggers_destroy
    intent: Delete a tagger (hard delete not allowed)
    question: Can I hard delete a tagger?
  - id: taggers_test_hog_create
    intent: Test tagger code against sample events
    question: Can I test tagger code against sample events without saving it?
  phrasing_ops: 7
  slug: posthog-taggers-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The task-automations API from PostHog — 3 operation(s) for task-automations.
  name: PostHog Task Automations API
  phrasing_intents:
  - id: task_automations_list
    intent: List task automations
    question: What task automations are set up in my project?
  - id: task_automations_create
    intent: Create a task automation
    question: How do I create a task automation that runs on a cron schedule?
  - id: task_automations_retrieve
    intent: Get a task automation
    question: What cron schedule and last run does a specific task automation have?
  - id: task_automations_update
    intent: Replace a task automation
    question: How do I fully replace an existing task automation's cron and prompt?
  - id: task_automations_partial_update
    intent: Edit a task automation's cron or prompt
    question: Can I change just the cron schedule of a task automation?
  - id: task_automations_destroy
    intent: Delete a task automation
    question: How do I delete a task automation I no longer need?
  - id: task_automations_run_create
    intent: Run a task automation now
    question: How do I trigger a task automation immediately instead of waiting for its cron?
  phrasing_ops: 7
  slug: posthog-task-automations-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The task-runs API from PostHog — 17 operation(s) for task-runs.
  name: PostHog Task Runs API
  phrasing_intents:
  - id: tasks_runs_list
    intent: List runs of a task
    question: Which runs have been executed for a given task?
  - id: tasks_runs_create
    intent: Create a task run without starting it
    question: How do I create a new run for a task without starting execution?
  - id: tasks_runs_retrieve
    intent: Get a task run
    question: What is the status and output of a specific task run?
  - id: tasks_runs_partial_update
    intent: Update a task run
    question: Can I change the status or output of an existing task run?
  - id: tasks_runs_append_log_create
    intent: Append log entries to a task run
    question: How do I add log entries to a task run after the fact?
  - id: tasks_runs_artifacts_create
    intent: Upload artifacts to a task run
    question: How do I attach files to a task run?
  - id: tasks_runs_artifacts_download_create
    intent: Download an artifact from a task run
    question: How do I download an artifact that was saved in a task run?
  - id: tasks_runs_artifacts_finalize_upload_create
    intent: Finalize direct uploads of task run artifacts
    question: How do I confirm S3 objects I uploaded directly so they appear in a run's manifest?
  phrasing_ops: 19
  slug: posthog-task-runs-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The tasks API from PostHog — 24 operation(s) for tasks.
  name: PostHog Tasks API
  phrasing_intents:
  - id: tasks_list
    intent: List agent tasks in a project
    question: What agent tasks are open in my project?
  - id: tasks_create
    intent: Create an agent task
    question: How do I create a new agent task in a project?
  - id: tasks_retrieve
    intent: Get an agent task
    question: What are the details of one agent task?
  - id: tasks_update
    intent: Replace an agent task
    question: How do I overwrite an agent task's title and description?
  - id: tasks_partial_update
    intent: Edit fields of an agent task
    question: Can I change just a task's description without resending everything?
  - id: tasks_destroy
    intent: Delete an agent task
    question: How do I delete an agent task?
  - id: tasks_run_create
    intent: Run an agent task
    question: How do I kick off a workflow for an agent task?
  - id: tasks_staged_artifacts_finalize_upload_create
    intent: Finalize staged uploads for a task
    question: How do I verify staged S3 uploads so they can attach to a task run?
  phrasing_ops: 11
  slug: posthog-tasks-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The uploaded_media API from PostHog — 1 operation(s) for uploaded_media.
  name: PostHog Uploaded Media API
  phrasing_intents:
  - id: uploaded_media_create
    intent: Upload media for text cards
    question: How do I upload an image so it can be used in a text card?
  phrasing_ops: 1
  slug: posthog-uploaded-media-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The user_interviews API from PostHog — 2 operation(s) for user_interviews.
  name: PostHog User Interviews API
  phrasing_intents:
  - id: user_interviews_list
    intent: List user interviews
    question: Which user interviews have been recorded in my product?
  - id: user_interviews_create
    intent: Record a user interview
    question: How do I add a recorded interview with a customer?
  - id: user_interviews_retrieve
    intent: Get a user interview
    question: What transcript and summary does a specific interview have?
  - id: user_interviews_update
    intent: Replace a user interview
    question: How do I overwrite an interview's transcript and audio?
  - id: user_interviews_partial_update
    intent: Edit an interview's summary or emails
    question: Can I add a summary to an interview without resending the transcript?
  - id: user_interviews_destroy
    intent: Delete a user interview
    question: How do I delete a recorded interview?
  phrasing_ops: 6
  slug: posthog-user-interviews-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The users API from PostHog — 22 operation(s) for users.
  name: PostHog Users API
  phrasing_intents:
  - id: users_signal_autonomy_retrieve
    intent: Get a user's signal autonomy config
    question: What signal autonomy settings does a user have?
  - id: users_signal_autonomy_create
    intent: Set a user's signal autonomy config
    question: How do I opt a user out of signals by setting signal autonomy?
  - id: users_signal_autonomy_destroy
    intent: Opt a user out of signals
    question: How do I remove a user's signal autonomy config?
  phrasing_ops: 3
  slug: posthog-users-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The visual_review API from PostHog — 22 operation(s) for visual_review.
  name: PostHog Visual Review API
  phrasing_intents:
  - id: visual_review_repos_list
    intent: List visual review repos
    question: Which repositories have visual review set up for my team?
  - id: visual_review_repos_create
    intent: Add a repository to visual review
    question: How do I start visual review for a new repository?
  - id: visual_review_repos_retrieve
    intent: Get a visual review repo
    question: What settings does a particular visual review repo have?
  - id: visual_review_repos_partial_update
    intent: Update a visual review repo's settings
    question: How do I change the baseline file paths on a visual review repo?
  - id: visual_review_repos_baselines_retrieve
    intent: List a visual review repo's baselines
    question: Which visual review baselines exist for a repository?
  - id: visual_review_repos_quarantine_list
    intent: List quarantined visual review identifiers
    question: Which visual review snapshots are currently quarantined?
  - id: visual_review_repos_quarantine_create
    intent: Quarantine a visual review snapshot
    question: How do I quarantine a visual review snapshot so it's ignored?
  - id: visual_review_repos_quarantine_expire_create
    intent: Expire a quarantined visual review snapshot
    question: How do I lift the quarantine on a visual review snapshot?
  phrasing_ops: 25
  slug: posthog-visual-review-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The warehouse_dag API from PostHog — 1 operation(s) for warehouse_dag.
  name: PostHog Warehouse Dag API
  phrasing_intents:
  - id: warehouse_dag_list
    intent: Get the warehouse data warehouse DAG
    question: How do I see the warehouse DAG for a warehouse?
  phrasing_ops: 1
  slug: posthog-warehouse-dag-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The warehouse_model_paths API from PostHog — 2 operation(s) for warehouse_model_paths.
  name: PostHog Warehouse Model Paths API
  phrasing_intents:
  - id: warehouse_model_paths_list
    intent: List data warehouse model paths
    question: Which models are available for my warehouse?
  - id: warehouse_model_paths_retrieve
    intent: Get a warehouse model path
    question: How do I look up one warehouse model path by ID?
  phrasing_ops: 2
  slug: posthog-warehouse-model-paths-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The warehouse_tables API from PostHog — 10 operation(s) for warehouse_tables.
  name: PostHog Warehouse Tables API
  phrasing_intents:
  - id: warehouse_tables_list
    intent: List warehouse tables
    question: Which tables are set up for warehouse sync in my project?
  - id: warehouse_tables_create
    intent: Create a warehouse table in a project
    question: How do I add a new warehouse table to a project?
  - id: warehouse_tables_retrieve
    intent: Get a warehouse table in a project
    question: What format and credential does a specific warehouse table in a project use?
  - id: warehouse_tables_update
    intent: Replace a warehouse table in a project
    question: How do I overwrite an existing warehouse table in a project?
  - id: warehouse_tables_partial_update
    intent: Update a warehouse table
    question: How do I change the format of a warehouse table?
  - id: warehouse_tables_destroy
    intent: Delete a warehouse table in a project
    question: How do I remove a warehouse table from a project?
  - id: warehouse_tables_refresh_schema_create
    intent: Refresh a warehouse table's schema in a project
    question: How do I reload the schema of a warehouse table in a project?
  - id: warehouse_tables_update_schema_create
    intent: Update a warehouse table's schema in a project
    question: How do I update a warehouse table's schema in a project?
  phrasing_ops: 18
  slug: posthog-warehouse-tables-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The warehouse_view_link API from PostHog — 6 operation(s) for warehouse_view_link.
  name: PostHog Warehouse View Link API
  phrasing_intents:
  - id: warehouse_view_link_list
    intent: List data warehouse view links for a project
    question: Which tables in my warehouse have joins configured?
  - id: warehouse_view_link_create
    intent: Create a warehouse view link
    question: How do I join two warehouse tables together?
  - id: warehouse_view_link_retrieve
    intent: Get a warehouse view link
    question: How do I look up one warehouse join by its ID?
  - id: warehouse_view_link_update
    intent: Replace a warehouse view link
    question: How do I overwrite a warehouse join with a new source and joining table?
  - id: warehouse_view_link_partial_update
    intent: Update a data warehouse view link
    question: Can I change the field name used in a warehouse view link?
  - id: warehouse_view_link_destroy
    intent: Delete a warehouse view link
    question: How do I delete a warehouse join?
  - id: warehouse_view_link_validate_create
    intent: Validate a warehouse view link before creating it
    question: Will a proposed join between a source table and a joining table work in my project?
  - id: environments_warehouse_view_link_list
    intent: List warehouse view links (legacy endpoint)
    question: How do I list the joins between my warehouse tables through the legacy environments endpoint?
  phrasing_ops: 14
  slug: posthog-warehouse-view-link-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The warehouse_view_links API from PostHog — 6 operation(s) for warehouse_view_links.
  name: PostHog Warehouse View Links API
  phrasing_intents:
  - id: warehouse_view_links_list
    intent: List warehouse view links in a project
    question: How do I see the joins between my warehouse tables in a project?
  - id: warehouse_view_links_create
    intent: Add a warehouse view link
    question: How do I join two warehouse tables as a view column?
  - id: warehouse_view_links_retrieve
    intent: Get one warehouse view link
    question: How do I look up a single warehouse view link by ID?
  - id: warehouse_view_links_update
    intent: Replace a warehouse view link
    question: Can I overwrite a warehouse view link's configuration entirely?
  - id: warehouse_view_links_partial_update
    intent: Update part of a warehouse view link
    question: Can I change just the field name of a warehouse view link?
  - id: warehouse_view_links_destroy
    intent: Delete a warehouse view link
    question: How do I remove a join from my warehouse view?
  - id: warehouse_view_links_validate_create
    intent: Validate a warehouse view link before creating it
    question: Before I create a warehouse view link, can I check it joins the tables correctly?
  - id: environments_warehouse_view_links_list
    intent: List warehouse view links (legacy)
    question: How do I list the joins between my warehouse tables using the legacy environment path?
  phrasing_ops: 14
  slug: posthog-warehouse-view-links-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The web_analytics API from PostHog — 1 operation(s) for web_analytics.
  name: PostHog Web Analytics API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdWebAnalyticsWeeklyDigest
    intent: Summarize web analytics for a project
    question: How has my web traffic changed week over week?
  phrasing_ops: 1
  slug: posthog-web-analytics-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The web_experiments API from PostHog — 2 operation(s) for web_experiments.
  name: PostHog Web Experiments API
  phrasing_intents:
  - id: web_experiments_list
    intent: List web experiments
    question: What A/B experiments are running on my site?
  - id: web_experiments_create
    intent: Create a web experiment
    question: How do I run an A/B test on a page element?
  - id: web_experiments_retrieve
    intent: Get a web experiment
    question: What variants and feature flag does a web experiment use?
  - id: web_experiments_update
    intent: Replace a web experiment
    question: How do I overwrite all variants of an existing web experiment?
  - id: web_experiments_partial_update
    intent: Change some fields of a web experiment
    question: Can I rename a web experiment without resending all variants?
  - id: web_experiments_destroy
    intent: Delete a web experiment
    question: How do I stop and delete a web experiment?
  phrasing_ops: 6
  slug: posthog-web-experiments-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The web_vitals API from PostHog — 1 operation(s) for web_vitals.
  name: PostHog Web Vitals API
  phrasing_intents:
  - id: getApiEnvironmentsByProjectIdWebVitals
    intent: Get web vitals for a page
    question: How fast is a particular page loading for my users?
  phrasing_ops: 1
  slug: posthog-web-vitals-api
- baseURL: https://app.posthog.com/api
  baseurl_source: declared
  description: The workflows API from PostHog — 28 operation(s) for workflows.
  name: PostHog Workflows API
  phrasing_intents:
  - id: hog_flows_list
    intent: List workflow runs in a project
    question: Which workflow runs exist in my project?
  - id: hog_flows_create
    intent: Create a workflow run in a project
    question: How do I create a workflow run in a project?
  - id: hog_flows_retrieve
    intent: Get a workflow run in a project
    question: How do I fetch one workflow run in a project?
  - id: hog_flows_update
    intent: Replace a workflow's actions and abort condition
    question: How do I overwrite every action and abort condition of a workflow?
  - id: hog_flows_partial_update
    intent: Change just some fields of a workflow
    question: Can I turn on a single workflow without touching its actions and abort condition?
  - id: hog_flows_destroy
    intent: Delete a workflow run in a project
    question: How do I delete a workflow run from a project?
  - id: hog_flows_batch_jobs_list
    intent: List batch jobs for a workflow run
    question: Which batch jobs have been run for a workflow run?
  - id: hog_flows_batch_jobs_create
    intent: Create a batch job for a workflow run
    question: How do I create a batch job for a workflow run?
  phrasing_ops: 42
  slug: posthog-workflows-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The account_notes API from PostHog, for account_notes.
  name: PostHog Account Notes API
  slug: posthog-account-notes-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The account_relationship_definitions API from PostHog, for account_relationship_definitions.
  name: PostHog Account Relationship Definitions API
  slug: posthog-account-relationship-definitions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The account_track_rules API from PostHog, for account_track_rules.
  name: PostHog Account Track Rules API
  slug: posthog-account-track-rules-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The account_views API from PostHog, for account_views.
  name: PostHog Account Views API
  slug: posthog-account-views-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The accounts API from PostHog, for accounts.
  name: PostHog Accounts API
  slug: posthog-accounts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The accounts_table_query API from PostHog, for accounts_table_query.
  name: PostHog Accounts Table Query API
  slug: posthog-accounts-table-query-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The activity_log API from PostHog, for activity_log.
  name: PostHog Activity Log API
  slug: posthog-activity-log-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The advanced_activity_logs API from PostHog, for advanced_activity_logs.
  name: PostHog Advanced Activity Logs API
  slug: posthog-advanced-activity-logs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The aeo_brands API from PostHog, for aeo_brands.
  name: PostHog Aeo Brands API
  slug: posthog-aeo-brands-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The aeo_engines API from PostHog, for aeo_engines.
  name: PostHog Aeo Engines API
  slug: posthog-aeo-engines-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The aeo_keywords API from PostHog, for aeo_keywords.
  name: PostHog Aeo Keywords API
  slug: posthog-aeo-keywords-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The aeo_prompts API from PostHog, for aeo_prompts.
  name: PostHog Aeo Prompts API
  slug: posthog-aeo-prompts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The aeo_setup API from PostHog, for aeo_setup.
  name: PostHog Aeo Setup API
  slug: posthog-aeo-setup-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The ai_blob API from PostHog, for ai_blob.
  name: PostHog AI Blob API
  slug: posthog-ai-blob-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The AI observability API from PostHog, for ai observability.
  name: PostHog AI observability API
  slug: posthog-ai-observability-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The annotations API from PostHog, for annotations.
  name: PostHog Annotations API
  slug: posthog-annotations-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The announcements API from PostHog, for announcements.
  name: PostHog Announcements API
  slug: posthog-announcements-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The apm API from PostHog, for apm.
  name: PostHog Apm API
  slug: posthog-apm-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The approval_policies API from PostHog, for approval_policies.
  name: PostHog Approval Policies API
  slug: posthog-approval-policies-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The autoresearch API from PostHog, for autoresearch.
  name: PostHog Autoresearch API
  slug: posthog-autoresearch-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The billing API from PostHog, for billing.
  name: PostHog Billing API
  slug: posthog-billing-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The broadcast_audience_suggestions API from PostHog, for broadcast_audience_suggestions.
  name: PostHog Broadcast Audience Suggestions API
  slug: posthog-broadcast-audience-suggestions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The broadcasts API from PostHog, for broadcasts.
  name: PostHog Broadcasts API
  slug: posthog-broadcasts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The business_knowledge API from PostHog, for business_knowledge.
  name: PostHog Business Knowledge API
  slug: posthog-business-knowledge-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The calendar_sync API from PostHog, for calendar_sync.
  name: PostHog Calendar Sync API
  slug: posthog-calendar-sync-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The canvases API from PostHog, for canvases.
  name: PostHog Canvases API
  slug: posthog-canvases-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The change_feed API from PostHog, for change_feed.
  name: PostHog Change Feed API
  slug: posthog-change-feed-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The change_requests API from PostHog, for change_requests.
  name: PostHog Change Requests API
  slug: posthog-change-requests-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The cimd_verification_tokens API from PostHog, for cimd_verification_tokens.
  name: PostHog Cimd Verification Tokens API
  slug: posthog-cimd-verification-tokens-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The code API from PostHog, for code.
  name: PostHog Code API
  slug: posthog-code-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The code_review API from PostHog, for code_review.
  name: PostHog Code Review API
  slug: posthog-code-review-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The cohorts API from PostHog, for cohorts.
  name: PostHog Cohorts API
  slug: posthog-cohorts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The comments API from PostHog, for comments.
  name: PostHog Comments API
  slug: posthog-comments-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The context_layer API from PostHog, for context_layer.
  name: PostHog Context Layer API
  slug: posthog-context-layer-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The cross_project_dashboards API from PostHog, for cross_project_dashboards.
  name: PostHog Cross Project Dashboards API
  slug: posthog-cross-project-dashboards-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The custom_property_definitions API from PostHog, for custom_property_definitions.
  name: PostHog Custom Property Definitions API
  slug: posthog-custom-property-definitions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The custom_property_sources API from PostHog, for custom_property_sources.
  name: PostHog Custom Property Sources API
  slug: posthog-custom-property-sources-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The customer_tasks API from PostHog, for customer_tasks.
  name: PostHog Customer Tasks API
  slug: posthog-customer-tasks-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The dashboard_templates API from PostHog, for dashboard_templates.
  name: PostHog Dashboard Templates API
  slug: posthog-dashboard-templates-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The dashboard_v2 API from PostHog, for dashboard_v2.
  name: PostHog Dashboard V2 API
  slug: posthog-dashboard-v2-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The data_catalog API from PostHog, for data_catalog.
  name: PostHog Data Catalog API
  slug: posthog-data-catalog-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The data_color_themes API from PostHog, for data_color_themes.
  name: PostHog Data Color Themes API
  slug: posthog-data-color-themes-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The data_deletion_requests API from PostHog, for data_deletion_requests.
  name: PostHog Data Deletion Requests API
  slug: posthog-data-deletion-requests-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The data_modeling_jobs API from PostHog, for data_modeling_jobs.
  name: PostHog Data Modeling Jobs API
  slug: posthog-data-modeling-jobs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The data_modeling_usage API from PostHog, for data_modeling_usage.
  name: PostHog Data Modeling Usage API
  slug: posthog-data-modeling-usage-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The data_quality_checks API from PostHog, for data_quality_checks.
  name: PostHog Data Quality Checks API
  slug: posthog-data-quality-checks-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The data_quality_runs API from PostHog, for data_quality_runs.
  name: PostHog Data Quality Runs API
  slug: posthog-data-quality-runs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The dataset_items API from PostHog, for dataset_items.
  name: PostHog Dataset Items API
  slug: posthog-dataset-items-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The datasets API from PostHog, for datasets.
  name: PostHog Datasets API
  slug: posthog-datasets-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The desktop API from PostHog, for desktop.
  name: PostHog Desktop API
  slug: posthog-desktop-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The desktop_beta_terms API from PostHog, for desktop_beta_terms.
  name: PostHog Desktop Beta Terms API
  slug: posthog-desktop-beta-terms-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The desktop_feedback API from PostHog, for desktop_feedback.
  name: PostHog Desktop Feedback API
  slug: posthog-desktop-feedback-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The docs API from PostHog, for docs.
  name: PostHog Docs API
  slug: posthog-docs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The domains API from PostHog, for domains.
  name: PostHog Domains API
  slug: posthog-domains-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The early_access_feature API from PostHog, for early_access_feature.
  name: PostHog Early Access Feature API
  slug: posthog-early-access-feature-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The elements API from PostHog, for elements.
  name: PostHog Elements API
  slug: posthog-elements-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The email_logs API from PostHog, for email_logs.
  name: PostHog Email Logs API
  slug: posthog-email-logs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The email_subscriptions API from PostHog, for email_subscriptions.
  name: PostHog Email Subscriptions API
  slug: posthog-email-subscriptions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The email_templates API from PostHog, for email_templates.
  name: PostHog Email Templates API
  slug: posthog-email-templates-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The engineering_analytics API from PostHog, for engineering_analytics.
  name: PostHog Engineering Analytics API
  slug: posthog-engineering-analytics-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The evaluation_directories API from PostHog, for evaluation_directories.
  name: PostHog Evaluation Directories API
  slug: posthog-evaluation-directories-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The evaluation_runs API from PostHog, for evaluation_runs.
  name: PostHog Evaluation Runs API
  slug: posthog-evaluation-runs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The evaluation_suggestions API from PostHog, for evaluation_suggestions.
  name: PostHog Evaluation Suggestions API
  slug: posthog-evaluation-suggestions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The evaluations API from PostHog, for evaluations.
  name: PostHog Evaluations API
  slug: posthog-evaluations-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The event_definitions API from PostHog, for event_definitions.
  name: PostHog Event Definitions API
  slug: posthog-event-definitions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The event_streams API from PostHog, for event_streams.
  name: PostHog Event Streams API
  slug: posthog-event-streams-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The events_retention API from PostHog, for events_retention.
  name: PostHog Events Retention API
  slug: posthog-events-retention-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The events_retention_setting API from PostHog, for events_retention_setting.
  name: PostHog Events Retention Setting API
  slug: posthog-events-retention-setting-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The exports API from PostHog, for exports.
  name: PostHog Exports API
  slug: posthog-exports-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The external_data_destinations API from PostHog, for external_data_destinations.
  name: PostHog External Data Destinations API
  slug: posthog-external-data-destinations-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The external_data_schemas API from PostHog, for external_data_schemas.
  name: PostHog External Data Schemas API
  slug: posthog-external-data-schemas-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The external_data_sources API from PostHog, for external_data_sources.
  name: PostHog External Data Sources API
  slug: posthog-external-data-sources-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The feature_flag_replication_links API from PostHog, for feature_flag_replication_links.
  name: PostHog Feature Flag Replication Links API
  slug: posthog-feature-flag-replication-links-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The feature_flag_request_usage API from PostHog, for feature_flag_request_usage.
  name: PostHog Feature Flag Request Usage API
  slug: posthog-feature-flag-request-usage-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The feature_request_product_areas API from PostHog, for feature_request_product_areas.
  name: PostHog Feature Request Product Areas API
  slug: posthog-feature-request-product-areas-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The feature_requests API from PostHog, for feature_requests.
  name: PostHog Feature Requests API
  slug: posthog-feature-requests-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The field_notes API from PostHog, for field_notes.
  name: PostHog Field Notes API
  slug: posthog-field-notes-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The file_download_batch_exports API from PostHog, for file_download_batch_exports.
  name: PostHog File Download Batch Exports API
  slug: posthog-file-download-batch-exports-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The file_system API from PostHog, for file_system.
  name: PostHog File System API
  slug: posthog-file-system-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The flag_windows API from PostHog, for flag_windows.
  name: PostHog Flag Windows API
  slug: posthog-flag-windows-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The groups API from PostHog, for groups.
  name: PostHog Groups API
  slug: posthog-groups-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The heatmap_capture API from PostHog, for heatmap_capture.
  name: PostHog Heatmap Capture API
  slug: posthog-heatmap-capture-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The heatmap_screenshot API from PostHog, for heatmap_screenshot.
  name: PostHog Heatmap Screenshot API
  slug: posthog-heatmap-screenshot-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The identity_provider_configs API from PostHog, for identity_provider_configs.
  name: PostHog Identity Provider Configs API
  slug: posthog-identity-provider-configs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The ingestion_warnings_v2 API from PostHog, for ingestion_warnings_v2.
  name: PostHog Ingestion Warnings V2 API
  slug: posthog-ingestion-warnings-v2-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The insight_variables API from PostHog, for insight_variables.
  name: PostHog Insight Variables API
  slug: posthog-insight-variables-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The invites API from PostHog, for invites.
  name: PostHog Invites API
  slug: posthog-invites-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The legal_documents API from PostHog, for legal_documents.
  name: PostHog Legal Documents API
  slug: posthog-legal-documents-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The llm_prompts API from PostHog, for llm_prompts.
  name: PostHog Llm Prompts API
  slug: posthog-llm-prompts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The llm_skills API from PostHog, for llm_skills.
  name: PostHog Llm Skills API
  slug: posthog-llm-skills-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The managed_warehouse_console API from PostHog, for managed_warehouse_console.
  name: PostHog Managed Warehouse Console API
  slug: posthog-managed-warehouse-console-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The marketing_analytics API from PostHog, for marketing_analytics.
  name: PostHog Marketing Analytics API
  slug: posthog-marketing-analytics-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The marketing_analytics_recommendation_resolutions API from PostHog, for marketing_analytics_recommendation_resolutions.
  name: PostHog Marketing Analytics Recommendation Resolutions API
  slug: posthog-marketing-analytics-recommendation-resolutions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The mcp_analytics API from PostHog, for mcp_analytics.
  name: PostHog MCP Analytics API
  slug: posthog-mcp-analytics-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The mcp_gateway API from PostHog, for mcp_gateway.
  name: PostHog MCP Gateway API
  slug: posthog-mcp-gateway-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The mcp_server_installations API from PostHog, for mcp_server_installations.
  name: PostHog MCP Server Installations API
  slug: posthog-mcp-server-installations-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The mcp_servers API from PostHog, for mcp_servers.
  name: PostHog MCP Servers API
  slug: posthog-mcp-servers-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The members API from PostHog, for members.
  name: PostHog Members API
  slug: posthog-members-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The messaging_provider_imports API from PostHog, for messaging_provider_imports.
  name: PostHog Messaging Provider Imports API
  slug: posthog-messaging-provider-imports-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The messaging_supabase_auth_emails API from PostHog, for messaging_supabase_auth_emails.
  name: PostHog Messaging Supabase Auth Emails API
  slug: posthog-messaging-supabase-auth-emails-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The metrics API from PostHog, for metrics.
  name: PostHog Metrics API
  slug: posthog-metrics-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The notebook_widgets API from PostHog, for notebook_widgets.
  name: PostHog Notebook Widgets API
  slug: posthog-notebook-widgets-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The oauth_applications API from PostHog, for oauth_applications.
  name: PostHog OAUTH Applications API
  slug: posthog-oauth-applications-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The paths_v2 API from PostHog, for paths_v2.
  name: PostHog Paths V2 API
  slug: posthog-paths-v2-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The platform_alert_receivers API from PostHog, for platform_alert_receivers.
  name: PostHog Platform Alert Receivers API
  slug: posthog-platform-alert-receivers-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The platform_alert_routes API from PostHog, for platform_alert_routes.
  name: PostHog Platform Alert Routes API
  slug: posthog-platform-alert-routes-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The platform_alerts API from PostHog, for platform_alerts.
  name: PostHog Platform Alerts API
  slug: posthog-platform-alerts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The posthog_connections API from PostHog, for posthog_connections.
  name: PostHog Posthog Connections API
  slug: posthog-posthog-connections-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The product_enablement API from PostHog, for product_enablement.
  name: PostHog Product Enablement API
  slug: posthog-product-enablement-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The project_secret_api_keys API from PostHog, for project_secret_api_keys.
  name: PostHog Project Secret API Keys API
  slug: posthog-project-secret-api-keys-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The projects API from PostHog, for projects.
  name: PostHog Projects API
  slug: posthog-projects-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The property_access_controls API from PostHog, for property_access_controls.
  name: PostHog Property Access Controls API
  slug: posthog-property-access-controls-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The property_definitions API from PostHog, for property_definitions.
  name: PostHog Property Definitions API
  slug: posthog-property-definitions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The proxy_records API from PostHog, for proxy_records.
  name: PostHog Proxy Records API
  slug: posthog-proxy-records-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The public_hog_function_templates API from PostHog, for public_hog_function_templates.
  name: PostHog Public Hog Function Templates API
  slug: posthog-public-hog-function-templates-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The pulse API from PostHog, for pulse.
  name: PostHog Pulse API
  slug: posthog-pulse-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The push_token_imports API from PostHog, for push_token_imports.
  name: PostHog Push Token Imports API
  slug: posthog-push-token-imports-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The quota_limits API from PostHog, for quota_limits.
  name: PostHog Quota Limits API
  slug: posthog-quota-limits-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The realtime_cohorts API from PostHog, for realtime_cohorts.
  name: PostHog Realtime Cohorts API
  slug: posthog-realtime-cohorts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The releases API from PostHog, for releases.
  name: PostHog Releases API
  slug: posthog-releases-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The reminders API from PostHog, for reminders.
  name: PostHog Reminders API
  slug: posthog-reminders-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The remove_blocked_members_and_enforce_verified_domains API from PostHog, for remove_blocked_members_and_enforce_verified_domains.
  name: PostHog Remove Blocked Members And Enforce Verified Domains API
  slug: posthog-remove-blocked-members-and-enforce-verified-domains-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The request_ai_access API from PostHog, for request_ai_access.
  name: PostHog Request AI Access API
  slug: posthog-request-ai-access-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The revoke_leaked_key API from PostHog, for revoke_leaked_key.
  name: PostHog Revoke Leaked Key API
  slug: posthog-revoke-leaked-key-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The role_external_references API from PostHog, for role_external_references.
  name: PostHog Role External References API
  slug: posthog-role-external-references-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The roles API from PostHog, for roles.
  name: PostHog Roles API
  slug: posthog-roles-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The sandbox-custom-images API from PostHog, for sandbox-custom-images.
  name: PostHog Sandbox Custom Images API
  slug: posthog-sandbox-custom-images-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The saved_query_column_annotations API from PostHog, for saved_query_column_annotations.
  name: PostHog Saved Query Column Annotations API
  slug: posthog-saved-query-column-annotations-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The scheduled_changes API from PostHog, for scheduled_changes.
  name: PostHog Scheduled Changes API
  slug: posthog-scheduled-changes-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The sdk_health API from PostHog, for sdk_health.
  name: PostHog SDK Health API
  slug: posthog-sdk-health-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The service_accounts API from PostHog, for service_accounts.
  name: PostHog Service Accounts API
  slug: posthog-service-accounts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The session_recording_playlists API from PostHog, for session_recording_playlists.
  name: PostHog Session Recording Playlists API
  slug: posthog-session-recording-playlists-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The session_recordings API from PostHog, for session_recordings.
  name: PostHog Session Recordings API
  slug: posthog-session-recordings-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The slack_app_settings API from PostHog, for slack_app_settings.
  name: PostHog Slack App Settings API
  slug: posthog-slack-app-settings-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The slack_app_workspace_setup API from PostHog, for slack_app_workspace_setup.
  name: PostHog Slack App Workspace Setup API
  slug: posthog-slack-app-workspace-setup-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The streamlit_apps API from PostHog, for streamlit_apps.
  name: PostHog Streamlit Apps API
  slug: posthog-streamlit-apps-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The subscriptions API from PostHog, for subscriptions.
  name: PostHog Subscriptions API
  slug: posthog-subscriptions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The task_activity API from PostHog, for task_activity.
  name: PostHog Task Activity API
  slug: posthog-task-activity-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The task_channels API from PostHog, for task_channels.
  name: PostHog Task Channels API
  slug: posthog-task-channels-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The task_mentions API from PostHog, for task_mentions.
  name: PostHog Task Mentions API
  slug: posthog-task-mentions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The teams API from PostHog, for teams.
  name: PostHog Teams API
  slug: posthog-teams-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The terminal_ai API from PostHog, for terminal_ai.
  name: PostHog Terminal AI API
  slug: posthog-terminal-ai-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The today API from PostHog, for today.
  name: PostHog Today API
  slug: posthog-today-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The tracing API from PostHog, for tracing.
  name: PostHog Tracing API
  slug: posthog-tracing-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The transactional_email API from PostHog, for transactional_email.
  name: PostHog Transactional Email API
  slug: posthog-transactional-email-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The turn_suggestions API from PostHog, for turn_suggestions.
  name: PostHog Turn Suggestions API
  slug: posthog-turn-suggestions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The ui_customization API from PostHog, for ui_customization.
  name: PostHog UI Customization API
  slug: posthog-ui-customization-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The user API from PostHog, for user.
  name: PostHog User API
  slug: posthog-user-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The user_customer_analytics_config API from PostHog, for user_customer_analytics_config.
  name: PostHog User Customer Analytics Config API
  slug: posthog-user-customer-analytics-config-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The user_facet_settings API from PostHog, for user_facet_settings.
  name: PostHog User Facet Settings API
  slug: posthog-user-facet-settings-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The user_home_settings API from PostHog, for user_home_settings.
  name: PostHog User Home Settings API
  slug: posthog-user-home-settings-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The vision API from PostHog, for vision.
  name: PostHog Vision API
  slug: posthog-vision-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_alerts API from PostHog, for warehouse_alerts.
  name: PostHog Warehouse Alerts API
  slug: posthog-warehouse-alerts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_column_annotations API from PostHog, for warehouse_column_annotations.
  name: PostHog Warehouse Column Annotations API
  slug: posthog-warehouse-column-annotations-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_column_statistics API from PostHog, for warehouse_column_statistics.
  name: PostHog Warehouse Column Statistics API
  slug: posthog-warehouse-column-statistics-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_expressions API from PostHog, for warehouse_expressions.
  name: PostHog Warehouse Expressions API
  slug: posthog-warehouse-expressions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_migrations API from PostHog, for warehouse_migrations.
  name: PostHog Warehouse Migrations API
  slug: posthog-warehouse-migrations-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_saved_queries API from PostHog, for warehouse_saved_queries.
  name: PostHog Warehouse Saved Queries API
  slug: posthog-warehouse-saved-queries-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_saved_query_folders API from PostHog, for warehouse_saved_query_folders.
  name: PostHog Warehouse Saved Query Folders API
  slug: posthog-warehouse-saved-query-folders-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The warehouse_suggestions API from PostHog, for warehouse_suggestions.
  name: PostHog Warehouse Suggestions API
  slug: posthog-warehouse-suggestions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The web_analytics_achievements API from PostHog, for web_analytics_achievements.
  name: PostHog Web Analytics Achievements API
  slug: posthog-web-analytics-achievements-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The web_analytics_bot_rules API from PostHog, for web_analytics_bot_rules.
  name: PostHog Web Analytics Bot Rules API
  slug: posthog-web-analytics-bot-rules-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The web_analytics_content_autopilot_opportunities API from PostHog, for web_analytics_content_autopilot_opportunities.
  name: PostHog Web Analytics Content Autopilot Opportunities API
  slug: posthog-web-analytics-content-autopilot-opportunities-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The web_analytics_content_autopilot_profiles API from PostHog, for web_analytics_content_autopilot_profiles.
  name: PostHog Web Analytics Content Autopilot Profiles API
  slug: posthog-web-analytics-content-autopilot-profiles-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The web_analytics_content_autopilot_proposals API from PostHog, for web_analytics_content_autopilot_proposals.
  name: PostHog Web Analytics Content Autopilot Proposals API
  slug: posthog-web-analytics-content-autopilot-proposals-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The web_analytics_content_autopilot_runs API from PostHog, for web_analytics_content_autopilot_runs.
  name: PostHog Web Analytics Content Autopilot Runs API
  slug: posthog-web-analytics-content-autopilot-runs-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The web_analytics_path_cleaning_suggestions API from PostHog, for web_analytics_path_cleaning_suggestions.
  name: PostHog Web Analytics Path Cleaning Suggestions API
  slug: posthog-web-analytics-path-cleaning-suggestions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The welcome API from PostHog, for welcome.
  name: PostHog Welcome API
  slug: posthog-welcome-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The wizard API from PostHog, for wizard.
  name: PostHog Wizard API
  slug: posthog-wizard-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workflow_data_suggestions API from PostHog, for workflow_data_suggestions.
  name: PostHog Workflow Data Suggestions API
  slug: posthog-workflow-data-suggestions-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workflow_email_drafts API from PostHog, for workflow_email_drafts.
  name: PostHog Workflow Email Drafts API
  slug: posthog-workflow-email-drafts-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workflow_email_sandbox API from PostHog, for workflow_email_sandbox.
  name: PostHog Workflow Email Sandbox API
  slug: posthog-workflow-email-sandbox-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workflow_imports API from PostHog, for workflow_imports.
  name: PostHog Workflow Imports API
  slug: posthog-workflow-imports-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workflow_people_imports API from PostHog, for workflow_people_imports.
  name: PostHog Workflow People Imports API
  slug: posthog-workflow-people-imports-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workflow_sending_rules API from PostHog, for workflow_sending_rules.
  name: PostHog Workflow Sending Rules API
  slug: posthog-workflow-sending-rules-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workflow_setup API from PostHog, for workflow_setup.
  name: PostHog Workflow Setup API
  slug: posthog-workflow-setup-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workload_trust_policies API from PostHog, for workload_trust_policies.
  name: PostHog Workload Trust Policies API
  slug: posthog-workload-trust-policies-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The workload_trust_policy_requests API from PostHog, for workload_trust_policy_requests.
  name: PostHog Workload Trust Policy Requests API
  slug: posthog-workload-trust-policy-requests-api
- baseURL: https://us.posthog.com
  baseurl_source: declared
  description: The Heat Maps API from PostHog, for heat maps.
  name: PostHog Heat Maps API
  phrasing_intents:
  - id: heatmaps_list
    intent: List heatmaps for a project
    question: Which heatmaps exist in my project?
  - id: heatmaps_events_retrieve
    intent: Get heatmap events for a project
    question: What events are recorded for heatmaps in a project?
  - id: environments_heatmaps_list
    intent: List heatmaps for an environment
    question: How do I list heatmaps for an environment?
  - id: environments_heatmaps_events_retrieve
    intent: Get heatmap events for an environment
    question: What events are recorded for heatmaps in an environment?
  phrasing_ops: 4
  slug: posthog-heat-maps-api
artifact_total: 2446
asyncapis:
- description: 'PostHog''s Customer Data Platform (CDP) exposes a webhook destination that sends event and person data from PostHog to any external HTTP endpoint in real time. The generic Webhook destination supports '
  name: PostHog Webhook Destinations
  slug: posthog-webhooks-asyncapi
collections:
- collection_type: postman
  name: PostHog actions API
  slug: postman-posthog-actions-api
- collection_type: postman
  name: PostHog actions activity_log API
  slug: postman-posthog-activity-log-api
- collection_type: postman
  name: PostHog actions activity_logs API
  slug: postman-posthog-activity-logs-api
- collection_type: postman
  name: PostHog actions advanced_activity_logs API
  slug: postman-posthog-advanced-activity-logs-api
- collection_type: postman
  name: PostHog actions alerts API
  slug: postman-posthog-alerts-api
- collection_type: postman
  name: PostHog actions annotations API
  slug: postman-posthog-annotations-api
- collection_type: postman
  name: PostHog actions approval_policies API
  slug: postman-posthog-approval-policies-api
- collection_type: postman
  name: PostHog actions batch_exports API
  slug: postman-posthog-batch-exports-api
- collection_type: postman
  name: PostHog actions cdp API
  slug: postman-posthog-cdp-api
- collection_type: postman
  name: PostHog actions change_requests API
  slug: postman-posthog-change-requests-api
- collection_type: postman
  name: PostHog actions code API
  slug: postman-posthog-code-api
- collection_type: postman
  name: PostHog actions code-invites API
  slug: postman-posthog-code-invites-api
- collection_type: postman
  name: PostHog actions cohorts API
  slug: postman-posthog-cohorts-api
- collection_type: postman
  name: PostHog actions comments API
  slug: postman-posthog-comments-api
- collection_type: postman
  name: PostHog actions conversations API
  slug: postman-posthog-conversations-api
- collection_type: postman
  name: PostHog actions core API
  slug: postman-posthog-core-api
- collection_type: postman
  name: PostHog actions customer_analytics API
  slug: postman-posthog-customer-analytics-api
- collection_type: postman
  name: PostHog actions customer_journeys API
  slug: postman-posthog-customer-journeys-api
- collection_type: postman
  name: PostHog actions customer_profile_configs API
  slug: postman-posthog-customer-profile-configs-api
- collection_type: postman
  name: PostHog actions dashboard_templates API
  slug: postman-posthog-dashboard-templates-api
- collection_type: postman
  name: PostHog actions dashboards API
  slug: postman-posthog-dashboards-api
- collection_type: postman
  name: PostHog actions data_color_themes API
  slug: postman-posthog-data-color-themes-api
- collection_type: postman
  name: PostHog actions data_modeling_jobs API
  slug: postman-posthog-data-modeling-jobs-api
- collection_type: postman
  name: PostHog actions data_warehouse API
  slug: postman-posthog-data-warehouse-api
- collection_type: postman
  name: PostHog actions dataset_items API
  slug: postman-posthog-dataset-items-api
- collection_type: postman
  name: PostHog actions datasets API
  slug: postman-posthog-datasets-api
- collection_type: postman
  name: PostHog actions desktop_recordings API
  slug: postman-posthog-desktop-recordings-api
- collection_type: postman
  name: PostHog actions domains API
  slug: postman-posthog-domains-api
- collection_type: postman
  name: PostHog actions early_access_feature API
  slug: postman-posthog-early-access-feature-api
- collection_type: postman
  name: PostHog actions early_access_features API
  slug: postman-posthog-early-access-features-api
- collection_type: postman
  name: PostHog actions elements API
  slug: postman-posthog-elements-api
- collection_type: postman
  name: PostHog actions endpoints API
  slug: postman-posthog-endpoints-api
- collection_type: postman
  name: PostHog actions environments API
  slug: postman-posthog-environments-api
- collection_type: postman
  name: PostHog actions error_tracking API
  slug: postman-posthog-error-tracking-api
- collection_type: postman
  name: PostHog actions evaluation_runs API
  slug: postman-posthog-evaluation-runs-api
- collection_type: postman
  name: PostHog actions evaluations API
  slug: postman-posthog-evaluations-api
- collection_type: postman
  name: PostHog actions event_definitions API
  slug: postman-posthog-event-definitions-api
- collection_type: postman
  name: PostHog actions event_filter API
  slug: postman-posthog-event-filter-api
- collection_type: postman
  name: PostHog actions event_schemas API
  slug: postman-posthog-event-schemas-api
- collection_type: postman
  name: PostHog actions events API
  slug: postman-posthog-events-api
- collection_type: postman
  name: PostHog actions experiment_holdouts API
  slug: postman-posthog-experiment-holdouts-api
- collection_type: postman
  name: PostHog actions experiment_saved_metrics API
  slug: postman-posthog-experiment-saved-metrics-api
- collection_type: postman
  name: PostHog actions experiments API
  slug: postman-posthog-experiments-api
- collection_type: postman
  name: PostHog actions exports API
  slug: postman-posthog-exports-api
- collection_type: postman
  name: PostHog actions external_data_schemas API
  slug: postman-posthog-external-data-schemas-api
- collection_type: postman
  name: PostHog actions external_data_sources API
  slug: postman-posthog-external-data-sources-api
- collection_type: postman
  name: PostHog actions feature_flags API
  slug: postman-posthog-feature-flags-api
- collection_type: postman
  name: PostHog actions file_system API
  slug: postman-posthog-file-system-api
- collection_type: postman
  name: PostHog actions file_system_shortcut API
  slug: postman-posthog-file-system-shortcut-api
- collection_type: postman
  name: PostHog actions flag_value API
  slug: postman-posthog-flag-value-api
- collection_type: postman
  name: PostHog actions groups API
  slug: postman-posthog-groups-api
- collection_type: postman
  name: PostHog actions groups_types API
  slug: postman-posthog-groups-types-api
- collection_type: postman
  name: PostHog actions health_issues API
  slug: postman-posthog-health-issues-api
- collection_type: postman
  name: PostHog actions heatmap_screenshots API
  slug: postman-posthog-heatmap-screenshots-api
- collection_type: postman
  name: PostHog actions heatmaps API
  slug: postman-posthog-heatmaps-api
- collection_type: postman
  name: PostHog actions hog_flows API
  slug: postman-posthog-hog-flows-api
- collection_type: postman
  name: PostHog actions hog_function_templates API
  slug: postman-posthog-hog-function-templates-api
- collection_type: postman
  name: PostHog actions hog_functions API
  slug: postman-posthog-hog-functions-api
- collection_type: postman
  name: PostHog actions insight_variables API
  slug: postman-posthog-insight-variables-api
- collection_type: postman
  name: PostHog actions insights API
  slug: postman-posthog-insights-api
- collection_type: postman
  name: PostHog actions integrations API
  slug: postman-posthog-integrations-api
- collection_type: postman
  name: PostHog actions invites API
  slug: postman-posthog-invites-api
- collection_type: postman
  name: PostHog actions js-snippet API
  slug: postman-posthog-js-snippet-api
- collection_type: postman
  name: PostHog actions legal_documents API
  slug: postman-posthog-legal-documents-api
- collection_type: postman
  name: PostHog actions lineage API
  slug: postman-posthog-lineage-api
- collection_type: postman
  name: PostHog actions live_debugger_breakpoints API
  slug: postman-posthog-live-debugger-breakpoints-api
- collection_type: postman
  name: PostHog actions LLM Analytics API
  slug: postman-posthog-llm-analytics-api
- collection_type: postman
  name: PostHog actions llm_prompts API
  slug: postman-posthog-llm-prompts-api
- collection_type: postman
  name: PostHog actions llm_skills API
  slug: postman-posthog-llm-skills-api
- collection_type: postman
  name: PostHog actions logs API
  slug: postman-posthog-logs-api
- collection_type: postman
  name: PostHog actions managed_viewsets API
  slug: postman-posthog-managed-viewsets-api
- collection_type: postman
  name: PostHog actions max API
  slug: postman-posthog-max-api
- collection_type: postman
  name: PostHog actions max_tools API
  slug: postman-posthog-max-tools-api
- collection_type: postman
  name: PostHog actions mcp_server_installations API
  slug: postman-posthog-mcp-server-installations-api
- collection_type: postman
  name: PostHog actions mcp_servers API
  slug: postman-posthog-mcp-servers-api
- collection_type: postman
  name: PostHog actions mcp_store API
  slug: postman-posthog-mcp-store-api
- collection_type: postman
  name: PostHog actions mcp_tools API
  slug: postman-posthog-mcp-tools-api
- collection_type: postman
  name: PostHog actions members API
  slug: postman-posthog-members-api
- collection_type: postman
  name: PostHog actions notebooks API
  slug: postman-posthog-notebooks-api
- collection_type: postman
  name: PostHog actions oauth_applications API
  slug: postman-posthog-oauth-applications-api
- collection_type: postman
  name: PostHog actions object_media_previews API
  slug: postman-posthog-object-media-previews-api
- collection_type: postman
  name: PostHog actions organizations API
  slug: postman-posthog-organizations-api
- collection_type: postman
  name: PostHog actions persisted_folder API
  slug: postman-posthog-persisted-folder-api
- collection_type: postman
  name: PostHog actions persons API
  slug: postman-posthog-persons-api
- collection_type: postman
  name: PostHog actions platform_features API
  slug: postman-posthog-platform-features-api
- collection_type: postman
  name: PostHog actions plugin_configs API
  slug: postman-posthog-plugin-configs-api
- collection_type: postman
  name: PostHog actions product_analytics API
  slug: postman-posthog-product-analytics-api
- collection_type: postman
  name: PostHog actions product_tours API
  slug: postman-posthog-product-tours-api
- collection_type: postman
  name: PostHog actions project_secret_api_keys API
  slug: postman-posthog-project-secret-api-keys-api
- collection_type: postman
  name: PostHog actions projects API
  slug: postman-posthog-projects-api
- collection_type: postman
  name: PostHog actions property_definitions API
  slug: postman-posthog-property-definitions-api
- collection_type: postman
  name: PostHog actions proxy_records API
  slug: postman-posthog-proxy-records-api
- collection_type: postman
  name: PostHog actions public_hog_function_templates API
  slug: postman-posthog-public-hog-function-templates-api
- collection_type: postman
  name: PostHog actions query API
  slug: postman-posthog-query-api
- collection_type: postman
  name: PostHog actions replay API
  slug: postman-posthog-replay-api
- collection_type: postman
  name: PostHog actions reverse_proxy API
  slug: postman-posthog-reverse-proxy-api
- collection_type: postman
  name: PostHog actions role_external_references API
  slug: postman-posthog-role-external-references-api
- collection_type: postman
  name: PostHog actions roles API
  slug: postman-posthog-roles-api
- collection_type: postman
  name: PostHog actions sandbox-environments API
  slug: postman-posthog-sandbox-environments-api
- collection_type: postman
  name: PostHog actions saved API
  slug: postman-posthog-saved-api
- collection_type: postman
  name: PostHog actions schema_property_groups API
  slug: postman-posthog-schema-property-groups-api
- collection_type: postman
  name: PostHog actions sdk_doctor API
  slug: postman-posthog-sdk-doctor-api
- collection_type: postman
  name: PostHog actions session_group_summaries API
  slug: postman-posthog-session-group-summaries-api
- collection_type: postman
  name: PostHog actions session_recording_playlists API
  slug: postman-posthog-session-recording-playlists-api
- collection_type: postman
  name: PostHog actions session_recordings API
  slug: postman-posthog-session-recordings-api
- collection_type: postman
  name: PostHog actions session_summaries API
  slug: postman-posthog-session-summaries-api
- collection_type: postman
  name: PostHog actions sessions API
  slug: postman-posthog-sessions-api
- collection_type: postman
  name: PostHog actions signals API
  slug: postman-posthog-signals-api
- collection_type: postman
  name: PostHog actions subscriptions API
  slug: postman-posthog-subscriptions-api
- collection_type: postman
  name: PostHog actions surveys API
  slug: postman-posthog-surveys-api
- collection_type: postman
  name: PostHog actions taggers API
  slug: postman-posthog-taggers-api
- collection_type: postman
  name: PostHog actions task-automations API
  slug: postman-posthog-task-automations-api
- collection_type: postman
  name: PostHog actions task-runs API
  slug: postman-posthog-task-runs-api
- collection_type: postman
  name: PostHog actions tasks API
  slug: postman-posthog-tasks-api
- collection_type: postman
  name: PostHog actions uploaded_media API
  slug: postman-posthog-uploaded-media-api
- collection_type: postman
  name: PostHog actions user_home_settings API
  slug: postman-posthog-user-home-settings-api
- collection_type: postman
  name: PostHog actions user_interviews API
  slug: postman-posthog-user-interviews-api
- collection_type: postman
  name: PostHog actions users API
  slug: postman-posthog-users-api
- collection_type: postman
  name: PostHog actions visual_review API
  slug: postman-posthog-visual-review-api
- collection_type: postman
  name: PostHog actions warehouse_dag API
  slug: postman-posthog-warehouse-dag-api
- collection_type: postman
  name: PostHog actions warehouse_model_paths API
  slug: postman-posthog-warehouse-model-paths-api
- collection_type: postman
  name: PostHog actions warehouse_saved_queries API
  slug: postman-posthog-warehouse-saved-queries-api
- collection_type: postman
  name: PostHog actions warehouse_saved_query_folders API
  slug: postman-posthog-warehouse-saved-query-folders-api
- collection_type: postman
  name: PostHog actions warehouse_tables API
  slug: postman-posthog-warehouse-tables-api
- collection_type: postman
  name: PostHog actions warehouse_view_link API
  slug: postman-posthog-warehouse-view-link-api
- collection_type: postman
  name: PostHog actions warehouse_view_links API
  slug: postman-posthog-warehouse-view-links-api
- collection_type: postman
  name: PostHog actions web_analytics API
  slug: postman-posthog-web-analytics-api
- collection_type: postman
  name: PostHog actions web_experiments API
  slug: postman-posthog-web-experiments-api
- collection_type: postman
  name: PostHog actions web_vitals API
  slug: postman-posthog-web-vitals-api
- collection_type: postman
  name: PostHog actions welcome API
  slug: postman-posthog-welcome-api
- collection_type: postman
  name: PostHog actions workflows API
  slug: postman-posthog-workflows-api
- collection_type: open
  name: PostHog actions API
  slug: open-posthog-actions-api
- collection_type: open
  name: PostHog actions activity_log API
  slug: open-posthog-activity-log-api
- collection_type: open
  name: PostHog actions activity_logs API
  slug: open-posthog-activity-logs-api
- collection_type: open
  name: PostHog actions advanced_activity_logs API
  slug: open-posthog-advanced-activity-logs-api
- collection_type: open
  name: PostHog actions alerts API
  slug: open-posthog-alerts-api
- collection_type: open
  name: PostHog actions annotations API
  slug: open-posthog-annotations-api
- collection_type: open
  name: PostHog actions approval_policies API
  slug: open-posthog-approval-policies-api
- collection_type: open
  name: PostHog actions batch_exports API
  slug: open-posthog-batch-exports-api
- collection_type: open
  name: PostHog actions cdp API
  slug: open-posthog-cdp-api
- collection_type: open
  name: PostHog actions change_requests API
  slug: open-posthog-change-requests-api
- collection_type: open
  name: PostHog actions code API
  slug: open-posthog-code-api
- collection_type: open
  name: PostHog actions code-invites API
  slug: open-posthog-code-invites-api
- collection_type: open
  name: PostHog actions cohorts API
  slug: open-posthog-cohorts-api
- collection_type: open
  name: PostHog actions comments API
  slug: open-posthog-comments-api
- collection_type: open
  name: PostHog actions conversations API
  slug: open-posthog-conversations-api
- collection_type: open
  name: PostHog actions core API
  slug: open-posthog-core-api
- collection_type: open
  name: PostHog actions customer_analytics API
  slug: open-posthog-customer-analytics-api
- collection_type: open
  name: PostHog actions customer_journeys API
  slug: open-posthog-customer-journeys-api
- collection_type: open
  name: PostHog actions customer_profile_configs API
  slug: open-posthog-customer-profile-configs-api
- collection_type: open
  name: PostHog actions dashboard_templates API
  slug: open-posthog-dashboard-templates-api
- collection_type: open
  name: PostHog actions dashboards API
  slug: open-posthog-dashboards-api
- collection_type: open
  name: PostHog actions data_color_themes API
  slug: open-posthog-data-color-themes-api
- collection_type: open
  name: PostHog actions data_modeling_jobs API
  slug: open-posthog-data-modeling-jobs-api
- collection_type: open
  name: PostHog actions data_warehouse API
  slug: open-posthog-data-warehouse-api
- collection_type: open
  name: PostHog actions dataset_items API
  slug: open-posthog-dataset-items-api
- collection_type: open
  name: PostHog actions datasets API
  slug: open-posthog-datasets-api
- collection_type: open
  name: PostHog actions desktop_recordings API
  slug: open-posthog-desktop-recordings-api
- collection_type: open
  name: PostHog actions domains API
  slug: open-posthog-domains-api
- collection_type: open
  name: PostHog actions early_access_feature API
  slug: open-posthog-early-access-feature-api
- collection_type: open
  name: PostHog actions early_access_features API
  slug: open-posthog-early-access-features-api
- collection_type: open
  name: PostHog actions elements API
  slug: open-posthog-elements-api
- collection_type: open
  name: PostHog actions endpoints API
  slug: open-posthog-endpoints-api
- collection_type: open
  name: PostHog actions environments API
  slug: open-posthog-environments-api
- collection_type: open
  name: PostHog actions error_tracking API
  slug: open-posthog-error-tracking-api
- collection_type: open
  name: PostHog actions evaluation_runs API
  slug: open-posthog-evaluation-runs-api
- collection_type: open
  name: PostHog actions evaluations API
  slug: open-posthog-evaluations-api
- collection_type: open
  name: PostHog actions event_definitions API
  slug: open-posthog-event-definitions-api
- collection_type: open
  name: PostHog actions event_filter API
  slug: open-posthog-event-filter-api
- collection_type: open
  name: PostHog actions event_schemas API
  slug: open-posthog-event-schemas-api
- collection_type: open
  name: PostHog actions events API
  slug: open-posthog-events-api
- collection_type: open
  name: PostHog actions experiment_holdouts API
  slug: open-posthog-experiment-holdouts-api
- collection_type: open
  name: PostHog actions experiment_saved_metrics API
  slug: open-posthog-experiment-saved-metrics-api
- collection_type: open
  name: PostHog actions experiments API
  slug: open-posthog-experiments-api
- collection_type: open
  name: PostHog actions exports API
  slug: open-posthog-exports-api
- collection_type: open
  name: PostHog actions external_data_schemas API
  slug: open-posthog-external-data-schemas-api
- collection_type: open
  name: PostHog actions external_data_sources API
  slug: open-posthog-external-data-sources-api
- collection_type: open
  name: PostHog actions feature_flags API
  slug: open-posthog-feature-flags-api
- collection_type: open
  name: PostHog actions file_system API
  slug: open-posthog-file-system-api
- collection_type: open
  name: PostHog actions file_system_shortcut API
  slug: open-posthog-file-system-shortcut-api
- collection_type: open
  name: PostHog actions flag_value API
  slug: open-posthog-flag-value-api
- collection_type: open
  name: PostHog actions groups API
  slug: open-posthog-groups-api
- collection_type: open
  name: PostHog actions groups_types API
  slug: open-posthog-groups-types-api
- collection_type: open
  name: PostHog actions health_issues API
  slug: open-posthog-health-issues-api
- collection_type: open
  name: PostHog actions heatmap_screenshots API
  slug: open-posthog-heatmap-screenshots-api
- collection_type: open
  name: PostHog actions heatmaps API
  slug: open-posthog-heatmaps-api
- collection_type: open
  name: PostHog actions hog_flows API
  slug: open-posthog-hog-flows-api
- collection_type: open
  name: PostHog actions hog_function_templates API
  slug: open-posthog-hog-function-templates-api
- collection_type: open
  name: PostHog actions hog_functions API
  slug: open-posthog-hog-functions-api
- collection_type: open
  name: PostHog actions insight_variables API
  slug: open-posthog-insight-variables-api
- collection_type: open
  name: PostHog actions insights API
  slug: open-posthog-insights-api
- collection_type: open
  name: PostHog actions integrations API
  slug: open-posthog-integrations-api
- collection_type: open
  name: PostHog actions invites API
  slug: open-posthog-invites-api
- collection_type: open
  name: PostHog actions js-snippet API
  slug: open-posthog-js-snippet-api
- collection_type: open
  name: PostHog actions legal_documents API
  slug: open-posthog-legal-documents-api
- collection_type: open
  name: PostHog actions lineage API
  slug: open-posthog-lineage-api
- collection_type: open
  name: PostHog actions live_debugger_breakpoints API
  slug: open-posthog-live-debugger-breakpoints-api
- collection_type: open
  name: PostHog actions LLM Analytics API
  slug: open-posthog-llm-analytics-api
- collection_type: open
  name: PostHog actions llm_prompts API
  slug: open-posthog-llm-prompts-api
- collection_type: open
  name: PostHog actions llm_skills API
  slug: open-posthog-llm-skills-api
- collection_type: open
  name: PostHog actions logs API
  slug: open-posthog-logs-api
- collection_type: open
  name: PostHog actions managed_viewsets API
  slug: open-posthog-managed-viewsets-api
- collection_type: open
  name: PostHog actions max API
  slug: open-posthog-max-api
- collection_type: open
  name: PostHog actions max_tools API
  slug: open-posthog-max-tools-api
- collection_type: open
  name: PostHog actions mcp_server_installations API
  slug: open-posthog-mcp-server-installations-api
- collection_type: open
  name: PostHog actions mcp_servers API
  slug: open-posthog-mcp-servers-api
- collection_type: open
  name: PostHog actions mcp_store API
  slug: open-posthog-mcp-store-api
- collection_type: open
  name: PostHog actions mcp_tools API
  slug: open-posthog-mcp-tools-api
- collection_type: open
  name: PostHog actions members API
  slug: open-posthog-members-api
- collection_type: open
  name: PostHog actions notebooks API
  slug: open-posthog-notebooks-api
- collection_type: open
  name: PostHog actions oauth_applications API
  slug: open-posthog-oauth-applications-api
- collection_type: open
  name: PostHog actions organizations API
  slug: open-posthog-organizations-api
- collection_type: open
  name: PostHog actions persisted_folder API
  slug: open-posthog-persisted-folder-api
- collection_type: open
  name: PostHog actions persons API
  slug: open-posthog-persons-api
- collection_type: open
  name: PostHog actions platform_features API
  slug: open-posthog-platform-features-api
- collection_type: open
  name: PostHog actions plugin_configs API
  slug: open-posthog-plugin-configs-api
- collection_type: open
  name: PostHog actions product_analytics API
  slug: open-posthog-product-analytics-api
- collection_type: open
  name: PostHog actions product_tours API
  slug: open-posthog-product-tours-api
- collection_type: open
  name: PostHog actions project_secret_api_keys API
  slug: open-posthog-project-secret-api-keys-api
- collection_type: open
  name: PostHog actions projects API
  slug: open-posthog-projects-api
- collection_type: open
  name: PostHog actions property_definitions API
  slug: open-posthog-property-definitions-api
- collection_type: open
  name: PostHog actions proxy_records API
  slug: open-posthog-proxy-records-api
- collection_type: open
  name: PostHog actions public_hog_function_templates API
  slug: open-posthog-public-hog-function-templates-api
- collection_type: open
  name: PostHog actions query API
  slug: open-posthog-query-api
- collection_type: open
  name: PostHog actions replay API
  slug: open-posthog-replay-api
- collection_type: open
  name: PostHog actions reverse_proxy API
  slug: open-posthog-reverse-proxy-api
- collection_type: open
  name: PostHog actions role_external_references API
  slug: open-posthog-role-external-references-api
- collection_type: open
  name: PostHog actions roles API
  slug: open-posthog-roles-api
- collection_type: open
  name: PostHog actions sandbox-environments API
  slug: open-posthog-sandbox-environments-api
- collection_type: open
  name: PostHog actions saved API
  slug: open-posthog-saved-api
- collection_type: open
  name: PostHog actions schema_property_groups API
  slug: open-posthog-schema-property-groups-api
- collection_type: open
  name: PostHog actions sdk_doctor API
  slug: open-posthog-sdk-doctor-api
- collection_type: open
  name: PostHog actions session_group_summaries API
  slug: open-posthog-session-group-summaries-api
- collection_type: open
  name: PostHog actions session_recording_playlists API
  slug: open-posthog-session-recording-playlists-api
- collection_type: open
  name: PostHog actions session_recordings API
  slug: open-posthog-session-recordings-api
- collection_type: open
  name: PostHog actions session_summaries API
  slug: open-posthog-session-summaries-api
- collection_type: open
  name: PostHog actions sessions API
  slug: open-posthog-sessions-api
- collection_type: open
  name: PostHog actions signals API
  slug: open-posthog-signals-api
- collection_type: open
  name: PostHog actions subscriptions API
  slug: open-posthog-subscriptions-api
- collection_type: open
  name: PostHog actions surveys API
  slug: open-posthog-surveys-api
- collection_type: open
  name: PostHog actions taggers API
  slug: open-posthog-taggers-api
- collection_type: open
  name: PostHog actions task-automations API
  slug: open-posthog-task-automations-api
- collection_type: open
  name: PostHog actions task-runs API
  slug: open-posthog-task-runs-api
- collection_type: open
  name: PostHog actions tasks API
  slug: open-posthog-tasks-api
- collection_type: open
  name: PostHog actions uploaded_media API
  slug: open-posthog-uploaded-media-api
- collection_type: open
  name: PostHog actions user_home_settings API
  slug: open-posthog-user-home-settings-api
- collection_type: open
  name: PostHog actions user_interviews API
  slug: open-posthog-user-interviews-api
- collection_type: open
  name: PostHog actions users API
  slug: open-posthog-users-api
- collection_type: open
  name: PostHog actions warehouse_dag API
  slug: open-posthog-warehouse-dag-api
- collection_type: open
  name: PostHog actions warehouse_model_paths API
  slug: open-posthog-warehouse-model-paths-api
- collection_type: open
  name: PostHog actions warehouse_saved_queries API
  slug: open-posthog-warehouse-saved-queries-api
- collection_type: open
  name: PostHog actions warehouse_saved_query_folders API
  slug: open-posthog-warehouse-saved-query-folders-api
- collection_type: open
  name: PostHog actions warehouse_tables API
  slug: open-posthog-warehouse-tables-api
- collection_type: open
  name: PostHog actions warehouse_view_link API
  slug: open-posthog-warehouse-view-link-api
- collection_type: open
  name: PostHog actions warehouse_view_links API
  slug: open-posthog-warehouse-view-links-api
- collection_type: open
  name: PostHog actions web_analytics API
  slug: open-posthog-web-analytics-api
- collection_type: open
  name: PostHog actions web_experiments API
  slug: open-posthog-web-experiments-api
- collection_type: open
  name: PostHog actions web_vitals API
  slug: open-posthog-web-vitals-api
- collection_type: open
  name: PostHog actions welcome API
  slug: open-posthog-welcome-api
- collection_type: open
  name: PostHog actions workflows API
  slug: open-posthog-workflows-api
- collection_type: open
  name: PostHog API
  slug: open-posthog
common:
- group: design
  href: https://artifacts.apis.io/posthog/rules/posthog-rules.yml
  title: ''
  type: Spectral
  url: rules/posthog-rules.yml
- group: design
  href: https://artifacts.apis.io/posthog/rules/posthog-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/posthog-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/posthog/rules/posthog-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/posthog-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/posthog/json-ld/posthog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/posthog-context.jsonld
- group: design
  href: https://artifacts.apis.io/posthog/vocabulary/posthog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/posthog-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/posthog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/posthog/asyncapi/posthog-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/posthog-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/posthog/data-model/posthog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/posthog-data-model.yml
- group: build
  href: https://artifacts.apis.io/posthog/cli/posthog-cli.yml
  title: ''
  type: CLI
  url: cli/posthog-cli.yml
- group: design
  href: https://artifacts.apis.io/posthog/conventions/posthog-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/posthog-conventions.yml
- group: design
  href: https://artifacts.apis.io/posthog/conventions/posthog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/posthog-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.posthog.com/
- group: design
  href: https://artifacts.apis.io/posthog/errors/posthog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/posthog-problem-types.yml
- group: design
  href: https://artifacts.apis.io/posthog/conformance/posthog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/posthog-conformance.yml
- group: other
  href: https://artifacts.apis.io/posthog/overlays/posthog-actions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/posthog-actions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/posthog/llms/posthog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posthog-llms.txt
- group: agent
  href: https://artifacts.apis.io/posthog/mcp/posthog-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/posthog-mcp.yml
- group: agent
  href: https://artifacts.apis.io/posthog/well-known/posthog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/posthog-well-known.yml
- group: other
  href: https://artifacts.apis.io/posthog/hosts/posthog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/posthog-hosts.yml
- group: build
  href: https://artifacts.apis.io/posthog/integrations/posthog-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/posthog-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/posthog/vendors/posthog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/posthog-vendors.yml
- group: build
  href: https://artifacts.apis.io/posthog/packages/posthog-packages.yml
  title: ''
  type: Packages
  url: packages/posthog-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://posthog.com/teams/security
- group: operate
  title: ''
  type: Roadmap
  url: https://posthog.com/handbook/engineering/posthog-com/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://posthog.com/handbook/marketing/press
- group: other
  title: ''
  type: Leadership
  url: https://posthog.com/handbook/company/management
- group: commercial
  href: https://artifacts.apis.io/posthog/plans/posthog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/posthog-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/posthog/rate-limits/posthog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/posthog-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/posthog/finops/posthog-finops.yml
  title: ''
  type: FinOps
  url: finops/posthog-finops.yml
- group: other
  href: https://artifacts.apis.io/posthog/capabilities/posthog-capability-edges.yml
  title: PostHog Business Capability Map
  type: CapabilityMap
  url: capabilities/posthog-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/posthog/overview
- group: agent
  href: https://artifacts.apis.io/posthog/agentic-access/posthog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/posthog-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/posthog/security/posthog-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/posthog-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/posthog/security/posthog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/posthog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/posthog/security/posthog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posthog-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/posthog/authentication/posthog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/posthog-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/posthog
- group: company
  title: ''
  type: Website
  url: https://posthog.com
- group: docs
  title: ''
  type: Documentation
  url: https://posthog.com/docs
- group: docs
  title: ''
  type: APIDocumentation
  url: https://posthog.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://posthog.com/docs/getting-started/install
- group: company
  title: ''
  type: Blog
  url: https://posthog.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://posthog.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PostHog/posthog
- group: start
  title: ''
  type: Login
  url: https://app.posthog.com/login
- group: start
  title: ''
  type: Signup
  url: https://app.posthog.com/signup
- group: operate
  title: ''
  type: Support
  url: https://posthog.com/questions
- group: operate
  title: ''
  type: ChangeLog
  url: https://posthog.com/changelog
- group: build
  title: ''
  type: SDKs
  url: https://posthog.com/docs/libraries
- group: other
  title: ''
  type: SelfHosted
  url: https://posthog.com/docs/self-host
- group: operate
  title: ''
  type: StatusPage
  url: https://status.posthog.com
- group: operate
  title: ''
  type: Slack
  url: https://posthog.com/slack
- group: commercial
  title: ''
  type: TermsOfService
  url: https://posthog.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://posthog.com/privacy
- group: agent
  title: ''
  type: LlmsText
  url: https://posthog.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/posthog/terms/posthog-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/posthog-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/posthog/privacy/posthog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/posthog-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/posthog/eligibility/posthog-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/posthog-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/posthog/ai-preferences/posthog-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/posthog-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/posthog/data-license/posthog-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/posthog-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/community-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/mcp-skill-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/codex-share-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/posthog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/context-mill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/hedge
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/posthog/artifacts
coverage:
  checked: '2026-12-10'
  detail: OpenAPI spec was only accessible via a JavaScript-rendered page, requiring rendering to retrieve.
  evidence:
  - status: 200
    url: https://posthog.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-26'
description: PostHog is an open source product analytics platform that provides event tracking, session recording, feature flags, A/B testing, and user surveys in a single platform. It can be self-hosted or used as a cloud service, giving teams full control over their product data while providing comprehensive tools for understanding and improving user experiences.
examples:
- key_count: 6
  name: PostHog Llm Analytics Evaluation Summary Create Example
  slug: posthog-llm-analytics-evaluation-summary-create-example
- key_count: 6
  name: PostHog Llm Analytics Summarization Create Example
  slug: posthog-llm-analytics-summarization-create-example
- key_count: 6
  name: PostHog Llm Analytics Text Repr Create Example
  slug: posthog-llm-analytics-text-repr-create-example
features:
- 'Product Analytics: 1M events free, tiered $0.0000500-$0.0000090 per event'
- 'Session Replay: 5K replays free, tiered $0.005-$0.0015 per replay'
- 'Feature Flags + Experiments: 1M requests free, tiered down to $0.00001'
- 'Enterprise: SAML/RBAC/audit logs as add-on'
- Open-source self-hosted alternative (PostHog Cloud or self-host)
- Capture API for events from web/mobile/server
- HogQL (SQL-style query language)
- Decide API for flag evaluation
- 'Public API: 240 req/min/user'
- Auto-capture for click/page-view tracking
- Webhooks for actions and cohort changes
- Personal API keys + project keys
- 'SDK ecosystem: JS, React, mobile, server (10+)'
- Surveys, A/B tests, multivariate experiments
- Data warehouse integration (BigQuery, Snowflake, Redshift)
- EU + US data residency
finops:
- has_sources: true
  method: derived
  name: PostHog Finops
  primary_unit: gb-month
  service_category: ''
  slug: posthog-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/posthog.png
json_schemas:
- name: AccessMethodEnum
  property_count: 0
  slug: posthog-accessmethodenum
- name: ActionReference
  property_count: 6
  slug: posthog-action-reference
- name: Action
  property_count: 19
  slug: posthog-action
- name: ActionConversionGoal
  property_count: 1
  slug: posthog-actionconversiongoal
- name: ActionEnum
  property_count: 0
  slug: posthog-actionenum
- name: ActionReference
  property_count: 6
  slug: posthog-actionreference
- name: ActionsNode
  property_count: 16
  slug: posthog-actionsnode
- name: ActionsPie
  property_count: 2
  slug: posthog-actionspie
- name: ActionStepJSON
  property_count: 11
  slug: posthog-actionstepjson
- name: ActionStepMatchingEnum
  property_count: 0
  slug: posthog-actionstepmatchingenum
- name: ActionStepPropertyFilter
  property_count: 0
  slug: posthog-actionsteppropertyfilter
- name: ActiveBreakpointsResponse
  property_count: 1
  slug: posthog-active-breakpoints-response
- name: ActiveBreakpoint
  property_count: 6
  slug: posthog-activebreakpoint
- name: ActiveBreakpointsResponse
  property_count: 1
  slug: posthog-activebreakpointsresponse
- name: ActivityLog
  property_count: 12
  slug: posthog-activity-log
- name: ActivityLog
  property_count: 12
  slug: posthog-activitylog
- name: ActivityLogEntry
  property_count: 7
  slug: posthog-activitylogentry
- name: ActivityLogPaginatedResponse
  property_count: 4
  slug: posthog-activitylogpaginatedresponse
- name: ActorsPropertyTaxonomyQuery
  property_count: 8
  slug: posthog-actorspropertytaxonomyquery
- name: ActorsPropertyTaxonomyQueryResponse
  property_count: 7
  slug: posthog-actorspropertytaxonomyqueryresponse
- name: ActorsPropertyTaxonomyResponse
  property_count: 2
  slug: posthog-actorspropertytaxonomyresponse
- name: ActorsQuery
  property_count: 13
  slug: posthog-actorsquery
- name: ActorsQueryResponse
  property_count: 13
  slug: posthog-actorsqueryresponse
- name: AddSnapshotsInput
  property_count: 2
  slug: posthog-addsnapshotsinput
- name: AddSnapshotsResult
  property_count: 2
  slug: posthog-addsnapshotsresult
- name: AEOBrandDetail
  property_count: 17
  slug: posthog-aeobrand-detail
- name: AEOPromptCheck
  property_count: 22
  slug: posthog-aeoprompt-check
- name: AEOPromptSetOverview
  property_count: 21
  slug: posthog-aeoprompt-set-overview
- name: AEOPromptSetRankings
  property_count: 14
  slug: posthog-aeoprompt-set-rankings
- name: AEOSetupContext
  property_count: 15
  slug: posthog-aeosetup-context
- name: AgentModeEnum
  property_count: 0
  slug: posthog-agentmodeenum
- name: AggregationAxisFormat
  property_count: 0
  slug: posthog-aggregationaxisformat
- name: AggregationPropertyType
  property_count: 0
  slug: posthog-aggregationpropertytype
- name: AggregationType
  property_count: 0
  slug: posthog-aggregationtype
- name: AIEventType
  property_count: 0
  slug: posthog-aieventtype
- name: Alert
  property_count: 25
  slug: posthog-alert
- name: AlertSimulateResponse
  property_count: 10
  slug: posthog-alert-simulate-response
- name: AlertSimulate
  property_count: 4
  slug: posthog-alert-simulate
- name: AlertCheck
  property_count: 16
  slug: posthog-alertcheck
- name: AlertCheckStateEnum
  property_count: 0
  slug: posthog-alertcheckstateenum
- name: AlertCondition
  property_count: 1
  slug: posthog-alertcondition
- name: AlertConditionType
  property_count: 0
  slug: posthog-alertconditiontype
- name: AlertScheduleRestriction
  property_count: 1
  slug: posthog-alertschedulerestriction
- name: AlertScheduleRestrictionWindow
  property_count: 2
  slug: posthog-alertschedulerestrictionwindow
- name: AlertSimulate
  property_count: 4
  slug: posthog-alertsimulate
- name: AlertSimulateResponse
  property_count: 10
  slug: posthog-alertsimulateresponse
- name: Annotation
  property_count: 15
  slug: posthog-annotation
- name: AnnotationScopeEnum
  property_count: 0
  slug: posthog-annotationscopeenum
- name: AppMetricsResponse
  property_count: 2
  slug: posthog-app-metrics-response
- name: AppMetricsTotalsResponse
  property_count: 1
  slug: posthog-app-metrics-totals-response
- name: AppendSegments
  property_count: 1
  slug: posthog-append-segments
- name: AppendSegments
  property_count: 1
  slug: posthog-appendsegments
- name: AppMetricSeries
  property_count: 2
  slug: posthog-appmetricseries
- name: AppMetricsResponse
  property_count: 2
  slug: posthog-appmetricsresponse
- name: AppMetricsTotalsResponse
  property_count: 1
  slug: posthog-appmetricstotalsresponse
- name: ApprovalPolicy
  property_count: 12
  slug: posthog-approval-policy
- name: ApprovalPolicy
  property_count: 12
  slug: posthog-approvalpolicy
- name: ApproveRunRequestInput
  property_count: 3
  slug: posthog-approverunrequestinput
- name: ApproveSnapshotInput
  property_count: 2
  slug: posthog-approvesnapshotinput
- name: ArrayPropertyFilter
  property_count: 4
  slug: posthog-arraypropertyfilter
- name: ArrayPropertyFilterOperatorEnum
  property_count: 0
  slug: posthog-arraypropertyfilteroperatorenum
- name: Artifact
  property_count: 5
  slug: posthog-artifact
- name: AssigneeTypeEnum
  property_count: 0
  slug: posthog-assigneetypeenum
- name: AsyncDeletionStatus
  property_count: 4
  slug: posthog-asyncdeletionstatus
- name: AttributionModeEnum
  property_count: 0
  slug: posthog-attributionmodeenum
- name: AutoApproveResult
  property_count: 2
  slug: posthog-autoapproveresult
- name: AutocompleteCompletionItem
  property_count: 5
  slug: posthog-autocompletecompletionitem
- name: AutocompleteCompletionItemKind
  property_count: 0
  slug: posthog-autocompletecompletionitemkind
- name: AutostartPriorityEnum
  property_count: 0
  slug: posthog-autostartpriorityenum
- name: AvailableFiltersResponse
  property_count: 2
  slug: posthog-availablefiltersresponse
- name: AvailableSetupTaskIdsEnum
  property_count: 0
  slug: posthog-availablesetuptaskidsenum
- name: BaseCurrencyEnum
  property_count: 0
  slug: posthog-basecurrencyenum
- name: BaselineEntry
  property_count: 12
  slug: posthog-baselineentry
- name: BaselineOverview
  property_count: 4
  slug: posthog-baselineoverview
- name: BaselineSparklineDay
  property_count: 4
  slug: posthog-baselinesparklineday
- name: BaselineTotals
  property_count: 5
  slug: posthog-baselinetotals
- name: BaseMathType
  property_count: 0
  slug: posthog-basemathtype
- name: BatchExportBackfill
  property_count: 12
  slug: posthog-batch-export-backfill
- name: BatchExportRun
  property_count: 15
  slug: posthog-batch-export-run
- name: BatchExport
  property_count: 19
  slug: posthog-batch-export
- name: BatchCheckRequest
  property_count: 3
  slug: posthog-batchcheckrequest
- name: BatchCheckResponse
  property_count: 1
  slug: posthog-batchcheckresponse
- name: BatchExport
  property_count: 19
  slug: posthog-batchexport
- name: BatchExportBackfill
  property_count: 12
  slug: posthog-batchexportbackfill
- name: BatchExportBackfillStatusEnum
  property_count: 0
  slug: posthog-batchexportbackfillstatusenum
- name: BatchExportDestination
  property_count: 4
  slug: posthog-batchexportdestination
- name: BatchExportDestinationTypeEnum
  property_count: 0
  slug: posthog-batchexportdestinationtypeenum
- name: BatchExportRun
  property_count: 15
  slug: posthog-batchexportrun
- name: BatchExportRunStatusEnum
  property_count: 0
  slug: posthog-batchexportrunstatusenum
- name: BehavioralFilter
  property_count: 21
  slug: posthog-behavioralfilter
- name: BiasRisk
  property_count: 1
  slug: posthog-biasrisk
- name: BlankEnum
  property_count: 0
  slug: posthog-blankenum
- name: BlastRadius
  property_count: 2
  slug: posthog-blastradius
- name: BlastRadiusRequest
  property_count: 2
  slug: posthog-blastradiusrequest
- name: BooleanScoreDefinitionConfig
  property_count: 2
  slug: posthog-booleanscoredefinitionconfig
- name: BounceRatePageViewMode
  property_count: 0
  slug: posthog-bounceratepageviewmode
- name: BoxPlotDatum
  property_count: 10
  slug: posthog-boxplotdatum
- name: Breakdown
  property_count: 5
  slug: posthog-breakdown
- name: BreakdownAttributionType
  property_count: 0
  slug: posthog-breakdownattributiontype
- name: BreakdownFilter
  property_count: 9
  slug: posthog-breakdownfilter
- name: BreakdownItem
  property_count: 2
  slug: posthog-breakdownitem
- name: BreakdownSimulationResult
  property_count: 9
  slug: posthog-breakdownsimulationresult
- name: BreakdownType
  property_count: 0
  slug: posthog-breakdowntype
- name: BreakdownValue
  property_count: 2
  slug: posthog-breakdownvalue
- name: BreakpointHitsResponse
  property_count: 3
  slug: posthog-breakpoint-hits-response
- name: BreakpointHit
  property_count: 8
  slug: posthog-breakpointhit
- name: BreakpointHitsResponse
  property_count: 3
  slug: posthog-breakpointhitsresponse
- name: BucketingIdentifierEnum
  property_count: 0
  slug: posthog-bucketingidentifierenum
- name: BulkUpdateTagsRequest
  property_count: 3
  slug: posthog-bulk-update-tags-request
- name: BulkUpdateTagsResponse
  property_count: 2
  slug: posthog-bulk-update-tags-response
- name: BulkUpdateTagsError
  property_count: 2
  slug: posthog-bulkupdatetagserror
- name: BulkUpdateTagsItem
  property_count: 2
  slug: posthog-bulkupdatetagsitem
- name: BulkUpdateTagsRequest
  property_count: 3
  slug: posthog-bulkupdatetagsrequest
- name: BulkUpdateTagsResponse
  property_count: 2
  slug: posthog-bulkupdatetagsresponse
- name: BusinessModelEnum
  property_count: 0
  slug: posthog-businessmodelenum
- name: ByweekdayEnum
  property_count: 0
  slug: posthog-byweekdayenum
- name: CachedSummary
  property_count: 3
  slug: posthog-cachedsummary
- name: CalculationIntervalEnum
  property_count: 0
  slug: posthog-calculationintervalenum
- name: CalendarHeatmapFilter
  property_count: 1
  slug: posthog-calendarheatmapfilter
- name: CalendarHeatmapMathType
  property_count: 0
  slug: posthog-calendarheatmapmathtype
- name: CalendarHeatmapQuery
  property_count: 15
  slug: posthog-calendarheatmapquery
- name: CalendarHeatmapResponse
  property_count: 8
  slug: posthog-calendarheatmapresponse
- name: CapabilityState
  property_count: 4
  slug: posthog-capabilitystate
- name: CapabilityStateStateEnum
  property_count: 0
  slug: posthog-capabilitystatestateenum
- name: CategoricalScoreDefinitionConfig
  property_count: 4
  slug: posthog-categoricalscoredefinitionconfig
- name: CategoricalScoreOption
  property_count: 2
  slug: posthog-categoricalscoreoption
- name: CategoryEnum
  property_count: 0
  slug: posthog-categoryenum
- name: CdcTableModeEnum
  property_count: 0
  slug: posthog-cdctablemodeenum
- name: ChangeRequest
  property_count: 25
  slug: posthog-change-request
- name: Change
  property_count: 5
  slug: posthog-change
- name: ChangeRequest
  property_count: 25
  slug: posthog-changerequest
- name: ChangeRequestStateEnum
  property_count: 0
  slug: posthog-changerequeststateenum
- name: ChannelDetailEnum
  property_count: 0
  slug: posthog-channeldetailenum
- name: ChannelSourceEnum
  property_count: 0
  slug: posthog-channelsourceenum
- name: ChartAxis
  property_count: 2
  slug: posthog-chartaxis
- name: ChartDisplayType
  property_count: 0
  slug: posthog-chartdisplaytype
- name: ChartSettings
  property_count: 17
  slug: posthog-chartsettings
- name: ChartSettingsDisplay
  property_count: 5
  slug: posthog-chartsettingsdisplay
- name: ChartSettingsFormatting
  property_count: 4
  slug: posthog-chartsettingsformatting
- name: CheckDatabaseNameResponse
  property_count: 2
  slug: posthog-checkdatabasenameresponse
- name: ClaudeRuntimeAdapterEnum
  property_count: 0
  slug: posthog-clauderuntimeadapterenum
- name: ClaudeTaskRunCreateSchema
  property_count: 14
  slug: posthog-claudetaskruncreateschema
- name: ClaudeTaskRunCreateSchemaInitialPermissionModeEnum
  property_count: 0
  slug: posthog-claudetaskruncreateschemainitialpermissionmodeenum
- name: ClickhouseEvent
  property_count: 8
  slug: posthog-clickhouseevent
- name: ClickhouseQueryProgress
  property_count: 5
  slug: posthog-clickhousequeryprogress
- name: ClusteringJob
  property_count: 7
  slug: posthog-clusteringjob
- name: ClusteringJobAnalysisLevelEnum
  property_count: 0
  slug: posthog-clusteringjobanalysislevelenum
- name: CodeInviteRedeemRequest
  property_count: 1
  slug: posthog-code-invite-redeem-request
- name: CodeInviteRedeemRequest
  property_count: 1
  slug: posthog-codeinviteredeemrequest
- name: CodexRuntimeAdapterEnum
  property_count: 0
  slug: posthog-codexruntimeadapterenum
- name: CodexTaskRunCreateSchema
  property_count: 14
  slug: posthog-codextaskruncreateschema
- name: CodexTaskRunCreateSchemaInitialPermissionModeEnum
  property_count: 0
  slug: posthog-codextaskruncreateschemainitialpermissionmodeenum
- name: Cohort
  property_count: 22
  slug: posthog-cohort
- name: CohortFilter
  property_count: 7
  slug: posthog-cohortfilter
- name: CohortFilterGroup
  property_count: 2
  slug: posthog-cohortfiltergroup
- name: CohortFilters
  property_count: 1
  slug: posthog-cohortfilters
- name: CohortPersonResult
  property_count: 11
  slug: posthog-cohortpersonresult
- name: CohortPersonResultTypeEnum
  property_count: 0
  slug: posthog-cohortpersonresulttypeenum
- name: CohortPersonsResponse
  property_count: 3
  slug: posthog-cohortpersonsresponse
- name: CohortPropertyFilter
  property_count: 6
  slug: posthog-cohortpropertyfilter
- name: CohortTypeEnum
  property_count: 0
  slug: posthog-cohorttypeenum
- name: ColorMode
  property_count: 0
  slug: posthog-colormode
- name: Comment
  property_count: 13
  slug: posthog-comment
- name: Compare
  property_count: 0
  slug: posthog-compare
- name: CompareFilter
  property_count: 2
  slug: posthog-comparefilter
- name: CompareItem
  property_count: 2
  slug: posthog-compareitem
- name: ConclusionEnum
  property_count: 0
  slug: posthog-conclusionenum
- name: ConditionalFormattingRule
  property_count: 7
  slug: posthog-conditionalformattingrule
- name: ConnectionTokenResponse
  property_count: 1
  slug: posthog-connectiontokenresponse
- name: ContentAutopilotOpportunity
  property_count: 16
  slug: posthog-content-autopilot-opportunity
- name: ContentEncodingEnum
  property_count: 0
  slug: posthog-contentencodingenum
- name: Conversation
  property_count: 15
  slug: posthog-conversation
- name: ConversationMinimal
  property_count: 10
  slug: posthog-conversationminimal
- name: ConversationStatus
  property_count: 0
  slug: posthog-conversationstatus
- name: ConversationType
  property_count: 0
  slug: posthog-conversationtype
- name: ConversionGoalFilter1
  property_count: 21
  slug: posthog-conversiongoalfilter1
- name: ConversionGoalFilter2
  property_count: 19
  slug: posthog-conversiongoalfilter2
- name: ConversionGoalFilter3
  property_count: 24
  slug: posthog-conversiongoalfilter3
- name: CookielessServerHashModeEnum
  property_count: 0
  slug: posthog-cookielessserverhashmodeenum
- name: COPODDetectorConfig
  property_count: 4
  slug: posthog-copoddetectorconfig
- name: CopyExperimentToProject
  property_count: 3
  slug: posthog-copy-experiment-to-project
- name: CopyDashboardTemplate
  property_count: 1
  slug: posthog-copydashboardtemplate
- name: CopyDashboardTileRequest
  property_count: 2
  slug: posthog-copydashboardtilerequest
- name: CopyExperimentToProject
  property_count: 3
  slug: posthog-copyexperimenttoproject
- name: CorrelationType
  property_count: 0
  slug: posthog-correlationtype
- name: CountPerActorMathType
  property_count: 0
  slug: posthog-countperactormathtype
- name: CreateRecordingRequest
  property_count: 1
  slug: posthog-create-recording-request
- name: CreateRecordingResponse
  property_count: 26
  slug: posthog-create-recording-response
- name: CreateTableFromFile
  property_count: 4
  slug: posthog-create-table-from-file
- name: CreateTableFromUpload
  property_count: 5
  slug: posthog-create-table-from-upload
- name: CreatedViaEnum
  property_count: 0
  slug: posthog-createdviaenum
- name: CreateGroup
  property_count: 3
  slug: posthog-creategroup
- name: CreateLegalDocument
  property_count: 4
  slug: posthog-createlegaldocument
- name: CreateRecordingRequest
  property_count: 1
  slug: posthog-createrecordingrequest
- name: CreateRecordingRequestPlatformEnum
  property_count: 0
  slug: posthog-createrecordingrequestplatformenum
- name: CreateRecordingResponse
  property_count: 26
  slug: posthog-createrecordingresponse
- name: CreateRepoInput
  property_count: 2
  slug: posthog-createrepoinput
- name: CreateRunInput
  property_count: 11
  slug: posthog-createruninput
- name: CreateRunResult
  property_count: 2
  slug: posthog-createrunresult
- name: CreationModeEnum
  property_count: 0
  slug: posthog-creationmodeenum
- name: CreationTypeEnum
  property_count: 0
  slug: posthog-creationtypeenum
- name: Credential
  property_count: 5
  slug: posthog-credential
- name: CurrencyCode
  property_count: 0
  slug: posthog-currencycode
- name: CustomChannelCondition
  property_count: 4
  slug: posthog-customchannelcondition
- name: CustomChannelField
  property_count: 0
  slug: posthog-customchannelfield
- name: CustomChannelOperator
  property_count: 0
  slug: posthog-customchanneloperator
- name: CustomChannelRule
  property_count: 4
  slug: posthog-customchannelrule
- name: CustomerJourney
  property_count: 7
  slug: posthog-customer-journey
- name: CustomerProfileConfig
  property_count: 6
  slug: posthog-customer-profile-config
- name: CustomerJourney
  property_count: 7
  slug: posthog-customerjourney
- name: CustomerProfileConfig
  property_count: 6
  slug: posthog-customerprofileconfig
- name: CustomerProfileConfigScopeEnum
  property_count: 0
  slug: posthog-customerprofileconfigscopeenum
- name: CustomEventConversionGoal
  property_count: 1
  slug: posthog-customeventconversiongoal
- name: DashboardCollaborator
  property_count: 7
  slug: posthog-dashboard-collaborator
- name: Dashboard
  property_count: 31
  slug: posthog-dashboard
- name: DashboardBasic
  property_count: 19
  slug: posthog-dashboardbasic
- name: DashboardCollaborator
  property_count: 7
  slug: posthog-dashboardcollaborator
- name: DashboardFilter
  property_count: 5
  slug: posthog-dashboardfilter
- name: DashboardTemplate
  property_count: 15
  slug: posthog-dashboardtemplate
- name: DashboardTemplateScopeEnum
  property_count: 0
  slug: posthog-dashboardtemplatescopeenum
- name: DashboardTileBasic
  property_count: 3
  slug: posthog-dashboardtilebasic
- name: DashboardTileResult
  property_count: 2
  slug: posthog-dashboardtileresult
- name: DataColorTheme
  property_count: 6
  slug: posthog-data-color-theme
- name: DataWarehouseManagedViewSetResponse
  property_count: 2
  slug: posthog-data-warehouse-managed-view-set-response
- name: DataWarehouseManagedViewSet
  property_count: 1
  slug: posthog-data-warehouse-managed-view-set
- name: DataWarehouseManagedViewSetUpdateResponse
  property_count: 2
  slug: posthog-data-warehouse-managed-view-set-update-response
- name: DataWarehouseModelPath
  property_count: 8
  slug: posthog-data-warehouse-model-path
- name: DataWarehouseSavedQuery
  property_count: 23
  slug: posthog-data-warehouse-saved-query
- name: DatabaseSchemaRequest
  property_count: 1
  slug: posthog-database-schema-request
- name: DatabaseSchemaBatchExportTable
  property_count: 5
  slug: posthog-databaseschemabatchexporttable
- name: DatabaseSchemaDataWarehouseTable
  property_count: 9
  slug: posthog-databaseschemadatawarehousetable
- name: DatabaseSchemaEndpointTable
  property_count: 7
  slug: posthog-databaseschemaendpointtable
- name: DatabaseSchemaField
  property_count: 8
  slug: posthog-databaseschemafield
- name: DatabaseSchemaManagedViewTable
  property_count: 8
  slug: posthog-databaseschemamanagedviewtable
- name: DatabaseSchemaManagedViewTableKind
  property_count: 0
  slug: posthog-databaseschemamanagedviewtablekind
- name: DatabaseSchemaMaterializedViewTable
  property_count: 8
  slug: posthog-databaseschemamaterializedviewtable
- name: DatabaseSchemaPostHogTable
  property_count: 5
  slug: posthog-databaseschemaposthogtable
- name: DatabaseSchemaQuery
  property_count: 6
  slug: posthog-databaseschemaquery
- name: DatabaseSchemaQueryResponse
  property_count: 2
  slug: posthog-databaseschemaqueryresponse
- name: DatabaseSchemaRequest
  property_count: 1
  slug: posthog-databaseschemarequest
- name: DatabaseSchemaSchema
  property_count: 6
  slug: posthog-databaseschemaschema
- name: DatabaseSchemaSource
  property_count: 6
  slug: posthog-databaseschemasource
- name: DatabaseSchemaSystemTable
  property_count: 5
  slug: posthog-databaseschemasystemtable
- name: DatabaseSchemaViewTable
  property_count: 6
  slug: posthog-databaseschemaviewtable
- name: DatabaseSerializedFieldType
  property_count: 0
  slug: posthog-databaseserializedfieldtype
- name: DataColorTheme
  property_count: 6
  slug: posthog-datacolortheme
- name: DataColorToken
  property_count: 0
  slug: posthog-datacolortoken
- name: DataModelingJob
  property_count: 10
  slug: posthog-datamodelingjob
- name: DataModelingJobStatusEnum
  property_count: 0
  slug: posthog-datamodelingjobstatusenum
- name: Dataset
  property_count: 9
  slug: posthog-dataset
- name: DatasetItem
  property_count: 13
  slug: posthog-datasetitem
- name: DataTableNode
  property_count: 38
  slug: posthog-datatablenode
- name: DataTableNodeViewPropsContext
  property_count: 2
  slug: posthog-datatablenodeviewpropscontext
- name: DataTableNodeViewPropsContextType
  property_count: 0
  slug: posthog-datatablenodeviewpropscontexttype
- name: DataVisualizationNode
  property_count: 6
  slug: posthog-datavisualizationnode
- name: DataWarehouseEventsModifier
  property_count: 4
  slug: posthog-datawarehouseeventsmodifier
- name: DataWarehouseModelPath
  property_count: 8
  slug: posthog-datawarehousemodelpath
- name: DataWarehouseNode
  property_count: 21
  slug: posthog-datawarehousenode
- name: DataWarehousePersonPropertyFilter
  property_count: 5
  slug: posthog-datawarehousepersonpropertyfilter
- name: DataWarehousePropertyFilter
  property_count: 5
  slug: posthog-datawarehousepropertyfilter
- name: DataWarehouseSavedQuery
  property_count: 23
  slug: posthog-datawarehousesavedquery
- name: DataWarehouseSavedQueryFolder
  property_count: 6
  slug: posthog-datawarehousesavedqueryfolder
- name: DataWarehouseSavedQueryMinimal
  property_count: 18
  slug: posthog-datawarehousesavedqueryminimal
- name: DataWarehouseViewLink
  property_count: 8
  slug: posthog-datawarehouseviewlink
- name: DateOperatorEnum
  property_count: 0
  slug: posthog-dateoperatorenum
- name: DatePropertyFilter
  property_count: 4
  slug: posthog-datepropertyfilter
- name: DateRange
  property_count: 3
  slug: posthog-daterange
- name: DayItem
  property_count: 2
  slug: posthog-dayitem
- name: DefaultExperimentStatsMethodEnum
  property_count: 0
  slug: posthog-defaultexperimentstatsmethodenum
- name: DeliveryStatusEnum
  property_count: 0
  slug: posthog-deliverystatusenum
- name: DependentFlag
  property_count: 3
  slug: posthog-dependentflag
- name: DeprovisionWarehouseResponse
  property_count: 2
  slug: posthog-deprovisionwarehouseresponse
- name: DescriptionContentTypeEnum
  property_count: 0
  slug: posthog-descriptioncontenttypeenum
- name: DesktopRecording
  property_count: 25
  slug: posthog-desktop-recording
- name: DesktopRecording
  property_count: 25
  slug: posthog-desktoprecording
- name: DesktopRecordingStatusEnum
  property_count: 0
  slug: posthog-desktoprecordingstatusenum
- name: DesktopRecordingTask
  property_count: 3
  slug: posthog-desktoprecordingtask
- name: Detail
  property_count: 7
  slug: posthog-detail
- name: DetailedResultsAggregationType
  property_count: 0
  slug: posthog-detailedresultsaggregationtype
- name: DetailModeValueEnum
  property_count: 0
  slug: posthog-detailmodevalueenum
- name: DetectorConfig
  property_count: 0
  slug: posthog-detectorconfig
- name: DeviceTypesEnum
  property_count: 0
  slug: posthog-devicetypesenum
- name: DiagnosticReport
  property_count: 3
  slug: posthog-diagnostic-report
- name: DirectionEnum
  property_count: 0
  slug: posthog-directionenum
- name: DisplayType
  property_count: 0
  slug: posthog-displaytype
- name: DistanceFunc
  property_count: 0
  slug: posthog-distancefunc
- name: DocsSearchRequest
  property_count: 1
  slug: posthog-docs-search-request
- name: DocsSearchResponse
  property_count: 1
  slug: posthog-docs-search-response
- name: DocumentSimilarityQuery
  property_count: 17
  slug: posthog-documentsimilarityquery
- name: DocumentSimilarityQueryResponse
  property_count: 10
  slug: posthog-documentsimilarityqueryresponse
- name: DocumentTypeEnum
  property_count: 0
  slug: posthog-documenttypeenum
- name: DraftStatusResponse
  property_count: 2
  slug: posthog-draft-status-response
- name: DraftStatusResponse
  property_count: 2
  slug: posthog-draftstatusresponse
- name: DurationMetric
  property_count: 3
  slug: posthog-durationmetric
- name: DurationType
  property_count: 0
  slug: posthog-durationtype
- name: EarlyAccessFeature
  property_count: 8
  slug: posthog-early-access-feature
- name: EarlyAccessFeatureSerializerCreateOnly
  property_count: 10
  slug: posthog-early-access-feature-serializer-create-only
- name: EarlyAccessFeature
  property_count: 8
  slug: posthog-earlyaccessfeature
- name: EarlyAccessFeatureSerializerCreateOnly
  property_count: 10
  slug: posthog-earlyaccessfeatureserializercreateonly
- name: ECODDetectorConfig
  property_count: 4
  slug: posthog-ecoddetectorconfig
- name: EditReportRequest
  property_count: 26
  slug: posthog-edit-report-request
- name: EffectiveMembershipLevelEnum
  property_count: 0
  slug: posthog-effectivemembershiplevelenum
- name: EffectivePrivilegeLevelEnum
  property_count: 0
  slug: posthog-effectiveprivilegelevelenum
- name: Element
  property_count: 9
  slug: posthog-element
- name: ElementPropertyFilter
  property_count: 5
  slug: posthog-elementpropertyfilter
- name: ElementType
  property_count: 9
  slug: posthog-elementtype
- name: EmbeddedDocument
  property_count: 4
  slug: posthog-embeddeddocument
- name: EmbeddingDistance
  property_count: 3
  slug: posthog-embeddingdistance
- name: EmbeddingModelName
  property_count: 0
  slug: posthog-embeddingmodelname
- name: EmbeddingRecord
  property_count: 6
  slug: posthog-embeddingrecord
- name: EmptyPropertyFilter
  property_count: 1
  slug: posthog-emptypropertyfilter
- name: EndExperiment
  property_count: 2
  slug: posthog-end-experiment
- name: EndExperiment
  property_count: 2
  slug: posthog-endexperiment
- name: EndpointVersionResponse
  property_count: 27
  slug: posthog-endpoint-version-response
- name: EndpointColumn
  property_count: 2
  slug: posthog-endpointcolumn
- name: EndpointLastExecutionTimesRequest
  property_count: 1
  slug: posthog-endpointlastexecutiontimesrequest
- name: EndpointMaterialization
  property_count: 7
  slug: posthog-endpointmaterialization
- name: EndpointRefreshMode
  property_count: 0
  slug: posthog-endpointrefreshmode
- name: EndpointRequest
  property_count: 10
  slug: posthog-endpointrequest
- name: EndpointResponse
  property_count: 21
  slug: posthog-endpointresponse
- name: EndpointRunRequest
  property_count: 8
  slug: posthog-endpointrunrequest
- name: EndpointRunResponse
  property_count: 5
  slug: posthog-endpointrunresponse
- name: EndpointsUsageBreakdown
  property_count: 0
  slug: posthog-endpointsusagebreakdown
- name: EndpointsUsageOrderByDirection
  property_count: 0
  slug: posthog-endpointsusageorderbydirection
- name: EndpointsUsageOrderByField
  property_count: 0
  slug: posthog-endpointsusageorderbyfield
- name: EndpointsUsageOverviewItem
  property_count: 4
  slug: posthog-endpointsusageoverviewitem
- name: EndpointsUsageOverviewItemKey
  property_count: 0
  slug: posthog-endpointsusageoverviewitemkey
- name: EndpointsUsageOverviewQuery
  property_count: 9
  slug: posthog-endpointsusageoverviewquery
- name: EndpointsUsageOverviewQueryResponse
  property_count: 7
  slug: posthog-endpointsusageoverviewqueryresponse
- name: EndpointsUsageTableQuery
  property_count: 12
  slug: posthog-endpointsusagetablequery
- name: EndpointsUsageTableQueryResponse
  property_count: 12
  slug: posthog-endpointsusagetablequeryresponse
- name: EndpointsUsageTrendsQuery
  property_count: 12
  slug: posthog-endpointsusagetrendsquery
- name: EndpointsUsageTrendsQueryResponse
  property_count: 7
  slug: posthog-endpointsusagetrendsqueryresponse
- name: EndpointVersionResponse
  property_count: 27
  slug: posthog-endpointversionresponse
- name: EnforcementModeEnum
  property_count: 0
  slug: posthog-enforcementmodeenum
- name: EngineEnum
  property_count: 0
  slug: posthog-engineenum
- name: EnsembleDetectorConfig
  property_count: 3
  slug: posthog-ensembledetectorconfig
- name: EnsembleOperator
  property_count: 0
  slug: posthog-ensembleoperator
- name: EnterpriseEventDefinition
  property_count: 24
  slug: posthog-enterpriseeventdefinition
- name: EnterprisePropertyDefinition
  property_count: 13
  slug: posthog-enterprisepropertydefinition
- name: EntityType
  property_count: 0
  slug: posthog-entitytype
- name: ErrorTrackingAssignmentRule
  property_count: 7
  slug: posthog-error-tracking-assignment-rule
- name: ErrorTrackingGroupingRule
  property_count: 9
  slug: posthog-error-tracking-grouping-rule
- name: ErrorTrackingIssueFull
  property_count: 8
  slug: posthog-error-tracking-issue-full
- name: ErrorTrackingRecommendation
  property_count: 8
  slug: posthog-error-tracking-recommendation
- name: ErrorResponse
  property_count: 1
  slug: posthog-errorresponse
- name: ErrorTrackingAssignmentRule
  property_count: 7
  slug: posthog-errortrackingassignmentrule
- name: ErrorTrackingAssignmentRuleAssigneeRequest
  property_count: 2
  slug: posthog-errortrackingassignmentruleassigneerequest
- name: ErrorTrackingAssignmentRuleCreateRequest
  property_count: 2
  slug: posthog-errortrackingassignmentrulecreaterequest
- name: ErrorTrackingAssignmentRuleUpdateRequest
  property_count: 2
  slug: posthog-errortrackingassignmentruleupdaterequest
- name: ErrorTrackingBreakdownsQuery
  property_count: 10
  slug: posthog-errortrackingbreakdownsquery
- name: ErrorTrackingBreakdownsQueryResponse
  property_count: 7
  slug: posthog-errortrackingbreakdownsqueryresponse
- name: ErrorTrackingCorrelatedIssue
  property_count: 13
  slug: posthog-errortrackingcorrelatedissue
- name: ErrorTrackingExternalReference
  property_count: 3
  slug: posthog-errortrackingexternalreference
- name: ErrorTrackingExternalReferenceIntegration
  property_count: 3
  slug: posthog-errortrackingexternalreferenceintegration
- name: ErrorTrackingExternalReferenceIntegrationResult
  property_count: 3
  slug: posthog-errortrackingexternalreferenceintegrationresult
- name: ErrorTrackingExternalReferenceResult
  property_count: 6
  slug: posthog-errortrackingexternalreferenceresult
- name: ErrorTrackingFingerprint
  property_count: 4
  slug: posthog-errortrackingfingerprint
- name: ErrorTrackingGroupingRule
  property_count: 9
  slug: posthog-errortrackinggroupingrule
- name: ErrorTrackingGroupingRuleAssigneeRequest
  property_count: 2
  slug: posthog-errortrackinggroupingruleassigneerequest
- name: ErrorTrackingGroupingRuleCreateRequest
  property_count: 3
  slug: posthog-errortrackinggroupingrulecreaterequest
- name: ErrorTrackingGroupingRuleListResponse
  property_count: 1
  slug: posthog-errortrackinggroupingrulelistresponse
- name: ErrorTrackingIssue
  property_count: 15
  slug: posthog-errortrackingissue
- name: ErrorTrackingIssueAggregations
  property_count: 5
  slug: posthog-errortrackingissueaggregations
- name: ErrorTrackingIssueAssignee
  property_count: 2
  slug: posthog-errortrackingissueassignee
- name: ErrorTrackingIssueAssigneeType
  property_count: 0
  slug: posthog-errortrackingissueassigneetype
- name: ErrorTrackingIssueAssignment
  property_count: 2
  slug: posthog-errortrackingissueassignment
- name: ErrorTrackingIssueCohort
  property_count: 2
  slug: posthog-errortrackingissuecohort
- name: ErrorTrackingIssueCorrelationQuery
  property_count: 6
  slug: posthog-errortrackingissuecorrelationquery
- name: ErrorTrackingIssueCorrelationQueryResponse
  property_count: 11
  slug: posthog-errortrackingissuecorrelationqueryresponse
- name: ErrorTrackingIssueFilter
  property_count: 5
  slug: posthog-errortrackingissuefilter
- name: ErrorTrackingIssueFull
  property_count: 8
  slug: posthog-errortrackingissuefull
- name: ErrorTrackingIssueFullStatusEnum
  property_count: 0
  slug: posthog-errortrackingissuefullstatusenum
- name: ErrorTrackingIssueMergeRequest
  property_count: 1
  slug: posthog-errortrackingissuemergerequest
- name: ErrorTrackingIssueMergeResponse
  property_count: 1
  slug: posthog-errortrackingissuemergeresponse
- name: ErrorTrackingIssueSplitFingerprint
  property_count: 3
  slug: posthog-errortrackingissuesplitfingerprint
- name: ErrorTrackingIssueSplitRequest
  property_count: 1
  slug: posthog-errortrackingissuesplitrequest
- name: ErrorTrackingIssueSplitResponse
  property_count: 2
  slug: posthog-errortrackingissuesplitresponse
- name: ErrorTrackingIssueStatus
  property_count: 0
  slug: posthog-errortrackingissuestatus
- name: ErrorTrackingOrderBy
  property_count: 0
  slug: posthog-errortrackingorderby
- name: ErrorTrackingPendingFingerprintIssueStateUpdate
  property_count: 10
  slug: posthog-errortrackingpendingfingerprintissuestateupdate
- name: ErrorTrackingQuery
  property_count: 26
  slug: posthog-errortrackingquery
- name: ErrorTrackingQueryResponse
  property_count: 11
  slug: posthog-errortrackingqueryresponse
- name: ErrorTrackingRecommendation
  property_count: 8
  slug: posthog-errortrackingrecommendation
- name: ErrorTrackingRelease
  property_count: 7
  slug: posthog-errortrackingrelease
- name: ErrorTrackingSimilarIssuesQuery
  property_count: 12
  slug: posthog-errortrackingsimilarissuesquery
- name: ErrorTrackingSimilarIssuesQueryResponse
  property_count: 10
  slug: posthog-errortrackingsimilarissuesqueryresponse
- name: ErrorTrackingSpikeDetectionConfig
  property_count: 3
  slug: posthog-errortrackingspikedetectionconfig
- name: ErrorTrackingSpikeEvent
  property_count: 5
  slug: posthog-errortrackingspikeevent
- name: ErrorTrackingSpikeEventIssue
  property_count: 3
  slug: posthog-errortrackingspikeeventissue
- name: ErrorTrackingStackFrame
  property_count: 8
  slug: posthog-errortrackingstackframe
- name: ErrorTrackingSuppressionRule
  property_count: 7
  slug: posthog-errortrackingsuppressionrule
- name: ErrorTrackingSuppressionRuleCreateRequest
  property_count: 2
  slug: posthog-errortrackingsuppressionrulecreaterequest
- name: ErrorTrackingSymbolSet
  property_count: 8
  slug: posthog-errortrackingsymbolset
- name: EvaluationReport
  property_count: 18
  slug: posthog-evaluation-report
- name: Evaluation
  property_count: 16
  slug: posthog-evaluation
- name: EvaluationConfig
  property_count: 6
  slug: posthog-evaluationconfig
- name: EvaluationConfigSetActiveKeyRequest
  property_count: 1
  slug: posthog-evaluationconfigsetactivekeyrequest
- name: EvaluationPattern
  property_count: 4
  slug: posthog-evaluationpattern
- name: EvaluationReport
  property_count: 18
  slug: posthog-evaluationreport
- name: EvaluationReportFrequencyEnum
  property_count: 0
  slug: posthog-evaluationreportfrequencyenum
- name: EvaluationReportRun
  property_count: 9
  slug: posthog-evaluationreportrun
- name: EvaluationRunRequest
  property_count: 5
  slug: posthog-evaluationrunrequest
- name: EvaluationRuntimeEnum
  property_count: 0
  slug: posthog-evaluationruntimeenum
- name: EvaluationStatusEnum
  property_count: 0
  slug: posthog-evaluationstatusenum
- name: EvaluationSummaryRequest
  property_count: 4
  slug: posthog-evaluationsummaryrequest
- name: EvaluationSummaryResponse
  property_count: 6
  slug: posthog-evaluationsummaryresponse
- name: EvaluationSummaryStatistics
  property_count: 4
  slug: posthog-evaluationsummarystatistics
- name: EvaluationTypeEnum
  property_count: 0
  slug: posthog-evaluationtypeenum
- name: EventFilterConfig
  property_count: 6
  slug: posthog-event-filter-config
- name: EventSchema
  property_count: 6
  slug: posthog-event-schema
- name: EventDefinition
  property_count: 3
  slug: posthog-eventdefinition
- name: EventDefinitionBasic
  property_count: 2
  slug: posthog-eventdefinitionbasic
- name: EventDefinitionRecord
  property_count: 14
  slug: posthog-eventdefinitionrecord
- name: EventElement
  property_count: 10
  slug: posthog-eventelement
- name: EventFilterConfig
  property_count: 6
  slug: posthog-eventfilterconfig
- name: EventFilterConfigModeEnum
  property_count: 0
  slug: posthog-eventfilterconfigmodeenum
- name: EventMetadataPropertyFilter
  property_count: 5
  slug: posthog-eventmetadatapropertyfilter
- name: EventOddsRatioSerialized
  property_count: 5
  slug: posthog-eventoddsratioserialized
- name: EventPropertyFilter
  property_count: 5
  slug: posthog-eventpropertyfilter
- name: EventPropFilter
  property_count: 4
  slug: posthog-eventpropfilter
- name: EventPropFilterTypeEnum
  property_count: 0
  slug: posthog-eventpropfiltertypeenum
- name: EventSchema
  property_count: 6
  slug: posthog-eventschema
- name: EventsHeatMapColumnAggregationResult
  property_count: 2
  slug: posthog-eventsheatmapcolumnaggregationresult
- name: EventsHeatMapDataResult
  property_count: 3
  slug: posthog-eventsheatmapdataresult
- name: EventsHeatMapRowAggregationResult
  property_count: 2
  slug: posthog-eventsheatmaprowaggregationresult
- name: EventsHeatMapStructuredResult
  property_count: 4
  slug: posthog-eventsheatmapstructuredresult
- name: EventsNode
  property_count: 18
  slug: posthog-eventsnode
- name: EventsQuery
  property_count: 21
  slug: posthog-eventsquery
- name: EventsQueryActionStep
  property_count: 10
  slug: posthog-eventsqueryactionstep
- name: EventsQueryResponse
  property_count: 13
  slug: posthog-eventsqueryresponse
- name: EventTaxonomyItem
  property_count: 3
  slug: posthog-eventtaxonomyitem
- name: EventTaxonomyQuery
  property_count: 11
  slug: posthog-eventtaxonomyquery
- name: EventTaxonomyQueryResponse
  property_count: 10
  slug: posthog-eventtaxonomyqueryresponse
- name: EventType
  property_count: 11
  slug: posthog-eventtype
- name: EventTypeEnum
  property_count: 0
  slug: posthog-eventtypeenum
- name: ExistenceOperatorEnum
  property_count: 0
  slug: posthog-existenceoperatorenum
- name: ExistencePropertyFilter
  property_count: 3
  slug: posthog-existencepropertyfilter
- name: ExitConditionEnum
  property_count: 0
  slug: posthog-exitconditionenum
- name: ExperimentHoldout
  property_count: 7
  slug: posthog-experiment-holdout
- name: ExperimentSavedMetric
  property_count: 9
  slug: posthog-experiment-saved-metric
- name: Experiment
  property_count: 36
  slug: posthog-experiment
- name: ExperimentActorsQuery
  property_count: 12
  slug: posthog-experimentactorsquery
- name: ExperimentApiEventSource
  property_count: 4
  slug: posthog-experimentapieventsource
- name: ExperimentApiExposureConfig
  property_count: 3
  slug: posthog-experimentapiexposureconfig
- name: ExperimentApiExposureCriteria
  property_count: 2
  slug: posthog-experimentapiexposurecriteria
- name: ExperimentApiMetric
  property_count: 16
  slug: posthog-experimentapimetric
- name: _ExperimentApiMetricsList
  property_count: 0
  slug: posthog-experimentapimetricslist
- name: ExperimentBreakdownResult
  property_count: 3
  slug: posthog-experimentbreakdownresult
- name: ExperimentDataWarehouseNode
  property_count: 19
  slug: posthog-experimentdatawarehousenode
- name: ExperimentEventExposureConfig
  property_count: 5
  slug: posthog-experimenteventexposureconfig
- name: ExperimentExposureCriteria
  property_count: 3
  slug: posthog-experimentexposurecriteria
- name: ExperimentExposureQuery
  property_count: 12
  slug: posthog-experimentexposurequery
- name: ExperimentExposureQueryResponse
  property_count: 6
  slug: posthog-experimentexposurequeryresponse
- name: ExperimentExposureTimeSeries
  property_count: 3
  slug: posthog-experimentexposuretimeseries
- name: ExperimentFunnelMetric
  property_count: 15
  slug: posthog-experimentfunnelmetric
- name: ExperimentFunnelsQuery
  property_count: 10
  slug: posthog-experimentfunnelsquery
- name: ExperimentFunnelsQueryResponse
  property_count: 10
  slug: posthog-experimentfunnelsqueryresponse
- name: ExperimentHoldout
  property_count: 7
  slug: posthog-experimentholdout
- name: ExperimentHoldoutType
  property_count: 7
  slug: posthog-experimentholdouttype
- name: ExperimentMeanMetric
  property_count: 17
  slug: posthog-experimentmeanmetric
- name: ExperimentMetricGoal
  property_count: 0
  slug: posthog-experimentmetricgoal
- name: ExperimentMetricKindEnum
  property_count: 0
  slug: posthog-experimentmetrickindenum
- name: ExperimentMetricMathType
  property_count: 0
  slug: posthog-experimentmetricmathtype
- name: ExperimentMetricType
  property_count: 0
  slug: posthog-experimentmetrictype
- name: ExperimentParameters
  property_count: 3
  slug: posthog-experimentparameters
- name: ExperimentQuery
  property_count: 9
  slug: posthog-experimentquery
- name: ExperimentQueryResponse
  property_count: 16
  slug: posthog-experimentqueryresponse
- name: ExperimentRatioMetric
  property_count: 15
  slug: posthog-experimentratiometric
- name: ExperimentRetentionMetric
  property_count: 19
  slug: posthog-experimentretentionmetric
- name: ExperimentSavedMetric
  property_count: 9
  slug: posthog-experimentsavedmetric
- name: ExperimentSignificanceCode
  property_count: 0
  slug: posthog-experimentsignificancecode
- name: ExperimentStatsBaseValidated
  property_count: 13
  slug: posthog-experimentstatsbasevalidated
- name: ExperimentStatsValidationFailure
  property_count: 0
  slug: posthog-experimentstatsvalidationfailure
- name: ExperimentStatusEnum
  property_count: 0
  slug: posthog-experimentstatusenum
- name: ExperimentToSavedMetric
  property_count: 7
  slug: posthog-experimenttosavedmetric
- name: ExperimentTrendsQuery
  property_count: 11
  slug: posthog-experimenttrendsquery
- name: ExperimentTrendsQueryResponse
  property_count: 11
  slug: posthog-experimenttrendsqueryresponse
- name: ExperimentTypeEnum
  property_count: 0
  slug: posthog-experimenttypeenum
- name: ExperimentVariant
  property_count: 4
  slug: posthog-experimentvariant
- name: ExperimentVariantFunnelsBaseStats
  property_count: 3
  slug: posthog-experimentvariantfunnelsbasestats
- name: ExperimentVariantResultBayesian
  property_count: 17
  slug: posthog-experimentvariantresultbayesian
- name: ExperimentVariantResultFrequentist
  property_count: 17
  slug: posthog-experimentvariantresultfrequentist
- name: ExperimentVariantTrendsBaseStats
  property_count: 4
  slug: posthog-experimentvarianttrendsbasestats
- name: ExplainRequest
  property_count: 3
  slug: posthog-explainrequest
- name: ExportedAsset
  property_count: 10
  slug: posthog-exportedasset
- name: ExportFormatEnum
  property_count: 0
  slug: posthog-exportformatenum
- name: ExternalDataSchema
  property_count: 17
  slug: posthog-external-data-schema
- name: ExternalDataSourceCreate
  property_count: 6
  slug: posthog-external-data-source-create
- name: ExternalDataSchema
  property_count: 17
  slug: posthog-externaldataschema
- name: ExternalDataSourceBulkUpdateSchema
  property_count: 8
  slug: posthog-externaldatasourcebulkupdateschema
- name: ExternalDataSourceConnectionOption
  property_count: 3
  slug: posthog-externaldatasourceconnectionoption
- name: ExternalDataSourceCreate
  property_count: 6
  slug: posthog-externaldatasourcecreate
- name: ExternalDataSourceRevenueAnalyticsConfig
  property_count: 2
  slug: posthog-externaldatasourcerevenueanalyticsconfig
- name: ExternalDataSourceSerializers
  property_count: 19
  slug: posthog-externaldatasourceserializers
- name: ExternalDataSourceTypeEnum
  property_count: 0
  slug: posthog-externaldatasourcetypeenum
- name: ExternalQueryError
  property_count: 2
  slug: posthog-externalqueryerror
- name: ExternalQueryErrorCode
  property_count: 0
  slug: posthog-externalqueryerrorcode
- name: ExternalQueryStatus
  property_count: 0
  slug: posthog-externalquerystatus
- name: FeatureFlagCreateRequestSchema
  property_count: 6
  slug: posthog-feature-flag-create-request-schema
- name: FeatureFlag
  property_count: 35
  slug: posthog-feature-flag
- name: FeatureFlagVersionResponse
  property_count: 21
  slug: posthog-feature-flag-version-response
- name: FeatureFlag
  property_count: 35
  slug: posthog-featureflag
- name: FeatureFlagConditionGroupSchema
  property_count: 4
  slug: posthog-featureflagconditiongroupschema
- name: FeatureFlagCreateRequestSchema
  property_count: 6
  slug: posthog-featureflagcreaterequestschema
- name: FeatureFlagCreationContextEnum
  property_count: 0
  slug: posthog-featureflagcreationcontextenum
- name: FeatureFlagFilterPropertyCohortInSchema
  property_count: 6
  slug: posthog-featureflagfilterpropertycohortinschema
- name: FeatureFlagFilterPropertyCohortInSchemaOperatorEnum
  property_count: 0
  slug: posthog-featureflagfilterpropertycohortinschemaoperatorenum
- name: FeatureFlagFilterPropertyCohortInSchemaTypeEnum
  property_count: 0
  slug: posthog-featureflagfilterpropertycohortinschematypeenum
- name: FeatureFlagFilterPropertyDateSchema
  property_count: 6
  slug: posthog-featureflagfilterpropertydateschema
- name: FeatureFlagFilterPropertyExistsSchema
  property_count: 6
  slug: posthog-featureflagfilterpropertyexistsschema
- name: FeatureFlagFilterPropertyFlagEvaluatesSchema
  property_count: 6
  slug: posthog-featureflagfilterpropertyflagevaluatesschema
- name: FeatureFlagFilterPropertyFlagEvaluatesSchemaOperatorEnum
  property_count: 0
  slug: posthog-featureflagfilterpropertyflagevaluatesschemaoperatorenum
- name: FeatureFlagFilterPropertyFlagEvaluatesSchemaTypeEnum
  property_count: 0
  slug: posthog-featureflagfilterpropertyflagevaluatesschematypeenum
- name: FeatureFlagFilterPropertyGenericSchema
  property_count: 6
  slug: posthog-featureflagfilterpropertygenericschema
- name: FeatureFlagFilterPropertyGenericSchemaOperatorEnum
  property_count: 0
  slug: posthog-featureflagfilterpropertygenericschemaoperatorenum
- name: FeatureFlagFilterPropertyMultiContainsSchema
  property_count: 6
  slug: posthog-featureflagfilterpropertymulticontainsschema
- name: FeatureFlagFilterPropertyMultiContainsSchemaOperatorEnum
  property_count: 0
  slug: posthog-featureflagfilterpropertymulticontainsschemaoperatorenum
- name: FeatureFlagFilterPropertySchema
  property_count: 0
  slug: posthog-featureflagfilterpropertyschema
- name: FeatureFlagFilterPropertySemverSchema
  property_count: 6
  slug: posthog-featureflagfilterpropertysemverschema
- name: FeatureFlagFilterPropertySemverSchemaOperatorEnum
  property_count: 0
  slug: posthog-featureflagfilterpropertysemverschemaoperatorenum
- name: FeatureFlagFiltersSchema
  property_count: 6
  slug: posthog-featureflagfiltersschema
- name: FeatureFlagGroupType
  property_count: 7
  slug: posthog-featureflaggrouptype
- name: FeatureFlagMultivariateSchema
  property_count: 1
  slug: posthog-featureflagmultivariateschema
- name: FeatureFlagMultivariateVariantSchema
  property_count: 3
  slug: posthog-featureflagmultivariatevariantschema
- name: FeatureFlagStatusResponse
  property_count: 2
  slug: posthog-featureflagstatusresponse
- name: FeatureFlagVersionResponse
  property_count: 21
  slug: posthog-featureflagversionresponse
- name: FeaturePropertyFilter
  property_count: 5
  slug: posthog-featurepropertyfilter
- name: FileSystemShortcutReorder
  property_count: 1
  slug: posthog-file-system-shortcut-reorder
- name: FileSystemShortcut
  property_count: 7
  slug: posthog-file-system-shortcut
- name: FileSystem
  property_count: 10
  slug: posthog-filesystem
- name: FileSystemShortcut
  property_count: 7
  slug: posthog-filesystemshortcut
- name: FileSystemShortcutReorder
  property_count: 1
  slug: posthog-filesystemshortcutreorder
- name: FilterEnum
  property_count: 0
  slug: posthog-filterenum
- name: FilterLogicalOperator
  property_count: 0
  slug: posthog-filterlogicaloperator
- name: Filters
  property_count: 2
  slug: posthog-filters
- name: FinalizeRunRequestInput
  property_count: 3
  slug: posthog-finalize-run-request-input
- name: FirstEvent
  property_count: 4
  slug: posthog-firstevent
- name: FlagValueResponse
  property_count: 2
  slug: posthog-flag-value-response
- name: FlagPropertyFilter
  property_count: 5
  slug: posthog-flagpropertyfilter
- name: FlagValueItem
  property_count: 1
  slug: posthog-flagvalueitem
- name: FlagValueResponse
  property_count: 2
  slug: posthog-flagvalueresponse
- name: FunnelConversionWindowTimeUnit
  property_count: 0
  slug: posthog-funnelconversionwindowtimeunit
- name: FunnelCorrelationActorsQuery
  property_count: 10
  slug: posthog-funnelcorrelationactorsquery
- name: FunnelCorrelationQuery
  property_count: 10
  slug: posthog-funnelcorrelationquery
- name: FunnelCorrelationResponse
  property_count: 12
  slug: posthog-funnelcorrelationresponse
- name: FunnelCorrelationResult
  property_count: 2
  slug: posthog-funnelcorrelationresult
- name: FunnelCorrelationResultsType
  property_count: 0
  slug: posthog-funnelcorrelationresultstype
- name: FunnelExclusionActionsNode
  property_count: 18
  slug: posthog-funnelexclusionactionsnode
- name: FunnelExclusionEventsNode
  property_count: 20
  slug: posthog-funnelexclusioneventsnode
- name: FunnelLayout
  property_count: 0
  slug: posthog-funnellayout
- name: FunnelMathType
  property_count: 0
  slug: posthog-funnelmathtype
- name: FunnelPathsFilter
  property_count: 3
  slug: posthog-funnelpathsfilter
- name: FunnelPathType
  property_count: 0
  slug: posthog-funnelpathtype
- name: FunnelsActorsQuery
  property_count: 11
  slug: posthog-funnelsactorsquery
- name: FunnelsDataWarehouseNode
  property_count: 21
  slug: posthog-funnelsdatawarehousenode
- name: FunnelsFilter
  property_count: 21
  slug: posthog-funnelsfilter
- name: FunnelsQuery
  property_count: 15
  slug: posthog-funnelsquery
- name: FunnelsQueryResponse
  property_count: 7
  slug: posthog-funnelsqueryresponse
- name: FunnelStepReference
  property_count: 0
  slug: posthog-funnelstepreference
- name: FunnelVizType
  property_count: 0
  slug: posthog-funnelviztype
- name: GenerateRequest
  property_count: 3
  slug: posthog-generate-request
- name: GeneratedSurveyQuestionTranslation
  property_count: 7
  slug: posthog-generatedsurveyquestiontranslation
- name: GeneratedSurveyQuestionTranslationPatch
  property_count: 2
  slug: posthog-generatedsurveyquestiontranslationpatch
- name: GeneratedSurveyRootTranslation
  property_count: 4
  slug: posthog-generatedsurveyroottranslation
- name: GenerateRequest
  property_count: 3
  slug: posthog-generaterequest
- name: GenerateResponse
  property_count: 1
  slug: posthog-generateresponse
- name: GenerateStepResponse
  property_count: 3
  slug: posthog-generatestepresponse
- name: GenerateSurveyTranslationsRequest
  property_count: 4
  slug: posthog-generatesurveytranslationsrequest
- name: GenerateSurveyTranslationsResponse
  property_count: 4
  slug: posthog-generatesurveytranslationsresponse
- name: GitHubReposResponse
  property_count: 6
  slug: posthog-git-hub-repos-response
- name: GitHubBranchesResponse
  property_count: 3
  slug: posthog-githubbranchesresponse
- name: GitHubRepo
  property_count: 3
  slug: posthog-githubrepo
- name: GitHubReposRefreshResponse
  property_count: 1
  slug: posthog-githubreposrefreshresponse
- name: GitHubReposResponse
  property_count: 2
  slug: posthog-githubreposresponse
- name: GitProviderFileLinkResolveResponse
  property_count: 3
  slug: posthog-gitproviderfilelinkresolveresponse
- name: Goal
  property_count: 3
  slug: posthog-goal
- name: GoalLine
  property_count: 6
  slug: posthog-goalline
- name: GradientScaleMode
  property_count: 0
  slug: posthog-gradientscalemode
- name: Group
  property_count: 4
  slug: posthog-group
- name: GroupType
  property_count: 7
  slug: posthog-group-type
- name: GroupUsageMetric
  property_count: 8
  slug: posthog-group-usage-metric
- name: GroupNode
  property_count: 19
  slug: posthog-groupnode
- name: GroupPropertyFilter
  property_count: 7
  slug: posthog-grouppropertyfilter
- name: GroupsQuery
  property_count: 12
  slug: posthog-groupsquery
- name: GroupsQueryResponse
  property_count: 13
  slug: posthog-groupsqueryresponse
- name: GroupType
  property_count: 7
  slug: posthog-grouptype
- name: GroupUsageMetric
  property_count: 8
  slug: posthog-groupusagemetric
- name: GroupUsageMetricDisplayEnum
  property_count: 0
  slug: posthog-groupusagemetricdisplayenum
- name: GroupUsageMetricFormatEnum
  property_count: 0
  slug: posthog-groupusagemetricformatenum
- name: HBOSDetectorConfig
  property_count: 5
  slug: posthog-hbosdetectorconfig
- name: HealthIssue
  property_count: 9
  slug: posthog-health-issue
- name: HealthEnum
  property_count: 0
  slug: posthog-healthenum
- name: HealthIssue
  property_count: 9
  slug: posthog-healthissue
- name: HealthIssueSeverityEnum
  property_count: 0
  slug: posthog-healthissueseverityenum
- name: HealthIssueStatusEnum
  property_count: 0
  slug: posthog-healthissuestatusenum
- name: HeatmapCaptureRequest
  property_count: 6
  slug: posthog-heatmap-capture-request
- name: HeatmapPreflightResponse
  property_count: 4
  slug: posthog-heatmap-preflight-response
- name: HeatmapScreenshotResponse_2
  property_count: 18
  slug: posthog-heatmap-screenshot-response-2
- name: HeatmapScreenshotResponse
  property_count: 15
  slug: posthog-heatmap-screenshot-response
- name: HeatmapGradientStop
  property_count: 2
  slug: posthog-heatmapgradientstop
- name: HeatmapResponseItem
  property_count: 4
  slug: posthog-heatmapresponseitem
- name: HeatmapScreenshotResponse
  property_count: 15
  slug: posthog-heatmapscreenshotresponse
- name: HeatmapScreenshotResponseStatusEnum
  property_count: 0
  slug: posthog-heatmapscreenshotresponsestatusenum
- name: HeatmapScreenshotResponseTypeEnum
  property_count: 0
  slug: posthog-heatmapscreenshotresponsetypeenum
- name: HeatmapSettings
  property_count: 12
  slug: posthog-heatmapsettings
- name: HeatmapSortOrder
  property_count: 0
  slug: posthog-heatmapsortorder
- name: HeatmapsResponse
  property_count: 1
  slug: posthog-heatmapsresponse
- name: HedgehogActorAccessoryOption
  property_count: 0
  slug: posthog-hedgehogactoraccessoryoption
- name: HedgehogActorColorOption
  property_count: 0
  slug: posthog-hedgehogactorcoloroption
- name: HedgehogActorSkinOption
  property_count: 0
  slug: posthog-hedgehogactorskinoption
- name: HogFlow_2
  property_count: 36
  slug: posthog-hog-flow-2
- name: HogFunctionInvocation
  property_count: 7
  slug: posthog-hog-function-invocation
- name: HogFunction
  property_count: 24
  slug: posthog-hog-function
- name: HogFunctionTemplate
  property_count: 14
  slug: posthog-hog-function-template
- name: HogFlow
  property_count: 17
  slug: posthog-hogflow
- name: HogFlowAction
  property_count: 10
  slug: posthog-hogflowaction
- name: HogFlowMasking
  property_count: 4
  slug: posthog-hogflowmasking
- name: HogFlowMinimal
  property_count: 17
  slug: posthog-hogflowminimal
- name: HogFlowSchedule
  property_count: 9
  slug: posthog-hogflowschedule
- name: HogFlowScheduleStatusEnum
  property_count: 0
  slug: posthog-hogflowschedulestatusenum
- name: HogFlowStatusEnum
  property_count: 0
  slug: posthog-hogflowstatusenum
- name: HogFunction
  property_count: 24
  slug: posthog-hogfunction
- name: HogFunctionFilters
  property_count: 9
  slug: posthog-hogfunctionfilters
- name: HogFunctionFiltersSourceEnum
  property_count: 0
  slug: posthog-hogfunctionfilterssourceenum
- name: HogFunctionInvocation
  property_count: 7
  slug: posthog-hogfunctioninvocation
- name: HogFunctionMappingTemplate
  property_count: 6
  slug: posthog-hogfunctionmappingtemplate
- name: HogFunctionMasking
  property_count: 4
  slug: posthog-hogfunctionmasking
- name: HogFunctionMinimal
  property_count: 14
  slug: posthog-hogfunctionminimal
- name: HogFunctionStatus
  property_count: 2
  slug: posthog-hogfunctionstatus
- name: HogFunctionStatusStateEnum
  property_count: 0
  slug: posthog-hogfunctionstatusstateenum
- name: HogFunctionTemplate
  property_count: 14
  slug: posthog-hogfunctiontemplate
- name: HogFunctionTemplatingEnum
  property_count: 0
  slug: posthog-hogfunctiontemplatingenum
- name: HogFunctionTypeEnum
  property_count: 0
  slug: posthog-hogfunctiontypeenum
- name: HogLanguage
  property_count: 0
  slug: posthog-hoglanguage
- name: HogQLAutocomplete
  property_count: 13
  slug: posthog-hogqlautocomplete
- name: HogQLAutocompleteResponse
  property_count: 3
  slug: posthog-hogqlautocompleteresponse
- name: HogQLFilter
  property_count: 3
  slug: posthog-hogqlfilter
- name: HogQLFilters
  property_count: 3
  slug: posthog-hogqlfilters
- name: HogQLMetadata
  property_count: 13
  slug: posthog-hogqlmetadata
- name: HogQLMetadataResponse
  property_count: 8
  slug: posthog-hogqlmetadataresponse
- name: HogQLNotice
  property_count: 4
  slug: posthog-hogqlnotice
- name: HogQLPropertyFilter
  property_count: 4
  slug: posthog-hogqlpropertyfilter
- name: HogQLQuery
  property_count: 13
  slug: posthog-hogqlquery
- name: HogQLQueryModifiers
  property_count: 27
  slug: posthog-hogqlquerymodifiers
- name: HogQLQueryResponse
  property_count: 16
  slug: posthog-hogqlqueryresponse
- name: HogQLVariable
  property_count: 4
  slug: posthog-hogqlvariable
- name: HogQuery
  property_count: 6
  slug: posthog-hogquery
- name: HogQueryResponse
  property_count: 4
  slug: posthog-hogqueryresponse
- name: HrefMatching
  property_count: 0
  slug: posthog-hrefmatching
- name: InCohortVia
  property_count: 0
  slug: posthog-incohortvia
- name: IncrementalFieldTypeEnum
  property_count: 0
  slug: posthog-incrementalfieldtypeenum
- name: InlineCohortCalculation
  property_count: 0
  slug: posthog-inlinecohortcalculation
- name: InputsItem
  property_count: 5
  slug: posthog-inputsitem
- name: InputsSchemaItem
  property_count: 15
  slug: posthog-inputsschemaitem
- name: InputsSchemaItemTypeEnum
  property_count: 0
  slug: posthog-inputsschemaitemtypeenum
- name: Insight
  property_count: 36
  slug: posthog-insight
- name: InsightActorsQuery
  property_count: 13
  slug: posthog-insightactorsquery
- name: InsightActorsQueryOptions
  property_count: 4
  slug: posthog-insightactorsqueryoptions
- name: InsightActorsQueryOptionsResponse
  property_count: 7
  slug: posthog-insightactorsqueryoptionsresponse
- name: _InsightQuerySchema
  property_count: 0
  slug: posthog-insightqueryschema
- name: InsightResult
  property_count: 5
  slug: posthog-insightresult
- name: InsightsToolCall
  property_count: 2
  slug: posthog-insights-tool-call
- name: InsightsThresholdBounds
  property_count: 2
  slug: posthog-insightsthresholdbounds
- name: InsightsToolCall
  property_count: 2
  slug: posthog-insightstoolcall
- name: InsightThreshold
  property_count: 2
  slug: posthog-insightthreshold
- name: InsightThresholdType
  property_count: 0
  slug: posthog-insightthresholdtype
- name: InsightTypeEnum
  property_count: 0
  slug: posthog-insighttypeenum
- name: InsightVariable
  property_count: 8
  slug: posthog-insightvariable
- name: InsightVariableTypeEnum
  property_count: 0
  slug: posthog-insightvariabletypeenum
- name: InsightVizNode
  property_count: 16
  slug: posthog-insightviznode
- name: InstallCustom
  property_count: 9
  slug: posthog-install-custom
- name: InstallCustom
  property_count: 9
  slug: posthog-installcustom
- name: InstallCustomAuthTypeEnum
  property_count: 0
  slug: posthog-installcustomauthtypeenum
- name: InstallSourceEnum
  property_count: 0
  slug: posthog-installsourceenum
- name: InstallTemplate
  property_count: 4
  slug: posthog-installtemplate
- name: IntegrationConfig
  property_count: 7
  slug: posthog-integration-config
- name: Integration
  property_count: 3
  slug: posthog-integration
- name: IntegrationConfig
  property_count: 7
  slug: posthog-integrationconfig
- name: IntegrationFilter
  property_count: 1
  slug: posthog-integrationfilter
- name: IntegrationKind
  property_count: 0
  slug: posthog-integrationkind
- name: IntegrationKindEnum
  property_count: 0
  slug: posthog-integrationkindenum
- name: InterestingNote
  property_count: 2
  slug: posthog-interestingnote
- name: IntervalEnum
  property_count: 0
  slug: posthog-intervalenum
- name: IntervalItem
  property_count: 2
  slug: posthog-intervalitem
- name: IntervalType
  property_count: 0
  slug: posthog-intervaltype
- name: InvestigationInconclusiveActionEnum
  property_count: 0
  slug: posthog-investigationinconclusiveactionenum
- name: InvestigationStatusEnum
  property_count: 0
  slug: posthog-investigationstatusenum
- name: InvestigationVerdictEnum
  property_count: 0
  slug: posthog-investigationverdictenum
- name: IQRDetectorConfig
  property_count: 4
  slug: posthog-iqrdetectorconfig
- name: IsolationForestDetectorConfig
  property_count: 5
  slug: posthog-isolationforestdetectorconfig
- name: JsonrpcEnum
  property_count: 0
  slug: posthog-jsonrpcenum
- name: Key10
  property_count: 0
  slug: posthog-key10
- name: Kind
  property_count: 0
  slug: posthog-kind
- name: KNNDetectorConfig
  property_count: 6
  slug: posthog-knndetectorconfig
- name: LastActiveEnum
  property_count: 0
  slug: posthog-lastactiveenum
- name: LastEvent
  property_count: 4
  slug: posthog-lastevent
- name: LegalDocumentCreator
  property_count: 2
  slug: posthog-legaldocumentcreator
- name: LegalDocumentDTO
  property_count: 7
  slug: posthog-legaldocumentdto
- name: LifecycleDataWarehouseNode
  property_count: 20
  slug: posthog-lifecycledatawarehousenode
- name: LifecycleFilter
  property_count: 4
  slug: posthog-lifecyclefilter
- name: LifecycleQuery
  property_count: 15
  slug: posthog-lifecyclequery
- name: LifecycleQueryResponse
  property_count: 7
  slug: posthog-lifecyclequeryresponse
- name: LifecycleToggle
  property_count: 0
  slug: posthog-lifecycletoggle
- name: LimitContext
  property_count: 0
  slug: posthog-limitcontext
- name: LiveDebuggerBreakpoint
  property_count: 8
  slug: posthog-live-debugger-breakpoint
- name: LiveDebuggerBreakpoint
  property_count: 8
  slug: posthog-livedebuggerbreakpoint
- name: LLMModelInfo
  property_count: 2
  slug: posthog-llmmodelinfo
- name: LLMModelsListResponse
  property_count: 1
  slug: posthog-llmmodelslistresponse
- name: LLMPrompt
  property_count: 13
  slug: posthog-llmprompt
- name: LLMPromptDuplicate
  property_count: 1
  slug: posthog-llmpromptduplicate
- name: LLMPromptEditOperation
  property_count: 2
  slug: posthog-llmprompteditoperation
- name: LLMPromptList
  property_count: 15
  slug: posthog-llmpromptlist
- name: LLMPromptOutlineEntry
  property_count: 2
  slug: posthog-llmpromptoutlineentry
- name: LLMPromptPublic
  property_count: 13
  slug: posthog-llmpromptpublic
- name: LLMPromptResolveResponse
  property_count: 3
  slug: posthog-llmpromptresolveresponse
- name: LLMPromptVersionSummary
  property_count: 5
  slug: posthog-llmpromptversionsummary
- name: LLMProviderEnum
  property_count: 0
  slug: posthog-llmproviderenum
- name: LLMProviderKey
  property_count: 15
  slug: posthog-llmproviderkey
- name: LLMProviderKeyStateEnum
  property_count: 0
  slug: posthog-llmproviderkeystateenum
- name: LLMSkillCreate
  property_count: 19
  slug: posthog-llmskill-create
- name: LLMSkill
  property_count: 19
  slug: posthog-llmskill
- name: LLMSkillCreate
  property_count: 19
  slug: posthog-llmskillcreate
- name: LLMSkillDuplicate
  property_count: 1
  slug: posthog-llmskillduplicate
- name: LLMSkillEditOperation
  property_count: 2
  slug: posthog-llmskilleditoperation
- name: LLMSkillFile
  property_count: 3
  slug: posthog-llmskillfile
- name: LLMSkillFileCreate
  property_count: 4
  slug: posthog-llmskillfilecreate
- name: LLMSkillFileEdit
  property_count: 2
  slug: posthog-llmskillfileedit
- name: LLMSkillFileInput
  property_count: 3
  slug: posthog-llmskillfileinput
- name: LLMSkillFileManifest
  property_count: 2
  slug: posthog-llmskillfilemanifest
- name: LLMSkillFileRename
  property_count: 3
  slug: posthog-llmskillfilerename
- name: LLMSkillList
  property_count: 17
  slug: posthog-llmskilllist
- name: LLMSkillOutlineEntry
  property_count: 2
  slug: posthog-llmskilloutlineentry
- name: LLMSkillResolveResponse
  property_count: 3
  slug: posthog-llmskillresolveresponse
- name: LLMSkillVersionSummary
  property_count: 5
  slug: posthog-llmskillversionsummary
- name: LLMTrace
  property_count: 20
  slug: posthog-llmtrace
- name: LLMTraceEvent
  property_count: 4
  slug: posthog-llmtraceevent
- name: LLMTracePerson
  property_count: 4
  slug: posthog-llmtraceperson
- name: LocalEvaluationResponse
  property_count: 3
  slug: posthog-local-evaluation-response
- name: LocalEvaluationResponse
  property_count: 3
  slug: posthog-localevaluationresponse
- name: LOFDetectorConfig
  property_count: 5
  slug: posthog-lofdetectorconfig
- name: _LogAttributeEntry
  property_count: 4
  slug: posthog-logattributeentry
- name: LogAttributeResult
  property_count: 4
  slug: posthog-logattributeresult
- name: LogAttributesQuery
  property_count: 14
  slug: posthog-logattributesquery
- name: LogAttributesQueryResponse
  property_count: 8
  slug: posthog-logattributesqueryresponse
- name: _LogAttributeValue
  property_count: 2
  slug: posthog-logattributevalue
- name: _LogEntry
  property_count: 13
  slug: posthog-logentry
- name: LogEntryPropertyFilter
  property_count: 5
  slug: posthog-logentrypropertyfilter
- name: LogPropertyFilter
  property_count: 5
  slug: posthog-logpropertyfilter
- name: _LogPropertyFilterOperatorEnum
  property_count: 0
  slug: posthog-logpropertyfilteroperatorenum
- name: LogPropertyFilterType
  property_count: 0
  slug: posthog-logpropertyfiltertype
- name: _LogPropertyFilterTypeEnum
  property_count: 0
  slug: posthog-logpropertyfiltertypeenum
- name: LogsAlertConfiguration
  property_count: 24
  slug: posthog-logs-alert-configuration
- name: LogsAlertSimulateRequest
  property_count: 8
  slug: posthog-logs-alert-simulate-request
- name: LogsAlertSimulateResponse
  property_count: 6
  slug: posthog-logs-alert-simulate-response
- name: LogsSamplingRule
  property_count: 13
  slug: posthog-logs-sampling-rule
- name: LogsAlertConfiguration
  property_count: 24
  slug: posthog-logsalertconfiguration
- name: LogsAlertConfigurationStateEnum
  property_count: 0
  slug: posthog-logsalertconfigurationstateenum
- name: LogsAlertCreateDestination
  property_count: 5
  slug: posthog-logsalertcreatedestination
- name: LogsAlertDeleteDestination
  property_count: 1
  slug: posthog-logsalertdeletedestination
- name: LogsAlertDestinationResponse
  property_count: 1
  slug: posthog-logsalertdestinationresponse
- name: LogsAlertEvent
  property_count: 9
  slug: posthog-logsalertevent
- name: LogsAlertEventKindEnum
  property_count: 0
  slug: posthog-logsalerteventkindenum
- name: LogsAlertSimulateBucket
  property_count: 6
  slug: posthog-logsalertsimulatebucket
- name: LogsAlertSimulateRequest
  property_count: 8
  slug: posthog-logsalertsimulaterequest
- name: LogsAlertSimulateResponse
  property_count: 6
  slug: posthog-logsalertsimulateresponse
- name: LogsAlertStateInterval
  property_count: 4
  slug: posthog-logsalertstateinterval
- name: _LogsAttributesResponse
  property_count: 2
  slug: posthog-logsattributesresponse
- name: _LogsCountBody
  property_count: 5
  slug: posthog-logscountbody
- name: _LogsCountRangeBucket
  property_count: 3
  slug: posthog-logscountrangebucket
- name: _LogsCountRangesBody
  property_count: 6
  slug: posthog-logscountrangesbody
- name: _LogsCountRangesRequest
  property_count: 1
  slug: posthog-logscountrangesrequest
- name: _LogsCountRangesResponse
  property_count: 2
  slug: posthog-logscountrangesresponse
- name: _LogsCountRequest
  property_count: 1
  slug: posthog-logscountrequest
- name: _LogsCountResponse
  property_count: 1
  slug: posthog-logscountresponse
- name: LogSeverityLevel
  property_count: 0
  slug: posthog-logseveritylevel
- name: LogsOrderBy
  property_count: 0
  slug: posthog-logsorderby
- name: LogsQuery
  property_count: 17
  slug: posthog-logsquery
- name: _LogsQueryBody
  property_count: 8
  slug: posthog-logsquerybody
- name: _LogsQueryRequest
  property_count: 1
  slug: posthog-logsqueryrequest
- name: LogsQueryResponse
  property_count: 12
  slug: posthog-logsqueryresponse
- name: LogsSamplingRule
  property_count: 13
  slug: posthog-logssamplingrule
- name: LogsSamplingRuleReorder
  property_count: 1
  slug: posthog-logssamplingrulereorder
- name: LogsSamplingRuleSimulateResponse
  property_count: 2
  slug: posthog-logssamplingrulesimulateresponse
- name: _LogsServiceActiveRule
  property_count: 3
  slug: posthog-logsserviceactiverule
- name: _LogsServiceAggregate
  property_count: 7
  slug: posthog-logsserviceaggregate
- name: _LogsServicesBody
  property_count: 5
  slug: posthog-logsservicesbody
- name: _LogsServiceSeverityBreakdown
  property_count: 4
  slug: posthog-logsserviceseveritybreakdown
- name: _LogsServicesRequest
  property_count: 1
  slug: posthog-logsservicesrequest
- name: _LogsServicesResponse
  property_count: 3
  slug: posthog-logsservicesresponse
- name: _LogsServicesSparklineBucket
  property_count: 3
  slug: posthog-logsservicessparklinebucket
- name: _LogsServicesSummary
  property_count: 2
  slug: posthog-logsservicessummary
- name: _LogsSparklineBody
  property_count: 6
  slug: posthog-logssparklinebody
- name: LogsSparklineBreakdownBy
  property_count: 0
  slug: posthog-logssparklinebreakdownby
- name: _LogsSparklineBucket
  property_count: 4
  slug: posthog-logssparklinebucket
- name: _LogsSparklineRequest
  property_count: 1
  slug: posthog-logssparklinerequest
- name: _LogsSparklineResponse
  property_count: 1
  slug: posthog-logssparklineresponse
- name: _LogsValuesResponse
  property_count: 2
  slug: posthog-logsvaluesresponse
- name: LogsView
  property_count: 8
  slug: posthog-logsview
- name: LogValueResult
  property_count: 2
  slug: posthog-logvalueresult
- name: LogValuesQuery
  property_count: 14
  slug: posthog-logvaluesquery
- name: LogValuesQueryResponse
  property_count: 7
  slug: posthog-logvaluesqueryresponse
- name: MADDetectorConfig
  property_count: 4
  slug: posthog-maddetectorconfig
- name: Mappings
  property_count: 4
  slug: posthog-mappings
- name: MarketingAnalyticsAggregatedQuery
  property_count: 22
  slug: posthog-marketinganalyticsaggregatedquery
- name: MarketingAnalyticsAggregatedQueryResponse
  property_count: 8
  slug: posthog-marketinganalyticsaggregatedqueryresponse
- name: MarketingAnalyticsDrillDownLevel
  property_count: 0
  slug: posthog-marketinganalyticsdrilldownlevel
- name: MarketingAnalyticsItem
  property_count: 7
  slug: posthog-marketinganalyticsitem
- name: MarketingAnalyticsOrderByEnum
  property_count: 0
  slug: posthog-marketinganalyticsorderbyenum
- name: MarketingAnalyticsTableQuery
  property_count: 25
  slug: posthog-marketinganalyticstablequery
- name: MarketingAnalyticsTableQueryResponse
  property_count: 13
  slug: posthog-marketinganalyticstablequeryresponse
- name: MarkToleratedInput
  property_count: 1
  slug: posthog-marktoleratedinput
- name: MatchedOn
  property_count: 0
  slug: posthog-matchedon
- name: MatchedOnEnum
  property_count: 0
  slug: posthog-matchedonenum
- name: MatchedRecording
  property_count: 2
  slug: posthog-matchedrecording
- name: MatchedRecordingEvent
  property_count: 2
  slug: posthog-matchedrecordingevent
- name: MaterializationMode
  property_count: 0
  slug: posthog-materializationmode
- name: MaterializationPreviewRequest
  property_count: 2
  slug: posthog-materializationpreviewrequest
- name: MaterializationType
  property_count: 0
  slug: posthog-materializationtype
- name: MaterializedColumnsOptimizationMode
  property_count: 0
  slug: posthog-materializedcolumnsoptimizationmode
- name: MathEnum
  property_count: 0
  slug: posthog-mathenum
- name: MathGroupTypeIndex
  property_count: 0
  slug: posthog-mathgrouptypeindex
- name: MCPAuthTypeEnum
  property_count: 0
  slug: posthog-mcpauthtypeenum
- name: MCPServerInstallation
  property_count: 15
  slug: posthog-mcpserver-installation
- name: MCPServerInstallationTool
  property_count: 10
  slug: posthog-mcpserver-installation-tool
- name: MCPServerInstallation
  property_count: 15
  slug: posthog-mcpserverinstallation
- name: MCPServerInstallationTool
  property_count: 10
  slug: posthog-mcpserverinstallationtool
- name: MCPServerInstallationToolApprovalStateEnum
  property_count: 0
  slug: posthog-mcpserverinstallationtoolapprovalstateenum
- name: MCPServerTemplate
  property_count: 8
  slug: posthog-mcpservertemplate
- name: MCPToolRequest
  property_count: 1
  slug: posthog-mcptool-request
- name: MCPToolResponse
  property_count: 5
  slug: posthog-mcptool-response
- name: MeanRetentionCalculation
  property_count: 0
  slug: posthog-meanretentioncalculation
- name: MeetingPlatformEnum
  property_count: 0
  slug: posthog-meetingplatformenum
- name: Merge
  property_count: 3
  slug: posthog-merge
- name: MessageMinimal
  property_count: 1
  slug: posthog-message-minimal
- name: Message
  property_count: 10
  slug: posthog-message
- name: MessageMinimal
  property_count: 1
  slug: posthog-messageminimal
- name: MessageSentiment
  property_count: 3
  slug: posthog-messagesentiment
- name: Method
  property_count: 0
  slug: posthog-method
- name: MethodEnum
  property_count: 0
  slug: posthog-methodenum
- name: Metric
  property_count: 0
  slug: posthog-metric
- name: Metrics
  property_count: 6
  slug: posthog-metrics
- name: MinimalFeatureFlag
  property_count: 13
  slug: posthog-minimalfeatureflag
- name: MinimalHedgehogConfig
  property_count: 4
  slug: posthog-minimalhedgehogconfig
- name: MinimalPerson
  property_count: 7
  slug: posthog-minimalperson
- name: ModelConfiguration
  property_count: 4
  slug: posthog-modelconfiguration
- name: ModelEnum
  property_count: 0
  slug: posthog-modelenum
- name: MultipleBreakdownOptions
  property_count: 1
  slug: posthog-multiplebreakdownoptions
- name: MultipleBreakdownType
  property_count: 0
  slug: posthog-multiplebreakdowntype
- name: MultipleVariantHandling
  property_count: 0
  slug: posthog-multiplevarianthandling
- name: MyFlagsResponse
  property_count: 2
  slug: posthog-myflagsresponse
- name: NetworkAccessLevelEnum
  property_count: 0
  slug: posthog-networkaccesslevelenum
- name: NoRunNeededInput
  property_count: 6
  slug: posthog-no-run-needed-input
- name: NonIntegratedConversionsTableQuery
  property_count: 23
  slug: posthog-nonintegratedconversionstablequery
- name: NonIntegratedConversionsTableQueryResponse
  property_count: 13
  slug: posthog-nonintegratedconversionstablequeryresponse
- name: NotebookCollabSave
  property_count: 7
  slug: posthog-notebook-collab-save
- name: Notebook
  property_count: 13
  slug: posthog-notebook
- name: NotebookCollabSave
  property_count: 7
  slug: posthog-notebookcollabsave
- name: NotebookMinimal
  property_count: 10
  slug: posthog-notebookminimal
- name: NotificationDestinationTypeEnum
  property_count: 0
  slug: posthog-notificationdestinationtypeenum
- name: NullEnum
  property_count: 0
  slug: posthog-nullenum
- name: NumericMetric
  property_count: 3
  slug: posthog-numericmetric
- name: NumericPropertyFilter
  property_count: 4
  slug: posthog-numericpropertyfilter
- name: NumericPropertyFilterOperatorEnum
  property_count: 0
  slug: posthog-numericpropertyfilteroperatorenum
- name: NumericScoreDefinitionConfig
  property_count: 3
  slug: posthog-numericscoredefinitionconfig
- name: OAuthRedirectResponse
  property_count: 1
  slug: posthog-oauthredirectresponse
- name: ObjectMediaPreview
  property_count: 9
  slug: posthog-object-media-preview
- name: ObjectMediaPreview
  property_count: 9
  slug: posthog-objectmediapreview
- name: OCSVMDetectorConfig
  property_count: 6
  slug: posthog-ocsvmdetectorconfig
- name: OnboardingSkipRequest
  property_count: 2
  slug: posthog-onboarding-skip-request
- name: OnErrorEnum
  property_count: 0
  slug: posthog-onerrorenum
- name: OrderBy
  property_count: 0
  slug: posthog-orderby
- name: OrderByEnum
  property_count: 0
  slug: posthog-orderbyenum
- name: OrderDirection1
  property_count: 0
  slug: posthog-orderdirection1
- name: OrderDirection2
  property_count: 0
  slug: posthog-orderdirection2
- name: OrganizationIntegration
  property_count: 7
  slug: posthog-organization-integration
- name: Organization
  property_count: 26
  slug: posthog-organization
- name: OrganizationBasic
  property_count: 9
  slug: posthog-organizationbasic
- name: OrganizationDomain
  property_count: 15
  slug: posthog-organizationdomain
- name: OrganizationIntegration
  property_count: 7
  slug: posthog-organizationintegration
- name: OrganizationIntegrationKindEnum
  property_count: 0
  slug: posthog-organizationintegrationkindenum
- name: OrganizationInvite
  property_count: 13
  slug: posthog-organizationinvite
- name: OrganizationMember
  property_count: 8
  slug: posthog-organizationmember
- name: OrganizationMembershipLevelEnum
  property_count: 0
  slug: posthog-organizationmembershiplevelenum
- name: OrganizationOAuthApplication
  property_count: 7
  slug: posthog-organizationoauthapplication
- name: OriginEnum
  property_count: 0
  slug: posthog-originenum
- name: OriginProductEnum
  property_count: 0
  slug: posthog-originproductenum
- name: Outcome
  property_count: 2
  slug: posthog-outcome
- name: OutdatedTrafficAlert
  property_count: 2
  slug: posthog-outdatedtrafficalert
- name: OutputTypeEnum
  property_count: 0
  slug: posthog-outputtypeenum
- name: OverallHealthEnum
  property_count: 0
  slug: posthog-overallhealthenum
- name: PageURL
  property_count: 1
  slug: posthog-pageurl
- name: PaginatedActionList
  property_count: 4
  slug: posthog-paginated-action-list
- name: PaginatedActivityLogList
  property_count: 4
  slug: posthog-paginated-activity-log-list
- name: PaginatedAlertList
  property_count: 4
  slug: posthog-paginated-alert-list
- name: PaginatedAsyncDeletionStatusList
  property_count: 4
  slug: posthog-paginated-async-deletion-status-list
- name: PaginatedBatchExportBackfillList
  property_count: 3
  slug: posthog-paginated-batch-export-backfill-list
- name: PaginatedBatchExportList
  property_count: 4
  slug: posthog-paginated-batch-export-list
- name: PaginatedClickhouseEventList
  property_count: 2
  slug: posthog-paginated-clickhouse-event-list
- name: PaginatedConversationMinimalList
  property_count: 4
  slug: posthog-paginated-conversation-minimal-list
- name: PaginatedCustomerJourneyList
  property_count: 4
  slug: posthog-paginated-customer-journey-list
- name: PaginatedCustomerProfileConfigList
  property_count: 4
  slug: posthog-paginated-customer-profile-config-list
- name: PaginatedDataColorThemeList
  property_count: 4
  slug: posthog-paginated-data-color-theme-list
- name: PaginatedDataWarehouseModelPathList
  property_count: 4
  slug: posthog-paginated-data-warehouse-model-path-list
- name: PaginatedDesktopRecordingList
  property_count: 4
  slug: posthog-paginated-desktop-recording-list
- name: PaginatedEarlyAccessFeatureList
  property_count: 4
  slug: posthog-paginated-early-access-feature-list
- name: PaginatedEventSchemaList
  property_count: 4
  slug: posthog-paginated-event-schema-list
- name: PaginatedExperimentHoldoutList
  property_count: 4
  slug: posthog-paginated-experiment-holdout-list
- name: PaginatedExperimentList
  property_count: 4
  slug: posthog-paginated-experiment-list
- name: PaginatedExperimentSavedMetricList
  property_count: 4
  slug: posthog-paginated-experiment-saved-metric-list
- name: PaginatedFileSystemShortcutList
  property_count: 4
  slug: posthog-paginated-file-system-shortcut-list
- name: PaginatedGroupUsageMetricList
  property_count: 4
  slug: posthog-paginated-group-usage-metric-list
- name: PaginatedHealthIssueList
  property_count: 4
  slug: posthog-paginated-health-issue-list
- name: PaginatedHogFunctionMinimalList
  property_count: 4
  slug: posthog-paginated-hog-function-minimal-list
- name: PaginatedHogFunctionTemplateList
  property_count: 4
  slug: posthog-paginated-hog-function-template-list
- name: PaginatedIntegrationConfigList
  property_count: 4
  slug: posthog-paginated-integration-config-list
- name: PaginatedLiveDebuggerBreakpointList
  property_count: 4
  slug: posthog-paginated-live-debugger-breakpoint-list
- name: PaginatedMCPServerInstallationList
  property_count: 4
  slug: posthog-paginated-mcpserver-installation-list
- name: PaginatedMCPServerInstallationToolList
  property_count: 4
  slug: posthog-paginated-mcpserver-installation-tool-list
- name: PaginatedMCPServerTemplateList
  property_count: 4
  slug: posthog-paginated-mcpserver-template-list
- name: PaginatedNotebookMinimalList
  property_count: 4
  slug: posthog-paginated-notebook-minimal-list
- name: PaginatedObjectMediaPreviewList
  property_count: 4
  slug: posthog-paginated-object-media-preview-list
- name: PaginatedOrganizationIntegrationList
  property_count: 4
  slug: posthog-paginated-organization-integration-list
- name: PaginatedPersistedFolderList
  property_count: 4
  slug: posthog-paginated-persisted-folder-list
- name: PaginatedPluginLogEntryList
  property_count: 4
  slug: posthog-paginated-plugin-log-entry-list
- name: PaginatedProductTourList
  property_count: 4
  slug: posthog-paginated-product-tour-list
- name: PaginatedRoleExternalReferenceList
  property_count: 4
  slug: posthog-paginated-role-external-reference-list
- name: PaginatedSandboxEnvironmentListList
  property_count: 4
  slug: posthog-paginated-sandbox-environment-list-list
- name: PaginatedSchemaPropertyGroupList
  property_count: 4
  slug: posthog-paginated-schema-property-group-list
- name: PaginatedSessionGroupSummaryMinimalList
  property_count: 4
  slug: posthog-paginated-session-group-summary-minimal-list
- name: PaginatedTaggerList
  property_count: 4
  slug: posthog-paginated-tagger-list
- name: PaginatedTaskAutomationList
  property_count: 4
  slug: posthog-paginated-task-automation-list
- name: PaginatedTeamBasicList
  property_count: 4
  slug: posthog-paginated-team-basic-list
- name: PaginatedThresholdWithAlertList
  property_count: 4
  slug: posthog-paginated-threshold-with-alert-list
- name: PaginatedTicketList
  property_count: 4
  slug: posthog-paginated-ticket-list
- name: PaginatedTicketViewList
  property_count: 4
  slug: posthog-paginated-ticket-view-list
- name: PaginatedUploadedMediaList
  property_count: 4
  slug: posthog-paginated-uploaded-media-list
- name: PaginatedUserInterviewList
  property_count: 4
  slug: posthog-paginated-user-interview-list
- name: PaginatedViewLinkList
  property_count: 4
  slug: posthog-paginated-view-link-list
- name: PaginatedWebExperimentsAPIList
  property_count: 4
  slug: posthog-paginated-web-experiments-apilist
- name: PaginatedActionList
  property_count: 4
  slug: posthog-paginatedactionlist
- name: PaginatedActivityLogList
  property_count: 4
  slug: posthog-paginatedactivityloglist
- name: PaginatedAlertList
  property_count: 4
  slug: posthog-paginatedalertlist
- name: PaginatedAnnotationList
  property_count: 4
  slug: posthog-paginatedannotationlist
- name: PaginatedApprovalPolicyList
  property_count: 4
  slug: posthog-paginatedapprovalpolicylist
- name: PaginatedAsyncDeletionStatusList
  property_count: 4
  slug: posthog-paginatedasyncdeletionstatuslist
- name: PaginatedBatchExportBackfillList
  property_count: 3
  slug: posthog-paginatedbatchexportbackfilllist
- name: PaginatedBatchExportList
  property_count: 4
  slug: posthog-paginatedbatchexportlist
- name: PaginatedBatchExportRunList
  property_count: 3
  slug: posthog-paginatedbatchexportrunlist
- name: PaginatedChangeRequestList
  property_count: 4
  slug: posthog-paginatedchangerequestlist
- name: PaginatedClickhouseEventList
  property_count: 2
  slug: posthog-paginatedclickhouseeventlist
- name: PaginatedClusteringJobList
  property_count: 4
  slug: posthog-paginatedclusteringjoblist
- name: PaginatedCohortList
  property_count: 4
  slug: posthog-paginatedcohortlist
- name: PaginatedCommentList
  property_count: 3
  slug: posthog-paginatedcommentlist
- name: PaginatedConversationMinimalList
  property_count: 4
  slug: posthog-paginatedconversationminimallist
- name: PaginatedCustomerJourneyList
  property_count: 4
  slug: posthog-paginatedcustomerjourneylist
- name: PaginatedCustomerProfileConfigList
  property_count: 4
  slug: posthog-paginatedcustomerprofileconfiglist
- name: PaginatedDashboardBasicList
  property_count: 4
  slug: posthog-paginateddashboardbasiclist
- name: PaginatedDashboardTemplateList
  property_count: 4
  slug: posthog-paginateddashboardtemplatelist
- name: PaginatedDataColorThemeList
  property_count: 4
  slug: posthog-paginateddatacolorthemelist
- name: PaginatedDataModelingJobList
  property_count: 3
  slug: posthog-paginateddatamodelingjoblist
- name: PaginatedDatasetItemList
  property_count: 4
  slug: posthog-paginateddatasetitemlist
- name: PaginatedDatasetList
  property_count: 4
  slug: posthog-paginateddatasetlist
- name: PaginatedDataWarehouseModelPathList
  property_count: 4
  slug: posthog-paginateddatawarehousemodelpathlist
- name: PaginatedDataWarehouseSavedQueryMinimalList
  property_count: 4
  slug: posthog-paginateddatawarehousesavedqueryminimallist
- name: PaginatedDesktopRecordingList
  property_count: 4
  slug: posthog-paginateddesktoprecordinglist
- name: PaginatedEarlyAccessFeatureList
  property_count: 4
  slug: posthog-paginatedearlyaccessfeaturelist
- name: PaginatedElementList
  property_count: 4
  slug: posthog-paginatedelementlist
- name: PaginatedEndpointResponseList
  property_count: 4
  slug: posthog-paginatedendpointresponselist
- name: PaginatedEndpointVersionResponseList
  property_count: 4
  slug: posthog-paginatedendpointversionresponselist
- name: PaginatedEnterpriseEventDefinitionList
  property_count: 4
  slug: posthog-paginatedenterpriseeventdefinitionlist
- name: PaginatedEnterprisePropertyDefinitionList
  property_count: 4
  slug: posthog-paginatedenterprisepropertydefinitionlist
- name: PaginatedErrorTrackingAssignmentRuleList
  property_count: 4
  slug: posthog-paginatederrortrackingassignmentrulelist
- name: PaginatedErrorTrackingFingerprintList
  property_count: 4
  slug: posthog-paginatederrortrackingfingerprintlist
- name: PaginatedErrorTrackingIssueFullList
  property_count: 4
  slug: posthog-paginatederrortrackingissuefulllist
- name: PaginatedErrorTrackingRecommendationList
  property_count: 4
  slug: posthog-paginatederrortrackingrecommendationlist
- name: PaginatedErrorTrackingReleaseList
  property_count: 4
  slug: posthog-paginatederrortrackingreleaselist
- name: PaginatedErrorTrackingSpikeEventList
  property_count: 4
  slug: posthog-paginatederrortrackingspikeeventlist
- name: PaginatedErrorTrackingStackFrameList
  property_count: 4
  slug: posthog-paginatederrortrackingstackframelist
- name: PaginatedErrorTrackingSuppressionRuleList
  property_count: 4
  slug: posthog-paginatederrortrackingsuppressionrulelist
- name: PaginatedErrorTrackingSymbolSetList
  property_count: 4
  slug: posthog-paginatederrortrackingsymbolsetlist
- name: PaginatedEvaluationList
  property_count: 4
  slug: posthog-paginatedevaluationlist
- name: PaginatedEvaluationReportList
  property_count: 4
  slug: posthog-paginatedevaluationreportlist
- name: PaginatedEvaluationReportRunList
  property_count: 4
  slug: posthog-paginatedevaluationreportrunlist
- name: PaginatedEventSchemaList
  property_count: 4
  slug: posthog-paginatedeventschemalist
- name: PaginatedExperimentHoldoutList
  property_count: 4
  slug: posthog-paginatedexperimentholdoutlist
- name: PaginatedExperimentList
  property_count: 4
  slug: posthog-paginatedexperimentlist
- name: PaginatedExperimentSavedMetricList
  property_count: 4
  slug: posthog-paginatedexperimentsavedmetriclist
- name: PaginatedExportedAssetList
  property_count: 4
  slug: posthog-paginatedexportedassetlist
- name: PaginatedExternalDataSchemaList
  property_count: 4
  slug: posthog-paginatedexternaldataschemalist
- name: PaginatedExternalDataSourceConnectionOptionList
  property_count: 4
  slug: posthog-paginatedexternaldatasourceconnectionoptionlist
- name: PaginatedExternalDataSourceSerializersList
  property_count: 4
  slug: posthog-paginatedexternaldatasourceserializerslist
- name: PaginatedFeatureFlagList
  property_count: 4
  slug: posthog-paginatedfeatureflaglist
- name: PaginatedFileSystemList
  property_count: 4
  slug: posthog-paginatedfilesystemlist
- name: PaginatedFileSystemShortcutList
  property_count: 4
  slug: posthog-paginatedfilesystemshortcutlist
- name: PaginatedGroupList
  property_count: 3
  slug: posthog-paginatedgrouplist
- name: PaginatedGroupUsageMetricList
  property_count: 4
  slug: posthog-paginatedgroupusagemetriclist
- name: PaginatedHealthIssueList
  property_count: 4
  slug: posthog-paginatedhealthissuelist
- name: PaginatedHeatmapScreenshotResponseList
  property_count: 4
  slug: posthog-paginatedheatmapscreenshotresponselist
- name: PaginatedHeatmapsResponseList
  property_count: 4
  slug: posthog-paginatedheatmapsresponselist
- name: PaginatedHogFlowMinimalList
  property_count: 4
  slug: posthog-paginatedhogflowminimallist
- name: PaginatedHogFlowScheduleList
  property_count: 4
  slug: posthog-paginatedhogflowschedulelist
- name: PaginatedHogFunctionMinimalList
  property_count: 4
  slug: posthog-paginatedhogfunctionminimallist
- name: PaginatedHogFunctionTemplateList
  property_count: 4
  slug: posthog-paginatedhogfunctiontemplatelist
- name: PaginatedInsightList
  property_count: 4
  slug: posthog-paginatedinsightlist
- name: PaginatedInsightVariableList
  property_count: 4
  slug: posthog-paginatedinsightvariablelist
- name: PaginatedIntegrationConfigList
  property_count: 4
  slug: posthog-paginatedintegrationconfiglist
- name: PaginatedLegalDocumentDTOList
  property_count: 4
  slug: posthog-paginatedlegaldocumentdtolist
- name: PaginatedLiveDebuggerBreakpointList
  property_count: 4
  slug: posthog-paginatedlivedebuggerbreakpointlist
- name: PaginatedLLMPromptListList
  property_count: 4
  slug: posthog-paginatedllmpromptlistlist
- name: PaginatedLLMProviderKeyList
  property_count: 4
  slug: posthog-paginatedllmproviderkeylist
- name: PaginatedLLMSkillListList
  property_count: 4
  slug: posthog-paginatedllmskilllistlist
- name: PaginatedLogsAlertConfigurationList
  property_count: 4
  slug: posthog-paginatedlogsalertconfigurationlist
- name: PaginatedLogsAlertEventList
  property_count: 4
  slug: posthog-paginatedlogsalerteventlist
- name: PaginatedLogsSamplingRuleList
  property_count: 4
  slug: posthog-paginatedlogssamplingrulelist
- name: PaginatedLogsViewList
  property_count: 4
  slug: posthog-paginatedlogsviewlist
- name: PaginatedMCPServerInstallationList
  property_count: 4
  slug: posthog-paginatedmcpserverinstallationlist
- name: PaginatedMCPServerInstallationToolList
  property_count: 4
  slug: posthog-paginatedmcpserverinstallationtoollist
- name: PaginatedMCPServerTemplateList
  property_count: 4
  slug: posthog-paginatedmcpservertemplatelist
- name: PaginatedNotebookMinimalList
  property_count: 4
  slug: posthog-paginatednotebookminimallist
- name: PaginatedObjectMediaPreviewList
  property_count: 4
  slug: posthog-paginatedobjectmediapreviewlist
- name: PaginatedOrganizationDomainList
  property_count: 4
  slug: posthog-paginatedorganizationdomainlist
- name: PaginatedOrganizationIntegrationList
  property_count: 4
  slug: posthog-paginatedorganizationintegrationlist
- name: PaginatedOrganizationInviteList
  property_count: 4
  slug: posthog-paginatedorganizationinvitelist
- name: PaginatedOrganizationList
  property_count: 4
  slug: posthog-paginatedorganizationlist
- name: PaginatedOrganizationMemberList
  property_count: 4
  slug: posthog-paginatedorganizationmemberlist
- name: PaginatedOrganizationOAuthApplicationList
  property_count: 4
  slug: posthog-paginatedorganizationoauthapplicationlist
- name: PaginatedPauseStateResponseList
  property_count: 4
  slug: posthog-paginatedpausestateresponselist
- name: PaginatedPersistedFolderList
  property_count: 4
  slug: posthog-paginatedpersistedfolderlist
- name: PaginatedPersonRecordList
  property_count: 4
  slug: posthog-paginatedpersonrecordlist
- name: PaginatedPluginLogEntryList
  property_count: 4
  slug: posthog-paginatedpluginlogentrylist
- name: PaginatedProductTourList
  property_count: 4
  slug: posthog-paginatedproducttourlist
- name: PaginatedProjectBackwardCompatBasicList
  property_count: 4
  slug: posthog-paginatedprojectbackwardcompatbasiclist
- name: PaginatedProjectSecretAPIKeyList
  property_count: 4
  slug: posthog-paginatedprojectsecretapikeylist
- name: PaginatedQuarantinedIdentifierEntryList
  property_count: 4
  slug: posthog-paginatedquarantinedidentifierentrylist
- name: PaginatedRepoList
  property_count: 4
  slug: posthog-paginatedrepolist
- name: PaginatedReviewQueueItemList
  property_count: 4
  slug: posthog-paginatedreviewqueueitemlist
- name: PaginatedReviewQueueList
  property_count: 4
  slug: posthog-paginatedreviewqueuelist
- name: PaginatedRoleExternalReferenceList
  property_count: 4
  slug: posthog-paginatedroleexternalreferencelist
- name: PaginatedRoleList
  property_count: 4
  slug: posthog-paginatedrolelist
- name: PaginatedRoleMembershipList
  property_count: 4
  slug: posthog-paginatedrolemembershiplist
- name: PaginatedRunList
  property_count: 4
  slug: posthog-paginatedrunlist
- name: PaginatedSandboxEnvironmentListList
  property_count: 4
  slug: posthog-paginatedsandboxenvironmentlistlist
- name: PaginatedSchemaPropertyGroupList
  property_count: 4
  slug: posthog-paginatedschemapropertygrouplist
- name: PaginatedScoreDefinitionList
  property_count: 4
  slug: posthog-paginatedscoredefinitionlist
- name: PaginatedSessionGroupSummaryMinimalList
  property_count: 4
  slug: posthog-paginatedsessiongroupsummaryminimallist
- name: PaginatedSessionRecordingList
  property_count: 4
  slug: posthog-paginatedsessionrecordinglist
- name: PaginatedSessionRecordingPlaylistList
  property_count: 4
  slug: posthog-paginatedsessionrecordingplaylistlist
- name: PaginatedSignalReportList
  property_count: 4
  slug: posthog-paginatedsignalreportlist
- name: PaginatedSignalSourceConfigList
  property_count: 4
  slug: posthog-paginatedsignalsourceconfiglist
- name: PaginatedSnapshotHistoryEntryList
  property_count: 4
  slug: posthog-paginatedsnapshothistoryentrylist
- name: PaginatedSnapshotList
  property_count: 4
  slug: posthog-paginatedsnapshotlist
- name: PaginatedSubscriptionDeliveryList
  property_count: 3
  slug: posthog-paginatedsubscriptiondeliverylist
- name: PaginatedSubscriptionList
  property_count: 4
  slug: posthog-paginatedsubscriptionlist
- name: PaginatedSurveyList
  property_count: 4
  slug: posthog-paginatedsurveylist
- name: PaginatedTableList
  property_count: 4
  slug: posthog-paginatedtablelist
- name: PaginatedTaggerList
  property_count: 4
  slug: posthog-paginatedtaggerlist
- name: PaginatedTaskAutomationList
  property_count: 4
  slug: posthog-paginatedtaskautomationlist
- name: PaginatedTaskList
  property_count: 4
  slug: posthog-paginatedtasklist
- name: PaginatedTaskRunDetailList
  property_count: 4
  slug: posthog-paginatedtaskrundetaillist
- name: PaginatedTeamBasicList
  property_count: 4
  slug: posthog-paginatedteambasiclist
- name: PaginatedThresholdWithAlertList
  property_count: 4
  slug: posthog-paginatedthresholdwithalertlist
- name: PaginatedTicketList
  property_count: 4
  slug: posthog-paginatedticketlist
- name: PaginatedTicketViewList
  property_count: 4
  slug: posthog-paginatedticketviewlist
- name: PaginatedToleratedHashEntryList
  property_count: 4
  slug: posthog-paginatedtoleratedhashentrylist
- name: PaginatedTraceReviewList
  property_count: 4
  slug: posthog-paginatedtracereviewlist
- name: PaginatedUserGitHubIntegrationListResponseList
  property_count: 4
  slug: posthog-paginatedusergithubintegrationlistresponselist
- name: PaginatedUserInterviewList
  property_count: 4
  slug: posthog-paginateduserinterviewlist
- name: PaginatedUserList
  property_count: 4
  slug: posthog-paginateduserlist
- name: PaginatedViewLinkList
  property_count: 4
  slug: posthog-paginatedviewlinklist
- name: PaginatedWebExperimentsAPIList
  property_count: 4
  slug: posthog-paginatedwebexperimentsapilist
- name: PatchedAction
  property_count: 19
  slug: posthog-patched-action
- name: PatchedAlert
  property_count: 25
  slug: posthog-patched-alert
- name: PatchedBatchExport
  property_count: 19
  slug: posthog-patched-batch-export
- name: PatchedConversation
  property_count: 15
  slug: posthog-patched-conversation
- name: PatchedCustomerJourney
  property_count: 7
  slug: posthog-patched-customer-journey
- name: PatchedCustomerProfileConfig
  property_count: 6
  slug: posthog-patched-customer-profile-config
- name: PatchedDataColorTheme
  property_count: 6
  slug: posthog-patched-data-color-theme
- name: PatchedDataWarehouseSavedQuery
  property_count: 23
  slug: posthog-patched-data-warehouse-saved-query
- name: PatchedDesktopRecording
  property_count: 25
  slug: posthog-patched-desktop-recording
- name: PatchedEarlyAccessFeature
  property_count: 8
  slug: posthog-patched-early-access-feature
- name: PatchedElement
  property_count: 9
  slug: posthog-patched-element
- name: PatchedErrorTrackingGroupingRule
  property_count: 9
  slug: posthog-patched-error-tracking-grouping-rule
- name: PatchedErrorTrackingIssueFull
  property_count: 8
  slug: posthog-patched-error-tracking-issue-full
- name: PatchedEvaluationReport
  property_count: 18
  slug: posthog-patched-evaluation-report
- name: PatchedEvaluation
  property_count: 16
  slug: posthog-patched-evaluation
- name: PatchedEventSchema
  property_count: 6
  slug: posthog-patched-event-schema
- name: PatchedExperimentHoldout
  property_count: 7
  slug: posthog-patched-experiment-holdout
- name: PatchedExperimentSavedMetric
  property_count: 9
  slug: posthog-patched-experiment-saved-metric
- name: PatchedExperiment
  property_count: 36
  slug: posthog-patched-experiment
- name: PatchedExternalDataSchema
  property_count: 17
  slug: posthog-patched-external-data-schema
- name: PatchedFeatureFlagPartialUpdateRequestSchema
  property_count: 6
  slug: posthog-patched-feature-flag-partial-update-request-schema
- name: PatchedFileSystemShortcut
  property_count: 7
  slug: posthog-patched-file-system-shortcut
- name: PatchedGroupType
  property_count: 7
  slug: posthog-patched-group-type
- name: PatchedGroupUsageMetric
  property_count: 8
  slug: posthog-patched-group-usage-metric
- name: PatchedHealthIssue
  property_count: 9
  slug: posthog-patched-health-issue
- name: PatchedHeatmapScreenshotResponse
  property_count: 15
  slug: posthog-patched-heatmap-screenshot-response
- name: PatchedHogFlowActionEmailUpdate
  property_count: 5
  slug: posthog-patched-hog-flow-action-email-update
- name: PatchedHogFunctionRearrange
  property_count: 1
  slug: posthog-patched-hog-function-rearrange
- name: PatchedHogFunction
  property_count: 24
  slug: posthog-patched-hog-function
- name: PatchedInsight
  property_count: 36
  slug: posthog-patched-insight
- name: PatchedIntegrationConfig
  property_count: 7
  slug: posthog-patched-integration-config
- name: PatchedJsSnippetVersion
  property_count: 1
  slug: posthog-patched-js-snippet-version
- name: PatchedLiveDebuggerBreakpoint
  property_count: 8
  slug: posthog-patched-live-debugger-breakpoint
- name: PatchedLogsAlertConfiguration
  property_count: 24
  slug: posthog-patched-logs-alert-configuration
- name: PatchedLogsSamplingRule
  property_count: 13
  slug: posthog-patched-logs-sampling-rule
- name: PatchedNotebook
  property_count: 13
  slug: posthog-patched-notebook
- name: PatchedObjectMediaPreview
  property_count: 9
  slug: posthog-patched-object-media-preview
- name: PatchedOrganizationIntegration
  property_count: 7
  slug: posthog-patched-organization-integration
- name: PatchedOrganization
  property_count: 26
  slug: posthog-patched-organization
- name: PatchedPersistedFolder
  property_count: 6
  slug: posthog-patched-persisted-folder
- name: PatchedPersonRecord
  property_count: 7
  slug: posthog-patched-person-record
- name: PatchedProductTourSerializerCreateUpdateOnly
  property_count: 16
  slug: posthog-patched-product-tour-serializer-create-update-only
- name: PatchedProjectBackwardCompat
  property_count: 69
  slug: posthog-patched-project-backward-compat
- name: PatchedProxyRecordUpdate
  property_count: 1
  slug: posthog-patched-proxy-record-update
- name: PatchedSandboxEnvironment
  property_count: 14
  slug: posthog-patched-sandbox-environment
- name: PatchedSchemaPropertyGroup
  property_count: 8
  slug: posthog-patched-schema-property-group
- name: PatchedSessionGroupSummary
  property_count: 9
  slug: posthog-patched-session-group-summary
- name: PatchedSessionRecordingPlaylist
  property_count: 16
  slug: posthog-patched-session-recording-playlist
- name: PatchedSessionRecording
  property_count: 27
  slug: posthog-patched-session-recording
- name: PatchedSessionSummariesConfig
  property_count: 1
  slug: posthog-patched-session-summaries-config
- name: PatchedSignalScoutConfigUpdate
  property_count: 27
  slug: posthog-patched-signal-scout-config-update
- name: PatchedSubscription
  property_count: 25
  slug: posthog-patched-subscription
- name: PatchedSurveySerializerCreateUpdateOnlySchema
  property_count: 37
  slug: posthog-patched-survey-serializer-create-update-only-schema
- name: PatchedTable
  property_count: 13
  slug: posthog-patched-table
- name: PatchedTagger
  property_count: 12
  slug: posthog-patched-tagger
- name: PatchedTaskAutomation
  property_count: 16
  slug: posthog-patched-task-automation
- name: PatchedTaskRunUpdate
  property_count: 8
  slug: posthog-patched-task-run-update
- name: PatchedTeam
  property_count: 85
  slug: posthog-patched-team
- name: PatchedTicket
  property_count: 31
  slug: posthog-patched-ticket
- name: PatchedUserInterview
  property_count: 7
  slug: posthog-patched-user-interview
- name: PatchedUser
  property_count: 40
  slug: posthog-patched-user
- name: PatchedViewLink
  property_count: 10
  slug: posthog-patched-view-link
- name: PatchedWebExperimentsAPI
  property_count: 5
  slug: posthog-patched-web-experiments-api
- name: PatchedAction
  property_count: 19
  slug: posthog-patchedaction
- name: PatchedAddPersonsToStaticCohortRequest
  property_count: 1
  slug: posthog-patchedaddpersonstostaticcohortrequest
- name: PatchedAlert
  property_count: 25
  slug: posthog-patchedalert
- name: PatchedAnnotation
  property_count: 15
  slug: posthog-patchedannotation
- name: PatchedApprovalPolicy
  property_count: 12
  slug: posthog-patchedapprovalpolicy
- name: PatchedBatchExport
  property_count: 19
  slug: posthog-patchedbatchexport
- name: PatchedClusteringJob
  property_count: 7
  slug: posthog-patchedclusteringjob
- name: PatchedCohort
  property_count: 22
  slug: posthog-patchedcohort
- name: PatchedComment
  property_count: 13
  slug: posthog-patchedcomment
- name: PatchedConversation
  property_count: 15
  slug: posthog-patchedconversation
- name: PatchedCustomerJourney
  property_count: 7
  slug: posthog-patchedcustomerjourney
- name: PatchedCustomerProfileConfig
  property_count: 6
  slug: posthog-patchedcustomerprofileconfig
- name: PatchedDashboard
  property_count: 31
  slug: posthog-patcheddashboard
- name: PatchedDashboardTemplate
  property_count: 15
  slug: posthog-patcheddashboardtemplate
- name: PatchedDataColorTheme
  property_count: 6
  slug: posthog-patcheddatacolortheme
- name: PatchedDataset
  property_count: 9
  slug: posthog-patcheddataset
- name: PatchedDatasetItem
  property_count: 13
  slug: posthog-patcheddatasetitem
- name: PatchedDataWarehouseSavedQuery
  property_count: 23
  slug: posthog-patcheddatawarehousesavedquery
- name: PatchedDataWarehouseSavedQueryFolder
  property_count: 6
  slug: posthog-patcheddatawarehousesavedqueryfolder
- name: PatchedDesktopRecording
  property_count: 25
  slug: posthog-patcheddesktoprecording
- name: PatchedEarlyAccessFeature
  property_count: 8
  slug: posthog-patchedearlyaccessfeature
- name: PatchedElement
  property_count: 9
  slug: posthog-patchedelement
- name: PatchedEndpointRequest
  property_count: 10
  slug: posthog-patchedendpointrequest
- name: PatchedEnterpriseEventDefinition
  property_count: 24
  slug: posthog-patchedenterpriseeventdefinition
- name: PatchedEnterprisePropertyDefinition
  property_count: 13
  slug: posthog-patchedenterprisepropertydefinition
- name: PatchedErrorTrackingAssignmentRule
  property_count: 7
  slug: posthog-patchederrortrackingassignmentrule
- name: PatchedErrorTrackingAssignmentRuleUpdateRequest
  property_count: 2
  slug: posthog-patchederrortrackingassignmentruleupdaterequest
- name: PatchedErrorTrackingGroupingRule
  property_count: 9
  slug: posthog-patchederrortrackinggroupingrule
- name: PatchedErrorTrackingIssueFull
  property_count: 8
  slug: posthog-patchederrortrackingissuefull
- name: PatchedErrorTrackingRelease
  property_count: 7
  slug: posthog-patchederrortrackingrelease
- name: PatchedErrorTrackingSpikeDetectionConfig
  property_count: 3
  slug: posthog-patchederrortrackingspikedetectionconfig
- name: PatchedErrorTrackingSuppressionRule
  property_count: 7
  slug: posthog-patchederrortrackingsuppressionrule
- name: PatchedErrorTrackingSymbolSet
  property_count: 8
  slug: posthog-patchederrortrackingsymbolset
- name: PatchedEvaluation
  property_count: 16
  slug: posthog-patchedevaluation
- name: PatchedEvaluationReport
  property_count: 18
  slug: posthog-patchedevaluationreport
- name: PatchedEventSchema
  property_count: 6
  slug: posthog-patchedeventschema
- name: PatchedExperiment
  property_count: 36
  slug: posthog-patchedexperiment
- name: PatchedExperimentHoldout
  property_count: 7
  slug: posthog-patchedexperimentholdout
- name: PatchedExperimentSavedMetric
  property_count: 9
  slug: posthog-patchedexperimentsavedmetric
- name: PatchedExternalDataSchema
  property_count: 17
  slug: posthog-patchedexternaldataschema
- name: PatchedExternalDataSourceBulkUpdateSchemas
  property_count: 1
  slug: posthog-patchedexternaldatasourcebulkupdateschemas
- name: PatchedExternalDataSourceSerializers
  property_count: 19
  slug: posthog-patchedexternaldatasourceserializers
- name: PatchedFeatureFlagPartialUpdateRequestSchema
  property_count: 6
  slug: posthog-patchedfeatureflagpartialupdaterequestschema
- name: PatchedFileSystem
  property_count: 10
  slug: posthog-patchedfilesystem
- name: PatchedFileSystemShortcut
  property_count: 7
  slug: posthog-patchedfilesystemshortcut
- name: PatchedGroupType
  property_count: 7
  slug: posthog-patchedgrouptype
- name: PatchedGroupUsageMetric
  property_count: 8
  slug: posthog-patchedgroupusagemetric
- name: PatchedHealthIssue
  property_count: 9
  slug: posthog-patchedhealthissue
- name: PatchedHeatmapScreenshotResponse
  property_count: 15
  slug: posthog-patchedheatmapscreenshotresponse
- name: PatchedHogFlow
  property_count: 17
  slug: posthog-patchedhogflow
- name: PatchedHogFunction
  property_count: 24
  slug: posthog-patchedhogfunction
- name: PatchedHogFunctionRearrange
  property_count: 1
  slug: posthog-patchedhogfunctionrearrange
- name: PatchedInsight
  property_count: 36
  slug: posthog-patchedinsight
- name: PatchedInsightVariable
  property_count: 8
  slug: posthog-patchedinsightvariable
- name: PatchedIntegrationConfig
  property_count: 7
  slug: posthog-patchedintegrationconfig
- name: PatchedJsSnippetVersion
  property_count: 1
  slug: posthog-patchedjssnippetversion
- name: PatchedLiveDebuggerBreakpoint
  property_count: 8
  slug: posthog-patchedlivedebuggerbreakpoint
- name: PatchedLLMPromptPublish
  property_count: 3
  slug: posthog-patchedllmpromptpublish
- name: PatchedLLMProviderKey
  property_count: 15
  slug: posthog-patchedllmproviderkey
- name: PatchedLLMSkillPublish
  property_count: 10
  slug: posthog-patchedllmskillpublish
- name: PatchedLogsAlertConfiguration
  property_count: 24
  slug: posthog-patchedlogsalertconfiguration
- name: PatchedLogsSamplingRule
  property_count: 13
  slug: posthog-patchedlogssamplingrule
- name: PatchedLogsView
  property_count: 8
  slug: posthog-patchedlogsview
- name: PatchedMCPServerInstallationUpdate
  property_count: 3
  slug: posthog-patchedmcpserverinstallationupdate
- name: PatchedNotebook
  property_count: 13
  slug: posthog-patchednotebook
- name: PatchedObjectMediaPreview
  property_count: 9
  slug: posthog-patchedobjectmediapreview
- name: PatchedOrganization
  property_count: 26
  slug: posthog-patchedorganization
- name: PatchedOrganizationDomain
  property_count: 15
  slug: posthog-patchedorganizationdomain
- name: PatchedOrganizationIntegration
  property_count: 7
  slug: posthog-patchedorganizationintegration
- name: PatchedOrganizationMember
  property_count: 8
  slug: posthog-patchedorganizationmember
- name: PatchedPersistedFolder
  property_count: 6
  slug: posthog-patchedpersistedfolder
- name: PatchedPersonRecord
  property_count: 7
  slug: posthog-patchedpersonrecord
- name: PatchedPinnedSceneTabs
  property_count: 2
  slug: posthog-patchedpinnedscenetabs
- name: PatchedProductTourSerializerCreateUpdateOnly
  property_count: 16
  slug: posthog-patchedproducttourserializercreateupdateonly
- name: PatchedProjectBackwardCompat
  property_count: 69
  slug: posthog-patchedprojectbackwardcompat
- name: PatchedProjectSecretAPIKey
  property_count: 9
  slug: posthog-patchedprojectsecretapikey
- name: PatchedRemovePersonRequest
  property_count: 1
  slug: posthog-patchedremovepersonrequest
- name: PatchedReviewQueueItemUpdate
  property_count: 1
  slug: posthog-patchedreviewqueueitemupdate
- name: PatchedReviewQueueUpdate
  property_count: 1
  slug: posthog-patchedreviewqueueupdate
- name: PatchedRole
  property_count: 6
  slug: posthog-patchedrole
- name: PatchedSandboxEnvironment
  property_count: 14
  slug: posthog-patchedsandboxenvironment
- name: PatchedSchemaPropertyGroup
  property_count: 8
  slug: posthog-patchedschemapropertygroup
- name: PatchedScoreDefinitionMetadata
  property_count: 3
  slug: posthog-patchedscoredefinitionmetadata
- name: PatchedSessionGroupSummary
  property_count: 9
  slug: posthog-patchedsessiongroupsummary
- name: PatchedSessionRecording
  property_count: 27
  slug: posthog-patchedsessionrecording
- name: PatchedSessionRecordingPlaylist
  property_count: 16
  slug: posthog-patchedsessionrecordingplaylist
- name: PatchedSessionSummariesConfig
  property_count: 1
  slug: posthog-patchedsessionsummariesconfig
- name: PatchedSignalSourceConfig
  property_count: 8
  slug: posthog-patchedsignalsourceconfig
- name: PatchedSubscription
  property_count: 25
  slug: posthog-patchedsubscription
- name: PatchedSurveySerializerCreateUpdateOnlySchema
  property_count: 37
  slug: posthog-patchedsurveyserializercreateupdateonlyschema
- name: PatchedTable
  property_count: 13
  slug: posthog-patchedtable
- name: PatchedTagger
  property_count: 12
  slug: posthog-patchedtagger
- name: PatchedTask
  property_count: 19
  slug: posthog-patchedtask
- name: PatchedTaskAutomation
  property_count: 16
  slug: posthog-patchedtaskautomation
- name: PatchedTaskRunSetOutputRequest
  property_count: 1
  slug: posthog-patchedtaskrunsetoutputrequest
- name: PatchedTaskRunUpdate
  property_count: 8
  slug: posthog-patchedtaskrunupdate
- name: PatchedTeam
  property_count: 85
  slug: posthog-patchedteam
- name: PatchedTicket
  property_count: 31
  slug: posthog-patchedticket
- name: PatchedToolApprovalUpdate
  property_count: 1
  slug: posthog-patchedtoolapprovalupdate
- name: PatchedTraceReviewUpdate
  property_count: 4
  slug: posthog-patchedtracereviewupdate
- name: PatchedUpdateRepoRequestInput
  property_count: 2
  slug: posthog-patchedupdatereporequestinput
- name: PatchedUser
  property_count: 40
  slug: posthog-patcheduser
- name: PatchedUserInterview
  property_count: 7
  slug: posthog-patcheduserinterview
- name: PatchedViewLink
  property_count: 10
  slug: posthog-patchedviewlink
- name: PatchedWebExperimentsAPI
  property_count: 5
  slug: posthog-patchedwebexperimentsapi
- name: PathCleaningFilter
  property_count: 3
  slug: posthog-pathcleaningfilter
- name: PathsFilter
  property_count: 16
  slug: posthog-pathsfilter
- name: PathsLink
  property_count: 4
  slug: posthog-pathslink
- name: PathsQuery
  property_count: 13
  slug: posthog-pathsquery
- name: PathsQueryResponse
  property_count: 7
  slug: posthog-pathsqueryresponse
- name: PathType
  property_count: 0
  slug: posthog-pathtype
- name: PauseResponse
  property_count: 2
  slug: posthog-pauseresponse
- name: PauseStateResponse
  property_count: 1
  slug: posthog-pausestateresponse
- name: PauseUntilRequest
  property_count: 1
  slug: posthog-pauseuntilrequest
- name: PCADetectorConfig
  property_count: 4
  slug: posthog-pcadetectorconfig
- name: PendingInvite
  property_count: 5
  slug: posthog-pendinginvite
- name: PersistedFolder
  property_count: 6
  slug: posthog-persisted-folder
- name: PersistedFolder
  property_count: 6
  slug: posthog-persistedfolder
- name: PersistedFolderTypeEnum
  property_count: 0
  slug: posthog-persistedfoldertypeenum
- name: PersonBulkDeleteRequest
  property_count: 5
  slug: posthog-person-bulk-delete-request
- name: PersonBulkDeleteResponse
  property_count: 5
  slug: posthog-person-bulk-delete-response
- name: PersonPropertiesAtTimeResponse
  property_count: 9
  slug: posthog-person-properties-at-time-response
- name: PersonRecord
  property_count: 7
  slug: posthog-person-record
- name: Person
  property_count: 3
  slug: posthog-person
- name: PersonBulkDeleteRequest
  property_count: 5
  slug: posthog-personbulkdeleterequest
- name: PersonBulkDeleteResponse
  property_count: 5
  slug: posthog-personbulkdeleteresponse
- name: PersonDeletePropertyRequest
  property_count: 1
  slug: posthog-persondeletepropertyrequest
- name: PersonFilter
  property_count: 8
  slug: posthog-personfilter
- name: PersonPropertiesAtTimeDebug
  property_count: 5
  slug: posthog-personpropertiesattimedebug
- name: PersonPropertiesAtTimeMetadata
  property_count: 7
  slug: posthog-personpropertiesattimemetadata
- name: PersonPropertiesAtTimeResponse
  property_count: 9
  slug: posthog-personpropertiesattimeresponse
- name: PersonPropertyFilter
  property_count: 5
  slug: posthog-personpropertyfilter
- name: PersonRecord
  property_count: 7
  slug: posthog-personrecord
- name: PersonsArgMaxVersion
  property_count: 0
  slug: posthog-personsargmaxversion
- name: PersonsJoinMode
  property_count: 0
  slug: posthog-personsjoinmode
- name: PersonsNode
  property_count: 12
  slug: posthog-personsnode
- name: PersonsOnEventsMode
  property_count: 0
  slug: posthog-personsoneventsmode
- name: PersonType
  property_count: 8
  slug: posthog-persontype
- name: PersonUpdatePropertyRequest
  property_count: 2
  slug: posthog-personupdatepropertyrequest
- name: PinnedSceneTab
  property_count: 11
  slug: posthog-pinnedscenetab
- name: PinnedSceneTabs
  property_count: 2
  slug: posthog-pinnedscenetabs
- name: PluginLogEntry
  property_count: 9
  slug: posthog-pluginlogentry
- name: PluginLogEntrySourceEnum
  property_count: 0
  slug: posthog-pluginlogentrysourceenum
- name: PluginLogEntryTypeEnum
  property_count: 0
  slug: posthog-pluginlogentrytypeenum
- name: PluginsAccessLevelEnum
  property_count: 0
  slug: posthog-pluginsaccesslevelenum
- name: Population
  property_count: 4
  slug: posthog-population
- name: Position
  property_count: 0
  slug: posthog-position
- name: PrAuthorshipModeEnum
  property_count: 0
  slug: posthog-prauthorshipmodeenum
- name: PrecomputationMode
  property_count: 0
  slug: posthog-precomputationmode
- name: PreprocessingConfig
  property_count: 3
  slug: posthog-preprocessingconfig
- name: PriorityEnum
  property_count: 0
  slug: posthog-priorityenum
- name: ProductTour
  property_count: 16
  slug: posthog-product-tour
- name: ProductTourSerializerCreateUpdateOnly
  property_count: 16
  slug: posthog-product-tour-serializer-create-update-only
- name: ProductTour
  property_count: 16
  slug: posthog-producttour
- name: ProductTourSerializerCreateUpdateOnly
  property_count: 16
  slug: posthog-producttourserializercreateupdateonly
- name: ProductTourSerializerCreateUpdateOnlyCreationContextEnum
  property_count: 0
  slug: posthog-producttourserializercreateupdateonlycreationcontextenum
- name: ProjectBackwardCompat
  property_count: 69
  slug: posthog-project-backward-compat
- name: ProjectBackwardCompat
  property_count: 69
  slug: posthog-projectbackwardcompat
- name: ProjectBackwardCompatBasic
  property_count: 11
  slug: posthog-projectbackwardcompatbasic
- name: ProjectSecretAPIKey
  property_count: 9
  slug: posthog-projectsecretapikey
- name: PromotedPropertiesResponse
  property_count: 1
  slug: posthog-promotedpropertiesresponse
- name: Property
  property_count: 2
  slug: posthog-property
- name: PropertyDefinitionTypeEnum
  property_count: 0
  slug: posthog-propertydefinitiontypeenum
- name: PropertyFilterTypeEnum
  property_count: 0
  slug: posthog-propertyfiltertypeenum
- name: PropertyGroupFilter
  property_count: 2
  slug: posthog-propertygroupfilter
- name: PropertyGroupFilterValue
  property_count: 2
  slug: posthog-propertygroupfiltervalue
- name: PropertyGroupOperator
  property_count: 0
  slug: posthog-propertygroupoperator
- name: PropertyGroupsMode
  property_count: 0
  slug: posthog-propertygroupsmode
- name: PropertyGroupTypeEnum
  property_count: 0
  slug: posthog-propertygrouptypeenum
- name: PropertyItem
  property_count: 4
  slug: posthog-propertyitem
- name: PropertyItemOperatorEnum
  property_count: 0
  slug: posthog-propertyitemoperatorenum
- name: PropertyMathType
  property_count: 0
  slug: posthog-propertymathtype
- name: PropertyOperator
  property_count: 0
  slug: posthog-propertyoperator
- name: PropertyType
  property_count: 0
  slug: posthog-propertytype
- name: PropertyValueItem
  property_count: 2
  slug: posthog-propertyvalueitem
- name: PropertyValuesQuery
  property_count: 10
  slug: posthog-propertyvaluesquery
- name: PropertyValuesQueryResponse
  property_count: 7
  slug: posthog-propertyvaluesqueryresponse
- name: ProvisionWarehouseRequest
  property_count: 1
  slug: posthog-provisionwarehouserequest
- name: ProvisionWarehouseResponse
  property_count: 2
  slug: posthog-provisionwarehouseresponse
- name: ProxyRecord_2
  property_count: 10
  slug: posthog-proxy-record-2
- name: ProxyRecordListResponse
  property_count: 2
  slug: posthog-proxy-record-list-response
- name: ProxyRecord
  property_count: 8
  slug: posthog-proxy-record
- name: ProxyRecord
  property_count: 8
  slug: posthog-proxyrecord
- name: ProxyRecordListResponse
  property_count: 2
  slug: posthog-proxyrecordlistresponse
- name: ProxyRecordStatusEnum
  property_count: 0
  slug: posthog-proxyrecordstatusenum
- name: QuarantineLiftEntry
  property_count: 17
  slug: posthog-quarantine-lift-entry
- name: QuarantinedIdentifierEntry
  property_count: 8
  slug: posthog-quarantinedidentifierentry
- name: QuarantineInput
  property_count: 3
  slug: posthog-quarantineinput
- name: QueryRequest
  property_count: 8
  slug: posthog-query-request
- name: QueryResponseAlternative
  property_count: 0
  slug: posthog-query-response-alternative
- name: QueryScanResponse
  property_count: 1
  slug: posthog-query-scan-response
- name: QueryStatusResponse
  property_count: 1
  slug: posthog-query-status-response
- name: QueryUpgradeRequest
  property_count: 1
  slug: posthog-query-upgrade-request
- name: QueryUpgradeResponse
  property_count: 1
  slug: posthog-query-upgrade-response
- name: QueryIndexUsage
  property_count: 0
  slug: posthog-queryindexusage
- name: QueryLogTags
  property_count: 3
  slug: posthog-querylogtags
- name: QueryRequest
  property_count: 8
  slug: posthog-queryrequest
- name: QueryResponseAlternative
  property_count: 0
  slug: posthog-queryresponsealternative
- name: QueryResponseAlternative1
  property_count: 13
  slug: posthog-queryresponsealternative1
- name: QueryResponseAlternative10
  property_count: 3
  slug: posthog-queryresponsealternative10
- name: QueryResponseAlternative11
  property_count: 12
  slug: posthog-queryresponsealternative11
- name: QueryResponseAlternative14
  property_count: 11
  slug: posthog-queryresponsealternative14
- name: QueryResponseAlternative15
  property_count: 10
  slug: posthog-queryresponsealternative15
- name: QueryResponseAlternative16
  property_count: 7
  slug: posthog-queryresponsealternative16
- name: QueryResponseAlternative17
  property_count: 11
  slug: posthog-queryresponsealternative17
- name: QueryResponseAlternative18
  property_count: 10
  slug: posthog-queryresponsealternative18
- name: QueryResponseAlternative19
  property_count: 11
  slug: posthog-queryresponsealternative19
- name: QueryResponseAlternative2
  property_count: 12
  slug: posthog-queryresponsealternative2
- name: QueryResponseAlternative20
  property_count: 16
  slug: posthog-queryresponsealternative20
- name: QueryResponseAlternative21
  property_count: 6
  slug: posthog-queryresponsealternative21
- name: QueryResponseAlternative22
  property_count: 10
  slug: posthog-queryresponsealternative22
- name: QueryResponseAlternative23
  property_count: 11
  slug: posthog-queryresponsealternative23
- name: QueryResponseAlternative24
  property_count: 14
  slug: posthog-queryresponsealternative24
- name: QueryResponseAlternative25
  property_count: 13
  slug: posthog-queryresponsealternative25
- name: QueryResponseAlternative27
  property_count: 7
  slug: posthog-queryresponsealternative27
- name: QueryResponseAlternative28
  property_count: 9
  slug: posthog-queryresponsealternative28
- name: QueryResponseAlternative29
  property_count: 3
  slug: posthog-queryresponsealternative29
- name: QueryResponseAlternative3
  property_count: 13
  slug: posthog-queryresponsealternative3
- name: QueryResponseAlternative30
  property_count: 9
  slug: posthog-queryresponsealternative30
- name: QueryResponseAlternative31
  property_count: 8
  slug: posthog-queryresponsealternative31
- name: QueryResponseAlternative32
  property_count: 8
  slug: posthog-queryresponsealternative32
- name: QueryResponseAlternative33
  property_count: 8
  slug: posthog-queryresponsealternative33
- name: QueryResponseAlternative34
  property_count: 7
  slug: posthog-queryresponsealternative34
- name: QueryResponseAlternative35
  property_count: 8
  slug: posthog-queryresponsealternative35
- name: QueryResponseAlternative36
  property_count: 13
  slug: posthog-queryresponsealternative36
- name: QueryResponseAlternative37
  property_count: 8
  slug: posthog-queryresponsealternative37
- name: QueryResponseAlternative38
  property_count: 13
  slug: posthog-queryresponsealternative38
- name: QueryResponseAlternative39
  property_count: 13
  slug: posthog-queryresponsealternative39
- name: QueryResponseAlternative4
  property_count: 13
  slug: posthog-queryresponsealternative4
- name: QueryResponseAlternative40
  property_count: 13
  slug: posthog-queryresponsealternative40
- name: QueryResponseAlternative41
  property_count: 13
  slug: posthog-queryresponsealternative41
- name: QueryResponseAlternative42
  property_count: 16
  slug: posthog-queryresponsealternative42
- name: QueryResponseAlternative43
  property_count: 11
  slug: posthog-queryresponsealternative43
- name: QueryResponseAlternative44
  property_count: 14
  slug: posthog-queryresponsealternative44
- name: QueryResponseAlternative45
  property_count: 13
  slug: posthog-queryresponsealternative45
- name: QueryResponseAlternative47
  property_count: 7
  slug: posthog-queryresponsealternative47
- name: QueryResponseAlternative48
  property_count: 12
  slug: posthog-queryresponsealternative48
- name: QueryResponseAlternative49
  property_count: 12
  slug: posthog-queryresponsealternative49
- name: QueryResponseAlternative5
  property_count: 7
  slug: posthog-queryresponsealternative5
- name: QueryResponseAlternative50
  property_count: 8
  slug: posthog-queryresponsealternative50
- name: QueryResponseAlternative51
  property_count: 8
  slug: posthog-queryresponsealternative51
- name: QueryResponseAlternative52
  property_count: 8
  slug: posthog-queryresponsealternative52
- name: QueryResponseAlternative53
  property_count: 7
  slug: posthog-queryresponsealternative53
- name: QueryResponseAlternative54
  property_count: 8
  slug: posthog-queryresponsealternative54
- name: QueryResponseAlternative55
  property_count: 12
  slug: posthog-queryresponsealternative55
- name: QueryResponseAlternative57
  property_count: 13
  slug: posthog-queryresponsealternative57
- name: QueryResponseAlternative58
  property_count: 8
  slug: posthog-queryresponsealternative58
- name: QueryResponseAlternative59
  property_count: 13
  slug: posthog-queryresponsealternative59
- name: QueryResponseAlternative6
  property_count: 8
  slug: posthog-queryresponsealternative6
- name: QueryResponseAlternative60
  property_count: 11
  slug: posthog-queryresponsealternative60
- name: QueryResponseAlternative62
  property_count: 10
  slug: posthog-queryresponsealternative62
- name: QueryResponseAlternative63
  property_count: 11
  slug: posthog-queryresponsealternative63
- name: QueryResponseAlternative64
  property_count: 11
  slug: posthog-queryresponsealternative64
- name: QueryResponseAlternative65
  property_count: 12
  slug: posthog-queryresponsealternative65
- name: QueryResponseAlternative66
  property_count: 9
  slug: posthog-queryresponsealternative66
- name: QueryResponseAlternative67
  property_count: 7
  slug: posthog-queryresponsealternative67
- name: QueryResponseAlternative68
  property_count: 7
  slug: posthog-queryresponsealternative68
- name: QueryResponseAlternative69
  property_count: 7
  slug: posthog-queryresponsealternative69
- name: QueryResponseAlternative7
  property_count: 4
  slug: posthog-queryresponsealternative7
- name: QueryResponseAlternative70
  property_count: 7
  slug: posthog-queryresponsealternative70
- name: QueryResponseAlternative72
  property_count: 12
  slug: posthog-queryresponsealternative72
- name: QueryResponseAlternative73
  property_count: 2
  slug: posthog-queryresponsealternative73
- name: QueryResponseAlternative74
  property_count: 9
  slug: posthog-queryresponsealternative74
- name: QueryResponseAlternative75
  property_count: 12
  slug: posthog-queryresponsealternative75
- name: QueryResponseAlternative76
  property_count: 8
  slug: posthog-queryresponsealternative76
- name: QueryResponseAlternative77
  property_count: 7
  slug: posthog-queryresponsealternative77
- name: QueryResponseAlternative78
  property_count: 11
  slug: posthog-queryresponsealternative78
- name: QueryResponseAlternative79
  property_count: 1
  slug: posthog-queryresponsealternative79
- name: QueryResponseAlternative8
  property_count: 16
  slug: posthog-queryresponsealternative8
- name: QueryResponseAlternative80
  property_count: 10
  slug: posthog-queryresponsealternative80
- name: QueryResponseAlternative81
  property_count: 10
  slug: posthog-queryresponsealternative81
- name: QueryResponseAlternative82
  property_count: 7
  slug: posthog-queryresponsealternative82
- name: QueryResponseAlternative83
  property_count: 11
  slug: posthog-queryresponsealternative83
- name: QueryResponseAlternative85
  property_count: 5
  slug: posthog-queryresponsealternative85
- name: QueryResponseAlternative86
  property_count: 7
  slug: posthog-queryresponsealternative86
- name: QueryResponseAlternative87
  property_count: 7
  slug: posthog-queryresponsealternative87
- name: QueryResponseAlternative88
  property_count: 7
  slug: posthog-queryresponsealternative88
- name: QueryResponseAlternative89
  property_count: 12
  slug: posthog-queryresponsealternative89
- name: QueryResponseAlternative9
  property_count: 8
  slug: posthog-queryresponsealternative9
- name: QueryResponseAlternative90
  property_count: 7
  slug: posthog-queryresponsealternative90
- name: QueryResponseAlternative91
  property_count: 7
  slug: posthog-queryresponsealternative91
- name: QueryStatus
  property_count: 16
  slug: posthog-querystatus
- name: QueryStatusResponse
  property_count: 1
  slug: posthog-querystatusresponse
- name: QueryTiming
  property_count: 2
  slug: posthog-querytiming
- name: QueryUpgradeRequest
  property_count: 1
  slug: posthog-queryupgraderequest
- name: QueryUpgradeResponse
  property_count: 1
  slug: posthog-queryupgraderesponse
- name: ReasoningEffortEnum
  property_count: 0
  slug: posthog-reasoningeffortenum
- name: RecomputeResult
  property_count: 5
  slug: posthog-recomputeresult
- name: RecordingOrder
  property_count: 0
  slug: posthog-recordingorder
- name: RecordingOrderDirection
  property_count: 0
  slug: posthog-recordingorderdirection
- name: RecordingPropertyFilter
  property_count: 5
  slug: posthog-recordingpropertyfilter
- name: RecordingsQuery
  property_count: 25
  slug: posthog-recordingsquery
- name: RecordingsQueryResponse
  property_count: 9
  slug: posthog-recordingsqueryresponse
- name: RefreshType
  property_count: 0
  slug: posthog-refreshtype
- name: ReorderTilesRequest
  property_count: 1
  slug: posthog-reordertilesrequest
- name: Repo
  property_count: 7
  slug: posthog-repo
- name: RepositoryReadinessResponse
  property_count: 12
  slug: posthog-repositoryreadinessresponse
- name: ResetPasswordResponse
  property_count: 2
  slug: posthog-resetpasswordresponse
- name: ResolvedDateRangeResponse
  property_count: 2
  slug: posthog-resolveddaterangeresponse
- name: Response
  property_count: 13
  slug: posthog-response
- name: Response1
  property_count: 13
  slug: posthog-response1
- name: Response10
  property_count: 12
  slug: posthog-response10
- name: Response11
  property_count: 8
  slug: posthog-response11
- name: Response12
  property_count: 8
  slug: posthog-response12
- name: Response13
  property_count: 8
  slug: posthog-response13
- name: Response14
  property_count: 7
  slug: posthog-response14
- name: Response15
  property_count: 8
  slug: posthog-response15
- name: Response16
  property_count: 12
  slug: posthog-response16
- name: Response18
  property_count: 13
  slug: posthog-response18
- name: Response19
  property_count: 8
  slug: posthog-response19
- name: Response2
  property_count: 13
  slug: posthog-response2
- name: Response20
  property_count: 13
  slug: posthog-response20
- name: Response21
  property_count: 11
  slug: posthog-response21
- name: Response22
  property_count: 11
  slug: posthog-response22
- name: Response23
  property_count: 10
  slug: posthog-response23
- name: Response24
  property_count: 11
  slug: posthog-response24
- name: Response25
  property_count: 11
  slug: posthog-response25
- name: Response26
  property_count: 12
  slug: posthog-response26
- name: Response3
  property_count: 16
  slug: posthog-response3
- name: Response4
  property_count: 11
  slug: posthog-response4
- name: Response5
  property_count: 14
  slug: posthog-response5
- name: Response6
  property_count: 13
  slug: posthog-response6
- name: Response8
  property_count: 7
  slug: posthog-response8
- name: Response9
  property_count: 12
  slug: posthog-response9
- name: ResponseSamplingIntervalTypeEnum
  property_count: 0
  slug: posthog-responsesamplingintervaltypeenum
- name: RestrictionLevelEnum
  property_count: 0
  slug: posthog-restrictionlevelenum
- name: ResultCustomizationBy
  property_count: 0
  slug: posthog-resultcustomizationby
- name: ResultCustomizationByPosition
  property_count: 3
  slug: posthog-resultcustomizationbyposition
- name: ResultCustomizationByValue
  property_count: 3
  slug: posthog-resultcustomizationbyvalue
- name: Results
  property_count: 2
  slug: posthog-results
- name: RETENTION
  property_count: 3
  slug: posthog-retention
- name: RetentionDashboardDisplayType
  property_count: 0
  slug: posthog-retentiondashboarddisplaytype
- name: RetentionEntity
  property_count: 11
  slug: posthog-retentionentity
- name: RetentionEntityKind
  property_count: 0
  slug: posthog-retentionentitykind
- name: RetentionFilter
  property_count: 20
  slug: posthog-retentionfilter
- name: RetentionPeriod
  property_count: 0
  slug: posthog-retentionperiod
- name: RetentionQuery
  property_count: 13
  slug: posthog-retentionquery
- name: RetentionQueryResponse
  property_count: 7
  slug: posthog-retentionqueryresponse
- name: RetentionReference
  property_count: 0
  slug: posthog-retentionreference
- name: RetentionResult
  property_count: 4
  slug: posthog-retentionresult
- name: RetentionType
  property_count: 0
  slug: posthog-retentiontype
- name: RetentionValue
  property_count: 3
  slug: posthog-retentionvalue
- name: RevenueAnalyticsBreakdown
  property_count: 2
  slug: posthog-revenueanalyticsbreakdown
- name: RevenueAnalyticsGrossRevenueQuery
  property_count: 9
  slug: posthog-revenueanalyticsgrossrevenuequery
- name: RevenueAnalyticsGrossRevenueQueryResponse
  property_count: 8
  slug: posthog-revenueanalyticsgrossrevenuequeryresponse
- name: RevenueAnalyticsMetricsQuery
  property_count: 9
  slug: posthog-revenueanalyticsmetricsquery
- name: RevenueAnalyticsMetricsQueryResponse
  property_count: 8
  slug: posthog-revenueanalyticsmetricsqueryresponse
- name: RevenueAnalyticsMRRQuery
  property_count: 9
  slug: posthog-revenueanalyticsmrrquery
- name: RevenueAnalyticsMRRQueryResponse
  property_count: 8
  slug: posthog-revenueanalyticsmrrqueryresponse
- name: RevenueAnalyticsMRRQueryResultItem
  property_count: 5
  slug: posthog-revenueanalyticsmrrqueryresultitem
- name: RevenueAnalyticsOverviewItem
  property_count: 2
  slug: posthog-revenueanalyticsoverviewitem
- name: RevenueAnalyticsOverviewItemKey
  property_count: 0
  slug: posthog-revenueanalyticsoverviewitemkey
- name: RevenueAnalyticsOverviewQuery
  property_count: 7
  slug: posthog-revenueanalyticsoverviewquery
- name: RevenueAnalyticsOverviewQueryResponse
  property_count: 7
  slug: posthog-revenueanalyticsoverviewqueryresponse
- name: RevenueAnalyticsPropertyFilter
  property_count: 5
  slug: posthog-revenueanalyticspropertyfilter
- name: RevenueAnalyticsTopCustomersGroupBy
  property_count: 0
  slug: posthog-revenueanalyticstopcustomersgroupby
- name: RevenueAnalyticsTopCustomersQuery
  property_count: 8
  slug: posthog-revenueanalyticstopcustomersquery
- name: RevenueAnalyticsTopCustomersQueryResponse
  property_count: 8
  slug: posthog-revenueanalyticstopcustomersqueryresponse
- name: RevenueCurrencyPropertyConfig
  property_count: 2
  slug: posthog-revenuecurrencypropertyconfig
- name: RevenueExampleDataWarehouseTablesQuery
  property_count: 7
  slug: posthog-revenueexampledatawarehousetablesquery
- name: RevenueExampleDataWarehouseTablesQueryResponse
  property_count: 12
  slug: posthog-revenueexampledatawarehousetablesqueryresponse
- name: RevenueExampleEventsQuery
  property_count: 7
  slug: posthog-revenueexampleeventsquery
- name: RevenueExampleEventsQueryResponse
  property_count: 12
  slug: posthog-revenueexampleeventsqueryresponse
- name: ReviewQueue
  property_count: 7
  slug: posthog-reviewqueue
- name: ReviewQueueCreate
  property_count: 1
  slug: posthog-reviewqueuecreate
- name: ReviewQueueItem
  property_count: 8
  slug: posthog-reviewqueueitem
- name: ReviewQueueItemCreate
  property_count: 2
  slug: posthog-reviewqueueitemcreate
- name: ReviewStateCounts
  property_count: 4
  slug: posthog-reviewstatecounts
- name: RoleExternalReference
  property_count: 9
  slug: posthog-role-external-reference
- name: Role
  property_count: 6
  slug: posthog-role
- name: RoleAtOrganizationEnum
  property_count: 0
  slug: posthog-roleatorganizationenum
- name: RoleExternalReference
  property_count: 9
  slug: posthog-roleexternalreference
- name: RoleLookupResponse
  property_count: 1
  slug: posthog-rolelookupresponse
- name: RoleMembership
  property_count: 7
  slug: posthog-rolemembership
- name: RuleTypeEnum
  property_count: 0
  slug: posthog-ruletypeenum
- name: Run
  property_count: 17
  slug: posthog-run
- name: RunInsightsResponse
  property_count: 1
  slug: posthog-runinsightsresponse
- name: RunSourceEnum
  property_count: 0
  slug: posthog-runsourceenum
- name: RunSummary
  property_count: 7
  slug: posthog-runsummary
- name: RuntimeAdapterEnum
  property_count: 0
  slug: posthog-runtimeadapterenum
- name: S3PresignedPost
  property_count: 2
  slug: posthog-s3presignedpost
- name: SampleRatioMismatch
  property_count: 2
  slug: posthog-sampleratiomismatch
- name: SamplingRate
  property_count: 2
  slug: posthog-samplingrate
- name: SandboxEnvironment
  property_count: 14
  slug: posthog-sandbox-environment
- name: SandboxEnvironment
  property_count: 14
  slug: posthog-sandboxenvironment
- name: SandboxEnvironmentList
  property_count: 10
  slug: posthog-sandboxenvironmentlist
- name: SavedHeatmapCaptureRequest
  property_count: 7
  slug: posthog-saved-heatmap-capture-request
- name: SavedInsightNode
  property_count: 44
  slug: posthog-savedinsightnode
- name: SavedQueryStatusEnum
  property_count: 0
  slug: posthog-savedquerystatusenum
- name: Scale
  property_count: 0
  slug: posthog-scale
- name: ScanEvidence
  property_count: 6
  slug: posthog-scanevidence
- name: ScenePersonalisationBasic
  property_count: 2
  slug: posthog-scenepersonalisationbasic
- name: ScheduleEnum
  property_count: 0
  slug: posthog-scheduleenum
- name: SchemaPropertyGroup
  property_count: 8
  slug: posthog-schema-property-group
- name: SchemaPropertyGroup
  property_count: 8
  slug: posthog-schemapropertygroup
- name: SchemaPropertyGroupProperty
  property_count: 8
  slug: posthog-schemapropertygroupproperty
- name: SchemaPropertyGroupPropertyPropertyTypeEnum
  property_count: 0
  slug: posthog-schemapropertygrouppropertypropertytypeenum
- name: ScoreDefinition
  property_count: 11
  slug: posthog-scoredefinition
- name: ScoreDefinitionConfig
  property_count: 0
  slug: posthog-scoredefinitionconfig
- name: ScoreDefinitionCreate
  property_count: 5
  slug: posthog-scoredefinitioncreate
- name: ScoreDefinitionNewVersion
  property_count: 1
  slug: posthog-scoredefinitionnewversion
- name: SdkHealthReport
  property_count: 5
  slug: posthog-sdk-health-report
- name: SdkAssessment
  property_count: 11
  slug: posthog-sdkassessment
- name: SdkAssessmentSeverityEnum
  property_count: 0
  slug: posthog-sdkassessmentseverityenum
- name: SdkHealthReport
  property_count: 5
  slug: posthog-sdkhealthreport
- name: SdkReleaseAssessment
  property_count: 13
  slug: posthog-sdkreleaseassessment
- name: SelectionModeEnum
  property_count: 0
  slug: posthog-selectionmodeenum
- name: SendCalendarFlow
  property_count: 12
  slug: posthog-send-calendar-flow
- name: SentimentBatchResponse
  property_count: 1
  slug: posthog-sentimentbatchresponse
- name: SentimentRequest
  property_count: 5
  slug: posthog-sentimentrequest
- name: SentimentRequestAnalysisLevelEnum
  property_count: 0
  slug: posthog-sentimentrequestanalysislevelenum
- name: SentimentResult
  property_count: 5
  slug: posthog-sentimentresult
- name: Series
  property_count: 2
  slug: posthog-series
- name: SessionGroupSummary
  property_count: 9
  slug: posthog-session-group-summary
- name: SessionRecordingBulkDeleteResponse
  property_count: 4
  slug: posthog-session-recording-bulk-delete-response
- name: SessionRecordingConsoleLogsResponse
  property_count: 4
  slug: posthog-session-recording-console-logs-response
- name: SessionRecordingPlaylist
  property_count: 16
  slug: posthog-session-recording-playlist
- name: SessionRecording
  property_count: 27
  slug: posthog-session-recording
- name: SessionSummariesConfig
  property_count: 1
  slug: posthog-session-summaries-config
- name: SessionSummaries
  property_count: 2
  slug: posthog-session-summaries
- name: SessionAttributionExplorerQuery
  property_count: 9
  slug: posthog-sessionattributionexplorerquery
- name: SessionAttributionExplorerQueryResponse
  property_count: 12
  slug: posthog-sessionattributionexplorerqueryresponse
- name: SessionAttributionGroupBy
  property_count: 0
  slug: posthog-sessionattributiongroupby
- name: SessionData
  property_count: 4
  slug: posthog-sessiondata
- name: SessionGroupSummary
  property_count: 9
  slug: posthog-sessiongroupsummary
- name: SessionGroupSummaryMinimal
  property_count: 5
  slug: posthog-sessiongroupsummaryminimal
- name: SessionPropertyFilter
  property_count: 5
  slug: posthog-sessionpropertyfilter
- name: SessionRecording
  property_count: 27
  slug: posthog-sessionrecording
- name: SessionRecordingExternalReference
  property_count: 6
  slug: posthog-sessionrecordingexternalreference
- name: SessionRecordingPlaylist
  property_count: 16
  slug: posthog-sessionrecordingplaylist
- name: SessionRecordingPlaylistTypeEnum
  property_count: 0
  slug: posthog-sessionrecordingplaylisttypeenum
- name: SessionRecordingRetentionPeriodEnum
  property_count: 0
  slug: posthog-sessionrecordingretentionperiodenum
- name: SessionRecordingType
  property_count: 30
  slug: posthog-sessionrecordingtype
- name: SessionsQuery
  property_count: 19
  slug: posthog-sessionsquery
- name: SessionsQueryResponse
  property_count: 12
  slug: posthog-sessionsqueryresponse
- name: SessionsTimelineQuery
  property_count: 8
  slug: posthog-sessionstimelinequery
- name: SessionsTimelineQueryResponse
  property_count: 8
  slug: posthog-sessionstimelinequeryresponse
- name: SessionSummaries
  property_count: 2
  slug: posthog-sessionsummaries
- name: SessionSummariesConfig
  property_count: 1
  slug: posthog-sessionsummariesconfig
- name: SessionsV2JoinMode
  property_count: 0
  slug: posthog-sessionsv2joinmode
- name: SessionTableVersion
  property_count: 0
  slug: posthog-sessiontableversion
- name: Settings
  property_count: 2
  slug: posthog-settings
- name: SeverityLevelsEnum
  property_count: 0
  slug: posthog-severitylevelsenum
- name: SharePassword
  property_count: 5
  slug: posthog-sharepassword
- name: SharingConfiguration
  property_count: 6
  slug: posthog-sharingconfiguration
- name: ShipVariant
  property_count: 3
  slug: posthog-ship-variant
- name: ShipVariant
  property_count: 3
  slug: posthog-shipvariant
- name: ShortcutPositionEnum
  property_count: 0
  slug: posthog-shortcutpositionenum
- name: SignalReport_2
  property_count: 55
  slug: posthog-signal-report-2
- name: SignalScoutConfigCreate
  property_count: 24
  slug: posthog-signal-scout-config-create
- name: SignalScoutConfig
  property_count: 57
  slug: posthog-signal-scout-config
- name: SignalTeamConfig
  property_count: 29
  slug: posthog-signal-team-config
- name: SignalReport
  property_count: 16
  slug: posthog-signalreport
- name: SignalReportStatusEnum
  property_count: 0
  slug: posthog-signalreportstatusenum
- name: SignalReportTaskRelationshipEnum
  property_count: 0
  slug: posthog-signalreporttaskrelationshipenum
- name: SignalSourceConfig
  property_count: 8
  slug: posthog-signalsourceconfig
- name: SignalSourceConfigSourceTypeEnum
  property_count: 0
  slug: posthog-signalsourceconfigsourcetypeenum
- name: SignalUserAutonomyConfig
  property_count: 5
  slug: posthog-signaluserautonomyconfig
- name: SimilarIssue
  property_count: 7
  slug: posthog-similarissue
- name: SimpleExternalDataSourceSerializers
  property_count: 5
  slug: posthog-simpleexternaldatasourceserializers
- name: SimpleIntervalType
  property_count: 0
  slug: posthog-simpleintervaltype
- name: SlackChannelsResponse
  property_count: 2
  slug: posthog-slack-channels-response
- name: SlackChannel
  property_count: 6
  slug: posthog-slackchannel
- name: SlackChannelsResponse
  property_count: 2
  slug: posthog-slackchannelsresponse
- name: Snapshot
  property_count: 16
  slug: posthog-snapshot
- name: SnapshotHistoryEntry
  property_count: 10
  slug: posthog-snapshothistoryentry
- name: SnapshotManifestItem
  property_count: 5
  slug: posthog-snapshotmanifestitem
- name: SnapshotSource
  property_count: 0
  slug: posthog-snapshotsource
- name: SourceProductEnum
  property_count: 0
  slug: posthog-sourceproductenum
- name: SpanPropertyFilter
  property_count: 5
  slug: posthog-spanpropertyfilter
- name: SpanPropertyFilterType
  property_count: 0
  slug: posthog-spanpropertyfiltertype
- name: SparklineBreakdownByEnum
  property_count: 0
  slug: posthog-sparklinebreakdownbyenum
- name: StageEnum
  property_count: 0
  slug: posthog-stageenum
- name: StartHandling
  property_count: 0
  slug: posthog-starthandling
- name: StaticFilters
  property_count: 4
  slug: posthog-staticfilters
- name: StatusItem
  property_count: 2
  slug: posthog-statusitem
- name: StatusReasonEnum
  property_count: 0
  slug: posthog-statusreasonenum
- name: StepOrderValue
  property_count: 0
  slug: posthog-stepordervalue
- name: StickinessActorsQuery
  property_count: 11
  slug: posthog-stickinessactorsquery
- name: StickinessComputationMode
  property_count: 0
  slug: posthog-stickinesscomputationmode
- name: StickinessCriteria
  property_count: 2
  slug: posthog-stickinesscriteria
- name: StickinessFilter
  property_count: 9
  slug: posthog-stickinessfilter
- name: StickinessOperator
  property_count: 0
  slug: posthog-stickinessoperator
- name: StickinessQuery
  property_count: 15
  slug: posthog-stickinessquery
- name: StickinessQueryResponse
  property_count: 7
  slug: posthog-stickinessqueryresponse
- name: StringMatchOperatorEnum
  property_count: 0
  slug: posthog-stringmatchoperatorenum
- name: StringPropertyFilter
  property_count: 4
  slug: posthog-stringpropertyfilter
- name: StructuredSummary
  property_count: 4
  slug: posthog-structuredsummary
- name: Style
  property_count: 0
  slug: posthog-style
- name: Subscription
  property_count: 25
  slug: posthog-subscription
- name: SubscriptionDelivery
  property_count: 17
  slug: posthog-subscriptiondelivery
- name: SubscriptionDeliveryStatusEnum
  property_count: 0
  slug: posthog-subscriptiondeliverystatusenum
- name: SubscriptionFrequencyEnum
  property_count: 0
  slug: posthog-subscriptionfrequencyenum
- name: SuggestedQuestionsQuery
  property_count: 5
  slug: posthog-suggestedquestionsquery
- name: SuggestedQuestionsQueryResponse
  property_count: 1
  slug: posthog-suggestedquestionsqueryresponse
- name: SuggestReplyError
  property_count: 2
  slug: posthog-suggestreplyerror
- name: SuggestReplyResponse
  property_count: 1
  slug: posthog-suggestreplyresponse
- name: SummarizeRequest
  property_count: 9
  slug: posthog-summarizerequest
- name: SummarizeResponse
  property_count: 3
  slug: posthog-summarizeresponse
- name: SummarizeTypeEnum
  property_count: 0
  slug: posthog-summarizetypeenum
- name: SummaryBullet
  property_count: 2
  slug: posthog-summarybullet
- name: SummaryOutcome
  property_count: 2
  slug: posthog-summaryoutcome
- name: Survey_2
  property_count: 38
  slug: posthog-survey-2
- name: Survey
  property_count: 35
  slug: posthog-survey
- name: SurveySerializerCreateUpdateOnlySchema
  property_count: 37
  slug: posthog-survey-serializer-create-update-only-schema
- name: SurveySerializerCreateUpdateOnly
  property_count: 37
  slug: posthog-survey-serializer-create-update-only
- name: SurveyAppearanceSchema
  property_count: 29
  slug: posthog-surveyappearanceschema
- name: SurveyBranchingSchema
  property_count: 0
  slug: posthog-surveybranchingschema
- name: SurveyConditionEventValueSchema
  property_count: 1
  slug: posthog-surveyconditioneventvalueschema
- name: SurveyConditionsSchema
  property_count: 8
  slug: posthog-surveyconditionsschema
- name: SurveyEndBranching
  property_count: 1
  slug: posthog-surveyendbranching
- name: SurveyEndBranchingTypeEnum
  property_count: 0
  slug: posthog-surveyendbranchingtypeenum
- name: SurveyEventsConditionSchema
  property_count: 2
  slug: posthog-surveyeventsconditionschema
- name: SurveyGlobalStatsResponse
  property_count: 2
  slug: posthog-surveyglobalstatsresponse
- name: SurveyLinkQuestionSchema
  property_count: 7
  slug: posthog-surveylinkquestionschema
- name: SurveyLinkQuestionSchemaTypeEnum
  property_count: 0
  slug: posthog-surveylinkquestionschematypeenum
- name: SurveyMultipleChoiceQuestionSchema
  property_count: 9
  slug: posthog-surveymultiplechoicequestionschema
- name: SurveyMultipleChoiceQuestionSchemaTypeEnum
  property_count: 0
  slug: posthog-surveymultiplechoicequestionschematypeenum
- name: SurveyNextQuestionBranching
  property_count: 1
  slug: posthog-surveynextquestionbranching
- name: SurveyNextQuestionBranchingTypeEnum
  property_count: 0
  slug: posthog-surveynextquestionbranchingtypeenum
- name: SurveyOpenQuestionSchema
  property_count: 6
  slug: posthog-surveyopenquestionschema
- name: SurveyOpenQuestionSchemaTypeEnum
  property_count: 0
  slug: posthog-surveyopenquestionschematypeenum
- name: SurveyQuestionInputSchema
  property_count: 0
  slug: posthog-surveyquestioninputschema
- name: SurveyRatingQuestionSchema
  property_count: 11
  slug: posthog-surveyratingquestionschema
- name: SurveyRatingQuestionSchemaDisplayEnum
  property_count: 0
  slug: posthog-surveyratingquestionschemadisplayenum
- name: SurveyRatingQuestionSchemaTypeEnum
  property_count: 0
  slug: posthog-surveyratingquestionschematypeenum
- name: SurveyResponseBasedBranching
  property_count: 2
  slug: posthog-surveyresponsebasedbranching
- name: SurveyResponseBasedBranchingTypeEnum
  property_count: 0
  slug: posthog-surveyresponsebasedbranchingtypeenum
- name: SurveySerializerCreateUpdateOnly
  property_count: 37
  slug: posthog-surveyserializercreateupdateonly
- name: SurveySerializerCreateUpdateOnlySchema
  property_count: 37
  slug: posthog-surveyserializercreateupdateonlyschema
- name: SurveySingleChoiceQuestionSchema
  property_count: 10
  slug: posthog-surveysinglechoicequestionschema
- name: SurveySingleChoiceQuestionSchemaTypeEnum
  property_count: 0
  slug: posthog-surveysinglechoicequestionschematypeenum
- name: SurveySpecificQuestionBranching
  property_count: 2
  slug: posthog-surveyspecificquestionbranching
- name: SurveySpecificQuestionBranchingTypeEnum
  property_count: 0
  slug: posthog-surveyspecificquestionbranchingtypeenum
- name: SurveyStatsResponse
  property_count: 5
  slug: posthog-surveystatsresponse
- name: SurveyType
  property_count: 0
  slug: posthog-surveytype
- name: _SymbolSetDownloadResponse
  property_count: 1
  slug: posthog-symbolsetdownloadresponse
- name: SyncFrequencyEnum
  property_count: 0
  slug: posthog-syncfrequencyenum
- name: SyncTypeEnum
  property_count: 0
  slug: posthog-synctypeenum
- name: Table_2
  property_count: 16
  slug: posthog-table-2
- name: Table
  property_count: 13
  slug: posthog-table
- name: TableFormatEnum
  property_count: 0
  slug: posthog-tableformatenum
- name: TableSettings
  property_count: 4
  slug: posthog-tablesettings
- name: Tagger
  property_count: 12
  slug: posthog-tagger
- name: TaggerCondition
  property_count: 3
  slug: posthog-taggercondition
- name: TaggerModelConfiguration
  property_count: 4
  slug: posthog-taggermodelconfiguration
- name: TaggerTypeEnum
  property_count: 0
  slug: posthog-taggertypeenum
- name: TargetTypeEnum
  property_count: 0
  slug: posthog-targettypeenum
- name: TaskAutomation
  property_count: 16
  slug: posthog-task-automation
- name: TaskDetailDTO
  property_count: 33
  slug: posthog-task-detail-dto
- name: TaskRunAnalysisActivityRequest
  property_count: 15
  slug: posthog-task-run-analysis-activity-request
- name: TaskRunBootstrapCreateRequest
  property_count: 12
  slug: posthog-task-run-bootstrap-create-request
- name: TaskRunDetailDTO
  property_count: 22
  slug: posthog-task-run-detail-dto
- name: TaskRunDetail
  property_count: 18
  slug: posthog-task-run-detail
- name: Task
  property_count: 19
  slug: posthog-task
- name: TaskAutomation
  property_count: 16
  slug: posthog-taskautomation
- name: TaskExecutionModeEnum
  property_count: 0
  slug: posthog-taskexecutionmodeenum
- name: TaskRepositoriesResponse
  property_count: 1
  slug: posthog-taskrepositoriesresponse
- name: TaskRunAppendLogRequest
  property_count: 1
  slug: posthog-taskrunappendlogrequest
- name: TaskRunArtifactFinalizeUpload
  property_count: 6
  slug: posthog-taskrunartifactfinalizeupload
- name: TaskRunArtifactPrepareUpload
  property_count: 5
  slug: posthog-taskrunartifactprepareupload
- name: TaskRunArtifactPrepareUploadResponse
  property_count: 9
  slug: posthog-taskrunartifactprepareuploadresponse
- name: TaskRunArtifactPresignRequest
  property_count: 1
  slug: posthog-taskrunartifactpresignrequest
- name: TaskRunArtifactPresignResponse
  property_count: 2
  slug: posthog-taskrunartifactpresignresponse
- name: TaskRunArtifactResponse
  property_count: 8
  slug: posthog-taskrunartifactresponse
- name: TaskRunArtifactsFinalizeUploadRequest
  property_count: 1
  slug: posthog-taskrunartifactsfinalizeuploadrequest
- name: TaskRunArtifactsFinalizeUploadResponse
  property_count: 1
  slug: posthog-taskrunartifactsfinalizeuploadresponse
- name: TaskRunArtifactsPrepareUploadRequest
  property_count: 1
  slug: posthog-taskrunartifactsprepareuploadrequest
- name: TaskRunArtifactsPrepareUploadResponse
  property_count: 1
  slug: posthog-taskrunartifactsprepareuploadresponse
- name: TaskRunArtifactsUploadRequest
  property_count: 1
  slug: posthog-taskrunartifactsuploadrequest
- name: TaskRunArtifactsUploadResponse
  property_count: 1
  slug: posthog-taskrunartifactsuploadresponse
- name: TaskRunArtifactTypeEnum
  property_count: 0
  slug: posthog-taskrunartifacttypeenum
- name: TaskRunArtifactUpload
  property_count: 6
  slug: posthog-taskrunartifactupload
- name: TaskRunBootstrapCreateRequest
  property_count: 12
  slug: posthog-taskrunbootstrapcreaterequest
- name: TaskRunBootstrapCreateRequestEnvironmentEnum
  property_count: 0
  slug: posthog-taskrunbootstrapcreaterequestenvironmentenum
- name: TaskRunBootstrapCreateRequestInitialPermissionModeEnum
  property_count: 0
  slug: posthog-taskrunbootstrapcreaterequestinitialpermissionmodeenum
- name: TaskRunCommandRequest
  property_count: 4
  slug: posthog-taskruncommandrequest
- name: TaskRunCommandResponse
  property_count: 4
  slug: posthog-taskruncommandresponse
- name: TaskRunCreateRequestSchema
  property_count: 0
  slug: posthog-taskruncreaterequestschema
- name: TaskRunDetail
  property_count: 18
  slug: posthog-taskrundetail
- name: TaskRunDetailEnvironmentEnum
  property_count: 0
  slug: posthog-taskrundetailenvironmentenum
- name: TaskRunDetailProviderEnum
  property_count: 0
  slug: posthog-taskrundetailproviderenum
- name: TaskRunDetailStatusEnum
  property_count: 0
  slug: posthog-taskrundetailstatusenum
- name: TaskRunErrorResponse
  property_count: 6
  slug: posthog-taskrunerrorresponse
- name: TaskRunRelayMessageRequest
  property_count: 1
  slug: posthog-taskrunrelaymessagerequest
- name: TaskRunRelayMessageResponse
  property_count: 2
  slug: posthog-taskrunrelaymessageresponse
- name: TaskRunResumeRequestSchema
  property_count: 9
  slug: posthog-taskrunresumerequestschema
- name: TaskRunStartRequest
  property_count: 2
  slug: posthog-taskrunstartrequest
- name: TaskRunUpdateEnvironmentEnum
  property_count: 0
  slug: posthog-taskrunupdateenvironmentenum
- name: TaskRunUpdateStatusEnum
  property_count: 0
  slug: posthog-taskrunupdatestatusenum
- name: TaskStagedArtifactFinalizeUpload
  property_count: 6
  slug: posthog-taskstagedartifactfinalizeupload
- name: TaskStagedArtifactPrepareUpload
  property_count: 5
  slug: posthog-taskstagedartifactprepareupload
- name: TaskStagedArtifactPrepareUploadResponse
  property_count: 9
  slug: posthog-taskstagedartifactprepareuploadresponse
- name: TaskStagedArtifactsFinalizeUploadRequest
  property_count: 1
  slug: posthog-taskstagedartifactsfinalizeuploadrequest
- name: TaskStagedArtifactsFinalizeUploadResponse
  property_count: 1
  slug: posthog-taskstagedartifactsfinalizeuploadresponse
- name: TaskStagedArtifactsPrepareUploadRequest
  property_count: 1
  slug: posthog-taskstagedartifactsprepareuploadrequest
- name: TaskStagedArtifactsPrepareUploadResponse
  property_count: 1
  slug: posthog-taskstagedartifactsprepareuploadresponse
- name: TaxonomicFilterGroupType
  property_count: 0
  slug: posthog-taxonomicfiltergrouptype
- name: TeamEmailReputationResponse
  property_count: 11
  slug: posthog-team-email-reputation-response
- name: Team
  property_count: 85
  slug: posthog-team
- name: TeamBasic
  property_count: 12
  slug: posthog-teambasic
- name: TeamCustomerAnalyticsConfig
  property_count: 5
  slug: posthog-teamcustomeranalyticsconfig
- name: TeamMarketingAnalyticsConfig
  property_count: 7
  slug: posthog-teammarketinganalyticsconfig
- name: TeamRevenueAnalyticsConfig
  property_count: 4
  slug: posthog-teamrevenueanalyticsconfig
- name: TeamTaxonomyItem
  property_count: 2
  slug: posthog-teamtaxonomyitem
- name: TeamTaxonomyQuery
  property_count: 7
  slug: posthog-teamtaxonomyquery
- name: TeamTaxonomyQueryResponse
  property_count: 10
  slug: posthog-teamtaxonomyqueryresponse
- name: TestHogRequest
  property_count: 4
  slug: posthog-testhogrequest
- name: TestHogResponse
  property_count: 2
  slug: posthog-testhogresponse
- name: TestHogResultItem
  property_count: 7
  slug: posthog-testhogresultitem
- name: TextMatching
  property_count: 0
  slug: posthog-textmatching
- name: TextReprMetadata
  property_count: 7
  slug: posthog-textreprmetadata
- name: TextReprOptions
  property_count: 10
  slug: posthog-textreproptions
- name: TextReprRequest
  property_count: 3
  slug: posthog-textreprrequest
- name: TextReprResponse
  property_count: 2
  slug: posthog-textreprresponse
- name: ThemeModeEnum
  property_count: 0
  slug: posthog-thememodeenum
- name: Threshold
  property_count: 4
  slug: posthog-threshold
- name: ThresholdWithAlert
  property_count: 5
  slug: posthog-threshold-with-alert
- name: ThresholdDetectorConfig
  property_count: 4
  slug: posthog-thresholddetectorconfig
- name: ThresholdOperatorEnum
  property_count: 0
  slug: posthog-thresholdoperatorenum
- name: ThresholdWithAlert
  property_count: 5
  slug: posthog-thresholdwithalert
- name: Ticket
  property_count: 31
  slug: posthog-ticket
- name: TicketView
  property_count: 6
  slug: posthog-ticket-view
- name: TicketAssignment
  property_count: 4
  slug: posthog-ticketassignment
- name: TicketPerson
  property_count: 6
  slug: posthog-ticketperson
- name: TicketStatusEnum
  property_count: 0
  slug: posthog-ticketstatusenum
- name: TicketView
  property_count: 6
  slug: posthog-ticketview
- name: TimelineEntry
  property_count: 3
  slug: posthog-timelineentry
- name: TimeWindowMode
  property_count: 0
  slug: posthog-timewindowmode
- name: TimezoneEnum
  property_count: 0
  slug: posthog-timezoneenum
- name: ToleratedHashEntry
  property_count: 7
  slug: posthog-toleratedhashentry
- name: TolerationPileups
  property_count: 7
  slug: posthog-toleration-pileups
- name: ToolApprovalUpdateApprovalStateEnum
  property_count: 0
  slug: posthog-toolapprovalupdateapprovalstateenum
- name: ToolbarModeEnum
  property_count: 0
  slug: posthog-toolbarmodeenum
- name: TopPage
  property_count: 4
  slug: posthog-toppage
- name: TopSource
  property_count: 3
  slug: posthog-topsource
- name: TraceNeighborsQuery
  property_count: 11
  slug: posthog-traceneighborsquery
- name: TraceNeighborsQueryResponse
  property_count: 5
  slug: posthog-traceneighborsqueryresponse
- name: TraceQuery
  property_count: 8
  slug: posthog-tracequery
- name: TraceQueryResponse
  property_count: 11
  slug: posthog-tracequeryresponse
- name: TraceReview
  property_count: 9
  slug: posthog-tracereview
- name: TraceReviewCreate
  property_count: 4
  slug: posthog-tracereviewcreate
- name: TraceReviewScore
  property_count: 13
  slug: posthog-tracereviewscore
- name: TraceReviewScoreWrite
  property_count: 5
  slug: posthog-tracereviewscorewrite
- name: TraceSpansQuery
  property_count: 16
  slug: posthog-tracespansquery
- name: TraceSpansQueryResponse
  property_count: 11
  slug: posthog-tracespansqueryresponse
- name: TracesQuery
  property_count: 16
  slug: posthog-tracesquery
- name: TracesQueryResponse
  property_count: 11
  slug: posthog-tracesqueryresponse
- name: TranscriptSegment
  property_count: 5
  slug: posthog-transcriptsegment
- name: TranslateRequest
  property_count: 2
  slug: posthog-translaterequest
- name: TrendsAlertConfig
  property_count: 3
  slug: posthog-trendsalertconfig
- name: TrendsFilter
  property_count: 30
  slug: posthog-trendsfilter
- name: TrendsFormulaNode
  property_count: 2
  slug: posthog-trendsformulanode
- name: TrendsQuery
  property_count: 17
  slug: posthog-trendsquery
- name: TrendsQueryResponse
  property_count: 9
  slug: posthog-trendsqueryresponse
- name: Trigger
  property_count: 3
  slug: posthog-trigger
- name: TwoFactorStatus
  property_count: 6
  slug: posthog-two-factor-status
- name: UploadedFile
  property_count: 4
  slug: posthog-uploaded-file
- name: UploadedMedia
  property_count: 9
  slug: posthog-uploaded-media
- name: UploadedMediaStartUpload
  property_count: 2
  slug: posthog-uploaded-media-start-upload
- name: UploadedMediaUploadStarted
  property_count: 4
  slug: posthog-uploaded-media-upload-started
- name: UploadTarget
  property_count: 3
  slug: posthog-uploadtarget
- name: UrlMatching
  property_count: 0
  slug: posthog-urlmatching
- name: UsageMetric
  property_count: 10
  slug: posthog-usagemetric
- name: UsageMetricDisplay
  property_count: 0
  slug: posthog-usagemetricdisplay
- name: UsageMetricFormat
  property_count: 0
  slug: posthog-usagemetricformat
- name: UsageMetricsQuery
  property_count: 8
  slug: posthog-usagemetricsquery
- name: UsageMetricsQueryResponse
  property_count: 7
  slug: posthog-usagemetricsqueryresponse
- name: UserAuthSession
  property_count: 7
  slug: posthog-user-auth-session
- name: UserInterview
  property_count: 7
  slug: posthog-user-interview
- name: User
  property_count: 40
  slug: posthog-user
- name: UserBasic
  property_count: 9
  slug: posthog-userbasic
- name: UserBasicInfo
  property_count: 3
  slug: posthog-userbasicinfo
- name: UserBasicType
  property_count: 9
  slug: posthog-userbasictype
- name: UserBlastRadiusRequest
  property_count: 2
  slug: posthog-userblastradiusrequest
- name: UserBlastRadiusResponse
  property_count: 2
  slug: posthog-userblastradiusresponse
- name: UserGitHubAccount
  property_count: 2
  slug: posthog-usergithubaccount
- name: UserGitHubIntegrationItem
  property_count: 7
  slug: posthog-usergithubintegrationitem
- name: UserGitHubIntegrationListResponse
  property_count: 1
  slug: posthog-usergithubintegrationlistresponse
- name: UserGitHubLinkStartRequest
  property_count: 2
  slug: posthog-usergithublinkstartrequest
- name: UserGitHubLinkStartResponse
  property_count: 2
  slug: posthog-usergithublinkstartresponse
- name: UserInterview
  property_count: 7
  slug: posthog-userinterview
- name: ValidationStatusEnum
  property_count: 0
  slug: posthog-validationstatusenum
- name: VectorSearchQuery
  property_count: 7
  slug: posthog-vectorsearchquery
- name: VectorSearchQueryResponse
  property_count: 7
  slug: posthog-vectorsearchqueryresponse
- name: VectorSearchResponseItem
  property_count: 2
  slug: posthog-vectorsearchresponseitem
- name: ViewLink
  property_count: 10
  slug: posthog-view-link
- name: ViewLinkValidation
  property_count: 4
  slug: posthog-view-link-validation
- name: ViewLink
  property_count: 10
  slug: posthog-viewlink
- name: ViewLinkValidation
  property_count: 4
  slug: posthog-viewlinkvalidation
- name: VizSpecificOptions
  property_count: 2
  slug: posthog-vizspecificoptions
- name: VolumeBucket
  property_count: 2
  slug: posthog-volumebucket
- name: WarehouseStatusResponse
  property_count: 5
  slug: posthog-warehousestatusresponse
- name: WarehouseStatusResponseStateEnum
  property_count: 0
  slug: posthog-warehousestatusresponsestateenum
- name: WarmTaskRequest
  property_count: 12
  slug: posthog-warm-task-request
- name: WebExperimentsAPI
  property_count: 5
  slug: posthog-web-experiments-api
- name: WebAnalyticsExternalSummaryQuery
  property_count: 5
  slug: posthog-webanalyticsexternalsummaryquery
- name: WebAnalyticsExternalSummaryQueryResponse
  property_count: 3
  slug: posthog-webanalyticsexternalsummaryqueryresponse
- name: WebAnalyticsItemKind
  property_count: 0
  slug: posthog-webanalyticsitemkind
- name: WebAnalyticsOrderByDirection
  property_count: 0
  slug: posthog-webanalyticsorderbydirection
- name: WebAnalyticsOrderByFields
  property_count: 0
  slug: posthog-webanalyticsorderbyfields
- name: WebAnalyticsSampling
  property_count: 2
  slug: posthog-webanalyticssampling
- name: WebExperimentsAPI
  property_count: 5
  slug: posthog-webexperimentsapi
- name: WebExternalClicksTableQuery
  property_count: 21
  slug: posthog-webexternalclickstablequery
- name: WebExternalClicksTableQueryResponse
  property_count: 13
  slug: posthog-webexternalclickstablequeryresponse
- name: WebGoalsQuery
  property_count: 20
  slug: posthog-webgoalsquery
- name: WebGoalsQueryResponse
  property_count: 13
  slug: posthog-webgoalsqueryresponse
- name: WebNotableChangeItem
  property_count: 7
  slug: posthog-webnotablechangeitem
- name: WebNotableChangesQuery
  property_count: 20
  slug: posthog-webnotablechangesquery
- name: WebNotableChangesQueryResponse
  property_count: 9
  slug: posthog-webnotablechangesqueryresponse
- name: WebOverviewItem
  property_count: 7
  slug: posthog-weboverviewitem
- name: WebOverviewQuery
  property_count: 19
  slug: posthog-weboverviewquery
- name: WebOverviewQueryResponse
  property_count: 11
  slug: posthog-weboverviewqueryresponse
- name: WebPageURLSearchQuery
  property_count: 22
  slug: posthog-webpageurlsearchquery
- name: WebPageURLSearchQueryResponse
  property_count: 9
  slug: posthog-webpageurlsearchqueryresponse
- name: WebStatsBreakdown
  property_count: 0
  slug: posthog-webstatsbreakdown
- name: WebStatsTableQuery
  property_count: 26
  slug: posthog-webstatstablequery
- name: WebStatsTableQueryResponse
  property_count: 14
  slug: posthog-webstatstablequeryresponse
- name: WebTrendsItem
  property_count: 2
  slug: posthog-webtrendsitem
- name: WebTrendsMetric
  property_count: 0
  slug: posthog-webtrendsmetric
- name: WebTrendsQuery
  property_count: 22
  slug: posthog-webtrendsquery
- name: WebTrendsQueryResponse
  property_count: 18
  slug: posthog-webtrendsqueryresponse
- name: WebVitalsMetric
  property_count: 0
  slug: posthog-webvitalsmetric
- name: WebVitalsPathBreakdownQuery
  property_count: 22
  slug: posthog-webvitalspathbreakdownquery
- name: WebVitalsPathBreakdownQueryResponse
  property_count: 7
  slug: posthog-webvitalspathbreakdownqueryresponse
- name: WebVitalsPathBreakdownResult
  property_count: 3
  slug: posthog-webvitalspathbreakdownresult
- name: WebVitalsPathBreakdownResultItem
  property_count: 2
  slug: posthog-webvitalspathbreakdownresultitem
- name: WebVitalsPercentile
  property_count: 0
  slug: posthog-webvitalspercentile
- name: WebVitalsQuery
  property_count: 20
  slug: posthog-webvitalsquery
- name: WeeklyDigestResponse
  property_count: 9
  slug: posthog-weeklydigestresponse
- name: WeekStartDayEnum
  property_count: 0
  slug: posthog-weekstartdayenum
- name: WelcomeResponse
  property_count: 8
  slug: posthog-welcome-response
- name: _WelcomeInviter
  property_count: 2
  slug: posthog-welcomeinviter
- name: _WelcomePopularDashboard
  property_count: 5
  slug: posthog-welcomepopulardashboard
- name: _WelcomeRecentActivity
  property_count: 5
  slug: posthog-welcomerecentactivity
- name: WelcomeResponse
  property_count: 8
  slug: posthog-welcomeresponse
- name: _WelcomeSuggestedStep
  property_count: 5
  slug: posthog-welcomesuggestedstep
- name: _WelcomeTeamMember
  property_count: 5
  slug: posthog-welcometeammember
- name: WidgetTypeEnum
  property_count: 0
  slug: posthog-widgettypeenum
- name: WorkflowProposalCreate
  property_count: 7
  slug: posthog-workflow-proposal-create
- name: WorkflowProposal
  property_count: 15
  slug: posthog-workflow-proposal
- name: WorkflowVariablePropertyFilter
  property_count: 5
  slug: posthog-workflowvariablepropertyfilter
- name: WoWChange
  property_count: 5
  slug: posthog-wowchange
- name: YAxisPosition
  property_count: 0
  slug: posthog-yaxisposition
- name: YAxisScaleType
  property_count: 0
  slug: posthog-yaxisscaletype
- name: YAxisSettings
  property_count: 4
  slug: posthog-yaxissettings
- name: ZScoreDetectorConfig
  property_count: 4
  slug: posthog-zscoredetectorconfig
json_structures:
- name: PostHog Structure
  property_count: 0
  slug: posthog-structure
jsonld:
- class_count: 120
  name: Posthog Context
  property_count: 356
  slug: posthog-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.posthog.com over HTTP.
  name: PostHog MCP Server
  slug: posthog
modified: '2026-05-30'
name: PostHog
nav: Providers
network: true
overview: 'PostHog publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 268 APIs, including Actions API, Activity Logs API, Alerts API, and 265 more. Tagged areas include A/B Testing, Analytics, Feature Flags, Open Source, and Product Analytics.


  The PostHog catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  PostHog''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, GitHub presence, and 61 more developer resources.'
plans:
- name: PostHog Plans Pricing
  plan_count: 5
  slug: posthog-plans-pricing
- name: PostHog Price Estimates
  plan_count: 0
  slug: posthog-price-estimates
random_paper: 12
rate_limits:
- limit_count: 4
  name: PostHog Rate Limits
  slug: posthog-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: PostHog — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: posthog-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PostHog — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: posthog-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PostHog API Rules
  rule_count: 48
  severity_counts:
    error: 27
    hint: 0
    info: 3
    warn: 18
  slug: posthog-rules
score:
  band: exemplar
  composite: 81.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 69.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.82
  coverage:
    artifact_dirs: 49
    catalog_earned: 82.0
    catalog_earned_first_party: 12.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 70.0
    developer_ergonomics: 70.2
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 81.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 92.7
      derived: 1
      marker_coverage: 0.4
      total: 260
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/posthog/posthog-2026-06-20T192012.png
security:
- kind: authentication
  name: PostHog Authentication
  slug: posthog-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PostHog Domain Security
  slug: posthog-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PostHog Vulnerability Disclosure
  slug: posthog-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PostHog Trust Center
  slug: posthog-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: billing
  slug: posthog-billing
  url: https://artifacts.apis.io/posthog/skills/posthog-billing.md
slug: posthog
tags:
- A/B Testing
- Analytics
- Feature Flags
- Open Source
- Product Analytics
- Session Recording
website: https://posthog.com
---
