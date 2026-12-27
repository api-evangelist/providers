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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 222
  human_in_the_loop: 2
  name: Frontline Agentic Access
  operation_count: 428
  slug: frontline-agentic-access
  summary_line: 428 operations · 222 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Inspect the identity attached to the current API key
  name: Frontline Account API
  phrasing_intents:
  - id: getMe
    intent: Get the identity behind the API key
    question: Which account and user does this API key belong to?
  - id: getAccountSequenceSettings
    intent: Get the account's sequence delivery settings
    question: What is the maximum number of active sequences my account can have?
  phrasing_ops: 2
  slug: frontline-account-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: View and manage your AI agents across your account
  name: Frontline Agent Builder API
  phrasing_intents:
  - id: listAgents
    intent: List agents in the account
    question: Which agents are set up in my account?
  - id: createAgent
    intent: Create an agent
    question: How do I create a new agent with the default settings?
  - id: getAgent
    intent: Get an agent's details
    question: What are the basic details of an agent?
  - id: updateAgent
    intent: Rename an agent
    question: How do I rename an existing agent?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I delete an agent?
  - id: getAgentSetting
    intent: Get an agent's settings
    question: What instructions, model and tools does an agent use?
  - id: updateAgentSetting
    intent: Update an agent's settings
    question: How do I change an agent's instructions or model?
  - id: getAgentTheme
    intent: Get an agent's theme
    question: What colors and avatar does an agent use?
  phrasing_ops: 20
  slug: frontline-agent-builder-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: 'Agent runtime data: conversations and transcripts'
  name: Frontline Agents API
  phrasing_intents:
  - id: runAgent
    intent: Send a message to an agent and get its reply
    question: How do I send a message to an agent and get its reply?
  - id: closeAgentConversation
    intent: Close an agent conversation
    question: How do I close an agent conversation?
  - id: listAgentConversations
    intent: List an agent's conversations
    question: How do I see all the conversations an agent has handled?
  - id: getAgentConversation
    intent: Get an agent conversation transcript
    question: How do I read the transcript of an agent conversation?
  - id: getAgentMessageTrace
    intent: Get the execution trace of an agent message
    question: How do I see the full LLM and tool execution trace for one agent message?
  phrasing_ops: 5
  slug: frontline-agents-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Discover available AI models for agent configuration
  name: Frontline AI Models API
  phrasing_intents:
  - id: listAiModels
    intent: List available AI models
    question: Which AI models can I use to configure an agent?
  - id: getDefaultAiModel
    intent: Get the default AI model for a type
    question: What is the default model for a given model type?
  - id: getAiModel
    intent: Get an AI model by ID
    question: How do I look up one AI model by its ID?
  phrasing_ops: 3
  slug: frontline-ai-models-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: View billing plan details, credits, and renewal information
  name: Frontline Billing API
  phrasing_intents:
  - id: getBillingPlan
    intent: Get my account's billing plan
    question: How many credits do I get per month on my plan?
  - id: getStudioUsage
    intent: Get Studio usage and limits
    question: How many agents, workflows and users have I created in Studio?
  - id: getCreditHistory
    intent: Get daily credit consumption history
    question: How much did I use in credits each day over the last month?
  - id: getMaxUsage
    intent: Get Max subscription state
    question: What Max plan am I on and what does it include?
  - id: getMaxPlans
    intent: List Max plans for purchase
    question: Which Max plans can I buy?
  - id: getMaxCatalog
    intent: Get everything Max sells
    question: What plans, add-ons and credit bags does Max sell?
  - id: getMaxSeatMatrix
    intent: Read Max seat and license assignments
    question: Which users hold a Max seat and which licenses?
  - id: setMaxAssignments
    intent: Assign Max seats and licenses
    question: How do I give a Max seat to a user?
  phrasing_ops: 8
  slug: frontline-billing-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage variables scoped to an agent's flow
  name: Frontline Flow Variables API
  phrasing_intents:
  - id: listAgentVariables
    intent: List an agent's variables
    question: What variables are defined for one of my agents?
  - id: createAgentVariable
    intent: Create a variable on an agent
    question: How do I add a new variable to an agent?
  - id: listAllAgentVariables
    intent: List all variables including defaults
    question: Which variables does an agent have, including the defaults?
  - id: checkAgentVariableName
    intent: Check if a variable name exists
    question: Is a variable name already taken on an agent?
  - id: getAgentVariable
    intent: Get one agent variable
    question: How do I read a single variable on an agent?
  - id: updateAgentVariable
    intent: Update an agent variable
    question: How do I change the pattern of an existing agent variable?
  - id: deleteAgentVariable
    intent: Delete an agent variable
    question: How do I remove a variable from an agent?
  phrasing_ops: 7
  slug: frontline-flow-variables-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: View and manage flows associated with your agents
  name: Frontline Flows API
  phrasing_intents:
  - id: listAgentFlows
    intent: List an agent's flows
    question: Which flows are connected to a given agent?
  - id: createAgentFlow
    intent: Create a flow for an agent
    question: How do I create a new flow for an agent?
  - id: getAgentFlow
    intent: Get a flow's metadata
    question: How do I see the details of one of my agent flows?
  - id: updateAgentFlow
    intent: Update an agent flow
    question: How do I rename an existing agent flow?
  - id: deleteAgentFlow
    intent: Delete an agent flow
    question: How do I delete a flow from an agent?
  - id: getAgentFlowGraph
    intent: Get an agent flow's graph
    question: What nodes and edges make up an agent flow?
  - id: createAgentFlowNode
    intent: Add a node to an agent flow
    question: How do I add a new node to an agent flow?
  - id: updateAgentFlowNode
    intent: Update a node in an agent flow
    question: How do I change the settings of a node in an agent flow?
  phrasing_ops: 11
  slug: frontline-flows-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Inbound HTTPS endpoints that external systems can post events to
  name: Frontline Incoming Webhooks API
  phrasing_intents:
  - id: listIncomingWebhooks
    intent: List incoming webhooks
    question: Which incoming webhooks are set up on my account?
  - id: createIncomingWebhook
    intent: Create an incoming webhook
    question: How do I create a new incoming webhook for my account?
  - id: getIncomingWebhook
    intent: Get an incoming webhook
    question: What are the details of a specific incoming webhook?
  - id: updateIncomingWebhook
    intent: Update an incoming webhook
    question: How do I rename an existing incoming webhook?
  - id: deleteIncomingWebhook
    intent: Delete an incoming webhook
    question: How do I delete an incoming webhook I no longer need?
  - id: regenerateIncomingWebhookAccessToken
    intent: Regenerate a webhook's access token
    question: How do I rotate the bearer token for an incoming webhook?
  - id: listIncomingWebhookEvents
    intent: List events received by a webhook
    question: Which events has a particular incoming webhook received?
  - id: getIncomingWebhookEvent
    intent: Get one event from a webhook
    question: What did a specific incoming webhook event contain, and which automations did it trigger?
  phrasing_ops: 8
  slug: frontline-incoming-webhooks-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage agent intents and training phrases
  name: Frontline Intents API
  phrasing_intents:
  - id: listIntents
    intent: List an agent's intents
    question: Which intents are defined for my agent?
  - id: createIntent
    intent: Create an agent intent
    question: How do I add a new intent to an agent?
  - id: listAllIntents
    intent: List all intents across an agent
    question: What intents exist across every flow of an agent?
  - id: generateIntentPhrases
    intent: Suggest phrases for an intent
    question: Can I get suggested phrases for an intent from sample utterances?
  - id: getIntent
    intent: Get an intent
    question: What phrases does a specific intent contain?
  - id: updateIntent
    intent: Update an intent
    question: How do I change the phrases of an existing intent?
  - id: deleteIntent
    intent: Delete an intent
    question: How do I remove an intent from an agent?
  phrasing_ops: 7
  slug: frontline-intents-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manual activities (notes, calls, meetings, emails) attached to object rows
  name: Frontline Object activities API
  phrasing_intents:
  - id: listObjectActivities
    intent: List a row's manual activities
    question: What notes, calls and meetings have been logged on a row?
  - id: createObjectActivity
    intent: Add a manual activity to a row
    question: How do I log a note, call or meeting on a row?
  - id: getObjectActivity
    intent: Get a manual activity
    question: What does a specific activity on a row say?
  - id: updateObjectActivity
    intent: Update a manual activity
    question: How do I edit the content of an activity I already logged?
  - id: deleteObjectActivity
    intent: Delete a manually-created object activity
    question: Can I delete an activity I created on an object?
  phrasing_ops: 5
  slug: frontline-object-activities-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Per-view aggregations on objects
  name: Frontline Object aggregations API
  phrasing_intents:
  - id: listObjectAggregations
    intent: List aggregations on a view
    question: What aggregations are configured on a view?
  - id: createObjectAggregation
    intent: Add an aggregation to a view
    question: How do I add a sum or count aggregation to a view?
  - id: updateObjectAggregation
    intent: Change an aggregation's operation
    question: Can I change an existing aggregation to a different operation?
  - id: deleteObjectAggregation
    intent: Remove an aggregation from a view
    question: How do I remove an aggregation from a view?
  - id: computeObjectAggregations
    intent: Compute aggregations for rows
    question: How do I compute aggregations for the rows matching a query?
  phrasing_ops: 5
  slug: frontline-object-aggregations-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Export object data as XLSX or CSV
  name: Frontline Object export API
  phrasing_intents:
  - id: exportObjectXlsx
    intent: Export an object as XLSX
    question: How do I export a table object as an Excel file?
  - id: exportObjectCsv
    intent: Export an object as CSV
    question: Can I download a table object as a CSV file?
  phrasing_ops: 2
  slug: frontline-object-export-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage columns on an object
  name: Frontline Object fields API
  phrasing_intents:
  - id: listObjectFields
    intent: List the fields of an object
    question: What columns are defined on a custom object?
  - id: createObjectField
    intent: Add a column to a custom object
    question: How do I add a new field to a custom object?
  - id: updateObjectField
    intent: Update an object field
    question: How do I change the default value of an object field?
  - id: deleteObjectField
    intent: Delete a field from an object
    question: How do I remove a column from a custom object?
  - id: getObjectFieldFormulaDependencies
    intent: List fields a formula depends on
    question: Which other fields does a formula field depend on?
  - id: previewObjectFormula
    intent: Preview a formula on existing data
    question: How do I test a formula on my existing records before saving it?
  phrasing_ops: 6
  slug: frontline-object-fields-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Files attached to object rows
  name: Frontline Object files API
  phrasing_intents:
  - id: listObjectFiles
    intent: List files on an object row
    question: Which files are attached to a row in an object?
  - id: uploadObjectFiles
    intent: Upload files to an object row
    question: How do I attach files to a row in an object?
  - id: getObjectFile
    intent: Get file metadata for an object
    question: What metadata is stored for a file on an object?
  - id: deleteObjectFile
    intent: Delete a file from an object row
    question: How do I remove a file from an object row?
  - id: downloadObjectFile
    intent: Download a file from an object
    question: Can I download the binary content of a file on an object?
  phrasing_ops: 5
  slug: frontline-object-files-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage tag/select options on object fields
  name: Frontline Object options API
  phrasing_intents:
  - id: listObjectFieldOptions
    intent: List options on a select field
    question: What tags are defined on a select field?
  - id: createObjectFieldOption
    intent: Add an option to a select field
    question: How do I add a new tag to a select field?
  - id: updateObjectFieldOption
    intent: Rename, recolor or reorder a field option
    question: Can I change the color of an existing option?
  - id: deleteObjectFieldOption
    intent: Delete an option from a select field
    question: How do I remove a tag from a select field?
  phrasing_ops: 4
  slug: frontline-object-options-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Categorize records inside an object
  name: Frontline Object record types API
  phrasing_intents:
  - id: listObjectRecordTypes
    intent: List record types on an object
    question: What record types are defined on an object?
  - id: createObjectRecordType
    intent: Add a record type to an object
    question: How do I add a new record type to an object?
  - id: updateObjectRecordType
    intent: Update a record type on an object
    question: How do I rename a record type on an object?
  - id: deleteObjectRecordType
    intent: Delete a record type from an object
    question: How do I delete a record type from an object?
  - id: getObjectRecordTypeSecurity
    intent: Get record-level security for a record type
    question: What record-level security is set on a record type?
  - id: updateObjectRecordTypeSecurity
    intent: Update record-level security for a record type
    question: How do I turn on record-level security for a record type?
  phrasing_ops: 6
  slug: frontline-object-record-types-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Link and unlink records across objects
  name: Frontline Object relations API
  phrasing_intents:
  - id: listObjectRelations
    intent: List rows linked by a relation
    question: Which rows on the other side of a relation field point to this row?
  - id: findObjectByRelation
    intent: Find rows that link to a target
    question: Which rows on the source object point to a given target id through a relation?
  - id: linkObjectRelation
    intent: Link a row to a target via a relation
    question: How do I connect a row to another row through a relation field?
  - id: unlinkObjectRelation
    intent: Unlink a row from a target
    question: Can I break the link between two rows on a relation?
  phrasing_ops: 4
  slug: frontline-object-relations-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Read and write object records
  name: Frontline Object rows API
  phrasing_intents:
  - id: listObjectRows
    intent: List rows of an object
    question: How do I list the rows of a custom object?
  - id: createObjectRow
    intent: Create a row in an object
    question: How do I add a row to a custom object?
  - id: createObjectRowsBulk
    intent: Bulk-create rows in an object
    question: Can I create many object rows in one call?
  - id: getObjectRow
    intent: Get a row from an object
    question: How do I fetch one row by its id?
  - id: updateObjectRow
    intent: Update a row in an object
    question: How do I change the fields of an existing object row?
  - id: deleteObjectRow
    intent: Delete a row from an object
    question: How do I delete a row from a custom object?
  - id: countObjectRows
    intent: Count rows of an object
    question: How many rows match a filter in an object?
  phrasing_ops: 7
  slug: frontline-object-rows-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Tasks attached to object rows
  name: Frontline Object tasks API
  phrasing_intents:
  - id: listObjectTasks
    intent: List tasks on an object row
    question: Which tasks are attached to a row in an object?
  - id: createObjectTask
    intent: Add a task to an object row
    question: How do I add a todo task to a row in an object?
  - id: getObjectTask
    intent: Get a task on an object
    question: What is the content of a task on an object row?
  - id: updateObjectTask
    intent: Update a task on an object
    question: Can I change the due date of a task on an object row?
  - id: deleteObjectTask
    intent: Delete a task on an object
    question: How do I remove a task from an object row?
  - id: completeObjectTask
    intent: Mark a task on an object as complete
    question: How do I mark a task on an object row as done?
  - id: uncompleteObjectTask
    intent: Mark a completed task on an object as open
    question: Can I reopen a task on an object row that was already completed?
  phrasing_ops: 7
  slug: frontline-object-tasks-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Saved view configurations on an object
  name: Frontline Object views API
  phrasing_intents:
  - id: listObjectViews
    intent: List saved views on an object
    question: Which saved views are configured on an object?
  - id: createObjectView
    intent: Create a saved view on an object
    question: How do I save a new view of a list of records?
  - id: updateObjectView
    intent: Update a saved view
    question: Can I rename an existing saved view?
  - id: deleteObjectView
    intent: Delete a saved view
    question: How do I remove a saved view from an object?
  phrasing_ops: 4
  slug: frontline-object-views-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage CRM objects (standard and custom)
  name: Frontline Objects API
  phrasing_intents:
  - id: listObjects
    intent: List all objects in the account
    question: Which standard and custom objects exist in my account?
  - id: createObject
    intent: Create a custom object
    question: How do I create a custom object with its own fields?
  - id: getObject
    intent: Get an object's fields and record types
    question: What fields and record types does an object have?
  - id: updateObject
    intent: Update an object's display name or emoji
    question: Can I change the emoji or color of an existing object?
  - id: deleteObject
    intent: Delete a custom object
    question: How do I delete a custom object I no longer use?
  - id: getObjectSchema
    intent: Get an object's field schema
    question: What field types and formats does an object have?
  phrasing_ops: 6
  slug: frontline-objects-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manual activities (notes, calls, meetings, emails) attached to table rows
  name: Frontline Table activities API
  phrasing_intents:
  - id: listTableActivities
    intent: List activities on a row
    question: What notes, calls and meetings have been logged on a row?
  - id: createTableActivity
    intent: Log an activity on a row
    question: How do I log a note or call on a row?
  - id: getTableActivity
    intent: Get an activity
    question: How do I read one activity by id?
  - id: updateTableActivity
    intent: Update an activity
    question: How do I edit an activity's content?
  - id: deleteTableActivity
    intent: Delete an activity
    question: Can I delete a manually logged activity?
  phrasing_ops: 5
  slug: frontline-table-activities-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Per-view aggregations on tables
  name: Frontline Table aggregations API
  phrasing_intents:
  - id: listTableAggregations
    intent: List aggregations on a table view
    question: What aggregations are configured on a table view?
  - id: createTableAggregation
    intent: Add an aggregation to a table view
    question: How do I add a sum or count aggregation to a table view?
  - id: updateTableAggregation
    intent: Change an aggregation's operation
    question: Can I change an existing aggregation to a different operation?
  - id: deleteTableAggregation
    intent: Remove an aggregation from a table view
    question: How do I remove an aggregation from a table view?
  - id: computeTableAggregations
    intent: Compute aggregations for a query
    question: How do I compute aggregations for rows matching a query?
  phrasing_ops: 5
  slug: frontline-table-aggregations-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Export table data as XLSX or CSV
  name: Frontline Table export API
  phrasing_intents:
  - id: exportTableXlsx
    intent: Export a table as XLSX
    question: How do I download a table's rows as an Excel file?
  - id: exportTableCsv
    intent: Export a table as CSV
    question: Can I export a table's rows as CSV?
  phrasing_ops: 2
  slug: frontline-table-export-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage columns on a table
  name: Frontline Table fields API
  phrasing_intents:
  - id: listTableFields
    intent: List the columns of a table
    question: Which fields are defined on a table?
  - id: createTableField
    intent: Add a column to a table
    question: How do I add a column to a table in Frontline?
  - id: updateTableField
    intent: Update a table column's metadata or defaults
    question: Can I change the default value of an existing column?
  - id: deleteTableField
    intent: Delete a column from a table
    question: How do I remove a column from a table?
  - id: getTableFieldFormulaDependencies
    intent: List what a formula field depends on
    question: What other fields does a formula field reference?
  - id: previewTableFormula
    intent: Preview a formula on existing table rows
    question: Can I test a formula on my existing data before saving it?
  phrasing_ops: 6
  slug: frontline-table-fields-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Files attached to table rows
  name: Frontline Table files API
  phrasing_intents:
  - id: listTableFiles
    intent: List files attached to a row
    question: Which files are attached to a specific row in a table?
  - id: uploadTableFiles
    intent: Upload files to a row
    question: How do I attach files to a row in a table?
  - id: getTableFile
    intent: Get a file's metadata
    question: What metadata is stored for a file on a row?
  - id: deleteTableFile
    intent: Delete a file from a row
    question: How do I remove a file from a row?
  - id: downloadTableFile
    intent: Download a file from a row
    question: How do I download the content of a file on a row?
  phrasing_ops: 5
  slug: frontline-table-files-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage tag/select options on table fields
  name: Frontline Table options API
  phrasing_intents:
  - id: listTableFieldOptions
    intent: List options on a select field
    question: What tags are defined on a select or tags field?
  - id: createTableFieldOption
    intent: Add an option to a select field
    question: How do I add a new tag to a select field?
  - id: updateTableFieldOption
    intent: Rename, recolor or reorder a select option
    question: Can I change the color of an option in a select field?
  - id: deleteTableFieldOption
    intent: Delete an option from a select field
    question: Can I remove an option from a select field?
  phrasing_ops: 4
  slug: frontline-table-options-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Read and write table rows
  name: Frontline Table rows API
  phrasing_intents:
  - id: listTableRows
    intent: List rows in a table
    question: How do I list the rows in a table?
  - id: createTableRow
    intent: Create a row in a table
    question: How do I add a single row to a table?
  - id: createTableRowsBulk
    intent: Bulk-create rows in a table
    question: How do I add many rows to a table at once?
  - id: getTableRow
    intent: Get a row from a table
    question: How do I fetch one row from a table by id?
  - id: updateTableRow
    intent: Update a row in a table
    question: How do I change the values of an existing table row?
  - id: deleteTableRow
    intent: Delete a row from a table
    question: How do I delete a row from a table?
  - id: countTableRows
    intent: Count rows in a table
    question: How many rows match a query in a table?
  phrasing_ops: 7
  slug: frontline-table-rows-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Tasks attached to table rows
  name: Frontline Table tasks API
  phrasing_intents:
  - id: listTableTasks
    intent: List tasks on a table row
    question: What tasks are attached to a particular row in a table?
  - id: createTableTask
    intent: Attach a task to a table row
    question: How do I add a new task to a row in a table?
  - id: getTableTask
    intent: Get a task by id
    question: What content and due date does a specific task have?
  - id: updateTableTask
    intent: Update a task's content, due date or assignees
    question: Can I change the due date or assignees of an existing task?
  - id: deleteTableTask
    intent: Delete a task
    question: How do I remove a task from a table row?
  - id: completeTableTask
    intent: Mark a task as completed
    question: How do I mark a task as done?
  - id: uncompleteTableTask
    intent: Reopen a completed task
    question: How do I reopen a task I already marked complete?
  phrasing_ops: 7
  slug: frontline-table-tasks-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage spreadsheet-style tables
  name: Frontline Tables API
  phrasing_intents:
  - id: listTables
    intent: List all tables in the account
    question: Which tables exist in my account?
  - id: createTable
    intent: Create a table
    question: How do I create a new table with columns?
  - id: getTable
    intent: Get a table with its fields and views
    question: What fields and views does a table have?
  - id: updateTable
    intent: Update a table's display name, emoji or description
    question: Can I change a table's emoji or description?
  - id: deleteTable
    intent: Delete a table
    question: How do I delete a table?
  - id: getTableSchema
    intent: Get a table's field schema
    question: What field types and formats does a table have?
  phrasing_ops: 6
  slug: frontline-tables-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage variables scoped to an automation workflow
  name: Frontline Workflow Variables API
  phrasing_intents:
  - id: listWorkflowVariables
    intent: List a workflow's variables
    question: Which variables are defined in my workflow?
  - id: createWorkflowVariable
    intent: Create a workflow variable
    question: How do I add a new variable to an automation workflow?
  - id: listAllWorkflowVariables
    intent: List all workflow variables including defaults
    question: What are all the variables in a workflow, including the defaults?
  - id: checkWorkflowVariableName
    intent: Check if a variable name exists in a workflow
    question: Is a variable name already taken in my workflow?
  - id: getWorkflowVariable
    intent: Get a workflow variable
    question: How do I look up one variable in a workflow?
  - id: updateWorkflowVariable
    intent: Update a workflow variable
    question: How do I change the pattern of an existing workflow variable?
  - id: deleteWorkflowVariable
    intent: Delete a workflow variable
    question: How do I remove a variable from a workflow?
  phrasing_ops: 7
  slug: frontline-workflow-variables-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: View and manage your workflows across your account
  name: Frontline Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List automation workflows
    question: Which automation workflows exist in my account?
  - id: createWorkflow
    intent: Create an automation workflow
    question: How do I create a new automation workflow?
  - id: getWorkflow
    intent: Get a workflow's metadata
    question: What is the status and description of a workflow?
  - id: updateWorkflow
    intent: Update a workflow's metadata or status
    question: How do I rename a workflow or change its status?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete an automation workflow?
  - id: getWorkflowGraph
    intent: Get a workflow's graph nodes and edges
    question: What does the workflow graph look like with its nodes and edges?
  - id: runWorkflow
    intent: Trigger a scheduled workflow run
    question: How do I manually trigger a scheduled workflow?
  - id: createWorkflowNode
    intent: Add a node to a workflow graph
    question: How do I add a node to an automation workflow?
  phrasing_ops: 16
  slug: frontline-workflows-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: View connected channel integrations (WhatsApp, Instagram, Messenger) and bind numbers/accounts/pages to agents
  name: Frontline Agent Channels API
  phrasing_intents:
  - id: listChannels
    intent: List connected WhatsApp, Instagram and Messenger channels
    question: Which WhatsApp Business numbers and Instagram accounts are connected to my account?
  - id: getChannelWhatsappFlowDefinition
    intent: Download a WhatsApp flow definition
    question: How do I download the flow.json definition for a WhatsApp flow?
  - id: listChannelWhatsappTemplates
    intent: List approved WhatsApp message templates
    question: Which WhatsApp message templates have been approved for my WhatsApp Business number?
  - id: getWhatsAppNumberBusinessInfo
    intent: Get a WhatsApp number's business profile
    question: What about, address and websites are on the WhatsApp Business profile of a number?
  - id: updateWhatsAppNumber
    intent: Set WhatsApp profile details or bind to an agent
    question: How do I set a WhatsApp number's business profile?
  - id: registerWhatsAppNumber
    intent: Register a WhatsApp number with Meta
    question: How do I register a connected WhatsApp number with Meta?
  - id: disconnectWhatsAppNumber
    intent: Disconnect a WhatsApp number from an integration
    question: How do I disconnect a WhatsApp number from its integration?
  - id: assignInstagramAccount
    intent: Assign an Instagram account to an agent
    question: How do I bind an Instagram account to an agent?
  phrasing_ops: 9
  slug: frontline-agent-channels-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage reusable instruction sets assigned to agents
  name: Frontline Agent Playbooks API
  phrasing_intents:
  - id: listAgentPlaybooks
    intent: List reusable agent playbooks
    question: Which reusable agent playbooks can I see?
  - id: createAgentPlaybook
    intent: Create a reusable agent playbook
    question: How do I create a reusable playbook of instructions for my agents?
  - id: getAgentPlaybook
    intent: Get an agent playbook
    question: What instructions and tools are in a specific agent playbook?
  - id: updateAgentPlaybook
    intent: Update an agent playbook
    question: Can I change the instructions in an existing agent playbook?
  - id: deleteAgentPlaybook
    intent: Delete an agent playbook
    question: How do I delete an agent playbook I no longer use?
  - id: listAssignedAgentPlaybooks
    intent: List playbooks assigned to an agent
    question: Which playbooks are assigned to a given agent?
  - id: assignAgentPlaybooks
    intent: Set the playbooks assigned to an agent
    question: How do I replace all the playbooks an agent uses?
  phrasing_ops: 7
  slug: frontline-agent-playbooks-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage custom tools — reusable HTTP/API-call integrations the account creates and assigns to agents, flows, and workflows. Distinct from built-in system tools and connected-integration (MCP) tools.
  name: Frontline Custom Tools API
  phrasing_intents:
  - id: listTools
    intent: List custom API call tools
    question: Which API call tools have I created?
  - id: createTool
    intent: Create a custom API call tool
    question: How do I create a new API call tool?
  - id: getTool
    intent: Get a custom tool's details
    question: What URL and method does a particular custom tool use?
  - id: updateTool
    intent: Update a custom tool
    question: Can I change the URL or method of an existing custom tool?
  - id: deleteTool
    intent: Delete a custom tool
    question: How do I remove a custom API call tool?
  - id: testTool
    intent: Test a custom tool with sample values
    question: Can I run a custom tool against sample arguments before using it?
  phrasing_ops: 6
  slug: frontline-custom-tools-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: 'Builder reference data sourced live from backend constants: valid icons, colors, and formats for objects/tables/fields, plus the workflow/flow node-type catalog. Use these instead of hard-coding allow'
  name: Frontline Guidance API
  phrasing_intents:
  - id: getVisualOptions
    intent: List valid icons and colors
    question: Which icon keys and colors can I use when creating objects or tables?
  - id: getFieldGuidance
    intent: Get field type reference
    question: What metadata does each field type expect, like currency or decimals?
  - id: listNodeTypes
    intent: List workflow node types
    question: Which node types can I use in an agent flow versus an automation workflow?
  - id: getNodeGuidance
    intent: Get configuration guidance for a node type
    question: What configuration guidance is published for a given node type?
  phrasing_ops: 4
  slug: frontline-guidance-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Resolve resource IDs (spreadsheets, docs, drive folders, Asana projects, Salesforce SObjects, Gmail labels, Outlook folders/calendars) needed to configure event triggers. Requires a USER API key.
  name: Frontline Integration Resources API
  phrasing_intents:
  - id: listGmailLabelResources
    intent: List Gmail labels for trigger configs
    question: Which Gmail labels can I use as a trigger config label?
  - id: listGoogleSpreadsheetResources
    intent: List Google Sheets spreadsheets for triggers
    question: Which Google Sheets spreadsheets can I use as a trigger config spreadsheet?
  - id: listGoogleSpreadsheetSheetResources
    intent: List sheets in a Google Sheet
    question: What sheets (tabs) are in a particular Google Sheet?
  - id: listGoogleDocumentResources
    intent: List Google Docs documents for triggers
    question: Which Google Docs documents can I use as a trigger config document?
  - id: listGoogleSharedDriveResources
    intent: List Google Drive shared drives for triggers
    question: Which Google Drive shared drives can I use as a trigger config drive?
  - id: listGoogleDriveFolderResources
    intent: List Google Drive folders for triggers
    question: Which Google Drive folders can I use as a trigger config folder?
  - id: listAsanaWorkspaceResources
    intent: List Asana workspaces for triggers
    question: Which Asana workspaces can I use as a trigger config workspace?
  - id: listAsanaProjectResources
    intent: List Asana projects in a workspace
    question: What Asana projects exist in a given workspace?
  phrasing_ops: 14
  slug: frontline-integration-resources-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: Manage knowledge bases, their sources (URLs, website crawls), search, and agent assignment
  name: Frontline Knowledge Bases API
  phrasing_intents:
  - id: listKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases exist in my account?
  - id: createKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a new knowledge base for my team?
  - id: getKnowledgeBase
    intent: Get a knowledge base
    question: What is the name and description of a knowledge base?
  - id: updateKnowledgeBase
    intent: Rename or redescribe a knowledge base
    question: Can I rename an existing knowledge base?
  - id: deleteKnowledgeBase
    intent: Delete a knowledge base and its sources
    question: How do I delete a knowledge base I no longer use?
  - id: searchKnowledgeBase
    intent: Semantic search a knowledge base
    question: Can I ask a question against a knowledge base and get matching chunks back?
  - id: listKnowledgeSources
    intent: List sources in a knowledge base
    question: Which files and URLs are in a knowledge base?
  - id: removeKnowledgeSources
    intent: Remove URLs or web pages from a knowledge base
    question: How do I remove specific URLs from a knowledge base?
  phrasing_ops: 16
  slug: frontline-knowledge-bases-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: 'User tasks — the account ''To-dos'' inbox: create, list, update, complete, and delete tasks, optionally linked to an object record. Distinct from object-row tasks (Object tasks) and from Max tasks.'
  name: Frontline User Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List user tasks
    question: What to-do items are assigned to me?
  - id: createTask
    intent: Create a user task
    question: How do I create a to-do item for a teammate?
  - id: getTask
    intent: Get a user task
    question: What are the details of one user task?
  - id: updateTask
    intent: Update a user task
    question: How do I change the due date of a to-do?
  - id: deleteTask
    intent: Delete a user task
    question: How do I permanently remove a to-do item?
  - id: completeTask
    intent: Mark a user task as completed
    question: How do I mark a to-do as done?
  - id: uncompleteTask
    intent: Uncomplete a user task
    question: How do I undo marking a to-do as completed?
  phrasing_ops: 7
  slug: frontline-user-tasks-api
