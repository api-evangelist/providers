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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 2
  name: Polytomic Agentic Access
  operation_count: 128
  slug: polytomic-agentic-access
  summary_line: 128 operations · 61 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_bulkSync API from Polytomic — 8 operation(s) for subpackage_bulksync.
  name: Polytomic Subpackage Bulk Sync API
  phrasing_intents:
  - id: list
    intent: List bulk syncs
    question: Which bulk syncs are running in my organization?
  - id: create
    intent: Create a bulk sync
    question: How do I sync data from a connection to a warehouse in bulk?
  - id: get
    intent: Get a bulk sync
    question: What source and destination does a bulk sync use?
  - id: update
    intent: Update a bulk sync
    question: How do I change the destination of an existing bulk sync?
  - id: delete
    intent: Delete a bulk sync
    question: How do I delete a bulk sync and its schedules?
  - id: activate
    intent: Activate or deactivate a bulk sync
    question: How do I pause a bulk sync so it stops running on schedule?
  - id: cancel
    intent: Cancel a running bulk sync execution
    question: How do I stop a bulk sync that is currently running?
  - id: start
    intent: Start a bulk sync execution
    question: How do I kick off a new run of a bulk sync?
  phrasing_ops: 11
  slug: polytomic-subpackage-bulksync-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_bulkSync.subpackage_bulkSync/executions API from Polytomic — 8 operation(s) for subpackage_bulksync.subpackage_bulksync/executions.
  name: Polytomic subpackage_bulkSync.subpackage_bulkSync/executions API
  phrasing_intents:
  - id: list
    intent: List executions of a bulk sync
    question: What has run so far on a bulk sync?
  - id: list-status
    intent: Get the current status of bulk syncs
    question: Which bulk syncs are still running right now?
  - id: get
    intent: Get one bulk sync execution
    question: What happened in a particular bulk sync run?
  - id: cancel
    intent: Cancel a bulk sync execution
    question: How do I stop a bulk sync that is still running?
  - id: get-console-logs
    intent: Get console logs for a bulk sync execution
    question: Where can I see the console output of a bulk sync run?
  - id: get-logs
    intent: Get signed URLs for a bulk sync execution's logs
    question: Where are the log files for a bulk sync run?
  - id: export-logs
    intent: Export logs for one bulk sync execution
    question: Can I download the log files from one bulk sync execution as an archive?
  - id: get-schema-console-logs
    intent: Get console logs for one schema in a bulk sync
    question: Can I see the console output for just one table in a bulk sync run?
  phrasing_ops: 8
  slug: polytomic-subpackage-bulksync-subpackage-bulksync-executions-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_bulkSync.subpackage_bulkSync/schedules API from Polytomic — 2 operation(s) for subpackage_bulksync.subpackage_bulksync/schedules.
  name: Polytomic Subpackage Bulk Sync.subpackage Bulk Sync/schedules API
  phrasing_intents:
  - id: list
    intent: List schedules on a bulk sync
    question: Which schedules are configured on my bulk sync?
  - id: create
    intent: Add a schedule to a bulk sync
    question: How do I schedule a bulk sync to run automatically?
  - id: get
    intent: Get one schedule on a bulk sync
    question: What time does a particular schedule on my bulk sync run?
  - id: update
    intent: Update a bulk sync schedule
    question: How do I change when a bulk sync runs?
  - id: delete
    intent: Remove a schedule from a bulk sync
    question: How do I stop a bulk sync from running automatically?
  phrasing_ops: 5
  slug: polytomic-subpackage-bulksync-subpackage-bulksync-schedules-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_bulkSync.subpackage_bulkSync/schemas API from Polytomic — 3 operation(s) for subpackage_bulksync.subpackage_bulksync/schemas.
  name: Polytomic Subpackage Bulk Sync.subpackage Bulk Sync/schemas API
  phrasing_intents:
  - id: list
    intent: List schemas configured on a bulk sync
    question: Which tables are included in a bulk sync?
  - id: patch
    intent: Update several bulk sync schemas at once
    question: Can I change a few tables on a bulk sync without touching the others?
  - id: get
    intent: Get one bulk sync schema's configuration
    question: What sync mode and field selection does one table on a bulk sync have?
  - id: update
    intent: Replace one bulk sync schema's configuration
    question: How do I fully replace a table's configuration on a bulk sync?
  - id: cancel
    intent: Cancel a running bulk sync schema
    question: How do I stop a table that is currently syncing on a bulk sync?
  phrasing_ops: 5
  slug: polytomic-subpackage-bulksync-subpackage-bulksync-schemas-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_connections API from Polytomic — 12 operation(s) for subpackage_connections.
  name: Polytomic Subpackage Connections API
  phrasing_intents:
  - id: get-types
    intent: List connection types
    question: Which connection types does my Polytomic deployment support?
  - id: get-connection-type-schema
    intent: Get a connection type's configuration schema
    question: What configuration fields does a given connection type expect?
  - id: get-type-parameter-values
    intent: Get completion values for a connection type's fields
    question: What database names can I pick when setting up a PostgreSQL connection?
  - id: list
    intent: List my organization's connections
    question: Which connections exist in my organization?
  - id: create
    intent: Create a connection
    question: How do I create a new connection of a given type?
  - id: connect
    intent: Start a Polytomic Connect session
    question: How do I open the Polytomic Connect modal to set up a new connection?
  - id: test-connection
    intent: Test a connection configuration
    question: Can I test credentials before saving a connection?
  - id: get
    intent: Get a connection
    question: What configuration does a specific connection have?
  phrasing_ops: 16
  slug: polytomic-subpackage-connections-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_entities API from Polytomic — 2 operation(s) for subpackage_entities.
  name: Polytomic Subpackage Entities API
  phrasing_intents:
  - id: get
    intent: Resolve an entity UUID to its type and path
    question: How do I find out what an execution or sync UUID refers to in my organization?
  - id: get-for-partner
    intent: Resolve a UUID across partner organizations
    question: How do I discover which organization a UUID belongs to when I'm a partner?
  phrasing_ops: 2
  slug: polytomic-subpackage-entities-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_events API from Polytomic — 2 operation(s) for subpackage_events.
  name: Polytomic Subpackage Events API
  phrasing_intents:
  - id: list
    intent: List audit events
    question: What audit activity has happened in my organization?
  - id: get-types
    intent: List audit event types
    question: Which event type identifiers can I filter audit events by?
  phrasing_ops: 2
  slug: polytomic-subpackage-events-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_identity API from Polytomic — 1 operation(s) for subpackage_identity.
  name: Polytomic Subpackage Identity API
  phrasing_intents:
  - id: get
    intent: Get the authenticated identity
    question: Which user and organization am I authenticated as?
  phrasing_ops: 1
  slug: polytomic-subpackage-identity-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_jobs API from Polytomic — 1 operation(s) for subpackage_jobs.
  name: Polytomic Subpackage Jobs API
  phrasing_intents:
  - id: get
    intent: Check an asynchronous job's status
    question: Has my model preview or log export finished?
  phrasing_ops: 1
  slug: polytomic-subpackage-jobs-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_models API from Polytomic — 6 operation(s) for subpackage_models.
  name: Polytomic Subpackage Models API
  phrasing_intents:
  - id: get-enrichment-source
    intent: Check whether a connection can be an enrichment source
    question: Can I use a given connection as an enrichment source in a model sync?
  - id: post
    intent: List valid input field sets for an enrichment
    question: Which input fields does an enrichment connection require for a model sync?
  - id: preview
    intent: Preview the fields a model would expose
    question: What fields would a model expose before I save it?
  - id: list
    intent: List models in my organization
    question: What models are available in my organization?
  - id: create
    intent: Create a model over a connection's data
    question: How do I define a query or view over a connection's data?
  - id: get
    intent: Get a model's configuration and fields
    question: What source fields, identity and filters does a model have?
  - id: update
    intent: Replace a model's configuration
    question: How do I change a model's source fields or filters?
  - id: delete
    intent: Delete a model
    question: What happens to syncs that use a model I delete?
  phrasing_ops: 9
  slug: polytomic-subpackage-models-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_modelSync API from Polytomic — 9 operation(s) for subpackage_modelsync.
  name: Polytomic Subpackage Model Sync API
  phrasing_intents:
  - id: get-source
    intent: Describe a connection's model sync source
    question: What source configuration does a connection support for model sync?
  - id: get-source-fields
    intent: List fields a sync source exposes
    question: Which fields does a given source configuration expose for sync mapping?
  - id: list
    intent: List model syncs
    question: Which model syncs exist in my organization?
  - id: create
    intent: Create a model sync
    question: How do I sync models from a warehouse to a destination?
  - id: get-schedule-options
    intent: List available sync schedule types
    question: What schedule types can I use when creating a sync?
  - id: get
    intent: Get a model sync
    question: What configuration does a specific model sync have?
  - id: update
    intent: Update a model sync
    question: How do I change the schedule of an existing sync?
  - id: delete
    intent: Delete a model sync
    question: How do I permanently delete a model sync?
  phrasing_ops: 12
  slug: polytomic-subpackage-modelsync-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_modelSync.subpackage_modelSync/executions API from Polytomic — 6 operation(s) for subpackage_modelsync.subpackage_modelsync/executions.
  name: Polytomic Subpackage Model Sync.subpackage Model Sync/executions API
  phrasing_intents:
  - id: list
    intent: List executions of a model sync
    question: What executions have run on a model sync?
  - id: get
    intent: Get a model sync execution
    question: How do I see the record counts and errors for one sync execution?
  - id: cancel
    intent: Cancel a model sync execution
    question: Can I stop a model sync execution that is still running?
  - id: get-console-logs
    intent: Get console logs for a sync execution
    question: What console output did a model sync execution produce?
  - id: get-log-urls
    intent: Get signed URLs for a sync execution's log files
    question: Where do I download the error and warning logs from a model sync execution?
  - id: get-logs
    intent: Get a signed URL for one sync execution log file
    question: How do I download a specific error log file from a model sync execution?
  phrasing_ops: 6
  slug: polytomic-subpackage-modelsync-subpackage-modelsync-executions-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_modelSync.subpackage_modelSync/targets API from Polytomic — 3 operation(s) for subpackage_modelsync.subpackage_modelsync/targets.
  name: Polytomic Subpackage Model Sync.subpackage Model Sync/targets API
  phrasing_intents:
  - id: get-target-fields
    intent: List fields of a sync target object
    question: Which fields can I map to on a database table in a model sync?
  - id: list
    intent: List sync target objects on a connection
    question: What destination objects can I sync to on this connection?
  - id: get-create-property
    intent: List valid values for a target creation property
    question: What values can I pick for a new target object's property?
  phrasing_ops: 3
  slug: polytomic-subpackage-modelsync-subpackage-modelsync-targets-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_notifications API from Polytomic — 1 operation(s) for subpackage_notifications.
  name: Polytomic Subpackage Notifications API
  phrasing_intents:
  - id: get-global-error-subscribers
    intent: List who gets global sync error emails
    question: Who receives global sync error notifications for my organization?
  - id: set-global-error-subscribers
    intent: Replace the global sync error subscriber list
    question: How do I change who gets global sync error notifications?
  phrasing_ops: 2
  slug: polytomic-subpackage-notifications-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_organization API from Polytomic — 3 operation(s) for subpackage_organization.
  name: Polytomic Subpackage Organization API
  phrasing_intents:
  - id: get-current
    intent: Get the organization behind my credential
    question: Which organization does my current API key belong to?
  - id: list
    intent: List organizations under my partner account
    question: Which organizations does my partner account have access to?
  - id: create
    intent: Create an organization under my partner account
    question: How do I create a new organization under my partner account?
  - id: get
    intent: Get an organization by ID
    question: How do I look up one organization by its ID?
  - id: update
    intent: Rename or change SSO settings of an organization
    question: Can I rename an organization or change its SSO configuration?
  - id: delete
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 6
  slug: polytomic-subpackage-organization-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_permissions.subpackage_permissions/policies API from Polytomic — 2 operation(s) for subpackage_permissions.subpackage_permissions/policies.
  name: Polytomic Subpackage Permissions.subpackage Permissions/policies API
  phrasing_intents:
  - id: list
    intent: List permission policies
    question: Which permission policies exist in my organization?
  - id: create
    intent: Create a permission policy
    question: How do I grant a role access to certain resources by creating a policy?
  - id: get
    intent: Get a permission policy
    question: What roles and resources does a specific policy cover?
  - id: update
    intent: Replace a permission policy
    question: How do I change a policy's role and resource bindings?
  - id: delete
    intent: Delete a permission policy
    question: How do I permanently remove a policy?
  phrasing_ops: 5
  slug: polytomic-subpackage-permissions-subpackage-permissions-policies-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_permissions.subpackage_permissions/roles API from Polytomic — 2 operation(s) for subpackage_permissions.subpackage_permissions/roles.
  name: Polytomic Subpackage Permissions.subpackage Permissions/roles API
  phrasing_intents:
  - id: list
    intent: List permission roles
    question: Which permission roles exist in my organization?
  - id: create
    intent: Create a permission role
    question: How do I create a new role for my organization's permissions?
  - id: get
    intent: Get a permission role
    question: What actions does a specific role allow?
  - id: update
    intent: Update a permission role
    question: Can I rename an existing role or change its actions?
  - id: delete
    intent: Delete a permission role
    question: How do I remove a role I no longer use?
  phrasing_ops: 5
  slug: polytomic-subpackage-permissions-subpackage-permissions-roles-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_queryRunner API from Polytomic — 2 operation(s) for subpackage_queryrunner.
  name: Polytomic Subpackage Query Runner API
  phrasing_intents:
  - id: run-query
    intent: Run a query against a connection
    question: How do I run a SQL query against a warehouse connection asynchronously?
  - id: get-query
    intent: Get results of a submitted query
    question: How do I fetch the results of a query I submitted earlier?
  phrasing_ops: 2
  slug: polytomic-subpackage-queryrunner-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_schemas API from Polytomic — 7 operation(s) for subpackage_schemas.
  name: Polytomic Subpackage Schemas API
  phrasing_intents:
  - id: upsert-field
    intent: Create or update user-defined fields on a schema
    question: How do I add a custom field to a schema?
  - id: delete-field
    intent: Delete a user-defined field from a schema
    question: How do I remove a custom field I added to a schema?
  - id: patch-field
    intent: Edit a single field on a schema
    question: How do I change the label or example of a schema field?
  - id: set-primary-keys
    intent: Set the primary keys of a schema
    question: How do I override the primary key detected on a schema?
  - id: reset-primary-keys
    intent: Revert a schema's primary keys to the source-detected keys
    question: How do I clear all primary key overrides on a schema?
  - id: refresh
    intent: Refresh a connection's cached schemas
    question: How do I force Polytomic to re-inspect my connection's tables after a change?
  - id: get-status
    intent: Check a connection's schema refresh progress
    question: Has the schema refresh on my connection finished?
  - id: get
    intent: Get one schema from a connection
    question: What fields does a schema on my connection have?
  phrasing_ops: 9
  slug: polytomic-subpackage-schemas-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_users API from Polytomic — 5 operation(s) for subpackage_users.
  name: Polytomic Subpackage Users API
  phrasing_intents:
  - id: list-current-org-users
    intent: List users in my organization
    question: Who are the users in my own organization?
  - id: create-current-org-user
    intent: Invite a user to my organization
    question: How do I add a new person to my own organization?
  - id: get-current-org-user
    intent: Get a user in my organization
    question: What roles does a specific user in my organization have?
  - id: update-current-org-user
    intent: Change a user's roles in my org
    question: Can I change the permissions roles assigned to a user in my organization?
  - id: delete-current-org-user
    intent: Remove a user from my organization
    question: What happens to a user's access when I remove them from my organization?
  - id: list
    intent: List users in any organization
    question: Can I list the users of any organization, not just my own?
  - id: create
    intent: Invite a user to any organization
    question: How do I invite someone to an organization I don't belong to?
  - id: get
    intent: Look up a partner user
    question: Can I fetch one partner user's details by ID in an organization?
  phrasing_ops: 11
  slug: polytomic-subpackage-users-api
