---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 10
  name: Nash Agentic Access
  operation_count: 173
  slug: nash-agentic-access
  summary_line: 173 operations · 115 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: LLM-backed domain tools
  name: Nash AI Functions API
  phrasing_intents:
  - id: detect_dropoff_anomaly_v1_ai_detect_dropoff_anomaly_post
    intent: Detect dropoff anomalies from a delivery's photos
    question: Did the delivery driver drop off the package at the wrong location?
  - id: mask_face_in_photo_v1_ai_mask_face_in_photo_post
    intent: Blur faces in a photo
    question: How do I blur people's faces in a delivery photo?
  - id: verify_photo_v1_ai_verify_photo_post
    intent: Verify a delivery photo with an LLM
    question: Did the driver actually take a photo of the package on the doorstep?
  phrasing_ops: 3
  slug: nash-ai-functions-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Annotate
  name: Nash Annotate API
  phrasing_intents:
  - id: create_flag_v1_flags_post
    intent: Flag a delivery or job for follow-up
    question: How do I mark a delivery as needing follow-up?
  - id: create_note_v1_notes_post
    intent: Add an internal note to a job or task
    question: How do I add an internal note to a delivery job?
  phrasing_ops: 2
  slug: nash-annotate-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Batch Job
  name: Nash Batch Job API
  phrasing_intents:
  - id: create_batch_job_v1_batch_job_post
    intent: Create a multi-stop delivery batch job
    question: How do I ship several packages to different dropoffs in one batch job?
  - id: update_job_v1_jobs__string_id___string_jobConfigurationId__patch
    intent: Update one package in a batch job
    question: Can I change the dropoff address of a single package in a batch job?
  - id: refresh_quotes_batch_v1_jobs__string_jobId__batch__string_batchId__refresh_quotes_post
    intent: Refresh delivery quotes for a batch
    question: How do I get new price quotes for all tasks in a batch?
  - id: cancel_job_v1_jobs__string_jobId___string_objectId__cancel_post
    intent: Cancel a task or package in a batch job
    question: How do I cancel a single task within a batch job?
  phrasing_ops: 4
  slug: nash-batch-job-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Provider contract pricing and version listings
  name: Nash Contracts API
  phrasing_intents:
  - id: contracts_v1_list_contracts_route_get
    intent: List contracts
    question: Which contracts does my organization have access to?
  phrasing_ops: 1
  slug: nash-contracts-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Couriers
  name: Nash Couriers API
  phrasing_intents:
  - id: create_courier_v1_courier_post
    intent: Add a courier to the internal fleet
    question: How do I register a new driver for my internal courier fleet?
  - id: get_couriers_v1_couriers_get
    intent: List internal couriers
    question: Which couriers are registered in my internal fleet?
  phrasing_ops: 2
  slug: nash-couriers-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Delivery Windows
  name: Nash Delivery Windows API
  phrasing_intents:
  - id: create_delivery_window_v1_delivery_window_post
    intent: Create one delivery window for a store
    question: How do I open a new time slot for deliveries at a store location?
  - id: get_delivery_window_v1_delivery_window__string_id__get
    intent: Get a delivery window
    question: What time slot and capacity does a delivery window have?
  - id: delete_delivery_window_v1_delivery_window__string_id__delete
    intent: Delete one delivery window
    question: How do I remove a single delivery window?
  - id: disable_delivery_window_v1_delivery_window__string_id__disable_patch
    intent: Disable a delivery window
    question: How do I stop a delivery window from taking new bookings?
  - id: enable_delivery_window_v1_delivery_window__string_id__enable_patch
    intent: Enable a disabled delivery window
    question: How do I make a disabled delivery window available again?
  - id: restore_delivery_window_v1_delivery_window__string_id__restore_patch
    intent: Restore a deleted delivery window
    question: How do I bring back a delivery window I deleted?
  - id: create_delivery_windows_v1_delivery_windows_post
    intent: Create several delivery windows at once
    question: Can I create many delivery windows for a store in one request?
  - id: delete_delivery_windows_v1_delivery_windows_delete
    intent: Delete several delivery windows at once
    question: Can I delete multiple delivery windows in one request?
  phrasing_ops: 17
  slug: nash-delivery-windows-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Dispatch Strategies
  name: Nash Dispatch Strategies API
  phrasing_intents:
  - id: evaluate_dispatch_v1_dispatch_evaluate_post
    intent: Evaluate dispatch rules without creating a job
    question: How do I rank delivery providers against my dispatch rules without placing an order?
  - id: list_options_group_v1_options_group_get
    intent: List dispatch strategies
    question: What dispatch strategies are configured for my organization?
  - id: create_options_group_v1_options_group_post
    intent: Create a dispatch strategy
    question: How do I set up a new dispatch strategy with provider selection rules?
  - id: delete_options_group_v1_options_group__string_id__delete
    intent: Delete a dispatch strategy
    question: How do I delete a dispatch strategy I no longer use?
  - id: update_options_group_v1_options_group__string_id__patch
    intent: Update a dispatch strategy
    question: How do I change the provider selection rules on an existing dispatch strategy?
  phrasing_ops: 5
  slug: nash-dispatch-strategies-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Feedback
  name: Nash Feedback API
  phrasing_intents:
  - id: add_delivery_feedback_by_external_id_v1_feedback_external_identifier__string_external_identifier__post
    intent: Give feedback for a delivery by external ID
    question: Can I leave feedback for a delivery using my own job ID instead of the delivery ID?
  - id: add_delivery_feedback_v1_feedback__string_delivery_id__post
    intent: Rate a completed delivery
    question: Can I leave a rating and comments on a delivery that has already been completed?
  phrasing_ops: 2
  slug: nash-feedback-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Inbound endpoints fleets call to update in-flight deliveries.
  name: Nash Fleet API
  phrasing_intents:
  - id: deliveries_v1_bulk_update_deliveries_route_patch
    intent: Update up to 100 deliveries in one request
    question: How do I update many deliveries in a single fleet request?
  - id: deliveries_v1_update_delivery_route__delivery_id__patch
    intent: Update a delivery's status or location
    question: How do I record a courier's location on a delivery?
  phrasing_ops: 2
  slug: nash-fleet-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Job
  name: Nash Job API
  phrasing_intents:
  - id: list_jobs_v1_jobs_get
    intent: List deliveries
    question: Which deliveries are in progress or delivered today?
  - id: create_job_v1_jobs_post
    intent: Create a delivery job
    question: How do I create a new delivery job from my own order system?
  - id: get_job_by_external_id_v1_jobs_external_identifier__string_externalIdentifier__get
    intent: Get a delivery by my ID
    question: How do I look up a delivery using my own order number?
  - id: create_or_update_job_by_external_id_v1_jobs_external_identifier__string_externalIdentifier__post
    intent: Create or update a delivery by my ID
    question: Can I create a delivery job using my own external identifier?
  - id: autodispatch_job_by_external_id_v1_jobs_external_identifier__string_externalIdentifier__autodispatch_post
    intent: Start dispatch and select a provider for a job
    question: How do I start dispatch on a job when I only have my own external job ID?
  - id: _cancel_job_by_external_identifier_v1_jobs_external_identifier__string_externalIdentifier__cancel_post
    intent: Cancel an active job by external identifier
    question: Can I cancel an active delivery using only my external job ID?
  - id: get_job_v1_jobs__string_id__get
    intent: Get a delivery job
    question: What are the pickup and dropoff times on a delivery?
  - id: update_job_v1_jobs__string_id__patch
    intent: Update a delivery job
    question: How do I change the pickup or dropoff time on a delivery?
  phrasing_ops: 19
  slug: nash-job-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Messaging
  name: Nash Messaging API
  phrasing_intents:
  - id: send_message_v1_v1_messages_send_post
    intent: Send a one-off SMS or email to an order contact
    question: How do I text the courier about a delivery?
  phrasing_ops: 1
  slug: nash-messaging-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Miscellaneous
  name: Nash Miscellaneous API
  phrasing_intents:
  - id: public_health_check_endpoint_v1_health_check_get
    intent: Check server health
    question: Is the server up and responding?
  phrasing_ops: 1
  slug: nash-miscellaneous-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Notifications
  name: Nash Notifications API
  phrasing_intents:
  - id: list_notification_triggers_v1_notification_triggers_get
    intent: List notification triggers
    question: Which notification triggers are configured on my organization?
  - id: create_notification_trigger_v1_notification_triggers_post
    intent: Create a notification trigger
    question: How do I set up a new notification trigger for deliveries?
  - id: get_notification_trigger_catalog_v1_notification_triggers_catalog_get
    intent: Browse the notification trigger catalog
    question: What trigger types can I automate, and what statuses do they support?
  - id: list_notification_trigger_templates_v1_notification_triggers_templates_get
    intent: List notification trigger templates
    question: What pre-defined notification trigger templates exist?
  - id: trigger_notification_v1_notification__string_id__trigger_post
    intent: Manually send a notification
    question: How do I send a delivery notification right away for a job?
  - id: _get_deny_list_v1_organization_management_notifications_deny_list_get
    intent: List contacts on the deny list
    question: Who is on my organization's notification deny list?
  - id: _add_contact_to_deny_list_v1_organization_management_notifications_deny_list_post
    intent: Block a contact from notifications
    question: How do I stop a phone number or email from getting delivery notifications?
  - id: _remove_contact_from_deny_list_v1_organization_management_notifications_deny_list_delete
    intent: Unblock a contact from notifications
    question: How do I let a blocked contact receive delivery notifications again?
  phrasing_ops: 8
  slug: nash-notifications-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Create, read, update, and delete route optimization strategies.
  name: Nash Optimization Strategies API
  phrasing_intents:
  - id: list_optimization_strategies_v1_optimization_strategies_get
    intent: List route optimization strategies
    question: Which route optimization strategies exist for my organization?
  - id: create_optimization_strategy_v1_optimization_strategies_post
    intent: Create a route optimization strategy
    question: How do I group orders into routes by store location, zone or contract?
  - id: get_optimization_strategy_v1_optimization_strategies__string_id__get
    intent: Get a route optimization strategy
    question: What settings does a specific optimization strategy use?
  - id: delete_optimization_strategy_v1_optimization_strategies__string_id__delete
    intent: Delete a route optimization strategy
    question: How do I remove an optimization strategy?
  - id: update_optimization_strategy_v1_optimization_strategies__string_id__patch
    intent: Update a route optimization strategy
    question: Can I change the pickup time window on an existing optimization strategy?
  phrasing_ops: 5
  slug: nash-optimization-strategies-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Order
  name: Nash Order API
  phrasing_intents:
  - id: create_order_v1_order_post
    intent: Create a pre-dispatch order
    question: How do I create an order that is not yet dispatched?
  - id: upsert_order_by_external_id_v1_order_external_identifier__string_externalId__post
    intent: Create or update an order by external ID
    question: Can I create an order using my own external identifier?
  - id: autodispatch_order_by_external_id_v1_order_external_identifier__string_externalId__autodispatch_post
    intent: Autodispatch an order by external ID
    question: Can an order be dispatched automatically using my external ID?
  - id: upsert_order_with_delivery_window_v1_order_external_identifier__string_externalId__delivery_window_post
    intent: Create or update an order linked to a delivery window
    question: Can I create an order and link it to a scheduled delivery window?
  - id: get_order_quotes_v1_order_get_quotes_post
    intent: Request delivery price quotes for an order
    question: How do I get delivery quotes from providers for an order?
  - id: refresh_order_quotes_v1_order_refresh_quotes_post
    intent: Refresh quotes on an existing order
    question: Can I get fresh quotes for an order that already has quotes?
  - id: get_order_v1_order__string_id__get
    intent: Get an order's details
    question: What are the pickup and dropoff details of an order?
  - id: archive_order_v1_order__string_id__delete
    intent: Archive an order
    question: Can I hide an order from listings without deleting it?
  phrasing_ops: 22
  slug: nash-order-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Organizations
  name: Nash Organizations API
  phrasing_intents:
  - id: list_organization_children_v1_organizations_children_get
    intent: List child organizations of my org
    question: Which child organizations belong to my organization?
  phrasing_ops: 1
  slug: nash-organizations-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Provider
  name: Nash Provider API
  phrasing_intents:
  - id: list_org_providers_v1_providers_get
    intent: List delivery providers
    question: Which delivery providers are configured for my organization?
  phrasing_ops: 1
  slug: nash-provider-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Route
  name: Nash Route API
  phrasing_intents:
  - id: dispatch_optimized_orders_v1_activities__string_id__dispatch_post
    intent: Dispatch an optimized delivery activity
    question: How do I send the optimized orders out to delivery providers?
  - id: routes_v1_save_optimization_routes_activities__string_id__save_routes_post
    intent: Save optimized routes from an activity
    question: How do I save the routes an optimization activity came up with?
  - id: routes_v1_upsert_route_routes_post
    intent: Create or update a route
    question: How do I create a route with its stops and timing?
  - id: routes_v1_dispatch_routes_routes_dispatch_post
    intent: Dispatch routes to providers
    question: How do I dispatch saved routes to delivery providers?
  - id: routes_v1_assign_route_by_external_id_routes_external_identifier__external_id__assign_post
    intent: Assign a route by external ID
    question: How do I assign a route using its external ID?
  - id: routes_v1_get_route_routes__string_id__get
    intent: Get a route
    question: What stops and travel metrics does a route have?
  - id: routes_v1_assign_route_routes__string_id__assign_post
    intent: Assign or reassign a route by its internal ID
    question: How do I assign a route to a driver group or courier using its internal route ID?
  - id: routes_v1_calculate_route_timing_routes__string_id__calculate_timing_post
    intent: Calculate per-stop ETAs for a route
    question: How do I get arrival and departure times for each stop on a route?
  phrasing_ops: 8
  slug: nash-route-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Org-scoped geographic areas the route optimizer must avoid traversing.
  name: Nash Route Restrictions API
  phrasing_intents:
  - id: route_restrictions_strategy_attach_v1_set_strategy_restrictions_route__id__route_restrictions_put
    intent: Set route restrictions on an optimization strategy
    question: How do I make the route optimizer avoid certain areas for a strategy?
  - id: route_restrictions_v1_list_route_restrictions_route_get
    intent: List route restrictions in the organization
    question: Which route restrictions are available in my organization?
  - id: route_restrictions_v1_create_route_restriction_route_post
    intent: Create a route restriction with avoid polygons
    question: How do I tell the optimizer to avoid a whole area?
  - id: route_restrictions_v1_get_route_restriction_route__id__get
    intent: Get a route restriction
    question: What polygons make up a specific route restriction?
  - id: route_restrictions_v1_delete_route_restriction_route__id__delete
    intent: Delete a route restriction
    question: How do I remove an avoid area we no longer need?
  - id: route_restrictions_v1_update_route_restriction_route__id__patch
    intent: Update a route restriction
    question: Can I change the polygons of an existing route restriction?
  phrasing_ops: 6
  slug: nash-route-restrictions-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Shifts
  name: Nash Shifts API
  phrasing_intents:
  - id: create_shift_v1_shift_post
    intent: Create a courier shift
    question: How do I create a courier shift with a start and end time?
  - id: get_shift_v1_shift__string_id__get
    intent: Get a courier shift
    question: Which courier is assigned to a shift and what store is it at?
  - id: get_shifts_v1_shifts_get
    intent: List courier shifts
    question: What courier shifts are planned for a given time range?
  - id: upsert_shifts_v1_shifts_upsert_post
    intent: Create or update courier shifts in bulk
    question: Can I create several courier shifts in one request?
  phrasing_ops: 4
  slug: nash-shifts-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Shipping operations
  name: Nash Shipping API
  phrasing_intents:
  - id: dispatch_and_manifest_v1_dispatch_and_manifest_post
    intent: Create, dispatch and manifest orders
    question: How do I create shipping orders and have them autodispatched and manifested in one request?
  - id: create_manifest_v1_manifest_post
    intent: Create manifests for dispatched orders
    question: How do I generate manifest documents for dispatched orders by store location?
  phrasing_ops: 2
  slug: nash-shipping-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Store Catalog
  name: Nash Store Catalog API
  phrasing_intents:
  - id: get_inventory_pagination_v1_inventory_get
    intent: List inventory levels per store location
    question: How much stock do I have at each of my store locations?
  - id: upsert_inventory_v1_inventory_post
    intent: Create or update store inventory levels
    question: How do I set the stock quantity of a product at a store location?
  - id: get_product_by_external_identifier_v1_product_external_identifier__string_externalIdentifier__get
    intent: Get a product by my external ID
    question: How do I look up a product using the external identifier I assigned?
  - id: get_product_v1_product__string_id__get
    intent: Get a product by its store catalog ID
    question: How do I fetch one product from the store catalog by its internal ID?
  - id: get_products_pagination_v1_products_get
    intent: List products in the store catalog
    question: What products are in the store catalog?
  - id: upsert_products_v1_products_post
    intent: Create or update products in the store catalog
    question: How do I add new products to the store catalog?
  phrasing_ops: 6
  slug: nash-store-catalog-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Store Locations
  name: Nash Store Locations API
  phrasing_intents:
  - id: set_store_location_day_capacity_v1_set_store_location_day_capacity_post
    intent: Override a store's capacity on one day
    question: How do I set a store's delivery capacity for a single day?
  - id: set_store_location_default_capacity_v1_set_store_location_default_capacity_post
    intent: Set a store's weekly default capacity
    question: How do I set the default weekly capacity for a store location?
  - id: store_locations_v1_list_store_locations_route_get
    intent: List store locations
    question: Which store locations does my organization have?
  - id: store_locations_v1_create_store_location_route_post
    intent: Create a store location
    question: How do I add a new pickup point with its address and hours?
  - id: get_store_locations_coverage_v1_store_locations_coverage_get
    intent: Find store locations covering a point
    question: Which store locations cover a given latitude and longitude?
  - id: upsert_store_location_by_external_id_v1_store_locations_external_identifier__string_externalIdentifier__post
    intent: Create or update a store by external ID
    question: How do I create a store location using my own external identifier?
  - id: store_locations_v1_get_store_location_by_external_id_route_external_identifier__string_external_identifier__get
    intent: Look up a store location by my external ID
    question: How do I find a store location when all I have is my own external reference?
  - id: create_or_update_store_location_v1_store_locations_upsert_post
    intent: Create or update a store location
    question: How do I create a store location or update it if it already exists?
  phrasing_ops: 12
  slug: nash-store-locations-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Templates
  name: Nash Templates API
  phrasing_intents:
  - id: upsert_templates_v1_templates_upsert_post
    intent: Create or update notification templates
    question: How do I create or update several notification templates in one request?
  phrasing_ops: 1
  slug: nash-templates-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: User, role, and organization-membership management.
  name: Nash Users API
  phrasing_intents:
  - id: users_v1_list_roles_route_roles_get
    intent: List roles in the organization
    question: What roles are defined in my organization?
  - id: users_v1_list_users_in_role_route_roles__role_id__users_get
    intent: List users with a role
    question: Who holds a particular role in the organization?
  - id: users_v1_list_users_route_users_get
    intent: List users with roles in the organization
    question: Which users have at least one role in the organization?
  - id: users_v1_create_user_route_users_post
    intent: Create a new user and assign roles
    question: How do I add a brand-new user to the organization?
  - id: users_v1_invite_user_route_users_invite_post
    intent: Invite an existing user to the organization
    question: How do I add someone who already has a Nash account to my organization?
  - id: users_v1_get_user_roles_route_users__user_id__roles_get
    intent: List a user's roles in the organization
    question: What roles does a specific user hold in the organization?
  - id: users_v1_add_user_roles_route_users__user_id__roles_post
    intent: Add roles to a user
    question: How do I give an existing user additional roles?
  - id: users_v1_remove_user_roles_route_users__user_id__roles_delete
    intent: Remove roles from a user
    question: How do I take roles away from a user?
  phrasing_ops: 9
  slug: nash-users-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Vehicles
  name: Nash Vehicles API
  phrasing_intents:
  - id: create_vehicle_v1_vehicle_post
    intent: Register a new fleet vehicle
    question: How do I add a new delivery van to our internal fleet?
  - id: get_vehicles_v1_vehicles_get
    intent: List all fleet vehicles
    question: Which vehicles are registered in our internal fleet?
  phrasing_ops: 2
  slug: nash-vehicles-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Webhook delivery inspection
  name: Nash Webhooks API
  phrasing_intents:
  - id: list_webhook_event_types_v1_webhooks_event_types_get
    intent: List webhook event types
    question: Which Svix event type names can I replay for my webhooks?
  - id: list_webhook_messages_v1_webhooks_messages_get
    intent: Inspect outbound webhooks
    question: Did the customer receive our webhook?
  - id: replay_webhook_message_v1_webhooks_messages_replay_post
    intent: Resend a webhook
    question: How do I resend a webhook to a customer's endpoint?
  - id: list_webhook_message_attempts_v1_webhooks_messages__string_msg_id__attempts_get
    intent: Check a webhook's delivery attempts
    question: Why didn't a webhook reach the customer?
  phrasing_ops: 4
  slug: nash-webhooks-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Workflow automation management
  name: Nash Workflow API
  phrasing_intents:
  - id: list_workflows_v1_workflows_get
    intent: List non-archived workflows
    question: Which workflows exist in my organization?
  - id: create_workflow_v1_workflows_post
    intent: Create a workflow
    question: How do I build a new workflow with nodes, edges and a trigger?
  - id: get_workflow_schema_v1_workflows_schema_get
    intent: Get workflow schema and types
    question: What triggers, action schemas and filter operators does a workflow support?
  - id: get_workflow_v1_workflows__string_id__get
    intent: Get a workflow
    question: How do I see the latest version of one workflow?
  - id: update_workflow_v1_workflows__string_id__patch
    intent: Update a workflow
    question: Can I change just the name or description of a workflow?
  - id: set_workflow_status_v1_workflows__string_id__status_post
    intent: Archive or activate a workflow
    question: How do I archive a workflow so its trigger stops firing?
  - id: trigger_workflow_v1_workflows__string_id__trigger_post
    intent: Trigger a workflow
    question: How do I kick off an active workflow with input data?
  phrasing_ops: 7
  slug: nash-workflow-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Workflow execution history and monitoring
  name: Nash Workflow Execution API
  phrasing_intents:
  - id: get_workflow_execution_v1_workflow_executions__string_id__get
    intent: Get one workflow execution
    question: What happened in a specific workflow run, step by step?
  - id: list_workflow_executions_v1_workflows__string_id__executions_get
    intent: List a workflow's executions
    question: Which runs of a workflow succeeded or failed?
  - id: count_workflow_executions_v1_workflows__string_id__executions_count_get
    intent: Count a workflow's executions
    question: How many runs has a workflow had?
  phrasing_ops: 3
  slug: nash-workflow-execution-api