- baseURL: https://prod-api.getfrontline.ai/public/v1
  baseurl_source: declared
  description: List account users to resolve IDs for relations and assignment
  name: Frontline Users API
  phrasing_intents:
  - id: listUsers
    intent: List the users in my account
    question: Which users are in my account?
  phrasing_ops: 1
  slug: frontline-users-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: Create and manage campaign audiences
  name: Frontline Audiences API
  phrasing_intents:
  - id: listAudienceDrafts
    intent: List my audience drafts
    question: Which audience drafts have I started but not published yet?
  - id: createAudienceDraft
    intent: Create an audience draft
    question: How do I start building a new audience before publishing it?
  - id: getAudienceDraft
    intent: Get an audience draft
    question: What record types and queries does a specific audience draft contain?
  - id: updateAudienceDraft
    intent: Update an audience draft
    question: Can I change the record types or queries in an audience draft?
  - id: discardAudienceDraft
    intent: Discard an audience draft
    question: How do I throw away an audience draft I no longer need?
  - id: createAudienceDraftImportBatch
    intent: Start a streaming CSV import into an audience draft
    question: How do I begin streaming CSV files into an audience draft?
  - id: downloadAudienceImportErrors
    intent: Download rejected rows from an audience import
    question: Which rows failed when I imported into an audience?
  - id: uploadAudienceDraftImportFile
    intent: Stream a CSV file into an audience draft import
    question: How do I stream a CSV file into an audience draft import batch?
  phrasing_ops: 23
  slug: frontline-audiences-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: Create, deliver, and report on campaigns
  name: Frontline Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List campaigns
    question: Which campaigns are running or paused right now?
  - id: createCampaign
    intent: Create a campaign draft
    question: How do I draft a new campaign before sending it?
  - id: getCampaignOverview
    intent: Get campaign overview
    question: What is the overall campaign performance overview?
  - id: preflightTransientCampaign
    intent: Preflight a draft campaign
    question: Can I check a campaign draft for errors before saving it?
  - id: previewCampaignContent
    intent: Preview personalized campaign content
    question: How do I see how personalized campaign content will look?
  - id: getCampaign
    intent: Get a campaign
    question: What are the settings of a specific campaign?
  - id: updateCampaign
    intent: Update a campaign draft
    question: How do I change the subject or content of a campaign draft?
  - id: preflightCampaign
    intent: Preflight a saved campaign draft
    question: Can I check a saved campaign draft for errors before submitting it?
  phrasing_ops: 22
  slug: frontline-campaigns-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: Account-wide defaults for how email, WhatsApp, calendar, and meetings turn activity into CRM records — contact auto-creation, People linking, record assignment, and whether each is a default users may
  name: Frontline Data & Sync API
  phrasing_intents:
  - id: getAccountEmailSettings
    intent: Get the account email sync settings
    question: How do I see whether contacts seen in email are created automatically?
  - id: getAccountWhatsAppSettings
    intent: Get the account WhatsApp sync settings
    question: How do I see which WhatsApp chats are in scope for personal WhatsApp sync?
  - id: getAccountCalendarSettings
    intent: Get the account calendar settings
    question: How do I see whether calendar attendees become contacts?
  - id: getAccountMeetingSettings
    intent: Get the account meeting settings
    question: How long are meeting recordings and transcripts kept?
  phrasing_ops: 4
  slug: frontline-data-sync-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: 'Account-scoped email templates: reusable, versioned content that a Sequence Send Email node references by id and any other feature can send standalone'
  name: Frontline Email Templates API
  phrasing_intents:
  - id: listEmailTemplates
    intent: List email templates
    question: Which email templates are available for my account?
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I create a new email template from a TipTap document?
  - id: listEmailTemplateVariables
    intent: List email template variables
    question: Which Person and User variables can an email template reference?
  - id: getEmailTemplate
    intent: Get an email template
    question: How do I fetch one email template by ID?
  - id: updateEmailTemplate
    intent: Replace an email template's content
    question: How do I overwrite an email template's full content?
  - id: patchEmailTemplate
    intent: Apply focused changes to an email template
    question: Can I change just the subject of an email template without resending the whole body?
  - id: previewEmailTemplatePatch
    intent: Preview a template patch without saving
    question: Can I see how a patch would change a template before applying it?
  - id: duplicateEmailTemplate
    intent: Duplicate an email template
    question: How do I copy an existing email template?
  phrasing_ops: 11
  slug: frontline-email-templates-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: 'The calling user''s own connected accounts — called ''my connectors'' in the app, and `integrations` in these URLs. Read-only: list and inspect connection health and enabled tools. Connecting, disconnect'
  name: Frontline Max Connectors API
  phrasing_intents:
  - id: listMaxIntegrations
    intent: List my personal Max connectors
    question: Which mailboxes and calendars have I connected to Max?
  - id: getMaxIntegration
    intent: Get one personal Max integration
    question: Is a specific personal integration still connected?
  phrasing_ops: 2
  slug: frontline-max-connectors-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: Chat with Max and manage the resulting conversation threads for the calling user
  name: Frontline Max Conversations API
  phrasing_intents:
  - id: listMaxConversations
    intent: List my chats with Max
    question: Which conversations have I had with Max?
  - id: sendMaxMessage
    intent: Ask Max a question
    question: How do I ask Max to write a plan for me?
  - id: getMaxConversation
    intent: Get a Max conversation
    question: What did Max say in a particular conversation?
  phrasing_ops: 3
  slug: frontline-max-conversations-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: 'The calling user''s notetaker meetings: recordings, transcripts, AI notes, action items, folders, and note templates'
  name: Frontline Max Meetings API
  phrasing_intents:
  - id: listMaxMeetings
    intent: List my tracked meetings
    question: Which meetings have I manually tracked?
  - id: createMaxMeeting
    intent: Track a meeting not on my calendar
    question: How do I log a call that wasn't on my calendar?
  - id: searchMaxMeetings
    intent: Search my meeting summaries
    question: What did we discuss in a past meeting?
  - id: getMyMeetingAnalytics
    intent: Get my meeting volume and duration
    question: How many meetings have I had this week?
  - id: listUpcomingMaxMeetings
    intent: List my upcoming meetings
    question: Which meetings do I have scheduled for tomorrow?
  - id: listPastMaxMeetings
    intent: List my finished meetings
    question: Which of my meetings have already finished?
  - id: quickStartMaxMeeting
    intent: Start the notetaker on a live call
    question: How do I get the notetaker into a call that's already happening?
  - id: getMaxMeeting
    intent: Get a meeting and its notes
    question: What did the AI note in a particular meeting?
  phrasing_ops: 33
  slug: frontline-max-meetings-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: Reusable instruction sets that steer how the calling user's Max handles recurring work
  name: Frontline Max Playbooks API
  phrasing_intents:
  - id: listMaxPlaybooks
    intent: List my Max playbooks
    question: Which reusable Max playbooks have I saved?
  - id: createMaxPlaybook
    intent: Create a Max playbook
    question: How do I make a reusable Max playbook for a task?
  - id: getMaxPlaybook
    intent: Get a Max playbook
    question: What instructions and assignment state does one Max playbook have?
  - id: updateMaxPlaybook
    intent: Update a Max playbook
    question: Can I change the instructions of an existing Max playbook?
  - id: deleteMaxPlaybook
    intent: Delete a Max playbook
    question: How do I permanently delete a Max playbook?
  - id: toggleMaxPlaybookAssignment
    intent: Assign or unassign a Max playbook
    question: How do I attach a playbook to my Max?
  phrasing_ops: 6
  slug: frontline-max-playbooks-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: Control whether Max reaches out unprompted, on which channel, how often, and within which hours
  name: Frontline Max Proactive API
  phrasing_intents:
  - id: getMaxProactiveSettings
    intent: Get Max's proactive settings
    question: When is Max allowed to reach out unprompted?
  phrasing_ops: 1
  slug: frontline-max-proactive-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: 'Configure the calling user''s Max assistant: overview, general behaviour, scheduling, knowledge base, and per-mailbox email'
  name: Frontline Max Settings API
  phrasing_intents:
  - id: getMaxOverviewSettings
    intent: Get the Max assistant's headline state
    question: Is Max enabled for me right now?
  - id: updateMaxOverviewSettings
    intent: Turn the Max assistant on or off
    question: How do I switch my Max assistant on or off?
  - id: getMaxAdvancedSettings
    intent: Get how Max speaks and behaves
    question: What language and personality does Max use?
  - id: updateMaxAdvancedSettings
    intent: Change how Max speaks and behaves
    question: How do I change Max's language or personality?
  - id: getMaxSchedulingSettings
    intent: Get Max's meeting-booking preferences
    question: What default meeting duration and buffers does Max use?
  - id: updateMaxSchedulingSettings
    intent: Update Max's meeting-booking preferences
    question: How do I change Max's meeting duration or working hours?
  - id: getMaxKnowledgeBaseSettings
    intent: Check whether Max uses my knowledge base
    question: Does Max consult my personal knowledge base?
  - id: updateMaxKnowledgeBaseSettings
    intent: Turn Max's knowledge base access on or off
    question: How do I stop Max from using my knowledge base?
  phrasing_ops: 10
  slug: frontline-max-settings-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: The calling user's Max automations — scheduled (cron) and event-triggered — plus their triggers and templates
  name: Frontline Max Tasks API
  phrasing_intents:
  - id: listMaxPeriodicTasks
    intent: List my Max automations
    question: Which scheduled and event automations have I set up in Max?
  - id: createMaxPeriodicTask
    intent: Create a Max automation
    question: How do I set up a Max automation that runs on a cron schedule?
  - id: listMaxPeriodicTaskTriggers
    intent: List available Max triggers
    question: Which integrations can I build an event automation on?
  - id: getMaxPeriodicTask
    intent: Get a Max automation
    question: What schedule or trigger does one of my Max tasks use?
  - id: updateMaxPeriodicTask
    intent: Update a Max automation
    question: How do I change the cron schedule of an existing Max task?
  - id: deleteMaxPeriodicTask
    intent: Delete a Max automation
    question: How do I permanently delete a Max automation?
  - id: runMaxPeriodicTask
    intent: Run a Max task now
    question: How do I test a new Max automation before its next cron run?
  phrasing_ops: 7
  slug: frontline-max-tasks-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: Meeting volume and duration across the whole account, broken down by day, platform, source, and user. Requires an OWNER or ADMIN.
  name: Frontline Meeting Analytics API
  phrasing_intents:
  - id: getAccountMeetingAnalytics
    intent: Get account meeting volume and duration
    question: How many meetings did my account have each day last month?
  phrasing_ops: 1
  slug: frontline-meeting-analytics-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: 'Build and run multi-step outbound sequences: graph, nodes, edges, enrollments, recipients, and analytics'
  name: Frontline Sequences API
  phrasing_intents:
  - id: listSequences
    intent: List sequences in an account
    question: Which sequences exist in my account?
  - id: createSequence
    intent: Create a draft sequence
    question: How do I create a new sequence with a Start node?
  - id: getSequence
    intent: Get a sequence
    question: What are the settings of a sequence?
  - id: updateSequence
    intent: Update a sequence's settings
    question: How do I change a sequence's name or timezone?
  - id: deleteSequence
    intent: Delete a sequence
    question: How do I delete a sequence?
  - id: publishSequence
    intent: Publish a sequence to live
    question: How do I publish a sequence so it starts sending?
  - id: getSequenceGraph
    intent: Get a sequence's workflow graph
    question: What does a sequence's workflow look like right now?
  - id: getSequenceVariableCatalog
    intent: List variables a sequence condition can reference
    question: Which variables can a sequence condition use?
  phrasing_ops: 30
  slug: frontline-sequences-api