- baseURL: https://app.polytomic.com
  baseurl_source: declared
  description: The subpackage_webhooks API from Polytomic — 4 operation(s) for subpackage_webhooks.
  name: Polytomic Subpackage Webhooks API
  phrasing_intents:
  - id: list
    intent: List the organization's webhook
    question: Which webhook endpoint is my organization registered to?
  - id: create
    intent: Register a webhook for the organization
    question: How do I register a webhook so my organization receives events?
  - id: get
    intent: Get a webhook by ID
    question: What endpoint and secret does a particular webhook have?
  - id: update
    intent: Update an existing webhook
    question: Can I change the endpoint or secret of a webhook I already have?
  - id: delete
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  - id: disable
    intent: Disable a webhook without deleting it
    question: Can I stop events going to my webhook without deleting it?
  - id: enable
    intent: Re-enable a disabled webhook
    question: How do I start receiving events on a webhook I disabled?
  phrasing_ops: 7
  slug: polytomic-subpackage-webhooks-api
artifact_total: 53
collections:
- collection_type: open
  name: API Reference subpackage_bulkSync API
  slug: open-polytomic-subpackage-bulksync-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_bulkSync.subpackage_bulkSync/executions API
  slug: open-polytomic-subpackage-bulksync-subpackage-bulksync-executions-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_bulkSync.subpackage_bulkSync/schedules API
  slug: open-polytomic-subpackage-bulksync-subpackage-bulksync-schedules-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_bulkSync.subpackage_bulkSync/schemas API
  slug: open-polytomic-subpackage-bulksync-subpackage-bulksync-schemas-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_connections API
  slug: open-polytomic-subpackage-connections-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_entities API
  slug: open-polytomic-subpackage-entities-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_events API
  slug: open-polytomic-subpackage-events-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_identity API
  slug: open-polytomic-subpackage-identity-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_jobs API
  slug: open-polytomic-subpackage-jobs-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_models API
  slug: open-polytomic-subpackage-models-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_modelSync API
  slug: open-polytomic-subpackage-modelsync-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_modelSync.subpackage_modelSync/executions API
  slug: open-polytomic-subpackage-modelsync-subpackage-modelsync-executions-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_modelSync.subpackage_modelSync/targets API
  slug: open-polytomic-subpackage-modelsync-subpackage-modelsync-targets-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_notifications API
  slug: open-polytomic-subpackage-notifications-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_organization API
  slug: open-polytomic-subpackage-organization-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_permissions.subpackage_permissions/policies API
  slug: open-polytomic-subpackage-permissions-subpackage-permissions-policies-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_permissions.subpackage_permissions/roles API
  slug: open-polytomic-subpackage-permissions-subpackage-permissions-roles-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_queryRunner API
  slug: open-polytomic-subpackage-queryrunner-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_schemas API
  slug: open-polytomic-subpackage-schemas-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_users API
  slug: open-polytomic-subpackage-users-api
