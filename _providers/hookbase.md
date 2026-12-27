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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 3
  name: Hookbase Agentic Access
  operation_count: 182
  slug: hookbase-agentic-access
  summary_line: 182 operations · 89 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Alert Rules API from Hookbase — 3 operation(s) for alert rules.
  name: Hookbase Alert Rules API
  phrasing_intents:
  - id: alert_rules_create_alert_rule
    intent: Create an alert rule
    question: How do I get notified when a destination stops sending data?
  - id: alert_rules_list_alert_rules
    intent: List alert rules
    question: Which alert rules are set up for my organization?
  - id: alert_rules_get_alert_rule
    intent: Get an alert rule
    question: What trigger and channels does a specific alert rule use?
  - id: alert_rules_update_alert_rule
    intent: Update an alert rule
    question: Can I change the channels an alert rule notifies?
  - id: alert_rules_delete_alert_rule
    intent: Delete an alert rule
    question: How do I remove an alert rule I no longer need?
  - id: alert_rules_test_alert_rule
    intent: Send a test notification for an alert rule
    question: Can I send a test alert to check my alert rule works?
  phrasing_ops: 6
  slug: hookbase-alert-rules-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Analytics API from Hookbase — 10 operation(s) for analytics.
  name: Hookbase Analytics API
  phrasing_intents:
  - id: analytics_dashboard
    intent: Get aggregated dashboard metrics for the org
    question: How has my webhook traffic changed over a chosen time range?
  - id: analytics_root_analytics
    intent: Get the top-level analytics summary
    question: What is the top-level summary of my org's webhook activity?
  - id: analytics_overview
    intent: Get high-level event and delivery counters
    question: How many events have been delivered and what is the success rate?
  - id: analytics_events_over_time
    intent: Get event volume over time
    question: How has event volume changed day by day over a period?
  - id: analytics_delivery_stats
    intent: Get delivery outcome counts and rates
    question: What are the counts and rates of successful, failed and dropped deliveries?
  - id: analytics_timeline
    intent: Get the event and delivery timeline
    question: Can I see the event and delivery timeline for a specific range?
  - id: analytics_latency_percentiles
    intent: Get delivery latency percentiles
    question: What are the p50, p95 and p99 delivery latencies over a range?
  - id: analytics_latency_distribution
    intent: Get the delivery latency histogram
    question: Can I see a histogram of delivery latencies over a range?
  phrasing_ops: 10
  slug: hookbase-analytics-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Audit Logs API from Hookbase — 4 operation(s) for audit logs.
  name: Hookbase Audit Logs API
  phrasing_intents:
  - id: audit_logs_list_audit_logs
    intent: List audit log entries
    question: Who changed what in Hookbase recently?
  - id: audit_logs_export_audit_logs
    intent: Export audit log entries
    question: Can I download the audit log for a date range?
  - id: audit_logs_audit_log_actions
    intent: List audit log action types
    question: Which action types are recorded in the audit log?
  - id: audit_logs_audit_log_users
    intent: List users in the audit log
    question: Which users appear in the audit log?
  phrasing_ops: 4
  slug: hookbase-audit-logs-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Cron Groups API from Hookbase — 3 operation(s) for cron groups.
  name: Hookbase Cron Groups API
  phrasing_intents:
  - id: cron_groups_create_cron_group
    intent: Create a cron job group
    question: How do I group cron jobs together?
  - id: cron_groups_list_cron_groups
    intent: List cron job groups
    question: Which cron job groups exist in my org?
  - id: cron_groups_get_cron_group
    intent: Get a cron job group
    question: What are the details of one cron group?
  - id: cron_groups_update_cron_group
    intent: Update a cron job group
    question: Can I rename a cron group?
  - id: cron_groups_reorder_cron_groups
    intent: Reorder cron job groups
    question: How do I change the display order of cron groups?
  phrasing_ops: 5
  slug: hookbase-cron-groups-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Cron Jobs API from Hookbase — 4 operation(s) for cron jobs.
  name: Hookbase Cron Jobs API
  phrasing_intents:
  - id: cron_jobs_create_cron_job
    intent: Schedule an HTTP job on a cron expression
    question: How do I call a URL on a schedule with a cron expression?
  - id: cron_jobs_list_cron_jobs
    intent: List scheduled cron jobs
    question: Which cron jobs are scheduled in my Hookbase org?
  - id: cron_jobs_get_cron_job
    intent: Get a cron job
    question: What cron expression and URL does a particular cron job use?
  - id: cron_jobs_update_cron_job
    intent: Update a cron job
    question: How do I change the cron expression of an existing job?
  - id: cron_jobs_trigger_cron_job
    intent: Run a cron job immediately
    question: Can I fire a scheduled job right now instead of waiting for its cron time?
  - id: cron_jobs_list_cron_job_executions
    intent: List a cron job's execution history
    question: Did my cron job succeed or fail in its last few runs?
  phrasing_ops: 6
  slug: hookbase-cron-jobs-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Custom Domains API from Hookbase — 3 operation(s) for custom domains.
  name: Hookbase Custom Domains API
  phrasing_intents:
  - id: custom_domains_create_custom_domain
    intent: Register a custom domain
    question: How do I point my own domain at Hookbase for source ingest or tunnel URLs?
  - id: custom_domains_list_custom_domains
    intent: List custom domains
    question: Which custom domains are registered for my org?
  - id: custom_domains_get_custom_domain
    intent: Get a custom domain
    question: Has my custom domain been verified yet?
  - id: custom_domains_delete_custom_domain
    intent: Delete a custom domain
    question: How do I remove a custom domain I no longer use?
  - id: custom_domains_verify_custom_domain
    intent: Verify a custom domain
    question: How do I confirm my DNS records are correct and activate a custom domain?
  phrasing_ops: 5
  slug: hookbase-custom-domains-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Deliveries API from Hookbase — 6 operation(s) for deliveries.
  name: Hookbase Deliveries API
  phrasing_intents:
  - id: deliveries_list_deliveries
    intent: List webhook delivery attempts
    question: Have my webhooks already been delivered to a destination?
  - id: deliveries_get_delivery_by_id
    intent: Get a delivery attempt
    question: What request and response did a specific delivery attempt carry?
  - id: deliveries_replay_delivery
    intent: Replay a single delivery
    question: How do I resend one failed delivery to a different destination?
  - id: deliveries_analyze_delivery
    intent: Analyze a failed delivery
    question: What caused a delivery to fail, according to AI root-cause analysis?
  - id: deliveries_bulk_replay_deliveries
    intent: Replay many deliveries at once
    question: Can I replay a whole batch of deliveries in one call?
  - id: deliveries_bulk_replay_events
    intent: Replay all deliveries for events
    question: How do I replay every delivery for a set of events?
  phrasing_ops: 6
  slug: hookbase-deliveries-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Delivery Clusters API from Hookbase — 3 operation(s) for delivery clusters.
  name: Hookbase Delivery Clusters API
  phrasing_intents:
  - id: delivery_clusters_list_delivery_clusters
    intent: List delivery clusters
    question: Which webhook deliveries have failed in the last few hours?
  - id: delivery_clusters_list_cluster_events
    intent: List events in a delivery cluster
    question: What events caused a particular delivery cluster?
  - id: delivery_clusters_replay_all_in_cluster
    intent: Replay all failed deliveries in a cluster
    question: Can I replay every failed delivery in a cluster at once?
  phrasing_ops: 3
  slug: hookbase-delivery-clusters-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Destinations API from Hookbase — 6 operation(s) for destinations.
  name: Hookbase Destinations API
  phrasing_intents:
  - id: destinations_create_destination
    intent: Create an outbound destination
    question: How do I send events to an HTTP endpoint?
  - id: destinations_list_destinations
    intent: List outbound destinations
    question: Which HTTP endpoints and queues am I sending events to?
  - id: destinations_get_destination_by_id
    intent: Get a destination
    question: What URL and auth settings does a destination use?
  - id: destinations_update_destination
    intent: Update a destination
    question: How do I change the URL or headers of an existing destination?
  - id: destinations_test_destination
    intent: Test a destination's connectivity
    question: Is my destination reachable and authenticated?
  - id: destinations_export_destinations
    intent: Export all destinations
    question: Can I download my destinations as JSON?
  - id: destinations_import_destinations
    intent: Import destinations from JSON
    question: How do I restore destinations from a JSON export?
  - id: destinations_bulk_delete_destinations
    intent: Delete multiple destinations
    question: Can I delete several destinations at once?
  phrasing_ops: 8
  slug: hookbase-destinations-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Event Types API from Hookbase — 2 operation(s) for event types.
  name: Hookbase Event Types API
  phrasing_intents:
  - id: event_types_create_event_type
    intent: Define an event type
    question: How do I define a new event type that endpoints can subscribe to?
  - id: event_types_list_event_types
    intent: List event types
    question: Which event types have I defined for my endpoints to subscribe to?
  - id: event_types_get_event_type_by_id
    intent: Get an event type
    question: What schema and example does a given event type have?
  - id: event_types_update_event_type
    intent: Update an event type
    question: Can I deprecate an event type and add a deprecation message?
  phrasing_ops: 4
  slug: hookbase-event-types-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Events API from Hookbase — 4 operation(s) for events.
  name: Hookbase Events API
  phrasing_intents:
  - id: events_list_events
    intent: List ingested events
    question: Which events has Hookbase received from my sources?
  - id: events_get_event_by_id
    intent: Get an event and its deliveries
    question: What did Hookbase receive for a particular event?
  - id: events_get_event_debug
    intent: Get full debug detail for an event
    question: Can I see the raw payload, headers and routing trace for an event?
  - id: events_export_events
    intent: Export events as JSON or CSV
    question: Can I export events as JSON or CSV for a time range?
  phrasing_ops: 4
  slug: hookbase-events-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Filters API from Hookbase — 3 operation(s) for filters.
  name: Hookbase Filters API
  phrasing_intents:
  - id: filters_create_filter
    intent: Create a reusable filter
    question: How do I save a set of conditions as a reusable filter?
  - id: filters_list_filters
    intent: List reusable filters
    question: Which filters are defined for routing my webhooks?
  - id: filters_get_filter_by_id
    intent: Get a filter by id or slug
    question: What conditions does a particular filter contain?
  - id: filters_update_filter
    intent: Update a reusable filter
    question: Can I change the conditions on a filter I already made?
  - id: filters_test_filter_against_payload
    intent: Test conditions against a sample payload
    question: Will a given set of conditions pass against a sample payload?
  phrasing_ops: 5
  slug: hookbase-filters-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Notification Channels API from Hookbase — 5 operation(s) for notification channels.
  name: Hookbase Notification Channels API
  phrasing_intents:
  - id: notification_channels_create_notification_channel
    intent: Create a notification channel
    question: How do I add a Slack channel so my routes can notify it?
  - id: notification_channels_list_notification_channels
    intent: List notification channels
    question: Which notification channels are set up for my organization?
  - id: notification_channels_get_notification_channel
    intent: Get a notification channel
    question: How do I look up one notification channel by ID?
  - id: notification_channels_update_notification_channel
    intent: Update a notification channel
    question: Can I rename an existing notification channel?
  - id: notification_channels_delete_notification_channel
    intent: Delete a notification channel
    question: How do I remove a notification channel?
  - id: notification_channels_test_notification_channel
    intent: Test a notification channel
    question: How do I verify a webhook channel is reachable?
  - id: notification_channels_link_route_to_channel
    intent: Link a route to a notification channel
    question: How do I make a route notify a Slack channel when it fails?
  - id: notification_channels_list_channel_routes
    intent: List routes linked to a channel
    question: Which routes are currently sending notifications to a channel?
  phrasing_ops: 10
  slug: hookbase-notification-channels-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Observability (OTel) API from Hookbase — 3 operation(s) for observability (otel).
  name: Hookbase Observability (OTel) API
  phrasing_intents:
  - id: observability_otel_create_otel_config
    intent: Export traces and metrics to an OTLP endpoint
    question: How do I send my Hookbase traces and metrics to a Honeycomb or New Relic backend?
  - id: observability_otel_list_otel_configs
    intent: List OpenTelemetry export configs
    question: Which OpenTelemetry exporters are configured for my org?
  - id: observability_otel_get_otel_export_status
    intent: Check OTel export health
    question: Is my OpenTelemetry export currently working?
  - id: observability_otel_get_otel_config
    intent: Get one OTel export config
    question: What endpoint and sampling rate does a specific OTel config use?
  - id: observability_otel_update_otel_config
    intent: Update an OTel export config
    question: Can I change the sampling rate of an existing OTel config?
  - id: observability_otel_delete_otel_config
    intent: Delete an OTel export config
    question: How do I stop exporting traces to a backend by deleting its config?
  phrasing_ops: 6
  slug: hookbase-observability-otel-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Operational Webhooks API from Hookbase — 2 operation(s) for operational webhooks.
  name: Hookbase Operational Webhooks API
  phrasing_intents:
  - id: operational_webhooks_create_operational_webhook
    intent: Register an endpoint lifecycle webhook
    question: How do I get notified when my endpoint circuit breaker opens?
  - id: operational_webhooks_list_operational_webhooks
    intent: List operational webhooks
    question: Which operational webhooks are registered on my application?
  - id: operational_webhooks_get_operational_webhook_by_id
    intent: Get an operational webhook
    question: What URL and settings does one operational webhook have?
  phrasing_ops: 3
  slug: hookbase-operational-webhooks-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Outbound Messages API from Hookbase — 5 operation(s) for outbound messages.
  name: Hookbase Outbound Messages API
  phrasing_intents:
  - id: outbound_messages_list_outbound_messages
    intent: List outbound messages
    question: Which messages have I sent out to webhooks?
  - id: outbound_messages_outbound_message_stats
    intent: Summarize outbound message status counts
    question: What are my outbound message totals by status?
  - id: outbound_messages_get_outbound_message_by_id
    intent: Get an outbound message
    question: What did a specific outbound message contain?
  - id: outbound_messages_get_outbound_message_attempts
    intent: List attempts for an outbound message
    question: Did a particular outbound message get delivered?
  - id: outbound_messages_replay_outbound_message
    intent: Re-send a failed outbound message
    question: Can I re-queue a message that failed or went to the dead-letter queue?
  phrasing_ops: 5
  slug: hookbase-outbound-messages-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Portal Tokens API from Hookbase — 3 operation(s) for portal tokens.
  name: Hookbase Portal Tokens API
  phrasing_intents:
  - id: portal_tokens_create_portal_token
    intent: Mint a portal token
    question: How do I give a user a token to access the embeddable portal?
  - id: portal_tokens_list_portal_tokens
    intent: List portal tokens for an app
    question: Which portal tokens are active for my webhook application?
  - id: portal_tokens_create_portal_magic_link
    intent: Create a magic link to the portal
    question: Can I send a user a magic link that opens the portal without a stored token?
  - id: portal_tokens_revoke_portal_token
    intent: Revoke a portal token
    question: How do I revoke a portal token that leaked?
  phrasing_ops: 4
  slug: hookbase-portal-tokens-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  conformant_ops: 1
  description: Public catalog of supported webhook providers and their signature/secret rules.
  name: Hookbase Provider Catalog API
  phrasing_intents:
  - id: catalog_list_providers
    intent: Browse the provider catalog
    question: Which webhook providers are in the catalog?
  - id: catalog_get_provider
    intent: Get a provider's catalog entry
    question: What does the setup guide say for a provider?
  - id: catalog_get_provider_events
    intent: List a provider's event types
    question: What event types does a provider emit?
  phrasing_ops: 3
  slug: hookbase-provider-catalog-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Publish Event (v1) API from Hookbase — 1 operation(s) for publish event (v1).
  name: Hookbase Publish Event (v1) API
  phrasing_intents:
  - id: publish_event_v1_send_event_v1
    intent: Publish an outbound event
    question: How do I fan an event out to all matching subscriptions?
  phrasing_ops: 1
  slug: hookbase-publish-event-v1-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Realtime API from Hookbase — 4 operation(s) for realtime.
  name: Hookbase Realtime API
  phrasing_intents:
  - id: realtime_stream_events
    intent: Stream live inbound events and deliveries
    question: How do I see incoming webhook events and delivery status in real time?
  - id: realtime_get_recent_events
    intent: Get recent inbound events and deliveries
    question: What happened in the last few minutes across all my sources?
  - id: realtime_stream_outbound_messages
    intent: Stream live outbound webhook attempts
    question: How do I watch outgoing webhook messages and delivery attempts as they happen?
  - id: realtime_get_recent_outbound_messages
    intent: Get recent outbound messages and attempts
    question: What outbound messages have been sent recently?
  phrasing_ops: 4
  slug: hookbase-realtime-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Redaction Policies API from Hookbase — 3 operation(s) for redaction policies.
  name: Hookbase Redaction Policies API
  phrasing_intents:
  - id: redaction_policies_create_redaction_policy
    intent: Create a redaction policy
    question: How do I redact credit card numbers from payloads before storage?
  - id: redaction_policies_list_redaction_policies
    intent: List redaction policies
    question: Which redaction policies are set up for my account?
  - id: redaction_policies_get_redaction_policy
    intent: Get a redaction policy
    question: What rules does a particular redaction policy contain?
  - id: redaction_policies_update_redaction_policy
    intent: Update a redaction policy
    question: How do I deactivate a redaction policy without deleting it?
  - id: redaction_policies_delete_redaction_policy
    intent: Delete a redaction policy
    question: How do I remove a redaction policy?
  - id: redaction_policies_preview_redaction_policy
    intent: Preview redaction rules against a sample
    question: Will my redaction rules actually remove the credit card field from a sample payload?
  phrasing_ops: 6
  slug: hookbase-redaction-policies-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Routes API from Hookbase — 9 operation(s) for routes.
  name: Hookbase Routes API
  phrasing_intents:
  - id: routes_create_route
    intent: Create a webhook route
    question: How do I send events from a source to a destination?
  - id: routes_list_routes
    intent: List webhook routes
    question: Which webhook routes are set up in my organization?
  - id: routes_get_route_by_id
    intent: Get a webhook route
    question: What source, destination and filter does a specific route use?
  - id: routes_update_route
    intent: Update a webhook route
    question: How do I change the destination of an existing route?
  - id: routes_bulk_toggle_routes
    intent: Enable or disable several routes
    question: How do I pause many routes at once?
  - id: routes_bulk_delete_routes
    intent: Delete several webhook routes
    question: Can I delete up to 100 routes in one call?
  - id: routes_export_routes
    intent: Export all webhook routes
    question: Can I export all my routes as a JSON config?
  - id: routes_import_routes
    intent: Import webhook routes
    question: How do I restore routes from an export file?
  phrasing_ops: 12
  slug: hookbase-routes-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Scheduled Sends API from Hookbase — 3 operation(s) for scheduled sends.
  name: Hookbase Scheduled Sends API
  phrasing_intents:
  - id: scheduled_sends_create_scheduled_send
    intent: Schedule a one-off HTTP request
    question: How do I fire a webhook at a future time?
  - id: scheduled_sends_list_scheduled_sends
    intent: List scheduled sends
    question: Which scheduled sends are waiting to fire?
  - id: scheduled_sends_get_scheduled_send
    intent: Get a scheduled send
    question: What URL and time is a scheduled send set for?
  - id: scheduled_sends_update_scheduled_send
    intent: Update a scheduled send
    question: Can I reschedule a pending send?
  - id: scheduled_sends_cancel_scheduled_send
    intent: Cancel a scheduled send
    question: How do I stop a scheduled send before it fires?
  - id: scheduled_sends_send_scheduled_send_now
    intent: Fire a scheduled send now
    question: How do I send a scheduled send immediately?
  phrasing_ops: 6
  slug: hookbase-scheduled-sends-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Schemas API from Hookbase — 3 operation(s) for schemas.
  name: Hookbase Schemas API
  phrasing_intents:
  - id: schemas_create_schema
    intent: Create a JSON schema
    question: How do I define a JSON Schema that routes can validate payloads against?
  - id: schemas_list_schemas
    intent: List JSON schemas
    question: Which JSON schemas have I defined for webhook validation?
  - id: schemas_get_schema_by_id
    intent: Get a JSON schema
    question: How do I fetch one JSON schema by its ID or slug?
  - id: schemas_update_schema
    intent: Replace a JSON schema
    question: How do I replace the JSON Schema of an existing schema?
  - id: schemas_validate_payload_against_schema
    intent: Validate a payload against a schema
    question: How do I check whether a webhook payload matches a schema?
  phrasing_ops: 5
  slug: hookbase-schemas-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Send Event API from Hookbase — 1 operation(s) for send event.
  name: Hookbase Send Event API
  phrasing_intents:
  - id: send_event_send_event
    intent: Publish an outbound event
    question: How do I fan an event out to all matching subscriptions?
  phrasing_ops: 1
  slug: hookbase-send-event-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Signature Testing API from Hookbase — 1 operation(s) for signature testing.
  name: Hookbase Signature Testing API
  slug: hookbase-signature-testing-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Sources API from Hookbase — 15 operation(s) for sources.
  name: Hookbase Sources API
  phrasing_intents:
  - id: sources_create_source
    intent: Create an inbound webhook source
    question: How do I create a new source that receives webhooks from a vendor?
  - id: sources_list_sources
    intent: List inbound webhook sources
    question: Which webhook sources ingest events into my organization?
  - id: sources_get_source_by_id
    intent: Get an inbound source
    question: What are the settings of one webhook source?
  - id: sources_update_source
    intent: Update an inbound source
    question: How do I change the signing secret or rate limit on an existing source?
  - id: sources_rotate_signing_secret
    intent: Rotate a source's signing secret
    question: How do I rotate the signing secret on a source I created?
  - id: sources_reveal_signing_secret
    intent: Reveal a source's signing secret
    question: Can I read the current signing secret of a source?
  - id: sources_get_verify_token
    intent: Get a source's WhatsApp verify token
    question: What Verify token does Meta check when I register a WhatsApp webhook source?
  - id: sources_rotate_verify_token
    intent: Rotate a source's WhatsApp verify token
    question: How do I rotate the WhatsApp verify token on a source?
  phrasing_ops: 18
  slug: hookbase-sources-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Transforms API from Hookbase — 6 operation(s) for transforms.
  name: Hookbase Transforms API
  phrasing_intents:
  - id: transforms_create_transform
    intent: Create a reusable payload transform
    question: How do I turn a webhook payload into a different format with a reusable transform?
  - id: transforms_list_transforms
    intent: List reusable payload transforms
    question: Which JSONata, XSLT, Liquid or JavaScript transforms have I saved?
  - id: transforms_get_transform_by_id
    intent: Get a transform by id or slug
    question: What code and settings does one of my transforms have?
  - id: transforms_update_transform
    intent: Update a transform
    question: How do I change the code of a transform I already made?
  - id: transforms_test_transform
    intent: Test transform code against a sample payload
    question: Can I run my transform code against a sample payload before saving it?
  - id: transforms_generate_transform_with_ai_starter
    intent: Generate transform code from a description
    question: Can AI write a transform for me from a plain-language description?
  - id: transforms_export_transform
    intent: Export a transform as JSON
    question: How do I back up a transform to a JSON file?
  - id: transforms_import_transform
    intent: Import a transform from an export
    question: How do I import a transform I exported earlier?
  phrasing_ops: 8
  slug: hookbase-transforms-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Tunnels API from Hookbase — 4 operation(s) for tunnels.
  name: Hookbase Tunnels API
  phrasing_intents:
  - id: tunnels_create_tunnel
    intent: Create a tunnel to forward webhooks
    question: How do I forward webhooks to my local development environment?
  - id: tunnels_list_tunnels
    intent: List tunnels
    question: Which tunnels are forwarding webhooks for my organization?
  - id: tunnels_get_tunnel
    intent: Get a tunnel
    question: What name and direction does a specific tunnel have?
  - id: tunnels_update_tunnel
    intent: Update a tunnel
    question: Can I change a tunnel's direction or allowed hosts?
  - id: tunnels_delete_tunnel
    intent: Delete a tunnel
    question: How do I stop forwarding webhooks by deleting a tunnel?
  - id: tunnels_get_tunnel_status
    intent: Check a tunnel's live connection status
    question: Is my tunnel currently connected and forwarding?
  - id: tunnels_regenerate_tunnel_token
    intent: Regenerate a tunnel's connection token
    question: How do I rotate a tunnel's connection token?
  phrasing_ops: 7
  slug: hookbase-tunnels-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Webhook Analytics API from Hookbase — 2 operation(s) for webhook analytics.
  name: Hookbase Webhook Analytics API
  phrasing_intents:
  - id: webhook_analytics_get_webhook_analytics
    intent: Get webhook delivery analytics for the org
    question: How many webhooks has my organization sent over a time range?
  - id: webhook_analytics_get_endpoint_analytics
    intent: Get analytics for one webhook endpoint
    question: How many deliveries has a specific webhook endpoint received?
  phrasing_ops: 2
  slug: hookbase-webhook-analytics-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Webhook Applications API from Hookbase — 2 operation(s) for webhook applications.
  name: Hookbase Webhook Applications API
  phrasing_intents:
  - id: webhook_applications_create_application
    intent: Create a webhook application
    question: How do I create a new webhook application?
  - id: webhook_applications_list_applications
    intent: List webhook applications
    question: Which webhook applications have I created?
  - id: webhook_applications_get_application_by_id
    intent: Get a webhook application
    question: What are the details of one webhook application?
  - id: webhook_applications_update_application
    intent: Update a webhook application
    question: How do I change the rate limits on an existing webhook application?
  phrasing_ops: 4
  slug: hookbase-webhook-applications-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Webhook Endpoints API from Hookbase — 4 operation(s) for webhook endpoints.
  name: Hookbase Webhook Endpoints API
  phrasing_intents:
  - id: webhook_endpoints_create_endpoint
    intent: Create a webhook endpoint
    question: How do I add a new URL to receive webhook deliveries?
  - id: webhook_endpoints_list_endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are set up for my application?
  - id: webhook_endpoints_get_endpoint_by_id
    intent: Get a webhook endpoint
    question: What URL and settings does a specific endpoint have?
  - id: webhook_endpoints_update_endpoint
    intent: Update a webhook endpoint
    question: How do I change the URL or headers of an existing endpoint?
  - id: webhook_endpoints_reset_endpoint_circuit
    intent: Reset an endpoint's circuit breaker
    question: How do I force a circuit breaker back to closed after it opened?
  - id: webhook_endpoints_rotate_endpoint_secret
    intent: Rotate an endpoint's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  phrasing_ops: 6
  slug: hookbase-webhook-endpoints-api