- baseURL: https://prod-api.getfrontline.ai
  baseurl_source: declared
  description: 'The account''s shared connected accounts — called ''workspace connectors'' in the app, and `integrations` in these URLs. Read-only: list them, discover connectable toolkits, and inspect which tools each '
  name: Frontline Workspace Connectors API
  phrasing_intents:
  - id: listAccountIntegrations
    intent: List connected integrations
    question: Which MCP toolkits like Gmail, Slack or Salesforce are connected to my account?
  - id: listIntegrationToolkits
    intent: List connectable toolkit catalog
    question: What toolkits can I connect to my account, and what OAuth scopes do they need?
  - id: getAccountIntegration
    intent: Get an integration's details
    question: What is the status of one connected integration?
  - id: getAccountIntegrationTools
    intent: List an integration's tools
    question: Which tools are enabled on a connected integration, and which scopes does each need?
  phrasing_ops: 4
  slug: frontline-workspace-connectors-api
artifact_total: 120
collections:
- collection_type: open
  name: Public Account API
  slug: open-frontline-account-api
- collection_type: open
  name: Public Account Agent Builder API
  slug: open-frontline-agent-builder-api
- collection_type: open
  name: Public Account Agents API
  slug: open-frontline-agents-api
- collection_type: open
  name: Public Account AI Models API
  slug: open-frontline-ai-models-api