- baseURL: https://api.usenash.com/v1
  baseurl_source: declared
  description: Zones
  name: Nash Zones API
  phrasing_intents:
  - id: get_zone_restrictions_v1_zone_restrictions_get
    intent: List zone restrictions
    question: Which zones have delivery restrictions set up for them?
  - id: create_zone_restriction_v1_zone_restrictions_post
    intent: Create a zone restriction
    question: How do I stop deliveries to a zone during certain hours?
  - id: upsert_zone_restrictions_v1_zone_restrictions_upsert_post
    intent: Create or update many zone restrictions
    question: Can I create several zone restrictions in one request?
  - id: update_zone_restriction_v1_zone_restrictions__string_id__patch
    intent: Update a zone restriction
    question: How do I deactivate a zone restriction without deleting it?
  - id: get_zones_list_v1_zones_get
    intent: List zones
    question: What geographic zones have I defined?
  - id: create_zone_v1_zones_post
    intent: Create a geographic zone
    question: How do I define a delivery zone by its polygon boundary?
  - id: get_zones_coverage_v1_zones_coverage_get
    intent: Find zones covering a location
    question: Which zones cover a given latitude and longitude?
  - id: get_zone_by_external_id_v1_zones_external_identifier__string_externalIdentifier__get
    intent: Get a zone by external ID
    question: How do I look up a zone using my own external identifier?
  phrasing_ops: 13
  slug: nash-zones-api
