---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 240
  human_in_the_loop: 12
  name: Vertesia Agentic Access
  operation_count: 473
  slug: vertesiahq-agentic-access
  summary_line: 473 operations · 240 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Access Control Entry endpoints manage account-, project-, and app-level role assignments for users, groups, and API keys.
  name: Vertesia Access Control Entries API
  phrasing_intents:
  - id: ListProjectAccessControlEntries
    intent: List ACEs scoped to the current project
    question: Which access control entries apply to the project I am in?
  - id: ListAccessControlEntries
    intent: List all account and project ACEs
    question: What access control entries can I see across the whole account and project?
  - id: CreateAccessControlEntry
    intent: Create an access control entry
    question: How do I give a user or group access to a resource with a role?
  - id: GetAccessControlEntry
    intent: Retrieve an access control entry
    question: What role and principal does a specific ACE grant?
  - id: UpdateAccessControlEntry
    intent: Update an access control entry
    question: How do I change the role on an existing ACE?
  - id: DeleteAccessControlEntry
    intent: Delete an access control entry
    question: How do I revoke a user's access by removing an ACE?
  phrasing_ops: 6
  slug: vertesiahq-access-control-entries-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Account API from Vertesia — 2 operation(s) for account.
  name: Vertesia Account API
  phrasing_intents:
  - id: CreateAccountApiKey
    intent: Create an account API key
    question: How do I generate a new API key for my account?
  - id: ListAccountApiKeys
    intent: List my account API keys
    question: Which API keys have I created for my account?
  - id: GetAccountApiKey
    intent: Get an account API key
    question: What are the details of one account API key?
  - id: UpdateAccountApiKey
    intent: Enable or rename an account API key
    question: How do I disable an account API key I no longer use?
  - id: DeleteAccountApiKey
    intent: Delete an account API key
    question: How do I revoke an account API key?
  phrasing_ops: 5
  slug: vertesiahq-account-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Account endpoints manage the current account, account membership, invites, onboarding state, and account-scoped integrations.
  name: Vertesia Accounts API
  phrasing_intents:
  - id: GetCurrentAccount
    intent: View the current account
    question: Which account am I authenticated as?
  - id: UpdateCurrentAccount
    intent: Update the current account
    question: How do I change my account's name or email domains?
  - id: ListAccountProjects
    intent: List projects in the current account
    question: Which projects does my account have?
  - id: ListUserInvites
    intent: List invites addressed to the current user
    question: What invites have been sent to me personally?
  - id: CreateAccountInvite
    intent: Invite a user to the current project
    question: How do I invite a teammate to my project?
  - id: ListProjectInvites
    intent: List pending invites for the current project
    question: Who has been invited to the project I am in and hasn't joined yet?
  - id: ListAccountInvites
    intent: List pending account-wide invites
    question: Which invites across the whole account are still waiting to be accepted?
  - id: AcceptAccountInvite
    intent: Accept a pending account invite
    question: How do I accept an invite that was sent to me?
  phrasing_ops: 12
  slug: vertesiahq-accounts-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Agent runs are long-running conversational workflow executions with stable IDs, message streams, artifacts, child workflow inspection, lifecycle controls, and searchable metadata.
  name: Vertesia Agent Runs API
  phrasing_intents:
  - id: CreateAgentRun
    intent: Start an agent run
    question: How do I start a new agent run for a process?
  - id: ListAgentRuns
    intent: List agent runs
    question: Which agent runs have failed or are still running?
  - id: SearchAgentRuns
    intent: Search agent runs
    question: Can I search agent runs by full text across title, topic and content?
  - id: GetAgentRun
    intent: Get an agent run
    question: How do I retrieve the full details of one agent run?
  - id: TerminateAgentRun
    intent: Cancel an agent run
    question: How do I cancel a running agent run?
  - id: RestartAgentRun
    intent: Restart a stopped agent run
    question: Can I restart an agent run that stopped or failed?
  - id: ForkAgentRun
    intent: Fork an agent run
    question: How do I create a new agent run from an existing one?
  - id: SignalAgentRun
    intent: Send a signal to an agent run
    question: Can I send a named signal to an agent run?
  phrasing_ops: 28
  slug: vertesiahq-agent-runs-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: API Key endpoints manage project and account API credentials used to authenticate automation and external clients.
  name: Vertesia API Keys API
  phrasing_intents:
  - id: CreateApiKey
    intent: Create an API key
    question: How do I create a new API key for a service account?
  - id: ListApiKeys
    intent: List API keys in my project
    question: Which API keys exist for my project?
  - id: DeleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key by its ID?
  - id: UpdateApiKey
    intent: Update an API key's metadata
    question: How do I disable an API key without deleting it?
  - id: GetApiKey
    intent: Retrieve an API key's metadata
    question: What role and clearance does a given API key have?
  - id: GetApiKeyToken
    intent: Get a token derived from an API key
    question: How do I get an auth token from an API key value?
  phrasing_ops: 6
  slug: vertesiahq-api-keys-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: App endpoints manage app manifests, project installations, installation settings, and installation-scoped tool visibility.
  name: Vertesia Apps API
  phrasing_intents:
  - id: GetAppGithubConfiguration
    intent: Get the App Builder GitHub provider config
    question: What GitHub provider settings does my App Builder use?
  - id: StartAppGithubAuthorization
    intent: Start GitHub authorization for an App Builder source
    question: How do I connect GitHub to an App Builder source?
  - id: ExchangeAppGithubAuthorization
    intent: Exchange a GitHub authorization code
    question: How do I finish the GitHub authorization after the user approves?
  - id: ListAppGithubRepositories
    intent: List GitHub repositories for an installation
    question: Which GitHub repositories can my App Builder access?
  - id: GetAppGithubRepositorySetup
    intent: Inspect a GitHub repository branch
    question: What branches exist in a GitHub repository I verified?
  - id: GetAppInstanceAvailability
    intent: Check if more MCP app instances are enabled
    question: Are additional MCP app instances enabled for my project?
  - id: GetAppRepoTree
    intent: List files in an app's git repository
    question: What files are in my app's git repository?
  - id: GetAppRepoFile
    intent: Read a file from an app's git repository
    question: How do I read a single file from my app's git repository?
  phrasing_ops: 52
  slug: vertesiahq-apps-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Audit Trail endpoints expose account and project audit events for administrative review and investigation.
  name: Vertesia Audit Trail API
  phrasing_intents:
  - id: GetAuditUsage
    intent: Get usage trends for users, agents and content
    question: How many authenticated users and agents has my project used over time?
  - id: GetAuditAdoption
    intent: Measure authenticated user adoption
    question: What is the adoption rate of authenticated users in my project?
  - id: ListAuditTrailEvents
    intent: List audit trail events
    question: Who deleted a collection or changed a setting in my project?
  - id: AggregateAuditTrailEvents
    intent: Aggregate audit trail events
    question: How many actions did each user take in my project last month?
  phrasing_ops: 4
  slug: vertesiahq-audit-trail-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Bulk Operation endpoints create, update, delete, or retag many content objects in a single request.
  name: Vertesia Bulk Operations API
  phrasing_intents:
  - id: RunBulkContentOperation
    intent: Run a bulk operation on content objects
    question: How do I bulk create, update or delete several content objects at once?
  phrasing_ops: 1
  slug: vertesiahq-bulk-operations-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Collections organize content objects into searchable groups. Collections can be static or dynamic and can carry ACLs, child collections, and shared-property synchronization rules.
  name: Vertesia Collections API
  phrasing_intents:
  - id: SearchCollections
    intent: Search collections
    question: How do I search collections by name or type?
  - id: ComputeCollectionsFacets
    intent: Compute collection facets
    question: What type and status counts can I get for collections?
  - id: CreateCollection
    intent: Create a collection
    question: How do I create a collection that includes documents matching a MongoDB query?
  - id: GetCollection
    intent: Get a collection
    question: What type and status does a collection have?
  - id: UpdateCollection
    intent: Update a collection
    question: How do I change the query that defines a dynamic collection?
  - id: DeleteCollection
    intent: Delete a collection
    question: How do I delete a collection?
  - id: ListCollectionMembers
    intent: List members of a collection
    question: Which documents are in a collection?
  - id: UpdateCollectionMembers
    intent: Add or remove documents from a static collection
    question: How do I add documents to a static collection?
  phrasing_ops: 15
  slug: vertesiahq-collections-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Command endpoints control project embeddings, Elasticsearch indexing, and operational content maintenance flows such as synchronous migrations.
  name: Vertesia Commands API
  phrasing_intents:
  - id: GetEmbeddingCommandStatus
    intent: Check an indexing type's status
    question: Is an embedding type currently indexing?
  - id: EnableProjectEmbeddings
    intent: Enable an embedding type
    question: How do I turn on embeddings for an embedding type?
  - id: DisableProjectEmbeddings
    intent: Disable an embedding type
    question: How do I stop embeddings for an embedding type?
  - id: RecalculateProjectEmbeddings
    intent: Recalculate missing or outdated embeddings
    question: How do I fix missing or stale embeddings for an embedding type?
  - id: GetIndexingStatus
    intent: Check project indexing status
    question: Is Elasticsearch indexing turned on for my project?
  - id: EnableProjectIndexing
    intent: Enable Elasticsearch indexing
    question: How do I turn on Elasticsearch-backed indexing for my project?
  - id: DisableProjectIndexing
    intent: Disable Elasticsearch indexing
    question: How do I turn off Elasticsearch indexing for my project?
  - id: EnableIndexQueries
    intent: Enable index-based queries (deprecated)
    question: Is there still a separate call to enable index-based queries?
  phrasing_ops: 15
  slug: vertesiahq-commands-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Content object types define schema, layout, and metadata structure for content objects.
  name: Vertesia Content Object Types API
  phrasing_intents:
  - id: ListContentObjectTypeCatalog
    intent: List all content object types
    question: Which content object types are available across system, app and stored catalogs?
  - id: ListSystemContentObjectTypes
    intent: List built-in system content object types
    question: What built-in content object types does the system provide?
  - id: ListApplicationContentObjectTypes
    intent: List application-provided content object types
    question: Which content object types have been added by my applications?
  - id: ListStoredContentObjectTypes
    intent: List stored object types
    question: Which object types are defined in my project?
  - id: ResolveContentObjectTypeCatalogEntry
    intent: Look up a content object type by ID
    question: How do I get the layout and schema details for a content object type from the catalog?
  - id: ListContentObjectTypes
    intent: List content object types
    question: Which content object types exist in my project?
  - id: CreateContentObjectType
    intent: Create a content object type
    question: How do I define a new content object type with its own JSON Schema?
  - id: GetContentObjectTypeByName
    intent: Look up a content object type by name
    question: How do I find a content object type by its unique name?
  phrasing_ops: 11
  slug: vertesiahq-content-object-types-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Content Query API from Vertesia — 1 operation(s) for content query.
  name: Vertesia Content Query API
  phrasing_intents:
  - id: ExecuteContentQuery
    intent: Run a SQL, ES|QL or DSL query on content
    question: How do I run a SQL query against the project's Elasticsearch index?
  phrasing_ops: 1
  slug: vertesiahq-content-query-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Cost endpoints expose billing analytics, model pricing, and run-level metering for project and account usage.
  name: Vertesia Costs API
  phrasing_intents:
  - id: GetCostAnalytics
    intent: Compute aggregated cost analytics
    question: How much did my agent runs cost this month?
  - id: GetModelPrices
    intent: List model pricing
    question: What are the current list prices for the models I use?
  - id: GetRunPrice
    intent: Price a single run
    question: How much would a specific interaction run cost?
  - id: ExportCostData
    intent: Export raw audit events as CSV
    question: Can I download the raw billable audit events for a time range?
  phrasing_ops: 4
  slug: vertesiahq-costs-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Data endpoints manage versioned project data stores, SQL schema evolution, imports, snapshots, queries, and dashboards.
  name: Vertesia Data API
  phrasing_intents:
  - id: ListDataStores
    intent: List data stores in a project
    question: Which data stores are active in my current project?
  - id: CreateDataStore
    intent: Create a data store
    question: How do I create a new data store for my content?
  - id: GetDataStore
    intent: Get a data store
    question: What are the details of one data store?
  - id: DeleteDataStore
    intent: Delete a data store
    question: How do I archive a data store?
  - id: GetDataStoreSchema
    intent: Get a data store's schema
    question: What does the current schema of a data store look like?
  - id: UpdateDataStoreSchema
    intent: Update a data store's schema
    question: How do I add tables or relationships to a data store?
  - id: ListDataStoreSchemaHistory
    intent: List a data store's schema history
    question: What schema versions has a data store had?
  - id: ListDataStoreTables
    intent: List tables in a data store
    question: Which tables are in a data store?
  phrasing_ops: 35
  slug: vertesiahq-data-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Delegation Grants API from Vertesia — 4 operation(s) for delegation grants.
  name: Vertesia Delegation Grants API
  phrasing_intents:
  - id: CreateDelegationGrant
    intent: Authorize a scheduled execution
    question: How do I let a scheduled user run a workflow on my behalf?
  - id: ListDelegationGrants
    intent: List all delegation grants in a project
    question: Which users and bot accounts hold delegation grants across my project?
  - id: ListMyDelegationGrants
    intent: List grants acting as the current user
    question: Which delegation grants act as my own identity?
  - id: GetDelegationGrant
    intent: Retrieve a delegation grant
    question: How do I look up one delegation grant by its ID?
  - id: RevokeDelegationGrant
    intent: Revoke a standing delegation
    question: How do I stop a scheduled execution from running on my behalf?
  phrasing_ops: 5
  slug: vertesiahq-delegation-grants-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Email API from Vertesia — 4 operation(s) for email.
  name: Vertesia Email API
  phrasing_intents:
  - id: SendAgentEmail
    intent: Send an email from an agent workflow
    question: How does an agent send an email to a user?
  - id: CreateEmailRoute
    intent: Create an email reply route
    question: How do I set up a reply route so external services can send emails back to a workflow?
  - id: GetEmailRoute
    intent: Look up an email reply route
    question: What does a given reply route contain?
  - id: UpdateEmailRoute
    intent: Update an email reply route's threading data
    question: How do I change the threading subject on an existing reply route?
  - id: ForwardEmailToWorkflow
    intent: Forward an email reply to a workflow
    question: How does an external service forward an email reply back to a workflow?
  phrasing_ops: 5
  slug: vertesiahq-email-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Environments configure model providers, endpoints, credentials, enabled models, and provider-specific execution settings. Use these endpoints to list, create, update, inspect, and operate model enviro
  name: Vertesia Environments API
  phrasing_intents:
  - id: ListEnvironments
    intent: List environments
    question: Which environment IDs does my account have access to?
  - id: CreateEnvironment
    intent: Create an execution environment
    question: How do I add a new execution environment for a model provider?
  - id: GetRunBudgetCapability
    intent: Check run budget pricing for a model
    question: How much would a run cost on a particular model in my environment?
  - id: DeleteEnvironment
    intent: Delete an execution environment
    question: How do I remove an execution environment?
  - id: GetEnvironment
    intent: Retrieve an execution environment
    question: What provider and endpoint URL does a given environment use?
  - id: UpdateEnvironment
    intent: Update an execution environment
    question: How do I change the endpoint URL or allowed projects of an existing environment?
  - id: UpdateEnvironmentConfig
    intent: Merge configuration into an environment
    question: How do I add model enablement to an environment without clearing the rest of its config?
  - id: ListEnvironmentModels
    intent: List models available from an environment
    question: Which models does my execution environment provider offer?
  phrasing_ops: 13
  slug: vertesiahq-environments-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Event Ingest Channels API from Vertesia — 2 operation(s) for event ingest channels.
  name: Vertesia Event Ingest Channels API
  phrasing_intents:
  - id: ListEventIngestChannels
    intent: List all event ingest channels
    question: Which channels can events be ingested into?
  - id: CreateEventIngestChannel
    intent: Create an event ingest channel
    question: How do I set up a webhook to send external events into Vertesia?
  - id: GetEventIngestChannel
    intent: Get an event ingest channel
    question: What transform and signature settings does one of my event channels have?
  - id: UpdateEventIngestChannel
    intent: Update an event ingest channel
    question: How do I rotate the ingest token on an existing event channel?
  - id: DeleteEventIngestChannel
    intent: Delete an event ingest channel
    question: How do I remove an external event channel I no longer use?
  phrasing_ops: 5
  slug: vertesiahq-event-ingest-channels-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Event Subscriptions API from Vertesia — 2 operation(s) for event subscriptions.
  name: Vertesia Event Subscriptions API
  phrasing_intents:
  - id: ListEventSubscriptions
    intent: List event subscriptions in a project
    question: Which webhook subscriptions does my project have?
  - id: CreateEventSubscription
    intent: Subscribe to events
    question: How do I get a webhook sent to my endpoint whenever a workflow finishes?
  - id: GetEventSubscription
    intent: Get an event subscription
    question: What filter and target does a specific event subscription use?
  - id: UpdateEventSubscription
    intent: Update an event subscription
    question: Can I change the filter on an existing event subscription?
  - id: DeleteEventSubscription
    intent: Delete an event subscription
    question: What happens to queued deliveries when I delete an event subscription?
  phrasing_ops: 5
  slug: vertesiahq-event-subscriptions-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Events API from Vertesia — 4 operation(s) for events.
  name: Vertesia Events API
  phrasing_intents:
  - id: StreamEventDeliveries
    intent: Stream event delivery rows
    question: Which event deliveries failed to reach their outbox?
  - id: SearchEventDeliveries
    intent: Search event outbox deliveries
    question: Which deliveries failed for a given resource?
  - id: GetEventDeliveryQueueSummary
    intent: Summarize the event delivery backlog
    question: How many deliveries are waiting to be sent for each subscription?
  - id: CancelEventDeliveryIntents
    intent: Cancel queued event deliveries
    question: Can I cancel pending deliveries for a subscription?
  phrasing_ops: 4
  slug: vertesiahq-events-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: File endpoints manage project-scoped object storage, including signed upload and download URLs, metadata updates, copies, and deletes.
  name: Vertesia Files API
  phrasing_intents:
  - id: GetFileMetadata
    intent: Get metadata for a file
    question: How do I read the metadata of a file in my project?
  - id: SetFileMetadata
    intent: Set custom metadata on a file
    question: How do I attach custom metadata to a file?
  - id: EnsureProjectFileBucket
    intent: Create the project's storage bucket
    question: How do I set up a storage bucket for my project's files?
  - id: GetFileUploadUrl
    intent: Get a signed upload URL for a file
    question: How do I upload a file into the project bucket?
  - id: GetBulkFileUploadUrls
    intent: Get signed upload URLs for many files
    question: Can I get upload URLs for a whole batch of files at once?
  - id: ListProjectFiles
    intent: List files under a prefix
    question: Which files are stored under a given prefix in my project?
  - id: GetFileDownloadUrl
    intent: Get a signed download URL for a file
    question: How do I download a file from the project bucket?
  - id: CopyProjectFile
    intent: Copy a file within the project bucket
    question: How do I copy a file to a new location in my project?
  phrasing_ops: 9
  slug: vertesiahq-files-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Inference Profiles API from Vertesia — 3 operation(s) for inference profiles.
  name: Vertesia Inference Profiles API
  phrasing_intents:
  - id: ListInferenceProfiles
    intent: List all inference profiles
    question: Which inference profiles are configured for my Vertesia project?
  - id: CreateInferenceProfile
    intent: Create an inference profile
    question: How do I add a new model profile for interactions?
  - id: GetInferenceProfile
    intent: Get an inference profile
    question: What model and options does a given inference profile use?
  - id: UpdateInferenceProfile
    intent: Update an inference profile
    question: How do I change the model a profile uses?
  - id: DeleteInferenceProfile
    intent: Delete an inference profile
    question: How do I remove a model profile I no longer use?
  - id: GetInferenceProfileUsage
    intent: List assignments of an inference profile
    question: Which interactions are assigned to a given inference profile?
  phrasing_ops: 6
  slug: vertesiahq-inference-profiles-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The `/runs` endpoints manage interaction execution records. Every interaction execution, whether synchronous, asynchronous, conversation-based, streamed, or batch, creates a run that tracks its input,
  name: Vertesia Interaction Runs API
  phrasing_intents:
  - id: CreateRun
    intent: Run an interaction
    question: How do I execute an interaction and capture its output and token usage?
  - id: ListRuns
    intent: List execution runs
    question: Which interactions were run in my project recently?
  - id: SearchRuns
    intent: Search interaction runs
    question: How do I find runs that failed on a specific interaction?
  - id: GetRun
    intent: Get an execution run
    question: What output, status and token usage did a specific run produce?
  - id: UpdateRun
    intent: Update a run's metadata
    question: Can I change the status or tags on a run after it has finished?
  - id: DeleteRun
    intent: Delete an execution run
    question: How do I delete a run from my project?
  - id: StreamRun
    intent: Stream an existing run's chunks
    question: Can I watch an existing run's chunks and completion events in real time?
  phrasing_ops: 7
  slug: vertesiahq-interaction-runs-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Interactions define executable GenAI tasks. Use these endpoints to create drafts, inspect and update definitions, publish immutable versions, fork interactions, resolve executable environment and mode
  name: Vertesia Interactions API
  phrasing_intents:
  - id: GetInteractionConfiguration
    intent: Get a saved code interaction configuration
    question: What inference profile and budget does a saved interaction configuration use?
  - id: UpdateInteractionConfiguration
    intent: Create or update a code interaction configuration
    question: How do I set the inference profile on a saved interaction configuration?
  - id: DeleteInteractionConfiguration
    intent: Remove a saved interaction configuration
    question: Can I delete a saved interaction configuration I no longer need?
  - id: ListSystemInteractions
    intent: List in-code system interactions
    question: Which system interactions are built into Vertesia?
  - id: ListAppInteractions
    intent: List an app's in-code interactions
    question: What interactions does a specific app provide?
  - id: ListAllAppInteractions
    intent: List in-code interactions for my apps
    question: Which interactions are defined inside apps assigned to me?
  - id: ListStoredCatalogInteractions
    intent: List stored project interactions
    question: Which stored interactions are published and which are drafts?
  - id: ResolveCatalogInteraction
    intent: Resolve an in-code interaction by ID
    question: What model and environment would an in-code interaction run with?
  phrasing_ops: 33
  slug: vertesiahq-interactions-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The OAuth API from Vertesia — 2 operation(s) for oauth.
  name: Vertesia OAuth API
  phrasing_intents:
  - id: GetOAuthGrantableProjects
    intent: List projects an OAuth request can grant access to
    question: Which projects can an OAuth request be granted for?
  - id: LoginOAuthAuthorizationRequest
    intent: Complete the login for an OAuth request
    question: How do I finish the login step of an OAuth request with an ID token?
  phrasing_ops: 2
  slug: vertesiahq-oauth-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: OAuth Client endpoints manage clients registered against the built-in OAuth server.
  name: Vertesia OAuth Clients API
  phrasing_intents:
  - id: ListOAuthClients
    intent: List registered OAuth clients
    question: Which OAuth clients are registered with the Vertesia OAuth server?
  - id: CreateOAuthClient
    intent: Create an OAuth client
    question: How do I register a new OAuth client for my application?
  - id: GetOAuthClientScopeMetadata
    intent: Get supported OAuth scopes for clients
    question: What OAuth scopes can an OAuth client be configured with?
  - id: GetOAuthClient
    intent: Retrieve an OAuth client
    question: How do I look up one OAuth client by its ID?
  - id: UpdateOAuthClient
    intent: Update an OAuth client
    question: How do I rotate the client secret of an existing OAuth client?
  - id: DeleteOAuthClient
    intent: Delete an OAuth client
    question: How do I delete an OAuth client and its authorization artifacts?
  phrasing_ops: 6
  slug: vertesiahq-oauth-clients-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: OAuth Grant endpoints list granted OAuth access, inspect grant details, and revoke one or more OAuth grants.
  name: Vertesia OAuth Grants API
  phrasing_intents:
  - id: ListOAuthGrants
    intent: List OAuth grants
    question: Which OAuth grants have been issued to a user or client?
  - id: GetOAuthGrant
    intent: Retrieve an OAuth grant
    question: How do I look up one OAuth grant by its ID?
  - id: RevokeOAuthGrant
    intent: Revoke an OAuth grant
    question: How do I revoke a single OAuth grant and its refresh tokens?
  - id: BulkRevokeOAuthGrants
    intent: Revoke many OAuth grants at once
    question: Can I revoke a batch of OAuth grants by user or client?
  phrasing_ops: 4
  slug: vertesiahq-oauth-grants-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: OAuth Provider endpoints manage project-scoped OAuth providers and the associated authorization flows and token lifecycle.
  name: Vertesia OAuth Providers API
  phrasing_intents:
  - id: ListOAuthProviders
    intent: List OAuth providers in the project
    question: Which OAuth providers are configured for my Vertesia project?
  - id: CreateOAuthProvider
    intent: Create an OAuth provider
    question: How do I add a new OAuth provider so users can log in with it?
  - id: GetOAuthProvider
    intent: Get an OAuth provider
    question: What client ID and scopes does a particular OAuth provider use?
  - id: UpdateOAuthProvider
    intent: Update an OAuth provider
    question: How do I change the scopes an existing OAuth provider requests?
  - id: DeleteOAuthProvider
    intent: Delete an OAuth provider
    question: How do I remove an OAuth provider and its stored tokens?
  - id: AuthorizeOAuthProvider
    intent: Start the OAuth login flow for a provider
    question: How do I start the OAuth 2.0 authorization flow for a provider?
  - id: ExchangeOAuthProviderCode
    intent: Exchange an OAuth authorization code for tokens
    question: How do I turn an OAuth authorization code into tokens?
  - id: GetOAuthProviderStatus
    intent: Check the OAuth login status of a provider
    question: Is the current user connected to an OAuth provider?
  phrasing_ops: 11
  slug: vertesiahq-oauth-providers-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Content objects represent documents, files, images, and extracted data stored in Vertesia Content. Use these endpoints to search and retrieve content records for downstream processing and retrieval wo
  name: Vertesia Objects API
  phrasing_intents:
  - id: CreateObjectUploadUrl
    intent: Create a signed upload URL for a file
    question: How do I get a temporary upload link for a file before I store it?
  - id: CreateObjectDownloadUrl
    intent: Create a signed download URL for a stored file
    question: How do I share a file I already stored with someone?
  - id: ComputeObjectsFacets
    intent: Compute aggregation buckets for content object filters
    question: How many content objects match a given filter?
  - id: StartContentObjectsExport
    intent: Start a bulk export of content objects
    question: How do I export all the content objects in a project?
  - id: ListContentObjectExports
    intent: List content object export artifacts
    question: Which export artifacts are sitting in my project bucket right now?
  - id: DeleteContentObjectExport
    intent: Delete a bulk content object export
    question: How do I clean up an old content object export?
  - id: GetContentObjectExportDownloadUrl
    intent: Create a download URL for an export file
    question: How do I download a data file from a content object export?
  - id: GetContentObjectsExportStatus
    intent: Check a bulk content object export workflow
    question: Has my bulk content object export finished?
  phrasing_ops: 29
  slug: vertesiahq-objects-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The OIDC Federation API from Vertesia — 2 operation(s) for oidc federation.
  name: Vertesia OIDC Federation API
  phrasing_intents:
  - id: ListOidcFederationConnections
    intent: List all OIDC federation connections
    question: Which OIDC federation connections are configured for identity federation in my account?
  - id: CreateOidcFederationConnection
    intent: Create an OIDC federation connection
    question: How do I federate my GitHub or GitLab identity provider with Vertesia?
  - id: GetOidcFederationConnection
    intent: Get one OIDC federation connection
    question: What are the settings of a specific OIDC federation connection?
  - id: UpdateOidcFederationConnection
    intent: Replace an OIDC federation trust policy
    question: How do I change the issuer or allowed audiences on an existing OIDC federation connection?
  - id: DeleteOidcFederationConnection
    intent: Delete an OIDC federation connection
    question: How do I remove an OIDC federation connection?
  phrasing_ops: 5
  slug: vertesiahq-oidc-federation-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Pending Asks API from Vertesia — 3 operation(s) for pending asks.
  name: Vertesia Pending Asks API
  phrasing_intents:
  - id: RegisterPendingAsk
    intent: Register a pending agent question
    question: How does an agent ask a user a question that stays pending?
  - id: ListPendingAsks
    intent: List pending agent questions
    question: Which agent questions are still waiting for a user response in my project?
  - id: ResolvePendingAsk
    intent: Answer a pending agent question
    question: How do I give a user's answer to a pending agent question?
  - id: GetPendingAsk
    intent: Get a pending agent question
    question: What does a specific pending agent question ask?
  phrasing_ops: 4
  slug: vertesiahq-pending-asks-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Process endpoints manage versioned process definitions, revisions, publishing, rollback, and isolated process test suites and test runs.
  name: Vertesia Processes API
  phrasing_intents:
  - id: ListProcessDefinitions
    intent: List process definitions in the project
    question: Which process definitions exist in my Vertesia project?
  - id: CreateProcessDefinition
    intent: Create a new process definition
    question: How do I create a new workflow process definition?
  - id: ListProcessDefinitionVersions
    intent: List revisions of a process definition
    question: What revisions exist for a process definition?
  - id: ListProcessTestSuites
    intent: List test suites attached to a process
    question: Which test suites are attached to a process revision family?
  - id: CreateProcessTestSuite
    intent: Create a test suite for a process
    question: How do I create a new test suite for a process?
  - id: UpdateProcessTestSuite
    intent: Update a test suite
    question: Can I rename an existing test suite?
  - id: DeleteProcessTestSuite
    intent: Delete a test suite
    question: How do I remove a test suite from a process?
  - id: StartProcessTestRun
    intent: Run a stored test suite against a process revision
    question: How do I run a stored test suite against a specific process revision?
  phrasing_ops: 20
  slug: vertesiahq-processes-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Project endpoints manage project records, configuration, integrations, enabled plugins, and project-scoped app assets.
  name: Vertesia Projects API
  phrasing_intents:
  - id: ListProjects
    intent: List projects
    question: Which projects do I have access to?
  - id: CreateProject
    intent: Create a project
    question: How do I create a new project with a namespace?
  - id: GetProject
    intent: Get a project
    question: What are the details of one project?
  - id: UpdateProject
    intent: Update a project's metadata
    question: How do I rename an existing project?
  - id: DeleteProject
    intent: Delete a project
    question: How do I delete a project I no longer use?
  - id: UpdateProjectConfiguration
    intent: Update a project's configuration
    question: How do I change the default model or environment for a project?
  - id: GetProjectIntegration
    intent: Get a project integration
    question: What are the settings of one integration in my project?
  - id: UpdateProjectIntegration
    intent: Update a project integration
    question: How do I rotate the API key on a project integration?
  phrasing_ops: 23
  slug: vertesiahq-projects-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Prompts are reusable template segments used by interactions. Use these endpoints to create draft prompts, update prompt content and schemas, inspect published versions, find interactions that use a pr
  name: Vertesia Prompt Templates API
  phrasing_intents:
  - id: ListPrompts
    intent: List draft prompt templates
    question: Which draft prompt templates exist in my project?
  - id: CreatePrompt
    intent: Create a draft prompt template
    question: How do I create a new prompt template?
  - id: ComputePromptFacets
    intent: Count prompts by role or name
    question: How many prompts are in each role?
  - id: GetPrompt
    intent: Get a prompt template
    question: What content and role does a prompt template have?
  - id: UpdatePrompt
    intent: Update a prompt template
    question: How do I change the content of an existing prompt?
  - id: DeletePrompt
    intent: Delete a prompt template
    question: How do I delete a prompt template?
  - id: ListPromptVersions
    intent: List published versions of a prompt
    question: What published versions exist for a prompt?
  - id: ListPromptInteractions
    intent: List interactions using a prompt
    question: Which interactions in my project use a given prompt?
  phrasing_ops: 11
  slug: vertesiahq-prompt-templates-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Quota API from Vertesia — 2 operation(s) for quota.
  name: Vertesia Quota API
  phrasing_intents:
  - id: GetQuotaStanding
    intent: Check my API rate limits and usage
    question: What are my effective API rate limits and current usage?
  - id: GetQuotaTier
    intent: Look up my account's quota tier
    question: Which quota tier does my account currently run under?
  phrasing_ops: 2
  slug: vertesiahq-quota-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Remote MCP Connection endpoints manage OAuth discovery, authorization, connection status, and token access for third-party MCP tool collections installed through apps.
  name: Vertesia Remote MCP Connections API
  phrasing_intents:
  - id: GetRemoteMcpConnectionMetadata
    intent: Get OAuth metadata for an MCP collection
    question: Where do I find the OAuth authorization server metadata for an MCP collection?
  - id: AuthorizeRemoteMcpConnection
    intent: Start the OAuth flow for an MCP collection
    question: How do I start the OAuth flow to connect an MCP collection?
  - id: ListRemoteMcpConnectionStatuses
    intent: List authentication status of all MCP collections
    question: Which of my installed MCP collections are connected?
  - id: GetRemoteMcpConnectionStatus
    intent: Check the connection status of one MCP collection
    question: Is a specific MCP collection connected?
  - id: ConnectRemoteMcpConnection
    intent: Connect an MCP collection with a client token
    question: How do I connect an MCP collection that uses client credentials?
  - id: GetRemoteMcpConnectionToken
    intent: Get or refresh an MCP access token
    question: How do I get an access token for an MCP collection?
  - id: DisconnectRemoteMcpConnection
    intent: Disconnect an MCP collection
    question: How do I disconnect an MCP collection and remove its tokens?
  phrasing_ops: 7
  slug: vertesiahq-remote-mcp-connections-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Rendering endpoints convert markdown content or stored objects into rendered artifacts such as PDF and DOCX files through asynchronous workflows.
  name: Vertesia Rendering API
  phrasing_intents:
  - id: CreateRenderingJob
    intent: Render markdown to PDF or DOCX
    question: How do I turn a markdown document into a PDF or DOCX file?
  - id: GetRenderingJobStatus
    intent: Check a rendering job and get its output
    question: Has my markdown rendering finished, and where is the PDF?
  phrasing_ops: 2
  slug: vertesiahq-rendering-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Role endpoints expose the built-in Vertesia role catalog and the permissions granted by each role.
  name: Vertesia Roles API
  phrasing_intents:
  - id: ListRoles
    intent: List all built-in IAM roles and permissions
    question: What built-in roles exist across the system, content and other partitions?
  - id: ListSystemRoles
    intent: List system-domain roles for permission gating
    question: What roles are defined in the system domain only?
  phrasing_ops: 2
  slug: vertesiahq-roles-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Secrets API from Vertesia — 3 operation(s) for secrets.
  name: Vertesia Secrets API
  phrasing_intents:
  - id: ListSecrets
    intent: List project secrets
    question: Which website credentials are stored in my project?
  - id: CreateSecret
    intent: Create a website credential secret
    question: How do I store a username and password for a website?
  - id: GetSecret
    intent: Get a secret's metadata
    question: What metadata is stored for one secret?
  - id: UpdateSecret
    intent: Update a secret's metadata or value
    question: How do I rotate the password in a secret?
  - id: DeleteSecret
    intent: Delete a secret
    question: How do I remove a leaked secret from my project?
  - id: FillWebsiteCredential
    intent: Fill a secret into a browser sandbox
    question: How do I auto-fill a stored password into a login form?
  phrasing_ops: 6
  slug: vertesiahq-secrets-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Task endpoints manage durable human tasks used by process runs and agent asks.
  name: Vertesia Tasks API
  phrasing_intents:
  - id: ListTasks
    intent: List human tasks
    question: Which human tasks are assigned to me?
  - id: CreateTask
    intent: Create a human task
    question: How do I create a human task for a process run?
  - id: GetTask
    intent: Retrieve a human task
    question: What is the status and assignee of a specific human task?
  - id: UpdateTask
    intent: Update a human task
    question: How do I reassign a human task or change its due date?
  - id: DeleteTask
    intent: Delete a human task
    question: How do I delete a human task I no longer need?
  - id: CompleteTask
    intent: Complete a human task
    question: How do I mark a human task as completed and submit a result?
  - id: CancelTask
    intent: Cancel a pending human task
    question: How do I cancel a human task that hasn't been started yet?
  phrasing_ops: 7
  slug: vertesiahq-tasks-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Security Token Service endpoints issue short-lived project, user, environment, service-account, and agent tokens.
  name: Vertesia Token Service API
  phrasing_intents:
  - id: MintAppSessionToken
    intent: Mint a session token for an iframe app
    question: How do I mint a short-lived token for an iframe app session?
  - id: IssueToken
    intent: Issue a short-lived Vertesia token
    question: How do I issue a short-lived Vertesia token for a workload?
  phrasing_ops: 2
  slug: vertesiahq-token-service-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Tools API from Vertesia — 3 operation(s) for tools.
  name: Vertesia Tools API
  phrasing_intents:
  - id: ListAgentTools
    intent: List the tools available in my project
    question: Which tools can my agent use in this project?
  - id: InspectProjectTool
    intent: Inspect one project tool
    question: What does a specific tool in my project do?
  - id: ValidateAgentToolNames
    intent: Check tool names against the project registry
    question: Are the tool names I plan to use valid in my project?
  phrasing_ops: 3
  slug: vertesiahq-tools-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: User Group endpoints manage account-level groups and their membership for access control and app visibility.
  name: Vertesia User Groups API
  phrasing_intents:
  - id: ListUserGroups
    intent: List user groups
    question: Which user groups exist in my account?
  - id: CreateUserGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: SyncMembersUserGroup
    intent: Sync the members group with account membership
    question: How do I sync the built-in members group with who is actually in the account?
  - id: UpdateUserGroup
    intent: Update a user group
    question: How do I rename an existing user group?
  - id: GetUserGroup
    intent: Retrieve a user group
    question: What are the settings of a specific user group?
  - id: ListUserGroupMembers
    intent: List members of a user group
    question: Who belongs to a particular user group?
  - id: AddUserGroupMember
    intent: Add a user to a group
    question: How do I add a user to an existing group?
  - id: RemoveUserGroupMember
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 8
  slug: vertesiahq-user-groups-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: User endpoints retrieve, update, and delete account members within the current account context.
  name: Vertesia Users API
  phrasing_intents:
  - id: GetCurrentUserIdentity
    intent: Get the signed-in user's identity
    question: What clearance, compartments and email does the current user have?
  - id: GetUser
    intent: Look up a user by ID
    question: How do I fetch a user's profile by their user ID?
  - id: UpdateUser
    intent: Update a user's profile
    question: How do I change a user's name or phone number?
  - id: DeleteUser
    intent: Delete a user from the account
    question: How do I remove a user from my account?
  phrasing_ops: 4
  slug: vertesiahq-users-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: The Views API from Vertesia — 4 operation(s) for views.
  name: Vertesia Views API
  phrasing_intents:
  - id: ListViews
    intent: List view experiences in the project
    question: Which view experiences exist in my project?
  - id: CreateView
    intent: Create a view experience
    question: How do I create a new view experience with a public slug?
  - id: GetView
    intent: Get a view experience by slug
    question: What are the settings of a view experience I already created?
  - id: UpdateView
    intent: Update a view experience
    question: How do I change the layout or navigation of an existing view?
  - id: DeleteView
    intent: Delete a view experience
    question: How do I delete a view experience I no longer need?
  - id: ExecuteView
    intent: Execute a view experience
    question: How do I run a stored view experience against content?
  - id: PreviewView
    intent: Preview an unsaved view configuration
    question: Can I test a view configuration without saving it?
  phrasing_ops: 7
  slug: vertesiahq-views-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Workflow definitions describe reusable DSL workflows and their activity graph.
  name: Vertesia Workflow Definitions API
  phrasing_intents:
  - id: ListWorkflowDefinitions
    intent: List workflow definitions in a project
    question: What workflow definitions exist in my current Vertesia project?
  - id: CreateWorkflowDefinition
    intent: Create or update a workflow definition
    question: How do I create a new workflow definition with its steps?
  - id: GetWorkflowDefinition
    intent: Retrieve a workflow definition
    question: What steps and variables does a particular workflow definition have?
  - id: UpdateWorkflowDefinition
    intent: Update a workflow definition
    question: How do I change the steps of an existing workflow definition?
  - id: DeleteWorkflowDefinition
    intent: Delete a workflow definition
    question: How do I delete a workflow definition I no longer need?
  phrasing_ops: 5
  slug: vertesiahq-workflow-definitions-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Workflow rules bind named endpoints and execution defaults to workflow definitions so they can be triggered consistently.
  name: Vertesia Workflow Rules API
  phrasing_intents:
  - id: ListWorkflowRules
    intent: List workflow rules in a project
    question: Which workflow rules are available in my project?
  - id: CreateWorkflowRule
    intent: Create or update a workflow rule
    question: How do I create a workflow rule that runs my endpoint when a condition matches?
  - id: UpdateWorkflowRule
    intent: Update a workflow rule
    question: How do I change the match condition of an existing workflow rule?
  - id: GetWorkflowRule
    intent: Get a workflow rule
    question: What match and config does a specific workflow rule have?
  - id: DeleteWorkflowRule
    intent: Delete a workflow rule
    question: How do I remove a workflow rule I no longer need?
  phrasing_ops: 5
  slug: vertesiahq-workflow-rules-api