- collection_type: open
  name: Public Account Billing API
  slug: open-frontline-billing-api
- collection_type: open
  name: Public Account Flow Variables API
  slug: open-frontline-flow-variables-api
- collection_type: open
  name: Public Account Flows API
  slug: open-frontline-flows-api
- collection_type: open
  name: Public Account Incoming Webhooks API
  slug: open-frontline-incoming-webhooks-api
- collection_type: open
  name: Public Account Intents API
  slug: open-frontline-intents-api
- collection_type: open
  name: Public Account Object activities API
  slug: open-frontline-object-activities-api
- collection_type: open
  name: Public Account Object aggregations API
  slug: open-frontline-object-aggregations-api
- collection_type: open
  name: Public Account Object export API
  slug: open-frontline-object-export-api
- collection_type: open
  name: Public Account Object fields API
  slug: open-frontline-object-fields-api
- collection_type: open
  name: Public Account Object files API
  slug: open-frontline-object-files-api
- collection_type: open
  name: Public Account Object options API
  slug: open-frontline-object-options-api
- collection_type: open
  name: Public Account Object record types API
  slug: open-frontline-object-record-types-api
- collection_type: open
  name: Public Account Object relations API
  slug: open-frontline-object-relations-api
- collection_type: open
  name: Public Account Object rows API
  slug: open-frontline-object-rows-api