artifact_total: 75
asyncapis:
- description: Real-time delivery events Nash pushes to subscriber endpoints over HTTP, delivered and signed via Svix. Each message carries `type`, `event`, and `data`. Endpoints are registered per event type in the
  name: Nash Webhooks
  slug: nash-webhooks-asyncapi
- description: ''
  name: Nash Webhooks
  slug: nash-webhooks
collections:
- collection_type: open
  name: Nash AI Functions API
  slug: open-nash-ai-functions-api
- collection_type: open
  name: Nash AI Functions Annotate API
  slug: open-nash-annotate-api
- collection_type: open
  name: Nash AI Functions Batch Job API
  slug: open-nash-batch-job-api
- collection_type: open
  name: Nash AI Functions Contracts API
  slug: open-nash-contracts-api
- collection_type: open
  name: Nash AI Functions Couriers API
  slug: open-nash-couriers-api
- collection_type: open
  name: Nash AI Functions Delivery Windows API
  slug: open-nash-delivery-windows-api
- collection_type: open
  name: Nash AI Functions Dispatch Strategies API
  slug: open-nash-dispatch-strategies-api
- collection_type: open
  name: Nash AI Functions Feedback API
  slug: open-nash-feedback-api
- collection_type: open
  name: Nash AI Functions Fleet API
  slug: open-nash-fleet-api
