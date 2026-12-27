---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 171
  human_in_the_loop: 10
  name: Integration.app (Membrane) Agentic Access
  operation_count: 303
  slug: integration-app-agentic-access
  summary_line: 303 operations · 171 acting · 10 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Actions API from Integration.app (Membrane) — 2 operation(s) for actions.
  name: Integration.app (Membrane) Actions API
  phrasing_intents:
  - id: listActions
    intent: List actions
    question: Which actions are available in my integration?
  - id: createAction
    intent: Create an action
    question: How do I add a new action to an integration?
  - id: getAction
    intent: Get an action
    question: What input and output schema does a particular action have?
  - id: replaceAction
    intent: Replace an action
    question: How do I overwrite an action's definition entirely?
  - id: updateAction
    intent: Update an action
    question: Can I change just the name of an action without touching its schema?
  - id: archiveAction
    intent: Archive an action
    question: How do I archive an action I no longer use?
  - id: cloneAction
    intent: Clone an action
    question: How do I duplicate an action into a different layer?
  - id: getActionDependencies
    intent: List an action's dependencies
    question: Which dependencies does an action depend on?
  phrasing_ops: 13
  slug: integration-app-actions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The App Event Subscriptions API from Integration.app (Membrane) — 2 operation(s) for app event subscriptions.
  name: Integration.app (Membrane) App Event Subscriptions API
  phrasing_intents:
  - id: listAppEventSubscriptions
    intent: List app event subscriptions
    question: Which app event subscriptions exist in my app?
  - id: getAppEventSubscription
    intent: Get an app event subscription
    question: How do I look up one app event subscription by id?
  - id: patchAppEventSubscription
    intent: Update fields of an app event subscription
    question: Can I change just the name of an event subscription?
  - id: updateAppEventSubscription
    intent: Replace an app event subscription
    question: How do I overwrite an event subscription's name and metadata?
  - id: archiveAppEventSubscription
    intent: Archive an app event subscription
    question: How do I archive an event subscription?
  - id: getAppEventSubscriptionDependencies
    intent: List dependencies of an app event subscription
    question: Which elements depend on a given app event subscription?
  - id: refreshAppEventSubscription
    intent: Refresh an app event subscription
    question: How do I refresh an event subscription's state?
  - id: restoreAppEventSubscription
    intent: Restore an archived app event subscription
    question: How do I bring back an archived event subscription?
  phrasing_ops: 10
  slug: integration-app-app-event-subscriptions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Connections API from Integration.app (Membrane) — 7 operation(s) for connections.
  name: Integration.app (Membrane) Connections API
  phrasing_intents:
  - id: listConnections
    intent: List connections
    question: Which connections are set up in Integration App?
  - id: createConnection
    intent: Create a connection
    question: How do I create a new connection to an integration?
  - id: getConnection
    intent: Get a connection
    question: What are the details of one connection?
  - id: replaceConnection
    intent: Replace a connection
    question: How do I overwrite a connection's credentials completely?
  - id: updateConnection
    intent: Update a connection
    question: How do I change a connection's name or state?
  - id: archiveConnection
    intent: Archive a connection
    question: How do I archive a connection?
  - id: postConnectionsByIdArchive
    intent: Archive a connection (POST)
    question: Is there a POST endpoint to archive a connection?
  - id: restoreConnection
    intent: Restore a connection
    question: How do I restore an archived connection?
  phrasing_ops: 18
  slug: integration-app-connections-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Connectors API from Integration.app (Membrane) — 3 operation(s) for connectors.
  name: Integration.app (Membrane) Connectors API
  phrasing_intents:
  - id: listConnectors
    intent: List connectors
    question: Which connectors are available to my workspace?
  - id: createConnector
    intent: Create a connector
    question: How do I create a new connector for my app?
  - id: getConnector
    intent: Get a connector by id
    question: How do I look up a connector by its id?
  - id: replaceConnector
    intent: Replace a connector's details
    question: How do I overwrite a connector's name and version in one call?
  - id: updateConnector
    intent: Update a connector's fields
    question: How do I change just a connector's name or version?
  - id: deleteConnector
    intent: Delete a connector
    question: How do I delete a connector I no longer use?
  - id: publishConnector
    intent: Publish a connector
    question: How do I publish a connector so it can be used?
  - id: getConnectorsByIdOrKey
    intent: Get a connector by id or key
    question: How do I fetch a connector using its key instead of its id?
  phrasing_ops: 25
  slug: integration-app-connectors-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Customers API from Integration.app (Membrane) — 2 operation(s) for customers.
  name: Integration.app (Membrane) Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Who are my customers?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer?
  - id: getCustomer
    intent: Get a customer
    question: What name and details are on a customer?
  - id: replaceCustomer
    intent: Replace a customer record
    question: How do I overwrite a customer's whole record?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's name?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I delete a customer?
  - id: restoreCustomer
    intent: Restore a customer
    question: How do I bring back a deleted customer?
  phrasing_ops: 7
  slug: integration-app-customers-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Data Collections API from Integration.app (Membrane) — 2 operation(s) for data collections.
  name: Integration.app (Membrane) Data Collections API
  phrasing_intents:
  - id: listDataCollectionRecords
    intent: List records in a data collection
    question: How do I read all the records stored in a data collection?
  - id: createDataCollectionRecord
    intent: Create a record in a data collection
    question: How do I add a new record to a data collection?
  - id: getDataCollectionRecord
    intent: Get one record from a data collection
    question: How do I fetch a single record from a data collection by ID?
  - id: updateDataCollectionRecord
    intent: Update a record in a data collection
    question: How do I change an existing record in a data collection?
  - id: deleteDataCollectionRecord
    intent: Delete a record from a data collection
    question: How do I remove a record from a data collection?
  - id: listConnectionDataCollections
    intent: List a connection's data collections
    question: Which data collections exist on a connection?
  - id: getConnectionDataCollection
    intent: Get a data collection's specification
    question: What fields does a data collection expose?
  - id: postConnectionsByIdDataByDataCollectionKeyCreate
    intent: Create a record in a data collection
    question: How do I create a record in a data collection through the connection's data endpoint?
  phrasing_ops: 15
  slug: integration-app-data-collections-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The External Event Subscriptions API from Integration.app (Membrane) — 2 operation(s) for external event subscriptions.
  name: Integration.app (Membrane) External Event Subscriptions API
  phrasing_intents:
  - id: subscribeExternalEvent
    intent: Subscribe a connection to an external event type
    question: How do I subscribe a connection to an external event type?
  - id: unsubscribeExternalEvent
    intent: Unsubscribe a connection from an external event type
    question: How do I unsubscribe a connection from an external event type?
  - id: listExternalEventSubscriptions
    intent: List external event subscriptions
    question: Which connections are subscribed to external event types?
  - id: createExternalEventSubscription
    intent: Subscribe a connection to an external event type
    question: How do I get a connection notified when an external event happens?
  - id: getExternalEventSubscriptionDependencies
    intent: Get dependencies of an external event subscription
    question: What does an external event subscription depend on?
  - id: refreshExternalEventSubscription
    intent: Refresh an external event subscription
    question: How do I refresh an external event subscription?
  - id: restoreExternalEventSubscription
    intent: Restore an archived external event subscription
    question: How do I restore an archived external event subscription?
  - id: getExternalEventSubscription
    intent: Get an external event subscription
    question: What are the details of an external event subscription?
  phrasing_ops: 15
  slug: integration-app-external-event-subscriptions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Field Mappings API from Integration.app (Membrane) — 2 operation(s) for field mappings.
  name: Integration.app (Membrane) Field Mappings API
  phrasing_intents:
  - id: listFieldMappings
    intent: List field mappings
    question: Which field mappings are defined in my integration?
  - id: createFieldMapping
    intent: Create a new field mapping
    question: How do I create a new field mapping for an integration?
  - id: getFieldMapping
    intent: Get a field mapping
    question: What fields does a particular field mapping map?
  - id: patchFieldMapping
    intent: Update a field mapping partially
    question: Can I change just the import value of a field mapping?
  - id: replaceFieldMapping
    intent: Replace a field mapping completely
    question: Can I overwrite an existing field mapping in full?
  - id: archiveFieldMapping
    intent: Archive a field mapping
    question: How do I archive a field mapping I no longer use?
  - id: getFieldMappingAppSchema
    intent: Get a field mapping's app schema
    question: What does the app schema look like for a field mapping?
  - id: cloneFieldMapping
    intent: Clone a field mapping
    question: How do I duplicate a field mapping for another connection?
  phrasing_ops: 14
  slug: integration-app-field-mappings-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Flow Runs API from Integration.app (Membrane) — 5 operation(s) for flow runs.
  name: Integration.app (Membrane) Flow Runs API
  phrasing_intents:
  - id: runFlow
    intent: Run a flow by selector
    question: How do I kick off a flow run by its unique key?
  - id: listFlowRuns
    intent: List flow runs
    question: Which flow runs have happened on my account?
  - id: getFlowRun
    intent: Get a flow run
    question: What happened in one particular flow run?
  - id: getFlowRunOutput
    intent: Get the output of a flow run
    question: What did a flow run produce overall?
  - id: stopFlowRun
    intent: Stop a running flow run
    question: How do I halt a flow run that is still running?
  - id: getNodeRunOutputs
    intent: List outputs of a node run
    question: What outputs did a node produce in a flow run?
  - id: getNodeRunOutput
    intent: Get one output of a node run
    question: Can I fetch a single output from a node run?
  - id: getNodeRuns
    intent: List runs of a node in a flow run
    question: Which runs did a node have in a flow run?
  phrasing_ops: 10
  slug: integration-app-flow-runs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Flows API from Integration.app (Membrane) — 2 operation(s) for flows.
  name: Integration.app (Membrane) Flows API
  phrasing_intents:
  - id: listFlows
    intent: List flows
    question: Which flows are defined in my integration?
  - id: createFlow
    intent: Create a flow
    question: How do I create a flow with a set of nodes?
  - id: getFlow
    intent: Get a flow
    question: What nodes and settings does a particular flow have?
  - id: patchFlow
    intent: Update a flow partially
    question: Can I rename a flow or change its description without resending all nodes?
  - id: replaceFlow
    intent: Replace a flow completely
    question: How do I overwrite a flow's nodes in one full replacement?
  - id: archiveFlow
    intent: Archive a flow
    question: How do I archive a flow so it's no longer used?
  - id: cloneFlow
    intent: Clone a flow
    question: How do I make a copy of an existing flow?
  - id: getFlowDependencies
    intent: List a flow's dependencies
    question: Which dependencies does a flow depend on?
  phrasing_ops: 12
  slug: integration-app-flows-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Integrations API from Integration.app (Membrane) — 2 operation(s) for integrations.
  name: Integration.app (Membrane) Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are set up in my account?
  - id: createIntegration
    intent: Create an integration
    question: How do I connect a new integration to my account?
  - id: getIntegration
    intent: Get an integration by selector
    question: Can I look up an integration by its unique key?
  - id: refreshIntegration
    intent: Refresh an integration's connection
    question: How do I reconnect an integration that lost its connection?
  - id: restoreIntegration
    intent: Restore an archived integration
    question: How do I unarchive an integration I archived by mistake?
  - id: getIntegrationsByIdOrKey
    intent: Get an integration by id, uuid or key
    question: Can I fetch an integration using its UUID instead of its key?
  - id: setIntegrationParameters
    intent: Set an integration's connector parameters
    question: How do I save the OAuth credentials for an integration?
  - id: patchIntegration
    intent: Update an integration partially
    question: How do I change just the description of an integration?
  phrasing_ops: 17
  slug: integration-app-integrations-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Logs API from Integration.app (Membrane) — 3 operation(s) for logs.
  name: Integration.app (Membrane) Logs API
  phrasing_intents:
  - id: getConnectionLogs
    intent: Get logs for a connection
    question: What did my connection to a customer's app do?
  - id: listExternalApiLogs
    intent: List external API logs
    question: Which external API calls has the platform made?
  - id: getExternalApiLog
    intent: Get one external API log
    question: What happened in a specific external API log?
  phrasing_ops: 3
  slug: integration-app-logs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Public API from Integration.app (Membrane) — 3 operation(s) for public.
  name: Integration.app (Membrane) Public API
  phrasing_intents:
  - id: listPublicApps
    intent: List public apps
    question: Which public apps can I connect to?
  - id: listPublicConnectors
    intent: List public connectors
    question: Which public connectors exist for my integrations?
  - id: listPublicPackages
    intent: List public packages
    question: Which public packages are available?
  phrasing_ops: 3
  slug: integration-app-public-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Search API from Integration.app (Membrane) — 2 operation(s) for search.
  name: Integration.app (Membrane) Search API
  phrasing_intents:
  - id: keywordSearch
    intent: Search resources by keyword
    question: How do I find connectors, flows or integrations by keyword?
  - id: semanticSearch
    intent: Find resources with a semantic query
    question: Can I search connectors and flows by meaning instead of keywords?
  phrasing_ops: 2
  slug: integration-app-search-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Sessions API from Integration.app (Membrane) — 4 operation(s) for sessions.
  name: Integration.app (Membrane) Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List agent sessions
    question: How do I see all the agent sessions I've created?
  - id: createSession
    intent: Start an agent session
    question: How do I start a new agent session with Integration App?
  - id: getSession
    intent: Get an agent session
    question: How do I look up one agent session by ID?
  - id: sendSessionMessage
    intent: Send a message to an agent session
    question: How do I send a message to an agent session?
  - id: stopSession
    intent: Stop an agent session
    question: How do I stop an agent session that is still running?
  - id: listAgentSessions
    intent: List agent sessions
    question: Which agent sessions are still running?
  - id: createAgentSession
    intent: Start an agent session with a prompt
    question: How do I start an agent session that answers a prompt?
  - id: getAgentSession
    intent: Check an agent session's current state
    question: What is the latest status of an agent session I started earlier?
  phrasing_ops: 12
  slug: integration-app-sessions-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Act API from Integration.app (Membrane) — 1 operation(s) for act.
  name: Integration.app (Membrane) Act API
  phrasing_intents:
  - id: act
    intent: Run an action on a connection
    question: How do I run an action on a connection through Membrane?
  phrasing_ops: 1
  slug: integration-app-act-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ActionRunLogs API from Integration.app (Membrane) — 3 operation(s) for actionrunlogs.
  name: Integration.app (Membrane) Action Run Logs API
  phrasing_intents:
  - id: listActionRunLogs
    intent: List action run logs
    question: How do I see the logs of actions run in Membrane?
  - id: getActionRunLog
    intent: Get an action run log
    question: What happened in a specific action run?
  - id: getActionRunLogDetails
    intent: Get the details of an action run log
    question: Where can I see the full details of an action run?
  phrasing_ops: 3
  slug: integration-app-actionrunlogs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The AppDataSchemas API from Integration.app (Membrane) — 6 operation(s) for appdataschemas.
  name: Integration.app (Membrane) App Data Schemas API
  phrasing_intents:
  - id: listAppDataSchemas
    intent: List app data schemas
    question: Which app data schemas are defined in my tenant?
  - id: createAppDataSchema
    intent: Create an app data schema
    question: How do I define a brand-new app data schema in Membrane?
  - id: getAppDataSchemaDependencies
    intent: List dependencies of an app data schema
    question: What other app data schemas depend on this one?
  - id: restoreAppDataSchema
    intent: Restore an archived app data schema
    question: How do I unarchive an app data schema I archived by mistake?
  - id: getAppDataSchema
    intent: Get an app data schema
    question: What does a particular app data schema contain?
  - id: updateAppDataSchema
    intent: Replace an app data schema
    question: How do I overwrite an app data schema's full definition?
  - id: patchAppDataSchema
    intent: Patch an app data schema
    question: Can I change just the description of an app data schema?
  - id: archiveAppDataSchema
    intent: Archive an app data schema
    question: How do I archive an app data schema I no longer use?
  phrasing_ops: 10
  slug: integration-app-appdataschemas-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The AppEventLogRecords API from Integration.app (Membrane) — 2 operation(s) for appeventlogrecords.
  name: Integration.app (Membrane) App Event Log Records API
  phrasing_intents:
  - id: listAppEventLogRecords
    intent: List internal event log records
    question: What internal events have happened in my app?
  - id: getAppEventLogRecord
    intent: Get an internal event log record
    question: What happened in a specific internal event log record?
  phrasing_ops: 2
  slug: integration-app-appeventlogrecords-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The AppEventTypes API from Integration.app (Membrane) — 7 operation(s) for appeventtypes.
  name: Integration.app (Membrane) App Event Types API
  phrasing_intents:
  - id: listAppEventTypes
    intent: List internal event types
    question: Which internal event types are defined in my Membrane app?
  - id: createAppEventType
    intent: Create an internal event type
    question: How do I define a new internal event type for my app?
  - id: getAppEventTypeDependencies
    intent: List dependencies of an event type
    question: What other event types does a given event type depend on?
  - id: refreshAppEventType
    intent: Refresh an event type's definition
    question: How do I reload an event type's definition from its source?
  - id: restoreAppEventType
    intent: Restore an archived event type
    question: How do I unarchive an event type I archived by mistake?
  - id: getAppEventType
    intent: Get an internal event type
    question: What schema and example does a particular event type have?
  - id: updateAppEventType
    intent: Replace an internal event type
    question: How do I overwrite an event type's schema and example in one full update?
  - id: patchAppEventType
    intent: Patch an internal event type
    question: How do I change just the description of an event type?
  phrasing_ops: 11
  slug: integration-app-appeventtypes-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The AppsUniverse API from Integration.app (Membrane) — 1 operation(s) for appsuniverse.
  name: Integration.app (Membrane) Apps Universe API
  phrasing_intents:
  - id: listPublicApps
    intent: Browse public apps in the Apps Universe
    question: Which public apps are available in the Apps Universe?
  phrasing_ops: 1
  slug: integration-app-appsuniverse-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Checkpoints API from Integration.app (Membrane) — 4 operation(s) for checkpoints.
  name: Integration.app (Membrane) Checkpoints API
  phrasing_intents:
  - id: getCheckpoints
    intent: List checkpoints for a workspace element
    question: What checkpoints exist for a given element in my workspace?
  - id: getCheckpoint
    intent: Get a checkpoint
    question: How do I view the state recorded in one checkpoint?
  - id: getCheckpointDiff
    intent: Compare an element's current state to a checkpoint
    question: How do I see what changed between a checkpoint and the current state?
  - id: revertToCheckpoint
    intent: Revert an element to a checkpoint
    question: How do I restore a workspace element to an earlier checkpoint?
  phrasing_ops: 4
  slug: integration-app-checkpoints-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ConnectedProducts API from Integration.app (Membrane) — 3 operation(s) for connectedproducts.
  name: Integration.app (Membrane) Connected Products API
  phrasing_intents:
  - id: listConnectedProducts
    intent: List connected products
    question: Which devices are connected to my account?
  - id: createConnectedProduct
    intent: Create a connected product
    question: How do I register a new connected device?
  - id: restoreConnectedProduct
    intent: Restore a connected product
    question: How do I bring back a connected product I archived?
  - id: getConnectedProduct
    intent: Get a connected product
    question: What are the details of one connected product?
  - id: updateConnectedProduct
    intent: Replace a connected product
    question: How do I overwrite a connected product's full definition?
  - id: patchConnectedProduct
    intent: Update a connected product partially
    question: How do I change just the parameters of a connected product?
  - id: deleteConnectedProduct
    intent: Delete a connected product
    question: How do I remove a connected product?
  phrasing_ops: 7
  slug: integration-app-connectedproducts-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 0
  description: The ConnectorsUniverse API from Integration.app (Membrane) — 1 operation(s) for connectorsuniverse.
  name: Integration.app (Membrane) Connectors Universe API
  phrasing_intents:
  - id: listPublicConnectors
    intent: Browse public connectors in the universe
    question: Which public connectors are available in the Connectors Universe?
  phrasing_ops: 1
  slug: integration-app-connectorsuniverse-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The DataLinkTables API from Integration.app (Membrane) — 7 operation(s) for datalinktables.
  name: Integration.app (Membrane) Data Link Tables API
  phrasing_intents:
  - id: listDataLinkTables
    intent: List data link tables
    question: Which data link tables exist in my Membrane tenant?
  - id: createDataLinkTable
    intent: Create a data link table
    question: How do I create a new data link table for a connection?
  - id: getDataLinkTableDependencies
    intent: Get a data link table's dependencies
    question: What does a given data link table depend on?
  - id: refreshDataLinkTable
    intent: Refresh a data link table
    question: How do I force a data link table to reload its data?
  - id: restoreDataLinkTable
    intent: Restore an archived data link table
    question: How do I unarchive a data link table I archived?
  - id: getDataLinkTable
    intent: Get a data link table
    question: How do I look up a data link table by its key?
  - id: updateDataLinkTable
    intent: Replace a data link table
    question: How do I overwrite a data link table's name and key?
  - id: patchDataLinkTable
    intent: Patch a data link table
    question: How do I rename a data link table without resending the rest of it?
  phrasing_ops: 13
  slug: integration-app-datalinktables-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExportMembraneInterfaces API from Integration.app (Membrane) — 1 operation(s) for exportmembraneinterfaces.
  name: Integration.app (Membrane) Export Membrane Interfaces API
  phrasing_intents:
  - id: exportWorkspace
    intent: Export all workspace elements
    question: Can I export every workspace element in one call?
  phrasing_ops: 1
  slug: integration-app-exportmembraneinterfaces-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalApiLogs API from Integration.app (Membrane) — 1 operation(s) for externalapilogs.
  name: Integration.app (Membrane) External API Logs API
  phrasing_intents:
  - id: getExternalApiLogContent
    intent: Get the details of an external API log
    question: How do I see the full details of an external API call log?
  phrasing_ops: 1
  slug: integration-app-externalapilogs-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalEventLogRecords API from Integration.app (Membrane) — 3 operation(s) for externaleventlogrecords.
  name: Integration.app (Membrane) External Event Log Records API
  phrasing_intents:
  - id: listExternalEventLogRecords
    intent: List external event log records
    question: Which external events failed to sync to an external app?
  - id: getExternalEventLogRecord
    intent: Get an external event log record
    question: What happened when a particular external event was processed?
  - id: getExternalEventLogRecordDetails
    intent: Get details of an external event log record
    question: Why did a specific external event fail to sync?
  phrasing_ops: 3
  slug: integration-app-externaleventlogrecords-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalEventPulls API from Integration.app (Membrane) — 4 operation(s) for externaleventpulls.
  name: Integration.app (Membrane) External Event Pulls API
  phrasing_intents:
  - id: listExternalEventPulls
    intent: List external event pulls
    question: Which external event pulls have failed for a given integration?
  - id: getExternalEventPull
    intent: Get an external event pull
    question: What is the status of a specific external event pull?
  - id: getExternalEventPullLogs
    intent: Get logs for an external event pull
    question: Where can I see the logs for a failed external event pull?
  - id: getExternalEventPullTelemetry
    intent: Get telemetry for an external event pull
    question: How long did a particular external event pull take?
  phrasing_ops: 4
  slug: integration-app-externaleventpulls-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ExternalEventTypes API from Integration.app (Membrane) — 8 operation(s) for externaleventtypes.
  name: Integration.app (Membrane) External Event Types API
  phrasing_intents:
  - id: listExternalEventTypes
    intent: List external event types
    question: Which external event types are defined in my integration?
  - id: createExternalEventType
    intent: Create an external event type
    question: How do I define a new external event type for my integration?
  - id: getExternalEventType
    intent: Get an external event type by selector
    question: What schema and example does a given external event type have?
  - id: patchExternalEventType
    intent: Update an external event type partially
    question: Can I change just the description of an external event type?
  - id: replaceExternalEventType
    intent: Replace an external event type completely
    question: How do I overwrite an external event type's schema and example in one call?
  - id: archiveExternalEventType
    intent: Archive an external event type
    question: How do I archive an external event type I no longer use?
  - id: cloneExternalEventType
    intent: Clone an external event type
    question: How do I duplicate an external event type for a different connection?
  - id: getExternalEventTypeDependencies
    intent: List an external event type's dependencies
    question: What dependencies does an external event type have?
  phrasing_ops: 12
  slug: integration-app-externaleventtypes-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Files API from Integration.app (Membrane) — 1 operation(s) for files.
  name: Integration.app (Membrane) Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file
    question: How do I upload a file to Membrane?
  phrasing_ops: 1
  slug: integration-app-files-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The ImportMembraneInterfaces API from Integration.app (Membrane) — 1 operation(s) for importmembraneinterfaces.
  name: Integration.app (Membrane) Import Membrane Interfaces API
  phrasing_intents:
  - id: importWorkspace
    intent: Import a Membrane workspace zip file
    question: How do I import a Membrane workspace zip file into the engine?
  phrasing_ops: 1
  slug: integration-app-importmembraneinterfaces-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The IncomingWebhooksReader API from Integration.app (Membrane) — 3 operation(s) for incomingwebhooksreader.
  name: Integration.app (Membrane) Incoming Webhooks Reader API
  phrasing_intents:
  - id: listIncomingWebhooks
    intent: List incoming webhooks
    question: Which incoming webhooks are set up for my integration?
  - id: getIncomingWebhook
    intent: Get an incoming webhook
    question: How do I look up one incoming webhook by ID?
  - id: getIncomingWebhookDetails
    intent: Get details of an incoming webhook
    question: Can I see the details behind an incoming webhook?
  phrasing_ops: 3
  slug: integration-app-incomingwebhooksreader-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The OrgWorkspaces API from Integration.app (Membrane) — 6 operation(s) for orgworkspaces.
  name: Integration.app (Membrane) Org Workspaces API
  phrasing_intents:
  - id: createOrgWorkspace
    intent: Create a workspace in an organization
    question: How do I create a new workspace inside an organization?
  - id: listOrgWorkspaces
    intent: List workspaces in an organization
    question: Which workspaces can I access in my organization?
  - id: getOrgWorkspace
    intent: Get an organization workspace
    question: What are the settings of one organization workspace?
  - id: updateOrgWorkspace
    intent: Update an organization workspace
    question: Can I change a workspace's limits or settings?
  - id: archiveOrgWorkspace
    intent: Archive an organization workspace
    question: How do I archive a workspace I no longer use?
  - id: generateOrgWorkspaceAccessToken
    intent: Generate an access token for a workspace
    question: How do I get an admin token for a workspace?
  - id: restoreOrgWorkspace
    intent: Restore an archived workspace
    question: How do I bring back a workspace I archived?
  - id: rotateOrgWorkspaceSecret
    intent: Rotate a workspace's secret
    question: How do I rotate the secret of an organization workspace?
  phrasing_ops: 9
  slug: integration-app-orgworkspaces-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The OrgWorkspacesTransfer API from Integration.app (Membrane) — 1 operation(s) for orgworkspacestransfer.
  name: Integration.app (Membrane) Org Workspaces Transfer API
  phrasing_intents:
  - id: importOrgWorkspaces
    intent: Import a source workspace into target workspaces
    question: How do I copy a source workspace into several target workspaces?
  phrasing_ops: 1
  slug: integration-app-orgworkspacestransfer-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Packages API from Integration.app (Membrane) — 9 operation(s) for packages.
  name: Integration.app (Membrane) Packages API
  phrasing_intents:
  - id: listPackages
    intent: List packages
    question: Which packages are defined in a given integration or connection?
  - id: createPackage
    intent: Create a package
    question: How do I create a new package in a connection?
  - id: getPackageVersions
    intent: List a package's versions
    question: What versions exist for a package?
  - id: getPackage
    intent: Get a package by selector
    question: How do I fetch a package by its key or UUID?
  - id: patchPackage
    intent: Update a package partially
    question: How do I rename a package without touching its elements?
  - id: replacePackage
    intent: Replace a package completely
    question: How do I overwrite a package's elements in full?
  - id: archivePackage
    intent: Archive a package
    question: How do I archive a package I no longer use?
  - id: clonePackage
    intent: Clone a package
    question: How do I copy a package into a connection?
  phrasing_ops: 13
  slug: integration-app-packages-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The PackagesUniverse API from Integration.app (Membrane) — 1 operation(s) for packagesuniverse.
  name: Integration.app (Membrane) Packages Universe API
  phrasing_intents:
  - id: listPublicPackages
    intent: List public packages in the Packages Universe
    question: Which public packages are available in the Packages Universe?
  phrasing_ops: 1
  slug: integration-app-packagesuniverse-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Tools API from Integration.app (Membrane) — 2 operation(s) for tools.
  name: Integration.app (Membrane) Tools API
  phrasing_intents:
  - id: searchApps
    intent: Find SaaS tools or APIs matching a query
    question: Which SaaS tools or APIs match my query?
  - id: websearch
    intent: Search the web for results matching a query
    question: What does the web say about a given query?
  phrasing_ops: 2
  slug: integration-app-tools-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Universe API from Integration.app (Membrane) — 1 operation(s) for universe.
  name: Integration.app (Membrane) Universe API
  phrasing_intents:
  - id: listPublicExternalApps
    intent: List public external apps with auth
    question: Which external apps support authentication?
  phrasing_ops: 1
  slug: integration-app-universe-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The WorkspaceElementsSearch API from Integration.app (Membrane) — 2 operation(s) for workspaceelementssearch.
  name: Integration.app (Membrane) Workspace Elements Search API
  phrasing_intents:
  - id: searchWorkspaceElements
    intent: Search workspace elements by keyword
    question: How do I find a workspace element by keyword?
  - id: semanticSearchWorkspaceElements
    intent: Find workspace elements by semantic similarity
    question: How do I find elements similar to a keyword using vector similarity?
  phrasing_ops: 2
  slug: integration-app-workspaceelementssearch-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Data links API from Integration.app (Membrane) — 2 operation(s) for data links.
  name: Integration.app (Membrane) Data links API
  phrasing_intents:
  - id: listDataLinks
    intent: List data links for a table instance
    question: Which data links exist between my app records and a table instance?
  - id: deleteDataLink
    intent: Delete a data link
    question: How do I remove a data link I no longer use?
  phrasing_ops: 2
  slug: integration-app-data-links-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The Data Sources API from Integration.app (Membrane) — 8 operation(s) for data sources.
  name: Integration.app (Membrane) Data Sources API
  phrasing_intents:
  - id: listDataSources
    intent: List data sources
    question: Which data sources are configured in my Membrane integration?
  - id: createDataSource
    intent: Create a data source
    question: How do I add a new data source to an integration?
  - id: getDataSource
    intent: Get a data source
    question: What are the settings of one data source?
  - id: patchDataSource
    intent: Update a data source partially
    question: Can I change just the description of a data source?
  - id: replaceDataSource
    intent: Replace a data source
    question: How do I overwrite a data source's configuration completely?
  - id: archiveDataSource
    intent: Archive a data source
    question: How do I archive a data source I no longer use?
  - id: cloneDataSource
    intent: Clone a data source
    question: Can I copy a data source into a different layer?
  - id: getDataSourceDependencies
    intent: List a data source's dependencies
    question: What does a data source depend on?
  phrasing_ops: 12
  slug: integration-app-data-sources-api