- baseURL: https://api.us1.vertesia.io/api/v1
  baseurl_source: declared
  description: Workflow run endpoints start workflows, inspect execution state, stream updates, and apply runtime actions such as signaling or cancellation.
  name: Vertesia Workflow Runs API
  phrasing_intents:
  - id: ListWorkflowRuns
    intent: List workflow runs
    question: Which workflow runs were created for a given document?
  - id: GetWorkflowRunUpdates
    intent: Get compact workflow updates since an offset
    question: How do I fetch the compact workflow updates published since a given offset?
  - id: StreamWorkflowRunUpdates
    intent: Stream workflow messages and updates
    question: How do I stream the messages and updates of a workflow run in real time?
  - id: PostWorkflowRunUpdate
    intent: Publish an update to a workflow run
    question: How do I publish a custom update event into a workflow run's stream?
  - id: GetWorkflowRun
    intent: Retrieve a workflow run
    question: What is the status, timing and result of a workflow run?
  - id: SignalWorkflowRun
    intent: Send a signal to a running workflow
    question: How do I send a named signal to a workflow that is already running?
  - id: QueryWorkflowRun
    intent: Run a named query against a workflow run
    question: How do I execute a named query against a workflow run?
  - id: ApplyWorkflowRunAction
    intent: Apply a runtime action to a workflow run
    question: How do I cancel or pause a running workflow run?
  phrasing_ops: 11
  slug: vertesiahq-workflow-runs-api