- collection_type: open
  name: Nash AI Functions Job API
  slug: open-nash-job-api
- collection_type: open
  name: Nash AI Functions Messaging API
  slug: open-nash-messaging-api
- collection_type: open
  name: Nash AI Functions Miscellaneous API
  slug: open-nash-miscellaneous-api
- collection_type: open
  name: Nash AI Functions Notifications API
  slug: open-nash-notifications-api
- collection_type: open
  name: Nash AI Functions Optimization Strategies API
  slug: open-nash-optimization-strategies-api
- collection_type: open
  name: Nash AI Functions Order API
  slug: open-nash-order-api
- collection_type: open
  name: Nash AI Functions Organizations API
  slug: open-nash-organizations-api
- collection_type: open
  name: Nash AI Functions Provider API
  slug: open-nash-provider-api
- collection_type: open
  name: Nash AI Functions Route API
  slug: open-nash-route-api
- collection_type: open
  name: Nash AI Functions Route Restrictions API
  slug: open-nash-route-restrictions-api
- collection_type: open
  name: Nash AI Functions Shifts API
  slug: open-nash-shifts-api
- collection_type: open
  name: Nash AI Functions Shipping API
  slug: open-nash-shipping-api
- collection_type: open
  name: Nash AI Functions Store Catalog API
  slug: open-nash-store-catalog-api