- collection_type: open
  name: API Reference subpackage_bulkSync subpackage_webhooks API
  slug: open-polytomic-subpackage-webhooks-api
- collection_type: open
  name: API Reference
  slug: open-polytomic
common:
- group: commercial
  href: https://artifacts.apis.io/polytomic/plans/polytomic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polytomic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/polytomic/rate-limits/polytomic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polytomic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polytomic/finops/polytomic-finops.yml
  title: ''
  type: FinOps
  url: finops/polytomic-finops.yml
- group: other
  href: https://artifacts.apis.io/polytomic/capabilities/polytomic-capability-edges.yml
  title: Polytomic Business Capability Map
  type: CapabilityMap
  url: capabilities/polytomic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/polytomic/agentic-access/polytomic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polytomic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polytomic/security/polytomic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/polytomic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/polytomic/security/polytomic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polytomic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polytomic/security/polytomic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polytomic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/polytomic/authentication/polytomic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polytomic-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/polytomic
- group: company
  title: ''
  type: Website
  url: https://www.polytomic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.polytomic.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.polytomic.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/polytomic
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.polytomic.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://polytomic.com/blog
- group: other
  href: https://artifacts.apis.io/polytomic/compliance/polytomic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/polytomic-compliance.yml
created: '2026-03-27'
description: Polytomic is a data integration platform providing no-code data syncing between databases, data warehouses, and SaaS applications. The Polytomic REST API exposes connections, syncs, models, bulk syncs, identity, schemas, and webhooks for programmatic management of data movement.
finops:
- has_sources: true
  method: derived
  name: Polytomic Finops
  primary_unit: ''
  service_category: ''
  slug: polytomic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polytomic.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.polytomic.com over HTTP.
  name: Polytomic MCP Server
  slug: polytomic