- baseURL: https://api.getmembrane.com
  baseurl_source: declared
  description: The External Apps API from Integration.app (Membrane) — 2 operation(s) for external apps.
  name: Integration.app (Membrane) External Apps API
  phrasing_intents:
  - id: listApps
    intent: List external apps
    question: Which external apps are connected to my workspace?
  - id: createApp
    intent: Add an external app
    question: How do I connect a new external app to my workspace?
  - id: getApp
    intent: Get an external app
    question: What are the OpenAPI specs for a public external app?
  - id: updateApp
    intent: Update an external app
    question: Can I change the name or logo of an existing external app?
  - id: deleteApp
    intent: Delete an external app
    question: How do I disconnect an external app from my workspace?
  phrasing_ops: 5
  slug: integration-app-external-apps-api
artifact_total: 72
asyncapis:
- description: ''
  name: Integration App Webhooks
  slug: integration-app-webhooks
collections:
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions API
  slug: open-integration-app-actions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions App Event Subscriptions API
  slug: open-integration-app-app-event-subscriptions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Connections API
  slug: open-integration-app-connections-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Connectors API
  slug: open-integration-app-connectors-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Customers API
  slug: open-integration-app-customers-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Data Collections API
  slug: open-integration-app-data-collections-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions External Event Subscriptions API
  slug: open-integration-app-external-event-subscriptions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Field Mappings API
  slug: open-integration-app-field-mappings-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Flow Runs API
  slug: open-integration-app-flow-runs-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Flows API
  slug: open-integration-app-flows-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Integrations API
  slug: open-integration-app-integrations-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Logs API
  slug: open-integration-app-logs-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Public API
  slug: open-integration-app-public-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Search API
  slug: open-integration-app-search-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform Actions Sessions API
  slug: open-integration-app-sessions-api
