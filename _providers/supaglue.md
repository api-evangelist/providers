---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: Supaglue Agentic Access
  operation_count: 139
  slug: supaglue-agentic-access
  summary_line: 139 operations · 61 acting
api_count: 9
apis:
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The `Account` Common Object represents a "company" in CRMs.
  name: Supaglue Accounts API
  phrasing_intents:
  - id: createAccount
    intent: Create an account
    question: How do I create a new account record in a provider?
  - id: listAccounts
    intent: List accounts across providers
    question: How do I list accounts from Salesforce, HubSpot or other CRM providers?
  - id: upsertAccount
    intent: Upsert an account (create or update)
    question: How do I create an account if it doesn't exist, or update it if it does?
  - id: getAccount
    intent: Get an account
    question: How do I fetch one account by its ID?
  - id: updateAccount
    intent: Update an account
    question: How do I update an existing account record?
  - id: searchAccounts
    intent: Search accounts by name or domain
    question: How do I find accounts by name or domain?
  phrasing_ops: 6
  slug: supaglue-accounts-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The Associations API from Supaglue — 1 operation(s) for associations.
  name: Supaglue Associations API
  phrasing_intents:
  - id: listAssociations
    intent: List associations for a record
    question: Which contacts are linked to a given account in HubSpot?
  - id: upsertAssociation
    intent: Create or update a record association
    question: How do I link a contact to an account in Salesforce?
  phrasing_ops: 2
  slug: supaglue-associations-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: An `Association Schema` is an object describing an association between two entities.
  name: Supaglue AssociationSchemas API
  phrasing_intents:
  - id: listAssociationSchemas
    intent: List association schemas between objects
    question: Which association schemas exist between accounts and contacts in HubSpot?
  - id: createAssociationSchema
    intent: Create a record association type
    question: How do I create an association between accounts and contacts?
  phrasing_ops: 2
  slug: supaglue-associationschemas-api
- baseURL: https://api.supaglue.io/ticketing/v2
  baseurl_source: contract
  description: The Attachment object is used to represent an attachment for a ticket.
  name: Supaglue Attachments API
  phrasing_intents:
  - id: listAttachments
    intent: List attachments on tickets
    question: Which attachments have been added to tickets recently?
  - id: createAttachment
    intent: Attach a file to a ticket
    question: How do I attach a file to a ticket in a ticketing system?
  - id: getAttachment
    intent: Get a ticket attachment
    question: How do I fetch one attachment from a ticket?
  phrasing_ops: 3
  slug: supaglue-attachments-api
- baseURL: https://api.supaglue.io/ticketing/v2
  baseurl_source: contract
  description: The Collection object is used to represent collections of tickets. Collections may include other collections as sub collections.
  name: Supaglue Collections API
  phrasing_intents:
  - id: listCollections
    intent: List ticket collections
    question: Which ticket collections exist in my account?
  - id: getCollection
    intent: Get a ticket collection
    question: How do I look up one ticket collection by id?
  - id: listCollectionUsers
    intent: List users in a ticket collection
    question: Who are the users assigned to a given ticket collection?
  phrasing_ops: 3
  slug: supaglue-collections-api