modified: '2026-05-19'
name: Polytomic
nav: Providers
network: true
overview: 'Polytomic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Subpackage Bulk Sync API, subpackage_bulkSync.subpackage_bulkSync/executions API, Subpackage Bulk Sync.subpackage Bulk Sync/schedules API, and 18 more. Tagged areas include Data Integration, Reverse ETL, Unified API, ELT, and Data Sync.


  The Polytomic catalog on APIs.io includes 1 Spectral governance ruleset.


  Polytomic''s developer surface includes authentication, documentation, API reference, GitHub presence, engineering blog, and 12 more developer resources.'
plans:
- name: Polytomic Plans Pricing
  plan_count: 2
  slug: polytomic-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Polytomic Rate Limits
  slug: polytomic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Polytomic API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 10
  slug: polytomic-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 40.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.34
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 58.7
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/polytomic/polytomic-2026-06-20T191910.png
security:
- kind: authentication
  name: Polytomic Authentication
  slug: polytomic-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Polytomic Domain Security
  slug: polytomic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Polytomic Vulnerability Disclosure
  slug: polytomic-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Polytomic Trust Center
  slug: polytomic-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: polytomic
tags:
- Data Integration
- Reverse ETL
- Unified API
- ELT
- Data Sync
website: https://www.polytomic.com/
---