- collection_type: open
  name: Membrane (formerly Integration.app) Platform API
  slug: open-integration-app
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/integrationapp-membrane/overview
- group: commercial
  href: https://artifacts.apis.io/integration-app/finops/integration-app-finops.yml
  title: ''
  type: FinOps
  url: finops/integration-app-finops.yml
- group: other
  href: https://artifacts.apis.io/integration-app/capabilities/integration-app-capability-edges.yml
  title: Integration.app (Membrane) Business Capability Map
  type: CapabilityMap
  url: capabilities/integration-app-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://getmembrane.com/
- group: build
  href: https://artifacts.apis.io/integration-app/packages/integration-app-packages.yml
  title: ''
  type: Packages
  url: packages/integration-app-packages.yml
- group: build
  href: https://artifacts.apis.io/integration-app/packages/integration-app-packages.yml
  title: ''
  type: SDKs
  url: packages/integration-app-packages.yml
- group: build
  href: https://artifacts.apis.io/integration-app/cli/integration-app-cli.yml
  title: ''
  type: CLI
  url: cli/integration-app-cli.yml
- group: design
  href: https://artifacts.apis.io/integration-app/components/integration-app-components.yml
  title: ''
  type: Components
  url: components/integration-app-components.yml
- group: agent
  href: https://artifacts.apis.io/integration-app/mcp/integration-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/integration-app-mcp.yml