artifact_total: 126
asyncapis:
- description: ''
  name: Vertesiahq Webhooks
  slug: vertesiahq-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vertesiahq/capabilities/vertesiahq-capability-edges.yml
  title: Vertesia Business Capability Map
  type: CapabilityMap
  url: capabilities/vertesiahq-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/well-known/vertesiahq-vertesia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vertesiahq-vertesia-security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://vertesiahq.com/getting-started
- group: agent
  href: https://artifacts.apis.io/vertesiahq/agentic-access/vertesiahq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vertesiahq-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/rules/vertesiahq-rules.yml
  title: ''
  type: Spectral
  url: rules/vertesiahq-rules.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/json-ld/vertesiahq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vertesiahq-context.jsonld
- group: design
  href: https://artifacts.apis.io/vertesiahq/vocabulary/vertesiahq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vertesiahq-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vertesiahq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/asyncapi/vertesiahq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vertesiahq-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/data-model/vertesiahq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vertesiahq-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vertesiahq/changelog/vertesiahq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vertesiahq-changelog.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/conventions/vertesiahq-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vertesiahq-conventions.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/conventions/vertesiahq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vertesiahq-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vertesiahq.com/security
- group: design
  href: https://artifacts.apis.io/vertesiahq/errors/vertesiahq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vertesiahq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vertesiahq/conformance/vertesiahq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vertesiahq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vertesiahq/llms/vertesiahq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vertesiahq-llms.txt