- collection_type: open
  name: Nash AI Functions Store Locations API
  slug: open-nash-store-locations-api
- collection_type: open
  name: Nash AI Functions Templates API
  slug: open-nash-templates-api
- collection_type: open
  name: Nash AI Functions Users API
  slug: open-nash-users-api
- collection_type: open
  name: Nash AI Functions Vehicles API
  slug: open-nash-vehicles-api
- collection_type: open
  name: Nash AI Functions Webhooks API
  slug: open-nash-webhooks-api
- collection_type: open
  name: Nash AI Functions Workflow API
  slug: open-nash-workflow-api
- collection_type: open
  name: Nash AI Functions Workflow Execution API
  slug: open-nash-workflow-execution-api
- collection_type: open
  name: Nash AI Functions Zones API
  slug: open-nash-zones-api
common:
- group: operate
  href: https://artifacts.apis.io/nash/rate-limits/nash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nash/plans/nash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nash-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nash/capabilities/nash-capability-edges.yml
  title: Nash Business Capability Map
  type: CapabilityMap
  url: capabilities/nash-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nash/overlays/nash-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nash-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.nash.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.usenash.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usenash.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usenash.com/api-reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usenash.com/reference/plan-your-integration
- group: start
  title: ''
  type: Quickstart
  url: https://docs.usenash.com/reference/generating-api-key-and-org-id