- collection_type: open
  name: Public Account Object tasks API
  slug: open-frontline-object-tasks-api
- collection_type: open
  name: Public Account Object views API
  slug: open-frontline-object-views-api
- collection_type: open
  name: Public Account Objects API
  slug: open-frontline-objects-api
- collection_type: open
  name: Public Account Table activities API
  slug: open-frontline-table-activities-api
- collection_type: open
  name: Public Account Table aggregations API
  slug: open-frontline-table-aggregations-api
- collection_type: open
  name: Public Account Table export API
  slug: open-frontline-table-export-api
- collection_type: open
  name: Public Account Table fields API
  slug: open-frontline-table-fields-api
- collection_type: open
  name: Public Account Table files API
  slug: open-frontline-table-files-api
- collection_type: open
  name: Public Account Table options API
  slug: open-frontline-table-options-api
- collection_type: open
  name: Public Account Table rows API
  slug: open-frontline-table-rows-api
- collection_type: open
  name: Public Account Table tasks API
  slug: open-frontline-table-tasks-api
- collection_type: open
  name: Public Account Tables API
  slug: open-frontline-tables-api
- collection_type: open
  name: Public Account Tools API
  slug: open-frontline-tools-api
- collection_type: open
  name: Public Account Workflow Variables API
  slug: open-frontline-workflow-variables-api