- group: agent
  href: https://artifacts.apis.io/vertesiahq/well-known/vertesiahq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vertesiahq-well-known.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/hosts/vertesiahq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vertesiahq-hosts.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/vendors/vertesiahq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vertesiahq-vendors.yml
- group: build
  href: https://artifacts.apis.io/vertesiahq/packages/vertesiahq-packages.yml
  title: ''
  type: SDKs
  url: packages/vertesiahq-packages.yml
- group: build
  href: https://artifacts.apis.io/vertesiahq/packages/vertesiahq-packages.yml
  title: ''
  type: Packages
  url: packages/vertesiahq-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vertesiahq.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.vertesiahq.com/
- group: operate
  title: ''
  type: StatusPage
  url: http://vertesia.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://vertesiahq.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vertesiahq.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://vertesiahq.com/about/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vertesia
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.vertesiahq.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://vertesiahq.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vertesiahq.com/
- group: auth
  href: https://artifacts.apis.io/vertesiahq/scopes/vertesiahq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vertesiahq-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/authentication/vertesiahq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vertesiahq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/security/vertesiahq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vertesiahq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vertesiahq/security/vertesiahq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertesiahq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vertesiahq.com/
- group: commercial
  href: https://artifacts.apis.io/vertesiahq/terms/vertesiahq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vertesiahq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/privacy/vertesiahq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vertesiahq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/compliance/vertesiahq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vertesiahq-compliance.yml