- baseURL: https://api.hookbase.app
  baseurl_source: declared
  description: The Webhook Subscriptions API from Hookbase — 2 operation(s) for webhook subscriptions.
  name: Hookbase Webhook Subscriptions API
  phrasing_intents:
  - id: webhook_subscriptions_create_subscription
    intent: Subscribe an endpoint to an event type
    question: How do I send events of one type to a specific endpoint?
  - id: webhook_subscriptions_list_subscriptions
    intent: List webhook subscriptions
    question: Which endpoints are subscribed to a given event type?
  - id: webhook_subscriptions_get_subscription_by_id
    intent: Get a webhook subscription
    question: What filter and transform does a specific webhook subscription use?
  - id: webhook_subscriptions_update_subscription
    intent: Update a webhook subscription
    question: How do I change the filter on an existing webhook subscription?
  phrasing_ops: 4
  slug: hookbase-webhook-subscriptions-api
artifact_total: 49
asyncapis:
- description: ''
  name: Hookbase Webhooks
  slug: hookbase-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hookbase/capabilities/hookbase-capability-edges.yml
  title: Hookbase Business Capability Map
  type: CapabilityMap
  url: capabilities/hookbase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hookbase/agentic-access/hookbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hookbase-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hookbase/rate-limits/hookbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hookbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hookbase/plans/hookbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hookbase-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hookbase/rules/hookbase-rules.yml
  title: ''
  type: Spectral
  url: rules/hookbase-rules.yml