- group: build
  href: https://artifacts.apis.io/integration-app/mcp/integration-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/integration-app-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/integration-app/a2a/integration-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/integration-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/integration-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/integration-app/llms/integration-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/integration-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/integration-app/well-known/integration-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/integration-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/integration-app/overlays/integration-app-membrane-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/integration-app-membrane-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/integration-app/conventions/integration-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/integration-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/integration-app/errors/integration-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/integration-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/integration-app/data-model/integration-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/integration-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/integration-app/lifecycle/integration-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/integration-app-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/integration-app/lifecycle/integration-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/integration-app-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/integration-app/changelog/integration-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/integration-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/integration-app/conformance/integration-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/integration-app-conformance.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/conformance/integration-app-conformance.yml
  title: ''
  type: Compliance
  url: conformance/integration-app-conformance.yml
- group: design
  href: https://artifacts.apis.io/integration-app/asyncapi/integration-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/integration-app-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/integration-app/rate-limits/integration-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/integration-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/integration-app/plans/integration-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/integration-app-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/integration-app/sandbox/integration-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/integration-app-sandbox.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getmembrane.com/docs/getting-started/overview
- group: start
  title: ''
  type: Quickstart
  url: https://docs.getmembrane.com/docs/getting-started/quickstart-agent
- group: operate
  title: ''
  type: Support
  url: https://docs.getmembrane.com/docs/support