- group: other
  href: https://artifacts.apis.io/vertesiahq/eligibility/vertesiahq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vertesiahq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vertesiahq/ai-preferences/vertesiahq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vertesiahq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vertesiahq/data-license/vertesiahq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vertesiahq-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vertesia/composableai
created: '2026-10-21'
description: Vertesia provides a comprehensive platform for managing and optimizing digital experiences, offering tools for content delivery, performance monitoring, and user engagement analytics. The company focuses on helping enterprises streamline their online presence, improve load times, and gain actionable insights through real-time data. Vertesia’s solutions are built on a scalable architecture that supports high traffic volumes and integrates with existing tech stacks, enabling businesses to deliver seamless experiences across web and mobile channels. With a commitment to security, compliance, and continuous innovation, Vertesia empowers organizations to stay ahead in the competitive digital landscape.
image: https://vertesiahq.com/hubfs/Vertesia-Featured-Image.jpg
json_schemas:
- name: AccessControlEntryArray
  property_count: 0
  slug: vertesiahq-access-control-entry-array
- name: AccessControlEntry
  property_count: 13
  slug: vertesiahq-access-control-entry
- name: AccountApiKeyArray
  property_count: 0
  slug: vertesiahq-account-api-key-array
- name: AccountApiKey
  property_count: 13
  slug: vertesiahq-account-api-key