- group: design
  href: https://artifacts.apis.io/hookbase/json-ld/hookbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hookbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/hookbase/vocabulary/hookbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hookbase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hookbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hookbase/asyncapi/hookbase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hookbase-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hookbase/data-model/hookbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hookbase-data-model.yml
- group: build
  href: https://artifacts.apis.io/hookbase/cli/hookbase-cli.yml
  title: ''
  type: CLI
  url: cli/hookbase-cli.yml
- group: operate
  href: https://artifacts.apis.io/hookbase/changelog/hookbase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hookbase-changelog.yml
- group: design
  href: https://artifacts.apis.io/hookbase/conventions/hookbase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hookbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/hookbase/conventions/hookbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hookbase-conventions.yml
- group: start
  href: https://artifacts.apis.io/hookbase/sandbox/hookbase-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hookbase-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hookbase/authentication/hookbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hookbase-authentication.yml
- group: design
  href: https://artifacts.apis.io/hookbase/errors/hookbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hookbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hookbase/conformance/hookbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hookbase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hookbase/llms/hookbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hookbase-llms.txt
- group: other
  href: https://artifacts.apis.io/hookbase/a2a/hookbase-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hookbase-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hookbase/well-known/hookbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hookbase-well-known.yml
- group: other
  href: https://artifacts.apis.io/hookbase/hosts/hookbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hookbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/hookbase/vendors/hookbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hookbase-vendors.yml