- group: operate
  title: ''
  type: Support
  url: https://help.usenash.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.usenash.com
- group: company
  title: ''
  type: Blog
  url: https://www.nash.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.usenash.com/release-notes/change
- group: operate
  title: ''
  type: StatusPage
  url: https://status.usenash.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usenash
- group: start
  title: ''
  type: SignUp
  url: https://portal.usenash.com
- group: start
  title: ''
  type: Login
  url: https://portal.usenash.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nash.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nash.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nash.ai/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/nash/mcp/nash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nash-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nash/llms/nash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nash-llms.txt
- group: agent
  href: https://artifacts.apis.io/nash/well-known/nash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nash-well-known.yml
- group: design
  href: https://artifacts.apis.io/nash/lifecycle/nash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nash-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nash/changelog/nash-changelog.yml
  title: Nash release notes (structured)
  type: ChangeLog
  url: changelog/nash-changelog.yml
- group: design
  href: https://artifacts.apis.io/nash/conformance/nash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nash-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nash.ai/legal/security
- group: auth
  href: https://artifacts.apis.io/nash/security/nash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nash/security/nash-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nash/security/nash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nash/security/nash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nash-domain-security.yml
- group: design
  href: https://artifacts.apis.io/nash/components/nash-components.yml
  title: ''
  type: Components
  url: components/nash-components.yml