- name: AccountApiKeyWithValue
  property_count: 14
  slug: vertesiahq-account-api-key-with-value
- name: AccountProjectsResponse
  property_count: 1
  slug: vertesiahq-account-projects-response
- name: Account
  property_count: 15
  slug: vertesiahq-account
- name: ACECreatePayload
  property_count: 10
  slug: vertesiahq-acecreate-payload
- name: ACEUpdatePayload
  property_count: 10
  slug: vertesiahq-aceupdate-payload
- name: AgentRun
  property_count: 55
  slug: vertesiahq-agent-run
- name: ApiKey
  property_count: 18
  slug: vertesiahq-api-key
- name: ApiKeyWithValue
  property_count: 19
  slug: vertesiahq-api-key-with-value
- name: AppManifestData
  property_count: 24
  slug: vertesiahq-app-manifest-data
- name: AppManifest
  property_count: 29
  slug: vertesiahq-app-manifest
- name: AuditAdoptionQuery
  property_count: 4
  slug: vertesiahq-audit-adoption-query
- name: AuditAdoptionResponse
  property_count: 15
  slug: vertesiahq-audit-adoption-response
- name: AuditAggregationQuery
  property_count: 7
  slug: vertesiahq-audit-aggregation-query
- name: AuditTrailResponse
  property_count: 4
  slug: vertesiahq-audit-trail-response