- group: agent
  href: https://artifacts.apis.io/integration-app/agentic-access/integration-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/integration-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/security/integration-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/integration-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/security/integration-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/integration-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/integration-app/authentication/integration-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/integration-app-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://getmembrane.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getmembrane.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getmembrane.com/reference/overview/authentication
- group: company
  title: ''
  type: Blog
  url: https://getmembrane.com/articles
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.getmembrane.com
- group: start
  title: ''
  type: Signup
  url: https://console.getmembrane.com
- group: start
  title: ''
  type: Login
  url: https://console.getmembrane.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getmembrane.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getmembrane.com
- group: commercial
  title: ''
  type: Privacy
  url: https://getmembrane.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmembrane.com/terms-and-conditions
- group: company
  title: ''
  type: About
  url: https://getmembrane.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/membrane
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/membranehq
- group: other
  title: ''
  type: X
  url: https://x.com/membrane_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getmembrane
created: '2026-03-27'
description: Integration.app, now operating as Membrane (getmembrane.com), is an agentic integration infrastructure platform that lets AI agents, products, and internal tools connect with 100,000+ applications through a unified interface. It exposes integrations via API, CLI, SDK, MCP servers, and embedded UI, with managed authentication, observability, self-hosting, and enterprise compliance (SOC 2 Type II, GDPR).
finops:
- has_sources: true
  method: derived
  name: Integration.app (Membrane) Finops
  primary_unit: ''
  service_category: ''
  slug: integration-app-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/integration-app.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getmembrane.com over HTTP requiring OAuth.
  name: Integration.app (Membrane) MCP Server
  slug: membrane-integrate-anything