- group: build
  href: https://artifacts.apis.io/hookbase/packages/hookbase-packages.yml
  title: ''
  type: SDKs
  url: packages/hookbase-packages.yml
- group: build
  href: https://artifacts.apis.io/hookbase/packages/hookbase-packages.yml
  title: ''
  type: Packages
  url: packages/hookbase-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hookbase.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hookbase.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hookbase.app/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hookbaseapp
- group: docs
  title: ''
  type: Documentation
  url: https://www.hookbase.app/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hookbase.app/docs/receive/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.hookbase.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hookbase.app/docs/receive/guide/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.hookbase.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/hookbase/security/hookbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hookbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hookbase.app/
- group: commercial
  href: https://artifacts.apis.io/hookbase/terms/hookbase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hookbase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hookbase/privacy/hookbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hookbase-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/hookbase/data-license/hookbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hookbase-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hookbase.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hookbase.app/.well-known/agent-skills/index.json
created: '2026-10-17'
description: Hookbase is a webhook relay platform that enables developers to receive inbound webhooks with provider signature verification, transform payloads using JSONata, JavaScript, or Liquid, and route them to unlimited destinations with automatic retries, filtering, and full delivery observability. It also offers an embeddable portal for outbound webhook delivery and provides an MCP server for AI agents to manage sources, routes, and deliveries conversationally. Hosted on Cloudflare Workers, Hookbase supports local development via CLI tunnels and offers transparent pricing plans from free to enterprise.
finops:
- has_sources: true
  method: derived
  name: Hookbase Finops
  primary_unit: ''
  service_category: ''
  slug: hookbase-finops
  template: true