- name: AuditUsageQuery
  property_count: 4
  slug: vertesiahq-audit-usage-query
- name: AuditUsageResponse
  property_count: 4
  slug: vertesiahq-audit-usage-response
- name: AuthTokenResponse
  property_count: 1
  slug: vertesiahq-auth-token-response
- name: BulkOperationPayload
  property_count: 3
  slug: vertesiahq-bulk-operation-payload
- name: BulkOperationResponse
  property_count: 0
  slug: vertesiahq-bulk-operation-response
- name: Collection
  property_count: 24
  slug: vertesiahq-collection
- name: ComplexCollectionSearchQuery
  property_count: 9
  slug: vertesiahq-complex-collection-search-query
- name: ComplexSearchPayload
  property_count: 10
  slug: vertesiahq-complex-search-payload
- name: ContentObjectTypeCatalogEntryArray
  property_count: 0
  slug: vertesiahq-content-object-type-catalog-entry-array
- name: ContentObjectTypeCatalogEntry
  property_count: 17
  slug: vertesiahq-content-object-type-catalog-entry
- name: ContentObjectType
  property_count: 16
  slug: vertesiahq-content-object-type
- name: ContentQueryPayload
  property_count: 4
  slug: vertesiahq-content-query-payload
- name: ContentQueryResult
  property_count: 8
  slug: vertesiahq-content-query-result