modified: '2026-09-13'
name: Integration.app (Membrane)
nav: Providers
network: true
overview: 'Integration.app (Membrane) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Actions API, App Event Subscriptions API, Connections API, and 40 more. Tagged areas include Agentic Integrations, AI Agents, Connectors, Embedded Integrations, and Embedded iPaaS.


  The Integration.app (Membrane) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Integration.app (Membrane)''s developer surface includes CLI, changelog, sandbox, getting-started guide, quickstart, support, authentication, and 43 more developer resources.'
plans:
- name: Integration.app (Membrane) Plans Pricing
  plan_count: 0
  slug: integration-app-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 16
  name: Integration.app (Membrane) Rate Limits
  slug: integration-app-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Integration.app (Membrane) API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: integration-app-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.59
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 87.2
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/integration-app/integration-app-2026-06-20T183430.png
security:
- kind: authentication
  name: Integration.app (Membrane) Authentication
  slug: integration-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Integration.app (Membrane) Domain Security
  slug: integration-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Integration.app (Membrane) Trust Center
  slug: integration-app-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: integrate-anything
  slug: integration-app-integrate-anything
  url: https://artifacts.apis.io/integration-app/skills/integration-app-integrate-anything.md
- name: integration-development
  slug: integration-app-integration-development
  url: https://artifacts.apis.io/integration-app/skills/integration-app-integration-development.md
- name: Membrane
  slug: integration-app-membrane
  url: https://artifacts.apis.io/integration-app/skills/integration-app-membrane.md
slug: integration-app
tags:
- Agentic Integrations
- AI Agents
- Connectors
- Embedded Integrations
- Embedded iPaaS
- Integration Marketplace
- MCP
- Self-Hosting
- Unified API
- A2A
website: https://getmembrane.com/
---
