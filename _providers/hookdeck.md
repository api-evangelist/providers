---
access_model:
  confidence: high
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
  - rate-limits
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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 9
  name: Hookdeck Agentic Access
  operation_count: 136
  slug: hookdeck-agentic-access
  summary_line: 136 operations · 71 acting · 9 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Create, update, list, archive, pause, and unpause connections. A connection routes events from a Source to a Destination and may carry rules (retry, alert, transform, filter, delay) that determine how
  name: Hookdeck Connections API
  phrasing_intents:
  - id: getConnections
    intent: List connections
    question: Which connections are set up in Hookdeck?
  - id: createConnection
    intent: Create a connection with source and destination
    question: Can I create a connection and its source and destination in one call?
  - id: upsertConnection
    intent: Create or update a connection
    question: How do I create a connection that reuses an existing source or destination?
  - id: countConnections
    intent: Count connections
    question: How many connections are set up in total?
  - id: getConnection
    intent: Retrieve a connection
    question: What are the source, destination and rules of a specific connection?
  - id: updateConnection
    intent: Edit a connection
    question: How do I rename an existing connection?
  - id: deleteConnection
    intent: Delete a connection permanently
    question: How do I permanently delete a connection?
  - id: disableConnection
    intent: Disable a connection
    question: How do I stop a connection from receiving or delivering events?
  phrasing_ops: 13
  slug: hookdeck-connections-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Manage sources — the upstream endpoints (webhook senders or push channels) that ingest events into Hookdeck. Sources support platform-specific verification (Stripe, GitHub, Twilio, Shopify, and many m
  name: Hookdeck Sources API
  phrasing_intents:
  - id: getSources
    intent: List sources
    question: Which sources are configured in Hookdeck?
  - id: createSource
    intent: Create a source
    question: How do I add a new source?
  - id: upsertSource
    intent: Create or update a source
    question: How do I create a source with a configuration?
  - id: countSources
    intent: Count sources
    question: How many sources do I have?
  - id: getSource
    intent: Retrieve a source
    question: What type and config does a given source have?
  - id: updateSource
    intent: Update a source
    question: How do I change a source's configuration?
  - id: deleteSource
    intent: Delete a source
    question: How do I permanently delete a source?
  - id: disableSource
    intent: Disable a source (legacy endpoint)
    question: Which endpoint disables a source by appending /disable?
  phrasing_ops: 11
  slug: hookdeck-sources-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: Manage destinations — the downstream targets (HTTP endpoints, AWS SQS, Azure Service Bus, GCP Pub/Sub, Kafka, RabbitMQ, MongoDB, and more) where Hookdeck delivers events. Supports configurable auth me
  name: Hookdeck Destinations API
  phrasing_intents:
  - id: listTenantDestinations
    intent: List a tenant's destinations
    question: Which destinations are configured for my tenant?
  - id: createTenantDestination
    intent: Create an event destination
    question: How do I send webhook events from Hookdeck to a destination like a URL or email?
  - id: getTenantDestination
    intent: Get a tenant destination
    question: What are the settings of one destination in a tenant?
  - id: updateTenantDestination
    intent: Update an event destination
    question: Can I change where an existing destination sends events?
  - id: deleteTenantDestination
    intent: Delete a tenant destination
    question: How do I remove a destination from a tenant?
  - id: enableTenantDestination
    intent: Enable a tenant destination
    question: How do I turn on a disabled destination for a tenant?
  - id: disableTenantDestination
    intent: Disable a tenant destination
    question: How do I stop a tenant destination from receiving events?
  - id: listTenantDestinationAttempts
    intent: List a tenant destination's delivery attempts
    question: Did my tenant's destination deliver an event?
  phrasing_ops: 20
  slug: hookdeck-destinations-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: List, retrieve, retry, mute, and inspect events and their delivery attempts. An event is any request Hookdeck received from a source; an attempt is each delivery try against a destination, including s
  name: Hookdeck Events API
  phrasing_intents:
  - id: listEvents
    intent: List delivery events
    question: Which events were delivered to a destination?
  - id: getEvent
    intent: Get an event's details
    question: What happened in a specific event?
  - id: getEventsById
    intent: Get an event's original body and headers
    question: What was the original body and headers of an event?
  - id: getEventRawBody
    intent: Get an event's raw body
    question: Can I read just the raw body of an event?
  - id: retryEvent
    intent: Retry a failed event
    question: Can I resend an event that failed to deliver?
  - id: cancelEvent
    intent: Cancel a queued or scheduled event
    question: Can I cancel an event that is still queued?
  - id: cancelEvent_mute
    intent: Mute a pending event
    question: Can I mute a pending event without cancelling it?
  phrasing_ops: 7
  slug: hookdeck-events-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: List and inspect raw requests received by Hookdeck. A request precedes events and is what gets accepted at the gateway boundary before verification, fan-out, transformation, and routing produce one or
  name: Hookdeck Requests API
  phrasing_intents:
  - id: getRequests
    intent: List incoming webhook requests
    question: Which incoming webhook requests did my app receive?
  - id: getRequest
    intent: Get one incoming request
    question: What exactly was sent in a particular incoming request?
  - id: getRequestRawBody
    intent: Get the raw body of a request
    question: How do I see the exact raw payload of a webhook request?
  - id: retryRequest
    intent: Retry a webhook request
    question: How do I replay a webhook request against my app again?
  - id: getRequestEvents
    intent: List events created by a request
    question: Which events were created as a result of a webhook request?
  - id: getRequestIgnoredEvents
    intent: List events a request was ignored for
    question: Which events did my app filter out for a webhook request?
  phrasing_ops: 6
  slug: hookdeck-requests-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: 'Manage transformations — sandboxed JavaScript executed against events to mutate headers, body, path, or query string before delivery. Also includes a sandboxed run endpoint for testing transformation '
  name: Hookdeck Transformations API
  phrasing_intents:
  - id: getTransformations
    intent: List event transformations
    question: Which transformations are available for my webhooks?
  - id: createTransformation
    intent: Create a transformation
    question: Can I create a new transformation without overwriting an existing one?
  - id: upsertTransformation
    intent: Create or update a transformation
    question: How do I create a transformation that runs JavaScript on my webhook payloads?
  - id: getTransformationsCount
    intent: Count transformations
    question: How many transformations do I have?
  - id: getTransformation
    intent: Get a transformation
    question: What code does a specific transformation run?
  - id: deleteTransformation
    intent: Delete a transformation
    question: How do I permanently delete a transformation?
  - id: updateTransformation
    intent: Update a transformation
    question: Can I change the JavaScript code of an existing transformation?
  - id: testTransformation
    intent: Test a transformation against a sample payload
    question: Can I run a transformation against a sample request without saving it?
  phrasing_ops: 10
  slug: hookdeck-transformations-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Save bookmarked events for quick replay and one-click testing during development. Bookmarks let your team capture canonical event payloads and trigger them on demand into any destination.
  name: Hookdeck Bookmarks API
  phrasing_intents:
  - id: getBookmarks
    intent: List saved event bookmarks
    question: Which saved bookmarks do I have for replaying events?
  - id: createBookmark
    intent: Bookmark an event for replay
    question: How do I save an event so I can replay it later?
  - id: getBookmark
    intent: Get a bookmark
    question: What event and label does a particular bookmark have?
  - id: updateBookmark
    intent: Update a bookmark
    question: Can I change the label on an existing bookmark?
  - id: deleteBookmark
    intent: Delete a bookmark
    question: How do I permanently remove a bookmark?
  - id: getBookmarkRawBody
    intent: Get a bookmark's raw body
    question: Can I see the raw payload a bookmark was saved from?
  - id: triggerBookmark
    intent: Replay a bookmarked event
    question: How do I replay a saved event against all matching connections?
  phrasing_ops: 7
  slug: hookdeck-bookmarks-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Track issues that occur on events, requests, and backpressure, and manage the triggers (rules) that open and route issues to Slack, Email, Microsoft Teams, Discord, BetterUptime, and other channels.
  name: Hookdeck Issues API
  phrasing_intents:
  - id: getIssues
    intent: List issues
    question: Which issues are open in my Hookdeck account?
  - id: getIssueCount
    intent: Count issues
    question: How many issues are currently open?
  - id: getIssue
    intent: Get an issue
    question: What details are recorded for one issue?
  - id: updateIssue
    intent: Change an issue's status
    question: How do I mark an issue as resolved?
  - id: dismissIssue
    intent: Dismiss an issue
    question: How do I dismiss an issue I no longer care about?
  phrasing_ops: 5
  slug: hookdeck-issues-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: Query aggregated metrics for events, requests, and attempts — success counts, failure counts, response time, throughput, and SLA bands grouped by source, destination, or connection. Backs the dashboar
  name: Hookdeck Metrics API
  phrasing_intents:
  - id: getEventMetrics
    intent: Get publish metrics for events
    question: How many events did my destinations publish over a time range?
  - id: getAttemptMetrics
    intent: Get delivery attempt metrics
    question: What is my delivery success rate and latency for each destination?
  - id: queryRequestMetrics
    intent: Query request metrics
    question: How many requests were made to Hookdeck over a date range?
  - id: queryEventsByIssueMetrics
    intent: Get event metrics per issue
    question: Which issues are affecting the most events over time?
  - id: queryQueueDepthMetrics
    intent: Get destination queue depth metrics
    question: How many events are pending in each destination's queue?
  - id: queryTransformationMetrics
    intent: Get transformation execution metrics
    question: How many transformations ran over a time range?
  - id: queryEventsPendingTimeseriesMetrics
    intent: Get events pending over time
    question: How has the number of events pending in the queue changed over time?
  phrasing_ops: 7
  slug: hookdeck-metrics-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Configure platform integrations that adapt Hookdeck behavior for specific source platforms — including signature verification, header normalization, allowed event types, and platform-aware retries (e.
  name: Hookdeck Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List integrations
    question: Which integrations have I set up?
  - id: createIntegration
    intent: Create an integration
    question: How do I set up a new integration?
  - id: getIntegration
    intent: Get an integration
    question: What are the settings of one integration?
  - id: updateIntegration
    intent: Update an integration
    question: Can I change an existing integration's label or configs?
  - id: deleteIntegration
    intent: Delete an integration
    question: How do I remove an integration?
  - id: attachIntegrationToSource
    intent: Attach an integration to a source
    question: How do I attach an integration to a source?
  - id: detachIntegrationToSource
    intent: Detach an integration from a source
    question: How do I stop an integration from receiving events from a source?
  phrasing_ops: 7
  slug: hookdeck-integrations-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Manage how your team is notified when issues occur — channel routing, mute windows, per-team subscriptions, and the templates rendered to Slack, Email, Microsoft Teams, and Discord.
  name: Hookdeck Notifications API
  phrasing_intents:
  - id: toggleWebhookNotifications
    intent: Enable or disable webhook notifications
    question: How do I turn on webhook notifications for my project?
  - id: postTeamsCurrentCustomDomains
    intent: Add a custom domain
    question: How do I attach a custom domain to my project?
  - id: getTeamsCurrentCustomDomains
    intent: List custom domains and verification status
    question: Which custom domains are attached to my project and are they verified?
  - id: deleteTeamsCurrentCustomDomainsByDomainId
    intent: Remove a custom domain
    question: How do I detach a custom domain from my project?
  phrasing_ops: 4
  slug: hookdeck-notifications-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: An attempt is any request that Hookdeck makes on behalf of an event.
  name: Hookdeck Attempts API
  phrasing_intents:
  - id: listAttempts
    intent: List delivery attempts
    question: Which attempts did a webhook destination make to deliver an event?
  - id: getAttempt
    intent: Get a delivery attempt
    question: What happened when a destination tried to deliver an event?
  - id: getAttemptsById
    intent: Retrieve a completed attempt
    question: Can I read the destination's response body for a completed attempt?
  phrasing_ops: 3
  slug: hookdeck-attempts-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Issue Triggers lets you setup rules that trigger issues when certain conditions are met.
  name: Hookdeck Issue Triggers API
  phrasing_intents:
  - id: getIssueTriggers
    intent: List issue triggers
    question: Which issue triggers are set up in Hookdeck?
  - id: createIssueTrigger
    intent: Create an issue trigger
    question: How do I set up a notification when an API issue happens?
  - id: upsertIssueTrigger
    intent: Create or update an issue trigger
    question: How do I create a new issue trigger?
  - id: getIssueTrigger
    intent: Get an issue trigger
    question: What channels and configs does a specific issue trigger have?
  - id: updateIssueTrigger
    intent: Update an issue trigger
    question: How do I change the channels on an existing issue trigger?
  - id: deleteIssueTrigger
    intent: Delete an issue trigger
    question: How do I permanently delete an issue trigger?
  - id: disableIssueTrigger
    intent: Disable an issue trigger
    question: How do I stop an issue trigger from producing issues?
  - id: enableIssueTrigger
    intent: Enable a disabled issue trigger
    question: How do I turn a disabled issue trigger back on?
  phrasing_ops: 8
  slug: hookdeck-issue-triggers-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: The Configuration API is only available on managed Outpost. It allows you to read and update instance-level settings, the same settings available as environment variables in self-hosted deployments.
  name: Hookdeck Configuration API
  phrasing_intents:
  - id: getManagedConfig
    intent: Get managed Outpost configuration
    question: What configuration values does managed Outpost use?
  - id: updateManagedConfig
    intent: Update managed Outpost configuration
    question: How do I change the managed Outpost delivery timeout?
  phrasing_ops: 2
  slug: hookdeck-configuration-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: This endpoint is only available for **self-hosted** Outpost deployments. Managed Outpost health is monitored by Hookdeck.
  name: Hookdeck Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check the health of self-hosted Outpost workers
    question: Are all the workers in my self-hosted Outpost healthy?
  phrasing_ops: 1
  slug: hookdeck-health-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: 'Operator events are Outpost''s own lifecycle and alerting stream: delivery failures, destinations being auto-disabled, retry exhaustion and tenant subscription changes. They are about the deployment, n'
  name: Hookdeck Operator Events API
  phrasing_intents:
  - id: listOperatorEventDestinationTypeSchemas
    intent: List operator event destination types
    question: Which destination types can operator events be delivered to?
  - id: listOperatorEventDestinations
    intent: List operator event destinations
    question: Which operator event destinations are configured for my deployment?
  - id: createOperatorEventDestination
    intent: Create an operator event destination
    question: How do I send operator events to a webhook or another destination type?
  - id: getOperatorEventDestination
    intent: Get an operator event destination
    question: What config and credentials does a specific operator event destination have?
  - id: updateOperatorEventDestination
    intent: Update an operator event destination
    question: Can I change which topics an operator event destination subscribes to?
  - id: deleteOperatorEventDestination
    intent: Delete an operator event destination
    question: How do I stop operator events being delivered to one destination?
  - id: enableOperatorEventDestination
    intent: Enable an operator event destination
    question: How do I re-enable an operator event destination I disabled?
  - id: disableOperatorEventDestination
    intent: Disable an operator event destination
    question: How do I pause delivery of operator events to one destination?
  phrasing_ops: 14
  slug: hookdeck-operator-events-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: Use the Publish endpoint to send events into Outpost. Events are matched against all destinations whose topic subscriptions and filters match the event. Requires Admin API Key.
  name: Hookdeck Publish API
  phrasing_intents:
  - id: publishEvent
    intent: Publish an event to a topic
    question: How do I publish a JSON event to a topic in Outpost?
  phrasing_ops: 1
  slug: hookdeck-publish-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: Triggers a retry for delivering an event to a destination. The event must exist, and the destination must be enabled, match the event's topic and filter, and already have a delivery attempt for the ev
  name: Hookdeck Retry API
  phrasing_intents:
  - id: retryEvent
    intent: Retry a failed event delivery
    question: How do I resend a failed event to a destination?
  phrasing_ops: 1
  slug: hookdeck-retry-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: Destination types describe the available event delivery targets and their configuration schemas. Use these endpoints to render UI forms and list available destination types with their configuration sc
  name: Hookdeck Schemas API
  phrasing_intents:
  - id: listDestinationTypeSchemas
    intent: List input schemas for destination types
    question: What input schema does each destination type expect?
  - id: getDestinationTypeSchema
    intent: Get the input schema for a destination type
    question: What input schema does a specific destination type expect?
  phrasing_ops: 2
  slug: hookdeck-schemas-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: The API segments resources per `tenant`. A tenant represents a user/team/organization in your product. The provided value determines the tenant's ID, which can be any string representation. If your sy
  name: Hookdeck Tenants API
  phrasing_intents:
  - id: listTenants
    intent: List tenants
    question: Which tenants exist in my managed Outpost?
  - id: upsertTenant
    intent: Create or update a tenant
    question: How do I create a tenant before adding destinations?
  - id: getTenant
    intent: Get a tenant
    question: What details are stored for one tenant?
  - id: deleteTenant
    intent: Delete a tenant and its destinations
    question: Does deleting a tenant also remove its destinations?
  - id: getTenantPortalUrl
    intent: Get a portal redirect URL for a tenant
    question: How do I send a tenant admin to the portal?
  - id: getTenantToken
    intent: Get a JWT scoped to a tenant
    question: What token can a browser use to call the tenant's API?
  phrasing_ops: 6
  slug: hookdeck-tenants-api
- baseURL: https://api.outpost.hookdeck.com/2025-07-01
  baseurl_source: contract
  description: Returns the list of topics configured for this Outpost deployment. Tenants subscribe their destinations to topics from this list. Topics are defined via your configuration file and not a specific Crea
  name: Hookdeck Topics API
  phrasing_intents:
  - id: listTopics
    intent: List event topics available in Outpost
    question: Which event topics are configured in my Outpost instance?
  phrasing_ops: 1
  slug: hookdeck-topics-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: 'An API key authenticates requests to Hookdeck''s APIs. An organization key (`type: organization`) belongs to the organization: it can call the Platform API, and the Event Gateway and Outpost APIs of ev'
  name: Hookdeck API Keys API
  slug: hookdeck-api-keys-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Bulk cancel operations allow you to cancel multiple pending events at once.
  name: Hookdeck Bulk cancel events API
  slug: hookdeck-bulk-cancel-events-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Bulk replay requests re-runs the full pipeline for many historical requests through a chosen set of target connections. Useful for backfilling new connections and for reprocessing after a transformati
  name: Hookdeck Bulk replay requests API
  slug: hookdeck-bulk-replay-requests-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Bulk retry operations allow you to retry many events at once. A bulk retry is first estimated, then created, then processed asynchronously.
  name: Hookdeck Bulk retry events API
  slug: hookdeck-bulk-retry-events-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Bulk retry ignored events allow you to retry many events that were previously ignored (for instance due to filter rules) at once.
  name: Hookdeck Bulk retry ignored events API
  slug: hookdeck-bulk-retry-ignored-events-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: Bulk retry requests allow you to re-ingest many previously received requests at once.
  name: Hookdeck Bulk retry requests API
  slug: hookdeck-bulk-retry-requests-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: An organization is the top-level entity that owns projects, members, and subscriptions.
  name: Hookdeck Organizations API
  slug: hookdeck-organizations-api
- baseURL: https://api.hookdeck.com/2025-07-01
  baseurl_source: declared
  description: A project is an isolated environment that owns sources, destinations, and connections within an organization.
  name: Hookdeck Projects API
  slug: hookdeck-projects-api
arazzos:
- description: Create a source, create an authentication integration, then attach the integration to the source.
  name: Hookdeck Attach an Integration to a New Source
  slug: hookdeck-attach-integration-to-source-workflow
- description: Create a transformation, run it against a sample request, then read it back.
  name: Hookdeck Author and Verify a Transformation
  slug: hookdeck-author-transformation-workflow
- description: Bookmark a known delivered event payload, then trigger the bookmark to replay it.
  name: Hookdeck Bookmark and Replay an Event
  slug: hookdeck-bookmark-and-replay-event-workflow
- description: Preview the impact of a bulk retry, start it, then poll until it completes.
  name: Hookdeck Bulk Retry Failed Events
  slug: hookdeck-bulk-retry-failed-events-workflow
- description: Find a queued event for a connection, inspect it, then cancel its delivery.
  name: Hookdeck Cancel a Pending Event
  slug: hookdeck-cancel-pending-event-workflow
- description: Read a source, disable it to stop ingestion, then delete it.
  name: Hookdeck Decommission a Source
  slug: hookdeck-decommission-source-workflow
- description: Create a connection along with its source and destination in a single call.
  name: Hookdeck Create an Inline Connection
  slug: hookdeck-inline-connection-workflow
- description: Resolve an event, list its delivery attempts, then read the latest attempt body.
  name: Hookdeck Investigate Event Delivery Attempts
  slug: hookdeck-investigate-event-attempts-workflow
- description: Read a connection, pause it for maintenance, then unpause it to drain held events.
  name: Hookdeck Pause and Resume a Connection
  slug: hookdeck-pause-resume-connection-workflow
- description: Create a source, create a destination, then wire them together with a connection.
  name: Hookdeck Provision a Connection
  slug: hookdeck-provision-connection-workflow
- description: Find a recent request, inspect it, replay it, then list the events it produced.
  name: Hookdeck Replay an Inbound Request
  slug: hookdeck-replay-request-workflow
- description: Find the most recent failed event, inspect it, and retry delivery.
  name: Hookdeck Retry a Failed Event
  slug: hookdeck-retry-failed-event-workflow
- description: Test new code against a sample request before persisting it to an existing transformation.
  name: Hookdeck Test Then Update a Transformation
  slug: hookdeck-update-transformation-workflow
- description: Idempotently create or update a connection by name, then confirm the result.
  name: Hookdeck Upsert a Connection by Name
  slug: hookdeck-upsert-connection-workflow
artifact_total: 154
collections:
- collection_type: postman
  name: Hookdeck Bookmarks API
  slug: postman-hookdeck-bookmarks-api
- collection_type: postman
  name: Hookdeck Bulk Operations API
  slug: postman-hookdeck-bulk-operations-api
- collection_type: postman
  name: Hookdeck Connections API
  slug: postman-hookdeck-connections-api
- collection_type: postman
  name: Hookdeck Destinations API
  slug: postman-hookdeck-destinations-api
- collection_type: postman
  name: Hookdeck Events API
  slug: postman-hookdeck-events-api
- collection_type: postman
  name: Hookdeck Integrations API
  slug: postman-hookdeck-integrations-api
- collection_type: postman
  name: Hookdeck Issues API
  slug: postman-hookdeck-issues-api
- collection_type: postman
  name: Hookdeck Metrics API
  slug: postman-hookdeck-metrics-api
- collection_type: postman
  name: Hookdeck Notifications API
  slug: postman-hookdeck-notifications-api
- collection_type: postman
  name: Hookdeck Requests API
  slug: postman-hookdeck-requests-api
- collection_type: postman
  name: Hookdeck Sources API
  slug: postman-hookdeck-sources-api
- collection_type: postman
  name: Hookdeck Transformations API
  slug: postman-hookdeck-transformations-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts API
  slug: open-hookdeck-attempts-api
- collection_type: open
  name: Hookdeck Attempts Bookmarks API
  slug: open-hookdeck-bookmarks-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Bulk cancel events API
  slug: open-hookdeck-bulk-cancel-events-api
- collection_type: open
  name: Hookdeck Bulk Operations API
  slug: open-hookdeck-bulk-operations-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Bulk retry events API
  slug: open-hookdeck-bulk-retry-events-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Bulk retry ignored events API
  slug: open-hookdeck-bulk-retry-ignored-events-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Bulk retry requests API
  slug: open-hookdeck-bulk-retry-requests-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Connections API
  slug: open-hookdeck-connections-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Destinations API
  slug: open-hookdeck-destinations-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Events API
  slug: open-hookdeck-events-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Integrations API
  slug: open-hookdeck-integrations-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Issue Triggers API
  slug: open-hookdeck-issue-triggers-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Issues API
  slug: open-hookdeck-issues-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Metrics API
  slug: open-hookdeck-metrics-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Notifications API
  slug: open-hookdeck-notifications-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Requests API
  slug: open-hookdeck-requests-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Sources API
  slug: open-hookdeck-sources-api
- collection_type: open
  name: Hookdeck Bookmarks Attempts Transformations API
  slug: open-hookdeck-transformations-api
common:
- group: design
  href: https://artifacts.apis.io/hookdeck/rules/hookdeck-rules.yml
  title: ''
  type: Spectral
  url: rules/hookdeck-rules.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/rules/hookdeck-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hookdeck-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/vocabulary/hookdeck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hookdeck-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hookdeck/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/data-model/hookdeck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hookdeck-data-model.yml
- group: build
  href: https://artifacts.apis.io/hookdeck/cli/hookdeck-cli.yml
  title: ''
  type: CLI
  url: cli/hookdeck-cli.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/errors/hookdeck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hookdeck-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/conformance/hookdeck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hookdeck-conformance.yml
- group: other
  href: https://artifacts.apis.io/hookdeck/overlays/hookdeck-attempts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hookdeck-attempts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hookdeck/llms/hookdeck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hookdeck-llms.txt
- group: agent
  href: https://artifacts.apis.io/hookdeck/well-known/hookdeck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hookdeck-well-known.yml
- group: other
  href: https://artifacts.apis.io/hookdeck/hosts/hookdeck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hookdeck-hosts.yml
- group: build
  href: https://artifacts.apis.io/hookdeck/integrations/hookdeck-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hookdeck-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hookdeck/vendors/hookdeck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hookdeck-vendors.yml
- group: build
  href: https://artifacts.apis.io/hookdeck/packages/hookdeck-packages.yml
  title: ''
  type: Packages
  url: packages/hookdeck-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://hookdeck.com/webhooks
- group: company
  title: ''
  type: Website
  url: https://www.hookdeck.com/
- group: other
  href: https://artifacts.apis.io/hookdeck/capabilities/hookdeck-capability-edges.yml
  title: Hookdeck Business Capability Map
  type: CapabilityMap
  url: capabilities/hookdeck-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/hookdeck/hookdeck-api-schema/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/hookdeck/hookdeck-api-schema/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/hookdeck/.github/blob/master/CODE_OF_CONDUCT.md
- group: agent
  href: https://artifacts.apis.io/hookdeck/agentic-access/hookdeck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hookdeck-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hookdeck/security/hookdeck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hookdeck-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hookdeck/authentication/hookdeck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hookdeck-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hookdeck/overview
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-attach-integration-to-source-workflow.yml
  title: Hookdeck Attach an Integration to a New Source
  type: Arazzo
  url: arazzo/hookdeck-attach-integration-to-source-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-author-transformation-workflow.yml
  title: Hookdeck Author and Verify a Transformation
  type: Arazzo
  url: arazzo/hookdeck-author-transformation-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-bookmark-and-replay-event-workflow.yml
  title: Hookdeck Bookmark and Replay an Event
  type: Arazzo
  url: arazzo/hookdeck-bookmark-and-replay-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-cancel-pending-event-workflow.yml
  title: Hookdeck Cancel a Pending Event
  type: Arazzo
  url: arazzo/hookdeck-cancel-pending-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-decommission-source-workflow.yml
  title: Hookdeck Decommission a Source
  type: Arazzo
  url: arazzo/hookdeck-decommission-source-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-inline-connection-workflow.yml
  title: Hookdeck Create an Inline Connection
  type: Arazzo
  url: arazzo/hookdeck-inline-connection-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-investigate-event-attempts-workflow.yml
  title: Hookdeck Investigate Event Delivery Attempts
  type: Arazzo
  url: arazzo/hookdeck-investigate-event-attempts-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-pause-resume-connection-workflow.yml
  title: Hookdeck Pause and Resume a Connection
  type: Arazzo
  url: arazzo/hookdeck-pause-resume-connection-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-provision-connection-workflow.yml
  title: Hookdeck Provision a Connection
  type: Arazzo
  url: arazzo/hookdeck-provision-connection-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-replay-request-workflow.yml
  title: Hookdeck Replay an Inbound Request
  type: Arazzo
  url: arazzo/hookdeck-replay-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-retry-failed-event-workflow.yml
  title: Hookdeck Retry a Failed Event
  type: Arazzo
  url: arazzo/hookdeck-retry-failed-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-update-transformation-workflow.yml
  title: Hookdeck Test Then Update a Transformation
  type: Arazzo
  url: arazzo/hookdeck-update-transformation-workflow.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/arazzo/hookdeck-upsert-connection-workflow.yml
  title: Hookdeck Upsert a Connection by Name
  type: Arazzo
  url: arazzo/hookdeck-upsert-connection-workflow.yml
- group: docs
  title: ''
  type: Documentation
  url: https://hookdeck.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hookdeck.com/docs/api
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.hookdeck.com/2025-07-01/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://hookdeck.com/docs/hookdeck-basics
- group: auth
  title: ''
  type: Authentication
  url: https://hookdeck.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://hookdeck.com/pricing
- group: commercial
  href: https://artifacts.apis.io/hookdeck/plans/hookdeck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hookdeck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hookdeck/rate-limits/hookdeck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hookdeck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hookdeck/finops/hookdeck-finops.yml
  title: ''
  type: FinOps
  url: finops/hookdeck-finops.yml
- group: design
  href: https://artifacts.apis.io/hookdeck/json-ld/hookdeck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hookdeck-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://hookdeck.com/blog
- group: build
  title: ''
  type: CLI
  url: https://hookdeck.com/docs/cli
- group: build
  title: ''
  type: CLI
  url: https://github.com/hookdeck/hookdeck-cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/hookdeck/hookdeck-typescript-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/hookdeck/hookdeck-go-sdk
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@hookdeck/sdk
- group: other
  title: ''
  type: TerraformProvider
  url: https://registry.terraform.io/providers/hookdeck/hookdeck/latest/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hookdeck
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/hookdeck/hookdeck-api-schema
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/hookdeck/outpost
- group: other
  title: Outpost
  type: OpenSource
  url: https://hookdeck.com/outpost
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/hookdeck/webhook-skills
- group: start
  title: ''
  type: GettingStarted
  url: https://hookdeck.com/docs/use-cases/receive-webhooks/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://hookdeck.com/docs/use-cases/send-webhooks
- group: docs
  title: ''
  type: Documentation
  url: https://hookdeck.com/event-gateway
- group: docs
  title: ''
  type: Documentation
  url: https://hookdeck.com/outpost
- group: operate
  title: ''
  type: ChangeLog
  url: https://hookdeck.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hookdeck.com/
- group: start
  title: ''
  type: Signup
  url: https://dashboard.hookdeck.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.hookdeck.com/signin
- group: operate
  title: ''
  type: Contact
  url: https://hookdeck.com/contact
- group: company
  title: ''
  type: About
  url: https://hookdeck.com/company
- group: other
  title: ''
  type: Customers
  url: https://hookdeck.com/customers
- group: company
  title: ''
  type: Careers
  url: https://hookdeck.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hookdeck.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hookdeck.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://trust.hookdeck.com
- group: other
  title: ''
  type: DataProcessingAddendum
  url: https://hookdeck.com/dpa
- group: other
  title: ''
  type: X
  url: https://x.com/Hookdeck
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hookdeck
- group: operate
  title: ''
  type: Slack
  url: https://join.slack.com/t/hookdeckdevelopers/shared_invite/zt-yw7hlyzp-EQuO3QvdiBlH9Tz2KZg5MQ
- group: commercial
  href: https://artifacts.apis.io/hookdeck/terms/hookdeck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hookdeck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hookdeck/privacy/hookdeck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hookdeck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hookdeck/compliance/hookdeck-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hookdeck-compliance.yml
- group: other
  href: https://artifacts.apis.io/hookdeck/eligibility/hookdeck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hookdeck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hookdeck/ai-preferences/hookdeck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hookdeck-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hookdeck/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hookdeck/mcp-events-bridge
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hookdeck/hermes-hookdeck
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hookdeck.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hookdeck.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-09'
  detail: Hookdeck provides only documented webhook infrastructure and no separate API product beyond the existing specs.
  evidence:
  - status: 200
    url: https://api.hookdeck.com/openapi
  reason: not-a-software-company
  state: none
created: '2025-08-19'
description: Hookdeck is a Toronto-based webhook and event-infrastructure platform. The Hookdeck Event Gateway sits between webhook senders and your services to receive, verify, queue, retry, transform, filter, route, and observe events reliably at scale. Hookdeck exposes a fully versioned REST Admin API, a CLI for local development, language SDKs (TypeScript, Go, Python, .NET), a Terraform provider, and the open-source Outpost project for self-hostable outbound webhook delivery.
finops:
- has_sources: true
  method: derived
  name: Hookdeck Finops
  primary_unit: additional 100k events
  service_category: ''
  slug: hookdeck-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hookdeck.png
json_schemas:
- name: AddCustomHostname
  property_count: 1
  slug: hookdeck-add-custom-hostname
- name: APIKeyIntegrationConfigs
  property_count: 2
  slug: hookdeck-apikey-integration-configs
- name: AttemptPaginatedResult
  property_count: 2
  slug: hookdeck-attempt-paginated-result
- name: Hookdeck EventAttempt
  property_count: 20
  slug: hookdeck-attempt
- name: BookmarkPaginatedResult
  property_count: 3
  slug: hookdeck-bookmark-paginated-result
- name: Bookmark
  property_count: 10
  slug: hookdeck-bookmark
- name: Hookdeck Connection
  property_count: 12
  slug: hookdeck-connection
- name: DeleteCustomDomainSchema
  property_count: 1
  slug: hookdeck-delete-custom-domain-schema
- name: DeletedBookmarkResponse
  property_count: 1
  slug: hookdeck-deleted-bookmark-response
- name: Hookdeck Destination
  property_count: 9
  slug: hookdeck-destination
- name: DestinationTypeSchema
  property_count: 8
  slug: hookdeck-destination-type-schema
- name: EventArray
  property_count: 0
  slug: hookdeck-event-array
- name: EventAttempt
  property_count: 20
  slug: hookdeck-event-attempt
- name: Hookdeck Event
  property_count: 18
  slug: hookdeck-event
- name: HMACIntegrationConfigs
  property_count: 4
  slug: hookdeck-hmacintegration-configs
- name: IntegrationPaginatedResult
  property_count: 3
  slug: hookdeck-integration-paginated-result
- name: IntegrationProvider
  property_count: 0
  slug: hookdeck-integration-provider
- name: Integration
  property_count: 9
  slug: hookdeck-integration
- name: Hookdeck Issue
  property_count: 0
  slug: hookdeck-issue
- name: IssueTriggerBackpressureConfigs
  property_count: 2
  slug: hookdeck-issue-trigger-backpressure-configs
- name: IssueTriggerChannels
  property_count: 7
  slug: hookdeck-issue-trigger-channels
- name: IssueTriggerDeliveryConfigs
  property_count: 2
  slug: hookdeck-issue-trigger-delivery-configs
- name: IssueTriggerRequestConfigs
  property_count: 3
  slug: hookdeck-issue-trigger-request-configs
- name: IssueTrigger
  property_count: 10
  slug: hookdeck-issue-trigger
- name: IssueTriggerTransformationConfigs
  property_count: 2
  slug: hookdeck-issue-trigger-transformation-configs
- name: ListCustomDomainSchema
  property_count: 0
  slug: hookdeck-list-custom-domain-schema
- name: ManagedConfig
  property_count: 74
  slug: hookdeck-managed-config
- name: MetricsResponse_2
  property_count: 2
  slug: hookdeck-metrics-response-2
- name: MetricsResponse
  property_count: 2
  slug: hookdeck-metrics-response
- name: OperatorEventDestinationCreate
  property_count: 4
  slug: hookdeck-operator-event-destination-create
- name: OperatorEventDestinationUpdate
  property_count: 3
  slug: hookdeck-operator-event-destination-update
- name: PortalRedirect
  property_count: 2
  slug: hookdeck-portal-redirect
- name: PublishRequest
  property_count: 8
  slug: hookdeck-publish-request
- name: PublishResponse
  property_count: 3
  slug: hookdeck-publish-response
- name: RawBody
  property_count: 1
  slug: hookdeck-raw-body
- name: Hookdeck Request
  property_count: 13
  slug: hookdeck-request
- name: RetryRequest
  property_count: 2
  slug: hookdeck-retry-request
- name: Hookdeck Source
  property_count: 11
  slug: hookdeck-source
- name: SuccessResponse
  property_count: 1
  slug: hookdeck-success-response
- name: TenantPaginatedResult
  property_count: 3
  slug: hookdeck-tenant-paginated-result
- name: Tenant
  property_count: 6
  slug: hookdeck-tenant
- name: TenantToken
  property_count: 2
  slug: hookdeck-tenant-token
- name: TenantUpsert
  property_count: 1
  slug: hookdeck-tenant-upsert
- name: ToggleWebhookNotifications
  property_count: 3
  slug: hookdeck-toggle-webhook-notifications
- name: TopicsValue
  property_count: 0
  slug: hookdeck-topics-value
- name: Hookdeck Transformation
  property_count: 9
  slug: hookdeck-transformation
- name: VercelLogDrainsIntegrationConfigs
  property_count: 2
  slug: hookdeck-vercel-log-drains-integration-configs
jsonld:
- class_count: 41
  name: Hookdeck Context
  property_count: 18
  slug: hookdeck-context
layout: provider
modified: '2026-05-25'
name: Hookdeck
nav: Providers
network: true
overview: 'Hookdeck publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Connections API, Sources API, Destinations API, and 26 more. Tagged areas include Webhook, Event Gateways, Gateways, Event, and Event Infrastructure.


  The Hookdeck catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Hookdeck''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 82 more developer resources.'
plans:
- name: Hookdeck Plans Pricing
  plan_count: 6
  slug: hookdeck-plans-pricing
- name: Hookdeck Price Estimates
  plan_count: 0
  slug: hookdeck-price-estimates
random_paper: 0
rate_limits:
- limit_count: 1
  name: Hookdeck Rate Limits
  slug: hookdeck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Hookdeck — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: hookdeck-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Hookdeck API Rules
  rule_count: 64
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 18
  slug: hookdeck-rules
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 68.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.33
  coverage:
    artifact_dirs: 48
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 75.0
    discoverability: 83.9
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 27.6
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hookdeck/hookdeck-2026-06-20T182825.png
security:
- kind: authentication
  name: Hookdeck Authentication
  slug: hookdeck-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Hookdeck Domain Security
  slug: hookdeck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 39
skills:
- name: chargebee-webhooks
  slug: chargebee-webhooks
- name: claude-managed-agents-webhooks
  slug: claude-managed-agents-webhooks
- name: clerk-webhooks
  slug: clerk-webhooks
- name: cursor-webhooks
  slug: cursor-webhooks
- name: deepgram-webhooks
  slug: deepgram-webhooks
- name: discord-webhooks
  slug: discord-webhooks
- name: elevenlabs-webhooks
  slug: elevenlabs-webhooks
- name: fusionauth-webhooks
  slug: fusionauth-webhooks
- name: gemini-webhooks
  slug: gemini-webhooks
- name: github-webhooks
  slug: github-webhooks
- name: gitlab-webhooks
  slug: gitlab-webhooks
- name: hookdeck-event-gateway-webhooks
  slug: hookdeck-event-gateway-webhooks
- name: hookdeck-event-gateway
  slug: hookdeck-event-gateway
- name: hubspot-webhooks
  slug: hubspot-webhooks
- name: huggingface-webhooks
  slug: huggingface-webhooks
- name: intercom-webhooks
  slug: intercom-webhooks
- name: knock-webhooks
  slug: knock-webhooks
- name: linear-webhooks
  slug: linear-webhooks
- name: mailgun-webhooks
  slug: mailgun-webhooks
- name: notion-webhooks
  slug: notion-webhooks
- name: openai-webhooks
  slug: openai-webhooks
- name: openclaw-webhooks
  slug: openclaw-webhooks
- name: orb-webhooks
  slug: orb-webhooks
- name: outpost
  slug: outpost
slug: hookdeck
tags:
- Webhook
- Event Gateways
- Gateways
- Event
- Event Infrastructure
- Event-Driven
- Messaging
- Queues
- Retries
- Transformation
- Observability
website: https://www.hookdeck.com/
---