- collection_type: open
  name: Public Account Workflows API
  slug: open-frontline-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/frontline/capabilities/frontline-capability-edges.yml
  title: Frontline Business Capability Map
  type: CapabilityMap
  url: capabilities/frontline-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/frontline/authentication/frontline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frontline-authentication.yml
- group: design
  href: https://artifacts.apis.io/frontline/conventions/frontline-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frontline-conventions.yml
- group: design
  href: https://artifacts.apis.io/frontline/errors/frontline-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frontline-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/frontline/rate-limits/frontline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frontline-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/frontline/lifecycle/frontline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/frontline-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/frontline/conformance/frontline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontline-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getfrontline.ai/
- group: auth
  href: https://artifacts.apis.io/frontline/security/frontline-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frontline-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/frontline/security/frontline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontline-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/frontline/agentic-access/frontline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frontline-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/frontline/mcp/frontline-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/frontline-mcp.yml
- group: agent
  href: https://artifacts.apis.io/frontline/llms/frontline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontline-llms.txt
- group: design
  href: https://artifacts.apis.io/frontline/data-model/frontline-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frontline-data-model.yml
- group: other
  href: https://artifacts.apis.io/frontline/overlays/frontline-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/frontline-overlay.yaml
- group: build
  href: https://artifacts.apis.io/frontline/packages/frontline-packages.yml
  title: ''
  type: Packages
  url: packages/frontline-packages.yml