- name: CostAnalyticsQuery
  property_count: 20
  slug: vertesiahq-cost-analytics-query
- name: CostAnalyticsResponse
  property_count: 7
  slug: vertesiahq-cost-analytics-response
- name: CostExportCsvResponse
  property_count: 0
  slug: vertesiahq-cost-export-csv-response
- name: CostRunPriceQuery
  property_count: 11
  slug: vertesiahq-cost-run-price-query
- name: CostRunPriceResponse
  property_count: 7
  slug: vertesiahq-cost-run-price-response
- name: CreateAccountApiKeyPayload
  property_count: 2
  slug: vertesiahq-create-account-api-key-payload
- name: CreateApiKeyPayload
  property_count: 8
  slug: vertesiahq-create-api-key-payload
- name: CreateCollectionPayload
  property_count: 16
  slug: vertesiahq-create-collection-payload
- name: CreateContentObjectTypePayload
  property_count: 10
  slug: vertesiahq-create-content-object-type-payload
- name: CreateDelegationGrantPayload
  property_count: 5
  slug: vertesiahq-create-delegation-grant-payload
- name: Dashboard
  property_count: 26
  slug: vertesiahq-dashboard
- name: DelegationGrantArray
  property_count: 0
  slug: vertesiahq-delegation-grant-array
- name: DelegationGrant
  property_count: 11
  slug: vertesiahq-delegation-grant
- name: DeleteByIdResult
  property_count: 1
  slug: vertesiahq-delete-by-id-result
- name: DeleteCountResult
  property_count: 2
  slug: vertesiahq-delete-count-result
- name: DeleteOperationResult
  property_count: 2
  slug: vertesiahq-delete-operation-result
- name: EmailRouteResponse
  property_count: 9
  slug: vertesiahq-email-route-response
- name: ExecutionEnvironment
  property_count: 17
  slug: vertesiahq-execution-environment
- name: ForwardEmailRequest
  property_count: 3
  slug: vertesiahq-forward-email-request
- name: ForwardEmailResponse
  property_count: 4
  slug: vertesiahq-forward-email-response
- name: IndexingStatusResponse
  property_count: 9
  slug: vertesiahq-indexing-status-response
- name: InviteUserRequestPayload
  property_count: 2
  slug: vertesiahq-invite-user-request-payload
- name: ModelPriceComparisonResponse
  property_count: 3
  slug: vertesiahq-model-price-comparison-response
- name: ObjectSearchResponse
  property_count: 3
  slug: vertesiahq-object-search-response
- name: OnboardingProgress
  property_count: 4
  slug: vertesiahq-onboarding-progress
- name: SendEmailRequest
  property_count: 9
  slug: vertesiahq-send-email-request
- name: SendEmailResponse
  property_count: 5
  slug: vertesiahq-send-email-response
- name: StripeBillingStatusResponse
  property_count: 0
  slug: vertesiahq-stripe-billing-status-response
- name: UpdateAccountApiKeyPayload
  property_count: 2
  slug: vertesiahq-update-account-api-key-payload
- name: UpdateAccountPayload
  property_count: 4
  slug: vertesiahq-update-account-payload
- name: UpdateApiKeyPayload
  property_count: 7
  slug: vertesiahq-update-api-key-payload
- name: UpdateAppPayload
  property_count: 25
  slug: vertesiahq-update-app-payload
- name: UpdateCollectionPayload
  property_count: 16
  slug: vertesiahq-update-collection-payload
- name: UpdateContentObjectTypePayload
  property_count: 11
  slug: vertesiahq-update-content-object-type-payload
- name: UpdateEmailRouteRequest
  property_count: 4
  slug: vertesiahq-update-email-route-request
jsonld:
- class_count: 120
  name: Vertesiahq Context
  property_count: 424
  slug: vertesiahq-context
layout: provider
modified: '2026-10-21'
name: Vertesia
nav: Providers
network: true
overview: 'Vertesia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Access Control Entries API, Account API, Accounts API, and 45 more. Tagged areas include Company, Digital Experience, Performance Monitoring, Analytics, and Content Delivery.


  The Vertesia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vertesia''s developer surface includes getting-started guide, changelog, support, engineering blog, documentation, authentication, and 38 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Vertesia API Rules
  rule_count: 73
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 14
  slug: vertesiahq-rules
scopes:
- name: Vertesia Scopes
  scope_count: 33
  slug: vertesiahq-scopes
  summary_line: 33 scopes · authorizationCode
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.58
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 50.0
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/vertesiahq/vertesiahq-2026-11-03T145730.png
security:
- kind: authentication
  name: Vertesia Authentication
  slug: vertesiahq-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Vertesia Domain Security
  slug: vertesiahq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vertesia Trust Center
  slug: vertesiahq-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 4
skills:
- name: vertesiahq-create-and-publish-interaction
  slug: vertesiahq-create-and-publish-interaction
  url: https://artifacts.apis.io/vertesiahq/skills/vertesiahq-create-and-publish-interaction.md
- name: vertesiahq-event-delivery-management
  slug: vertesiahq-event-delivery-management
  url: https://artifacts.apis.io/vertesiahq/skills/vertesiahq-event-delivery-management.md
- name: vertesiahq-upload-and-set-text
  slug: vertesiahq-upload-and-set-text
  url: https://artifacts.apis.io/vertesiahq/skills/vertesiahq-upload-and-set-text.md
- name: vertesiahq-view-account-details
  slug: vertesiahq-view-account-details
  url: https://artifacts.apis.io/vertesiahq/skills/vertesiahq-view-account-details.md
slug: vertesiahq
tags:
- Company
- Digital Experience
- Performance Monitoring
- Analytics
- Content Delivery
website: https://vertesiahq.com/
---