- group: agent
  href: https://artifacts.apis.io/nash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/nash/privacy/nash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nash/compliance/nash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nash-compliance.yml
created: '2026-07-17'
description: Nash is an AI-powered last-mile delivery orchestration platform that lets retailers, restaurants, grocers, pharmacies, and logistics teams quote, dispatch, and track deliveries across a network of third-party couriers and their own internal fleets from a single API. The Nash Platform API covers orders, jobs (deliveries), quoting, dispatch strategies, route optimization, delivery windows, zones, store locations, shifts, store catalog, notifications, and signed webhooks, alongside a Fleet API for owned-fleet delivery reporting and a Nash Agent copilot exposed over a Model Context Protocol (MCP) server for agent-driven delivery operations. Backed by a16z.
finops:
- has_sources: true
  method: derived
  name: Nash Finops
  primary_unit: ''
  service_category: ''
  slug: nash-finops
  template: true
image: https://www.nash.ai/favicon.ico
layout: provider
mcp_servers:
- description: ''
  name: Nash MCP Server
  slug: nash
modified: '2026-07-20'
name: Nash
nav: Providers
network: true
overview: 'Nash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including AI Functions API, Annotate API, Batch Job API, and 27 more. Tagged areas include Company, Delivery, Last Mile Delivery, Logistics, and Dispatch.


  The Nash catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Nash''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, changelog, and 29 more developer resources.'