- group: build
  href: https://artifacts.apis.io/frontline/cli/frontline-cli.yml
  title: ''
  type: CLI
  url: cli/frontline-cli.yml
- group: agent
  href: https://artifacts.apis.io/frontline/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getfrontline.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://frontline-public-api.redocly.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getfrontline.ai/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getfrontline.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getfrontline.ai
- group: operate
  title: ''
  type: Support
  url: https://help.getfrontline.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getfrontline.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getfrontline.ai/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.getfrontline.ai/integrations
- group: commercial
  href: https://artifacts.apis.io/frontline/plans/frontline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frontline-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getfrontline.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.getfrontline.ai/blog
- group: company
  title: ''
  type: Website
  url: https://getfrontline.ai
- group: commercial
  href: https://artifacts.apis.io/frontline/terms/frontline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frontline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/frontline/privacy/frontline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/frontline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/frontline/compliance/frontline-compliance.yml
  title: ''
  type: Attestations
  url: compliance/frontline-compliance.yml
- group: other
  href: https://artifacts.apis.io/frontline/eligibility/frontline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/frontline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/frontline/ai-preferences/frontline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/frontline-ai-preferences.yml
created: '2026-07-17'
description: Frontline is an AI-native CRM platform that builds and maintains itself. It unifies customer context from WhatsApp, email, and meetings, ships AI agents (Max) that draft replies, proposals, follow-ups and meeting notes, and a Studio for building an AI workforce for sales and support. The Frontline Public API exposes agents, agent-builder flows, automation workflows, CRM objects and rows, tables, tools, intents, AI models, incoming webhooks, account, and billing over REST at https://prod-api.getfrontline.ai/public/v1, authenticated with GENERAL (account) and USER Bearer API keys. Backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Frontline Finops
  primary_unit: user/month · billed annually
  service_category: ''
  slug: frontline-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frontline.png