image: https://www.hookbase.app/opengraph-image?d6cd45a937ac33da
json_schemas:
- name: CatalogSignatureVerification
  property_count: 12
  slug: hookbase-catalog-signature-verification
- name: CatalogSignatureVerificationSummary
  property_count: 6
  slug: hookbase-catalog-signature-verification-summary
- name: CreatedSource
  property_count: 32
  slug: hookbase-created-source
- name: Source
  property_count: 30
  slug: hookbase-source
jsonld:
- class_count: 4
  name: Hookbase Context
  property_count: 43
  slug: hookbase-context
layout: provider
modified: '2026-10-17'
name: Hookbase
nav: Providers
network: true
overview: 'Hookbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Alert Rules API, Analytics API, Audit Logs API, and 30 more. Tagged areas include Company, Webhook, Cloudflare, and Integration.


  The Hookbase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hookbase''s developer surface includes CLI, changelog, sandbox, authentication, pricing, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: Hookbase Plans Pricing
  plan_count: 4
  slug: hookbase-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Hookbase Rate Limits
  slug: hookbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Hookbase API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: hookbase-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.51
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/hookbase/hookbase-2026-11-03T133445.png
security:
- kind: authentication
  name: Hookbase Authentication
  slug: hookbase-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hookbase Domain Security
  slug: hookbase-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: hookbase-manage-event-type
  slug: hookbase-manage-event-type
  url: https://artifacts.apis.io/hookbase/skills/hookbase-manage-event-type.md
- name: hookbase-replay-delivery
  slug: hookbase-replay-delivery
  url: https://artifacts.apis.io/hookbase/skills/hookbase-replay-delivery.md
- name: hookbase-replay-outbound-message
  slug: hookbase-replay-outbound-message
  url: https://artifacts.apis.io/hookbase/skills/hookbase-replay-outbound-message.md
slug: hookbase
tags:
- Company
- Webhook
- Cloudflare
- Integration
website: https://hookbase.app/
---