plans:
- name: Nash Plans Pricing
  plan_count: 0
  slug: nash-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Nash Rate Limits
  slug: nash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Nash API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 13
  slug: nash-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 52.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.13
  coverage:
    artifact_dirs: 40
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 59.4
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/nash/nash-2026-08-07T184639.png
security:
- kind: authentication
  name: Nash Authentication
  slug: nash-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nash Domain Security
  slug: nash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nash Vulnerability Disclosure
  slug: nash-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Nash Trust Center
  slug: nash-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Create and dispatch a Nash delivery order
  slug: nash-create-and-dispatch-order
  url: https://artifacts.apis.io/nash/skills/nash-create-and-dispatch-order.md
- name: Report a Nash delivery incident and track a refund
  slug: nash-report-incident-and-refund
  url: https://artifacts.apis.io/nash/skills/nash-report-incident-and-refund.md
- name: Schedule a Nash order into a delivery window
  slug: nash-schedule-delivery-window
  url: https://artifacts.apis.io/nash/skills/nash-schedule-delivery-window.md
slug: nash
tags:
- Company
- Delivery
- Last Mile Delivery
- Logistics
- Dispatch
- Route Optimization
- Fleet Management
- Couriers
- Shipping
- Order
- Webhook
- AI Agents
website: https://www.nash.ai
---