layout: provider
modified: '2026-08-14'
name: Frontline
nav: Providers
network: true
overview: 'Frontline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Account API, Agent Builder API, Agents API, and 51 more. Tagged areas include Company, CRM, AI Agents, Sales Automation, and Customer Service.


  The Frontline catalog on APIs.io includes 1 Spectral governance ruleset.


  Frontline''s developer surface includes authentication, CLI, documentation, API reference, getting-started guide, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Frontline Plans Pricing
  plan_count: 10
  slug: frontline-plans-pricing
- name: Frontline Price Estimates
  plan_count: 0
  slug: frontline-price-estimates
random_paper: 17
rate_limits:
- limit_count: 1
  name: Frontline Rate Limits
  slug: frontline-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Frontline API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 13
  slug: frontline-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 17.9
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.06
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 64.5
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 54
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frontline/frontline-2026-07-25T215237.png
security:
- kind: authentication
  name: Frontline Authentication
  slug: frontline-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Frontline Domain Security
  slug: frontline-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Frontline Trust Center
  slug: frontline-trust-center
  summary_line: SOC 2 Type 1
skill_count: 41
skills:
- name: agent-builder
  slug: agent-builder
- name: agent-channels
  slug: agent-channels
- name: agent-playbooks
  slug: agent-playbooks
- name: agents-chat
  slug: agents-chat
- name: aggregations
  slug: aggregations
- name: ai-models
  slug: ai-models
- name: auth-and-profiles
  slug: auth-and-profiles
- name: crm-objects
  slug: crm-objects
- name: crm-setup
  slug: crm-setup
- name: crud-operations
  slug: crud-operations
- name: custom-tools
  slug: custom-tools
- name: export-and-delete
  slug: export-and-delete
- name: files
  slug: files
- name: filter-and-query
  slug: filter-and-query
- name: flow-builder
  slug: flow-builder
- name: formulas
  slug: formulas
- name: frontline-agents
  slug: frontline-agents
- name: frontline-api
  slug: frontline-api
- name: frontline-billing
  slug: frontline-billing
- name: frontline-docs
  slug: frontline-docs
- name: frontline-internals
  slug: frontline-internals
- name: frontline-workflows
  slug: frontline-workflows
- name: incoming-webhooks
  slug: incoming-webhooks
- name: integrations
  slug: integrations
slug: frontline
tags:
- Company
- CRM
- AI Agents
- Sales Automation
- Customer Service
- Workflows
- Conversational AI
website: https://getfrontline.ai
---