- baseURL: https://api.supaglue.io/ticketing/v2
  baseurl_source: contract
  description: The Comment object is used to represent a comment on a ticket.
  name: Supaglue Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments on tickets
    question: How do I see all comments on a ticket?
  - id: createComment
    intent: Add a comment to a ticket
    question: How do I add a comment to a ticket?
  - id: getComment
    intent: Get a ticket comment
    question: How do I read one comment on a ticket?
  phrasing_ops: 3
  slug: supaglue-comments-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `Connection` represents a Customer's connection to a Provider.
  name: Supaglue Connections API
  phrasing_intents:
  - id: getConnections
    intent: List a customer's connections
    question: Which connections does a customer have set up?
  - id: createConnection
    intent: Create a connection for a customer
    question: How do I connect a customer to a provider with an API key?
  - id: getProviderUserId
    intent: Get the logged-in user ID on a connection
    question: Which user ID is logged in on a customer's connection?
  - id: getConnection
    intent: Get a customer's connection to a provider
    question: Is a customer connected to a particular provider?
  - id: deleteConnection
    intent: Disconnect a customer from a provider
    question: How do I disconnect a customer from a provider?
  - id: getConnectionRateLimitInfo
    intent: Get rate limit info for a connection
    question: How many requests are left on a customer's connection?
  phrasing_ops: 6
  slug: supaglue-connections-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `ConnectionSyncConfig` is a configuration for how to sync a specific Customer's data from a Provider to a Destination on a schedule.
  name: Supaglue ConnectionSyncConfigs API
  phrasing_intents:
  - id: getConnectionSyncConfig
    intent: Get a customer's connection sync config
    question: Which objects and destination does a customer's connection sync config use?
  - id: upsertConnectionSyncConfig
    intent: Override a customer's connection sync config
    question: Can I change which objects a customer's connection syncs?
  - id: deleteConnectionSyncConfig
    intent: Delete a customer's connection sync config
    question: Can I reset a customer's connection sync config to the default?
  phrasing_ops: 3
  slug: supaglue-connectionsyncconfigs-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The `Contact` Common Object represents a "contact" in CRMs.
  name: Supaglue Contacts API
  phrasing_intents:
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to my CRM?
  - id: listContacts
    intent: List contacts
    question: How do I list all contacts in my CRM?
  - id: searchContacts
    intent: Search contacts by email
    question: How do I find a contact by email address?
  - id: upsertContact
    intent: Upsert a contact
    question: How do I create a contact if it doesn't exist, or update it if it does?
  - id: getContact
    intent: Get a contact
    question: How do I fetch one contact by ID?
  - id: updateContact
    intent: Update a contact
    question: How do I change an existing contact's details?
  phrasing_ops: 6
  slug: supaglue-contacts-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `Customer` represents one of your customers.
  name: Supaglue Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers have integrations set up?
  - id: upsertCustomer
    intent: Create or update a customer
    question: How do I create a customer with a name and email?
  - id: getCustomer
    intent: Get a customer
    question: What name and email does a customer have?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer?
  phrasing_ops: 4
  slug: supaglue-customers-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `Destination` is a data store where we write data in your infrastructure.
  name: Supaglue Destinations API
  phrasing_intents:
  - id: getDestinations
    intent: List data destinations
    question: Which destinations are configured for my data connections?
  - id: createDestination
    intent: Create a data destination
    question: How do I add a new destination for my customer data?
  - id: getDestination
    intent: Get a data destination
    question: What are the settings of one destination?
  - id: updateDestination
    intent: Update a data destination
    question: How do I change the settings of an existing destination?
  phrasing_ops: 4
  slug: supaglue-destinations-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: An [`Entity`](https://docs.supaglue.com/platform/entities/overview) allows you to represent your application data models in Supaglue so customers can map their different Provider objects and fields. S
  name: Supaglue Entities API
  phrasing_intents:
  - id: getEntities
    intent: List management entities
    question: Which management entities are configured in Supaglue?
  - id: createEntity
    intent: Create a management entity
    question: How do I add a new entity to management?
  - id: getEntity
    intent: Get a management entity
    question: What config does one entity have?
  - id: updateEntity
    intent: Update a management entity
    question: How do I change an existing entity's config?
  - id: deleteEntity
    intent: Delete a management entity
    question: How do I remove an entity from management?
  phrasing_ops: 5
  slug: supaglue-entities-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: An [`Entity Mapping`](https://docs.supaglue.com/platform/entities/overview#entity-mapping) maps an [Entity](https://docs.supaglue.com/platform/entities/overview) to a customer's Provider object and fi
  name: Supaglue EntityMappings API
  phrasing_intents:
  - id: listEntityMappings
    intent: List entity mappings
    question: Which entity mappings exist for my customer?
  - id: upsertEntityMapping
    intent: Create or update an entity mapping
    question: How do I map a customer entity to a provider object?
  - id: deleteEntityMapping
    intent: Delete an entity mapping
    question: Can I remove an entity mapping?
  phrasing_ops: 3
  slug: supaglue-entitymappings-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The `Lead` Common Object represents a "potential customer" in CRMs.
  name: Supaglue Leads API
  phrasing_intents:
  - id: createLead
    intent: Create a lead
    question: How do I add a new lead to my CRM?
  - id: listLeads
    intent: List leads across providers
    question: How do I get all leads from my CRM provider?
  - id: upsertLead
    intent: Upsert a lead (Salesforce only)
    question: How do I upsert a lead on Salesforce when I don't know if it exists?
  - id: searchLeads
    intent: Search leads by email
    question: How do I find a lead by email address?
  - id: getLead
    intent: Get a lead
    question: How do I fetch one lead by ID?
  - id: updateLead
    intent: Update a lead
    question: How do I update an existing lead?
  phrasing_ops: 6
  slug: supaglue-leads-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The `List` Object represents a collection of CRM records.
  name: Supaglue Lists API
  phrasing_intents:
  - id: listLists
    intent: List CRM lists
    question: What lists exist in my CRM provider?
  - id: listListMemberships
    intent: List members of a CRM list
    question: Who is on a particular list in my CRM?
  phrasing_ops: 2
  slug: supaglue-lists-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `Magic Link` is a secure URL that allows your customers to connect their accounts to Supaglue.
  name: Supaglue Magic Links API
  phrasing_intents:
  - id: getMagicLinks
    intent: List magic links
    question: Which magic links have been created for my customers?
  - id: createMagicLink
    intent: Create a magic link
    question: How do I send a customer a magic link to connect their account?
  - id: deleteMagicLink
    intent: Delete a magic link
    question: Can I revoke a magic link before it's used?
  phrasing_ops: 3
  slug: supaglue-magic-links-api
- baseURL: https://api.supaglue.io/engagement/v2
  baseurl_source: contract
  description: The `Mailbox` Common Object is used to represent email mailbox, used within the application for sending and syncing emails.
  name: Supaglue Mailboxes API
  phrasing_intents:
  - id: listMailboxes
    intent: List connected mailboxes
    question: Which email accounts are connected to my engagement platform?
  - id: getMailbox
    intent: Get a connected mailbox
    question: What are the details of one connected mailbox?
  phrasing_ops: 2
  slug: supaglue-mailboxes-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The `Opportunity` Common Object represents a "deal opportunity" in CRMs.
  name: Supaglue Opportunities API
  phrasing_intents:
  - id: createOpportunity
    intent: Create an opportunity
    question: How do I create a new opportunity in a CRM?
  - id: listOpportunities
    intent: List opportunities across providers
    question: How do I list opportunities from a CRM provider?
  - id: getOpportunity
    intent: Get an opportunity
    question: How do I look up one opportunity by ID?
  - id: updateOpportunity
    intent: Update an opportunity
    question: How do I change an existing opportunity?
  phrasing_ops: 4
  slug: supaglue-opportunities-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: A `Property` is a field in a Provider Object.
  name: Supaglue Properties API
  phrasing_intents:
  - id: listPropertiesPreview
    intent: List custom field properties for an object
    question: What custom fields exist on contacts or accounts in my provider?
  - id: createProperty
    intent: Create a custom field property
    question: How do I add a new custom field to contacts in Salesforce or HubSpot?
  - id: getProperty
    intent: Get a custom field property
    question: What type and label does a specific custom field have?
  - id: updateProperty
    intent: Update a custom field property
    question: Can I rename an existing custom field or change its label?
  - id: registerProperty
    intent: Register an existing custom field
    question: How do I map a custom field that already exists in the provider?
  - id: listPropertiesDeprecated
    intent: List properties (legacy)
    question: Which fields of a given type exist in the legacy properties list?
  phrasing_ops: 6
  slug: supaglue-properties-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `Provider` is a third-party SaaS tool we can connect to (e.g. Salesforce).
  name: Supaglue Providers API
  phrasing_intents:
  - id: getProviders
    intent: List data providers
    question: Which data providers can I connect to?
  - id: createProvider
    intent: Create a data provider
    question: How do I add a new data provider?
  - id: getProvider
    intent: Get a data provider
    question: How do I look up one provider by ID?
  - id: updateProvider
    intent: Update a data provider
    question: How do I rename or edit a provider?
  - id: deleteProvider
    intent: Delete a data provider
    question: How do I remove a provider I no longer use?
  phrasing_ops: 5
  slug: supaglue-providers-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A [`Schema`](https://docs.supaglue.com/platform/objects/overview#schemas) allows you to normalize fields for customers across a single Provider object. Supaglue uses Schemas for Managed Syncs and Acti
  name: Supaglue Schemas API
  phrasing_intents:
  - id: getSchemas
    intent: List data schemas
    question: Which data schemas are available?
  - id: createSchema
    intent: Create a data schema
    question: How do I define a new data schema?
  - id: getSchema
    intent: Get a data schema
    question: What config does a schema have?
  - id: updateSchema
    intent: Update a data schema
    question: Can I change a schema's config?
  - id: deleteSchema
    intent: Delete a data schema
    question: Can I remove a schema?
  phrasing_ops: 5
  slug: supaglue-schemas-api
- baseURL: https://api.supaglue.io/engagement/v2
  baseurl_source: contract
  description: The `Sequence State` Common Object represents the state of a contact in a sequence, commonly known as a "sequence membership".
  name: Supaglue Sequence States API
  phrasing_intents:
  - id: createSequenceState
    intent: Add a contact to a sequence
    question: How do I add a contact to an engagement sequence?
  - id: listSequenceStates
    intent: List engagement sequence states
    question: Which contacts are in which sequences across my CRM?
  - id: searchSequenceStates
    intent: Search sequence states
    question: Can I find which sequence a contact is in?
  - id: batchCreateSequenceState
    intent: Add many contacts to a sequence at once
    question: Can I add a batch of contacts to a sequence in one call?
  - id: getSequenceState
    intent: Get one sequence state
    question: What is the current state of a single sequence entry?
  phrasing_ops: 5
  slug: supaglue-sequence-states-api
- baseURL: https://api.supaglue.io/engagement/v2
  baseurl_source: contract
  description: The `Sequence` Common Object represents a "sequence" in Engagements.
  name: Supaglue Sequences API
  phrasing_intents:
  - id: createSequence
    intent: Create a sequence
    question: How do I create a new sequence in Outreach?
  - id: listSequences
    intent: List sequences
    question: What sequences have I set up in Outreach or Apollo?
  - id: getSequence
    intent: Get a sequence
    question: What steps and status does one sequence have?
  - id: createSequenceStep
    intent: Add a step to a sequence
    question: How do I add an email step to an existing sequence?
  - id: updateSequenceStep
    intent: Update a sequence step
    question: How do I edit an email step inside a sequence?
  phrasing_ops: 5
  slug: supaglue-sequences-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The StandardObjects API from Supaglue — 2 operation(s) for standardobjects.
  name: Supaglue StandardObjects API
  phrasing_intents:
  - id: createStandardObjectRecord
    intent: Create a record on a standard object
    question: How do I create a new contact record in a CRM?
  - id: listStandardObjectRecords
    intent: List records of a standard object
    question: How do I pull all contacts from a CRM provider into my app?
  - id: updateStandardObjectRecord
    intent: Update a standard object record
    question: How do I update an existing contact record?
  - id: getStandardObjectRecord
    intent: Get a standard object record
    question: How do I fetch one contact record by its ID?
  - id: listStandardObjects
    intent: List standard objects
    question: Which standard objects are available for my CRM?
  phrasing_ops: 5
  slug: supaglue-standardobjects-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: A `Standard Object Schema` is an object schema of a standard object type supported by the provider.
  name: Supaglue StandardObjectSchemas API
  phrasing_intents:
  - id: listStandardObjectSchemas
    intent: List standard object schemas
    question: What standard object schemas are available for my CRM provider?
  phrasing_ops: 1
  slug: supaglue-standardobjectschemas-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `SyncConfig` is a configuration for how to sync your Customers' data from a Provider to a Destination on a schedule.
  name: Supaglue SyncConfigs API
  phrasing_intents:
  - id: getSyncConfigs
    intent: List data sync configurations
    question: Which sync configurations exist for my data destinations?
  - id: createSyncConfig
    intent: Create a data sync configuration
    question: How do I set up a new sync config for a destination?
  - id: getSyncConfig
    intent: Get a data sync configuration
    question: What config is a particular sync config using?
  - id: updateSyncConfig
    intent: Update a data sync configuration
    question: Can I change the config of an existing sync config?
  - id: deleteSyncConfig
    intent: Delete a data sync configuration
    question: How do I remove a sync config?
  phrasing_ops: 5
  slug: supaglue-syncconfigs-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `SyncRun` is a single execution of a Sync at a point in time.
  name: Supaglue SyncRuns API
  phrasing_intents:
  - id: getSyncRuns
    intent: List sync runs
    question: Which sync runs have failed?
  phrasing_ops: 1
  slug: supaglue-syncruns-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `Sync` is a way for a Customer to sync data from a Provider to a Destination on a schedule.
  name: Supaglue Syncs API
  phrasing_intents:
  - id: getSyncs
    intent: List syncs for a customer
    question: Which syncs are running for my customer?
  - id: pauseSync
    intent: Pause a customer's sync
    question: How do I pause a customer's sync for a provider?
  - id: resumeSync
    intent: Resume a customer's sync
    question: How do I restart a paused sync for a customer?
  - id: triggerSync
    intent: Trigger a sync now
    question: How do I kick off a sync immediately instead of waiting for the schedule?
  phrasing_ops: 4
  slug: supaglue-syncs-api
- baseURL: https://api.supaglue.io/ticketing/v2
  baseurl_source: contract
  description: The Tag object is used to represent a tag or label for a ticket.
  name: Supaglue Tags API
  phrasing_intents:
  - id: listTags
    intent: List ticketing tags
    question: What tags exist on my ticketing provider?
  - id: getTag
    intent: Get a ticketing tag
    question: How do I look up one tag on my ticketing provider?
  phrasing_ops: 2
  slug: supaglue-tags-api
- baseURL: https://api.supaglue.io/ticketing/v2
  baseurl_source: contract
  description: The Team object is used to represent a team within the company receiving the ticket.
  name: Supaglue Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in our ticketing system?
  - id: getTeam
    intent: Get a team
    question: How do I look up one team by its ID?
  phrasing_ops: 2
  slug: supaglue-teams-api
- baseURL: https://api.supaglue.io/ticketing/v2
  baseurl_source: contract
  description: The Ticket object is used to represent a ticket or a task within a system.
  name: Supaglue Tickets API
  phrasing_intents:
  - id: listTickets
    intent: List tickets
    question: How do I get all tickets from a help desk provider?
  - id: createTicket
    intent: Create a ticket
    question: How do I open a new support ticket through the unified API?
  - id: getTicket
    intent: Get a ticket
    question: How do I fetch one ticket by its ID?
  - id: updateTicket
    intent: Update a ticket
    question: How do I close or change an existing ticket?
  phrasing_ops: 4
  slug: supaglue-tickets-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: The `User` Common Object represents a "user" that can log in to CRMs.
  name: Supaglue Users API
  phrasing_intents:
  - id: listUsers
    intent: List users across all connected apps
    question: How do I get all users from HubSpot, Dynamics and Intercom in one call?
  - id: getUser
    intent: Get a user across all connected apps
    question: How do I look up a single user across HubSpot, Dynamics and Intercom?
  phrasing_ops: 2
  slug: supaglue-users-api
- baseURL: https://api.supaglue.io/marketing-automation/v2
  baseurl_source: contract
  description: Endpoints for managing and submitting forms
  name: Supaglue Forms API
  phrasing_intents:
  - id: submitForm
    intent: Submit a form
    question: How do I submit a form to a third-party provider?
  - id: listForms
    intent: List forms
    question: Which forms are available to submit?
  - id: getFormFields
    intent: Get a form's fields
    question: What fields does a given form have?
  phrasing_ops: 3
  slug: supaglue-forms-api
- baseURL: https://api.supaglue.io/data/v2
  baseurl_source: contract
  description: Hubspot is a CRM Provider.
  name: Supaglue Hubspot API
  phrasing_intents:
  - id: listHubspotContacts
    intent: List HubSpot contacts
    question: How do I pull HubSpot contacts into my database?
  - id: listHubspotCompanies
    intent: List HubSpot companies
    question: How do I sync HubSpot companies?
  phrasing_ops: 2
  slug: supaglue-hubspot-api
- baseURL: https://api.supaglue.io/actions/v2
  baseurl_source: contract
  description: Passthrough operations to underlying providers.
  name: Supaglue Passthrough API
  phrasing_intents:
  - id: sendPassthroughRequest
    intent: Send a raw request to a provider
    question: How do I call a provider's API directly through Supaglue?
  phrasing_ops: 1
  slug: supaglue-passthrough-api
- baseURL: https://api.supaglue.io/enrichment/v2
  baseurl_source: contract
  description: Relating to enrichment data that is derived from information about a Person. This may include demographic and firmographic data.
  name: Supaglue Persons API
  phrasing_intents:
  - id: enrichPerson
    intent: Enrich a person record from a company email
    question: Can I enrich a person's profile from their company email address?
  phrasing_ops: 1
  slug: supaglue-persons-api
- baseURL: https://api.supaglue.io/data/v2
  baseurl_source: contract
  description: Salesforce is a CRM Provider.
  name: Supaglue Salesforce API
  phrasing_intents:
  - id: listSalesforceContacts
    intent: List Salesforce contacts
    question: How do I pull Salesforce contacts into my database?
  - id: listSalesforceAccounts
    intent: List Salesforce accounts
    question: How do I pull Salesforce accounts into my database?
  phrasing_ops: 2
  slug: supaglue-salesforce-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: The Webhook Events API from Supaglue — 0 operation(s) for webhook events.
  name: Supaglue Webhook Events API
  slug: supaglue-webhook-events-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: A `Custom Object Schema` is an object schema defined by the user.
  name: Supaglue Custom Object Schemas API
  phrasing_intents:
  - id: listCustomObjectSchemas
    intent: List custom object schemas
    question: Which custom object types have I defined in my CRM?
  - id: createCustomObjectSchema
    intent: Create a custom object schema
    question: How do I add a new custom object type to my CRM?
  - id: getCustomObjectSchema
    intent: Get a custom object schema
    question: What fields does a specific custom object type have?
  - id: updateCustomObjectSchema
    intent: Update a custom object schema
    question: How do I change the fields of an existing custom object?
  phrasing_ops: 4
  slug: supaglue-custom-object-schemas-api
- baseURL: https://api.supaglue.io/crm/v2
  baseurl_source: declared
  description: A `Custom Object` is an instance of a `Custom Object Schema`.
  name: Supaglue Custom Objects API
  phrasing_intents:
  - id: createCustomObjectRecord
    intent: Create a custom object record
    question: How do I add a new record to a custom object in my CRM?
  - id: listCustomObjectRecords
    intent: List records of a custom object
    question: How do I pull all the records of a custom object from my CRM?
  - id: updateCustomObjectRecord
    intent: Update a custom object record
    question: How do I change an existing record in a custom object?
  - id: getCustomObjectRecord
    intent: Get a custom object record
    question: How do I fetch one custom object record by its ID?
  - id: listCustomObjects
    intent: List custom objects (deprecated)
    question: Which custom objects have I defined in my CRM?
  phrasing_ops: 5
  slug: supaglue-custom-objects-api
- baseURL: https://api.supaglue.io/mgmt/v2
  baseurl_source: contract
  description: A `Schema Mapping` is a mapping between a Schema field and fields in your customer's Provider object.
  name: Supaglue Schema Mappings API
  phrasing_intents:
  - id: listFieldMappings
    intent: List field mappings
    question: Which field mappings are configured for my customer?
  - id: updateObjectFieldMappings
    intent: Update field mappings for an object
    question: How do I change how a field maps for an object?
  phrasing_ops: 2
  slug: supaglue-schema-mappings-api
artifact_total: 102
asyncapis:
- description: ''
  name: Supaglue Webhooks
  slug: supaglue-webhooks
collections:
- collection_type: open
  name: Unified CRM Accounts API
  slug: open-supaglue-accounts-api
- collection_type: open
  name: Actions API
  slug: open-supaglue-actions-api
- collection_type: open
  name: Unified CRM Accounts Associations API
  slug: open-supaglue-associations-api
- collection_type: open
  name: Unified CRM Accounts AssociationSchemas API
  slug: open-supaglue-associationschemas-api
- collection_type: open
  name: Unified CRM Accounts Attachments API
  slug: open-supaglue-attachments-api
- collection_type: open
  name: Unified CRM Accounts Collections API
  slug: open-supaglue-collections-api
- collection_type: open
  name: Unified CRM Accounts Comments API
  slug: open-supaglue-comments-api
- collection_type: open
  name: Unified CRM Accounts Connections API
  slug: open-supaglue-connections-api
- collection_type: open
  name: Unified CRM Accounts ConnectionSyncConfigs API
  slug: open-supaglue-connectionsyncconfigs-api
- collection_type: open
  name: Unified CRM Accounts Contacts API
  slug: open-supaglue-contacts-api
- collection_type: open
  name: Unified CRM API
  slug: open-supaglue-crm-api
- collection_type: open
  name: Unified CRM Accounts Customers API
  slug: open-supaglue-customers-api
- collection_type: open
  name: Unified CRM Accounts CustomObjects API
  slug: open-supaglue-customobjects-api
- collection_type: open
  name: Unified CRM Accounts CustomObjectSchemas API
  slug: open-supaglue-customobjectschemas-api
- collection_type: open
  name: Data Listing API
  slug: open-supaglue-data-api
- collection_type: open
  name: Unified CRM Accounts Destinations API
  slug: open-supaglue-destinations-api
- collection_type: open
  name: Unified Engagement API
  slug: open-supaglue-engagement-api
- collection_type: open
  name: Unified Enrichment API
  slug: open-supaglue-enrichment-api
- collection_type: open
  name: Unified CRM Accounts Entities API
  slug: open-supaglue-entities-api
- collection_type: open
  name: Unified CRM Accounts EntityMappings API
  slug: open-supaglue-entitymappings-api
- collection_type: open
  name: Unified CRM Accounts Leads API
  slug: open-supaglue-leads-api
- collection_type: open
  name: Unified CRM Accounts Lists API
  slug: open-supaglue-lists-api
- collection_type: open
  name: Unified CRM Accounts Magic Links API
  slug: open-supaglue-magic-links-api
- collection_type: open
  name: Unified CRM Accounts Mailboxes API
  slug: open-supaglue-mailboxes-api
- collection_type: open
  name: Management API
  slug: open-supaglue-management-api
- collection_type: open
  name: Unified Enrichment API
  slug: open-supaglue-marketing-automation-api
- collection_type: open
  name: Metadata API
  slug: open-supaglue-metadata-api
- collection_type: open
  name: Unified CRM Accounts Opportunities API
  slug: open-supaglue-opportunities-api
- collection_type: open
  name: Unified CRM Accounts Properties API
  slug: open-supaglue-properties-api
- collection_type: open
  name: Unified CRM Accounts Providers API
  slug: open-supaglue-providers-api
- collection_type: open
  name: Unified CRM Accounts SchemaMappings API
  slug: open-supaglue-schemamappings-api
- collection_type: open
  name: Unified CRM Accounts Schemas API
  slug: open-supaglue-schemas-api
- collection_type: open
  name: Unified CRM Accounts Sequence States API
  slug: open-supaglue-sequence-states-api
- collection_type: open
  name: Unified CRM Accounts Sequences API
  slug: open-supaglue-sequences-api
- collection_type: open
  name: Unified CRM Accounts StandardObjects API
  slug: open-supaglue-standardobjects-api
- collection_type: open
  name: Unified CRM Accounts StandardObjectSchemas API
  slug: open-supaglue-standardobjectschemas-api
- collection_type: open
  name: Unified CRM Accounts SyncConfigs API
  slug: open-supaglue-syncconfigs-api
- collection_type: open
  name: Unified CRM Accounts SyncRuns API
  slug: open-supaglue-syncruns-api
- collection_type: open
  name: Unified CRM Accounts Syncs API
  slug: open-supaglue-syncs-api
- collection_type: open
  name: Unified CRM Accounts Tags API
  slug: open-supaglue-tags-api
- collection_type: open
  name: Unified CRM Accounts Teams API
  slug: open-supaglue-teams-api
- collection_type: open
  name: Unified Ticketing API (Preview)
  slug: open-supaglue-ticketing-api
- collection_type: open
  name: Unified CRM Accounts Tickets API
  slug: open-supaglue-tickets-api
- collection_type: open
  name: Unified CRM Accounts Users API
  slug: open-supaglue-users-api
common:
- group: company
  title: ''
  type: Website
  url: https://supaglue.io
- group: commercial
  title: MIT
  type: License
  url: https://github.com/supaglue-labs/supaglue/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/supaglue/capabilities/supaglue-capability-edges.yml
  title: Supaglue Business Capability Map
  type: CapabilityMap
  url: capabilities/supaglue-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/supaglue/agentic-access/supaglue-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/supaglue-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/supaglue/authentication/supaglue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supaglue-authentication.yml
- group: design
  href: https://artifacts.apis.io/supaglue/conventions/supaglue-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supaglue-conventions.yml
- group: design
  href: https://artifacts.apis.io/supaglue/errors/supaglue-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supaglue-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supaglue/data-model/supaglue-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supaglue-data-model.yml
- group: design
  href: https://artifacts.apis.io/supaglue/lifecycle/supaglue-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/supaglue-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/supaglue/changelog/supaglue-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/supaglue-changelog.yml
- group: design
  href: https://artifacts.apis.io/supaglue/conformance/supaglue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supaglue-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://github.com/supaglue-labs/supaglue/blob/main/docs/docs/security_legal/security.md
- group: design
  href: https://artifacts.apis.io/supaglue/components/supaglue-components.yml
  title: ''
  type: Components
  url: components/supaglue-components.yml
- group: build
  href: https://artifacts.apis.io/supaglue/packages/supaglue-packages.yml
  title: ''
  type: Packages
  url: packages/supaglue-packages.yml
- group: design
  href: https://artifacts.apis.io/supaglue/asyncapi/supaglue-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/supaglue-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/supaglue/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/supaglue/llms/supaglue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supaglue-llms.txt
- group: auth
  href: https://artifacts.apis.io/supaglue/security/supaglue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supaglue-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/supaglue/security/supaglue-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supaglue-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/supaglue-labs/supaglue/blob/main/SECURITY.md
- group: operate
  href: https://artifacts.apis.io/supaglue/rate-limits/supaglue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supaglue-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/supaglue/plans/supaglue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supaglue-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/supaglue/finops/supaglue-finops.yml
  title: ''
  type: FinOps
  url: finops/supaglue-finops.yml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-actions-overlay.yaml
  title: Supaglue actions overlay
  type: Overlay
  url: overlays/supaglue-actions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-crm-overlay.yaml
  title: Supaglue crm overlay
  type: Overlay
  url: overlays/supaglue-crm-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-data-overlay.yaml
  title: Supaglue data overlay
  type: Overlay
  url: overlays/supaglue-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-engagement-overlay.yaml
  title: Supaglue engagement overlay
  type: Overlay
  url: overlays/supaglue-engagement-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-enrichment-overlay.yaml
  title: Supaglue enrichment overlay
  type: Overlay
  url: overlays/supaglue-enrichment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-management-overlay.yaml
  title: Supaglue management overlay
  type: Overlay
  url: overlays/supaglue-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-marketing-automation-overlay.yaml
  title: Supaglue marketing-automation overlay
  type: Overlay
  url: overlays/supaglue-marketing-automation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-metadata-overlay.yaml
  title: Supaglue metadata overlay
  type: Overlay
  url: overlays/supaglue-metadata-overlay.yaml
- group: other
  href: https://artifacts.apis.io/supaglue/overlays/supaglue-ticketing-overlay.yaml
  title: Supaglue ticketing overlay
  type: Overlay
  url: overlays/supaglue-ticketing-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/supaglue-labs/supaglue/tree/main/docs/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/supaglue-labs/supaglue/tree/main/docs/docs/api/v2
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/supaglue-labs/supaglue/blob/main/docs/docs/quickstart.mdx
- group: other
  title: ''
  type: API Introduction
  url: https://github.com/supaglue-labs/supaglue/blob/main/docs/docs/api/introduction.mdx
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/supaglue-labs/supaglue
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supaglue-labs
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/orgs/supaglue-labs/projects/4/views/1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/supaglue-labs/supaglue/blob/main/docs/docs/security_legal/terms.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/supaglue-labs/supaglue/blob/main/docs/docs/security_legal/privacy.md
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/supaglue
- group: company
  title: ''
  type: X (Twitter)
  url: https://twitter.com/supaglue_labs
- group: commercial
  href: https://artifacts.apis.io/supaglue/terms/supaglue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supaglue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supaglue/privacy/supaglue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supaglue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supaglue/compliance/supaglue-compliance.yml
  title: ''
  type: Attestations
  url: compliance/supaglue-compliance.yml
- group: other
  href: https://artifacts.apis.io/supaglue/eligibility/supaglue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supaglue-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/supaglue/data-license/supaglue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supaglue-data-license.yml
created: '2026-03-27'
description: 'Supaglue was an open-source unified API platform for B2B SaaS product integrations: a single contract for CRM, engagement, ticketing, enrichment and marketing-automation objects projected across 30+ third-party providers (Salesforce, HubSpot, Pipedrive, Outreach, Salesloft, Zendesk, Apollo and more), plus managed OAuth to those providers, managed syncs into the customer''s own warehouse (Postgres, BigQuery, Snowflake, Redshift, S3), a passthrough escape hatch to native provider APIs, and a Management API to configure customers, connections, schemas, entities and sync schedules. Nine first-party OpenAPI documents (v2, x-api-key auth) and nine typed webhook events were published. THE SERVICE IS RETIRED: the GitHub repository (github.com/supaglue-labs) was archived by its owner on 2024-03-10, api.supaglue.io and app.supaglue.io no longer resolve, and supaglue.com now redirects to a HugeDomains sale listing. The MIT-licensed code remains self-hostable, and the contract is preserved
  here as the historical record of a well-shaped unified API.'
examples:
- key_count: 4
  name: Supaglue List Contacts Example
  slug: supaglue-list-contacts-example
finops:
- has_sources: true
  method: derived
  name: Supaglue Finops
  primary_unit: ''
  service_category: ''
  slug: supaglue-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supaglue.png
json_schemas:
- name: Supaglue CRM Contact
  property_count: 15
  slug: supaglue-contact
json_structures:
- name: Supaglue Crm Structure
  property_count: 0
  slug: supaglue-crm-structure
jsonld:
- class_count: 0
  name: Supaglue Context
  property_count: 22
  slug: supaglue-context
layout: provider
modified: '2026-09-16'
name: Supaglue
nav: Providers
network: true
overview: 'Supaglue publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Accounts API, Associations API, AssociationSchemas API, and 38 more. Tagged areas include CRM, HRIS, Unified API, Open Source, and Integration.


  The Supaglue catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Supaglue''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, and 43 more developer resources.'
plans:
- name: Supaglue Plans Pricing
  plan_count: 1
  slug: supaglue-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Supaglue Rate Limits
  slug: supaglue-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Supaglue — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: supaglue-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Supaglue API Rules
  rule_count: 10
  severity_counts:
    error: 0
    hint: 0
    info: 6
    warn: 4
  slug: supaglue-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.29
      facet: regulatory
      mean: 18.8
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.17
  coverage:
    artifact_dirs: 43
    catalog_earned: 60.5
    catalog_earned_first_party: 8.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 65.2
    developer_ergonomics: 41.3
    discoverability: 71.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/supaglue/supaglue-2026-08-17T083633.png
security:
- kind: authentication
  name: Supaglue Authentication
  slug: supaglue-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Supaglue Domain Security
  slug: supaglue-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Supaglue Vulnerability Disclosure
  slug: supaglue-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Connect a customer to a third-party provider
  slug: supaglue-connect-a-customer
  url: https://artifacts.apis.io/supaglue/skills/supaglue-connect-a-customer.md
- name: Read and write CRM records through the unified API
  slug: supaglue-read-and-write-crm-records
  url: https://artifacts.apis.io/supaglue/skills/supaglue-read-and-write-crm-records.md
- name: Configure and run a managed sync into your warehouse
  slug: supaglue-run-a-managed-sync
  url: https://artifacts.apis.io/supaglue/skills/supaglue-run-a-managed-sync.md
slug: supaglue
tags:
- CRM
- HRIS
- Unified API
- Open Source
- Integration
- Sales Engagement
- Ticketing
- Data Synchronization
- Marketing Automation
- Data Enrichment
- Webhook
- Archived
website: https://supaglue.io
---
