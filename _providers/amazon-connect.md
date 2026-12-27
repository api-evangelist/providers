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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 253
  human_in_the_loop: 8
  name: Amazon Connect Agentic Access
  operation_count: 418
  slug: amazon-connect-agentic-access
  summary_line: 418 operations · 253 acting · 8 human-in-the-loop
api_count: 98
apis:
- description: Amazon Connect Streams is a browser-based integration API and JavaScript SDK that enables embedding and controlling the Amazon Connect Contact Control Panel (CCP) within your web application or CRM sy
  name: Amazon Connect Streams SDK
  slug: amazon-connect-streams-sdk
- description: The Amazon AppIntegrations service enables you to configure and reuse connections to external applications, powering third-party integrations in the Amazon Connect agent workspace.
  name: Amazon AppIntegrations API
  slug: amazon-appintegrations-api
- description: 'Amazon Connect Contact Lens enables you to analyze conversations between customers and agents using speech transcription, natural language processing, and intelligent search capabilities. It performs '
  name: Amazon Connect Contact Lens API
  slug: amazon-connect-contact-lens-api
- description: With the outbound campaigns feature of Amazon Connect, you can create high-volume outbound campaigns for appointment reminders, telemarketing, subscription renewals, or debt collection.
  name: Amazon Connect Outbound Campaigns API
  slug: amazon-connect-outbound-campaigns-api
- description: The outbound campaigns V2 API provides an updated interface for creating high-volume outbound campaigns including multi-channel support and availability in all Amazon Connect regions.
  name: Amazon Connect Outbound Campaigns V2 API
  slug: amazon-connect-outbound-campaigns-v2-api
- description: With Amazon Connect Cases, agents can track and manage customer issues that require multiple interactions, follow-up tasks, and teams in your contact center. A case represents a customer issue includi
  name: Amazon Connect Cases API
  slug: amazon-connect-cases-api-2
- description: The Amazon Connect Participant Service enables managing chat participants including agents, customers, and managers. Use it to send messages and events, manage connection state, share attachments, and
  name: Amazon Connect Participant Service API
  slug: amazon-connect-participant-service-api
- description: Amazon Connect Customer Profiles provides a unified customer profile for your contact center with pre-built connectors powered by AppFlow that make it easy to combine customer information from third-p
  name: Amazon Connect Customer Profiles API
  slug: amazon-connect-customer-profiles-api
- description: Amazon Q in Connect is a generative AI customer service assistant built on Amazon Bedrock. It provides real-time recommendations to help contact center agents resolve customer issues quickly and accur
  name: Amazon Q Connect API
  slug: amazon-q-connect-api
- description: Amazon Connect Voice ID provides real-time caller authentication and fraud risk detection to make voice interactions in contact centers more secure and efficient. Note - Voice ID end of support is sch
  name: Amazon Voice ID API
  slug: amazon-voice-id-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing agent status configurations
  name: Amazon Connect Agent Statuses API
  phrasing_intents:
  - id: ListAgentStatuses
    intent: List agent statuses
    question: What agent statuses are available in my contact center?
  phrasing_ops: 1
  slug: amazon-connect-agent-statuses-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for authentication and federation
  name: Amazon Connect Authentication API
  phrasing_intents:
  - id: GetFederationToken
    intent: Get a SAML federation token for a user
    question: How does a SAML user sign in to Connect Customer with their IAM credentials?
  phrasing_ops: 1
  slug: amazon-connect-authentication-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing contact flows
  name: Amazon Connect Contact Flows API
  phrasing_intents:
  - id: AssociatePhoneNumberContactFlow
    intent: Associate a contact flow with a phone number
    question: How do I attach a contact flow to a phone number?
  - id: DisassociatePhoneNumberContactFlow
    intent: Remove a contact flow from a phone number
    question: How do I detach a contact flow from a phone number?
  - id: CreateContactFlow
    intent: Create a contact flow
    question: How do I create a new contact flow for a phone number?
  - id: DeleteContactFlow
    intent: Delete a contact flow
    question: How do I delete a contact flow I no longer use?
  - id: DescribeContactFlow
    intent: Get a contact flow's details
    question: What type and content does a particular contact flow have?
  - id: ListContactFlows
    intent: List contact flows in an instance
    question: Which contact flows exist in my Connect instance?
  phrasing_ops: 6
  slug: amazon-connect-contact-flows-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing contacts and contact interactions
  name: Amazon Connect Contacts API
  phrasing_intents:
  - id: BatchPutContact
    intent: Create a batch of outbound dial requests
    question: How do I bulk-create contacts for outbound campaigns?
  - id: CreateContact
    intent: Create a voice, email or task contact
    question: How do I create an outbound voice call contact?
  - id: CreateParticipant
    intent: Add a participant to a chat or WebRTC call
    question: How do I add a custom participant to an ongoing chat?
  - id: CreatePersistentContactAssociation
    intent: Enable chat rehydration for a contact
    question: How do I keep a chat alive across a contact's lifespan?
  - id: DeleteContactData
    intent: Redact PII from a terminated contact
    question: How do I permanently remove a customer's phone number from a contact?
  - id: DescribeContact
    intent: Get details of a contact
    question: What phone number did a customer call from?
  - id: UpdateContact
    intent: Update a contact's attributes
    question: How do I change the name or description of a contact?
  - id: DismissUserContact
    intent: Dismiss a contact from an agent's CCP
    question: How do I dismiss a missed contact so an agent can take another?
  phrasing_ops: 43
  slug: amazon-connect-contacts-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing hours of operation configurations
  name: Amazon Connect Hours of Operations API
  phrasing_intents:
  - id: CreateHoursOfOperation
    intent: Create hours of operation
    question: How do I define when my queues are open for business?
  - id: DeleteHoursOfOperation
    intent: Delete hours of operation
    question: How do I remove hours of operation I no longer use?
  - id: DescribeHoursOfOperation
    intent: Get hours of operation
    question: What days and times are my hours of operation set to?
  - id: UpdateHoursOfOperation
    intent: Update hours of operation
    question: Can I change the hours of operation after creating it?
  - id: UpdateQueueHoursOfOperation
    intent: Set hours of operation for a queue
    question: How do I make a queue follow a specific hours of operation?
  - id: ListHoursOfOperations
    intent: List hours of operation
    question: Which hours of operation are defined in my instance?
  phrasing_ops: 6
  slug: amazon-connect-hours-of-operations-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Amazon Connect instances
  name: Amazon Connect Instances API
  phrasing_intents:
  - id: CreateInstance
    intent: Create a Connect Customer instance
    question: How do I create a new Connect Customer instance with inbound and outbound calling?
  - id: ListInstances
    intent: List active Connect Customer instances
    question: Which Connect Customer instances do I have in active, creating or failed state?
  - id: DeleteInstance
    intent: Delete a Connect Customer instance
    question: How do I delete a Connect Customer instance?
  - id: DescribeInstance
    intent: Describe a Connect Customer instance
    question: What is the current state of my Connect Customer instance?
  phrasing_ops: 4
  slug: amazon-connect-instances-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for retrieving real-time and historical metrics
  name: Amazon Connect Metrics API
  phrasing_intents:
  - id: CreateMetric
    intent: Create a custom metric
    question: How do I create a custom metric that combines existing metrics?
  - id: ListMetrics
    intent: List custom metrics definitions
    question: Which custom metrics have I defined in my Connect instance?
  - id: DeleteMetric
    intent: Delete a custom metric
    question: How do I remove a custom metric I no longer use?
  - id: DescribeMetric
    intent: Get a custom metric definition
    question: What calculation and unit does one of my custom metrics use?
  - id: GetContactMetrics
    intent: Get a contact's queue position and wait time
    question: How many callers are ahead of a specific contact in the queue?
  - id: GetCurrentMetricData
    intent: Get real-time metrics for an instance
    question: How many agents are online right now?
  - id: GetCurrentUserData
    intent: Get real-time user data for an instance
    question: Which agents are currently on the phone or in a queue?
  - id: GetMetricData
    intent: Get historical metrics for an instance
    question: How many contacts came in last month?
  phrasing_ops: 9
  slug: amazon-connect-metrics-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing queues
  name: Amazon Connect Queues API
  phrasing_intents:
  - id: CreateQueue
    intent: Create a queue for routing calls
    question: How do I create a new queue for inbound calls in Amazon Connect?
  - id: DeleteQueue
    intent: Delete a queue
    question: How do I remove a queue I no longer use?
  - id: DescribeQueue
    intent: Get details of one queue
    question: What are the settings of a specific queue?
  - id: ListRoutingProfileQueues
    intent: List queues assigned to a routing profile
    question: Which queues are assigned to a given routing profile?
  - id: UpdateRoutingProfileQueues
    intent: Reorder queues on a routing profile
    question: How do I change the order of queues on a routing profile?
  - id: ListQueues
    intent: List queues in an instance
    question: What queues exist in my Connect instance?
  phrasing_ops: 6
  slug: amazon-connect-queues-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing routing profiles
  name: Amazon Connect Routing Profiles API
  phrasing_intents:
  - id: CreateRoutingProfile
    intent: Create a routing profile
    question: How do I create a routing profile that agents can use to handle calls?
  - id: DeleteRoutingProfile
    intent: Delete a routing profile
    question: How do I delete a routing profile I no longer use?
  - id: DescribeRoutingProfile
    intent: Get a routing profile
    question: What inbound and outbound queues are attached to a routing profile?
  - id: UpdateUserRoutingProfile
    intent: Assign a routing profile to a user
    question: How do I give a specific agent a routing profile?
  - id: ListRoutingProfiles
    intent: List routing profiles in an instance
    question: Which routing profiles exist in my instance?
  phrasing_ops: 5
  slug: amazon-connect-routing-profiles-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing security profiles
  name: Amazon Connect Security Profiles API
  phrasing_intents:
  - id: CreateSecurityProfile
    intent: Create a security profile
    question: How do I create a security profile to restrict what agents can access?
  - id: DeleteSecurityProfile
    intent: Delete a security profile
    question: How do I remove a security profile I no longer use?
  - id: DescribeSecurityProfile
    intent: Get a security profile's details
    question: What permissions and hierarchy restrictions does a given security profile have?
  - id: UpdateSecurityProfile
    intent: Update a security profile
    question: How do I change the permissions on an existing security profile?
  - id: UpdateUserSecurityProfiles
    intent: Assign security profiles to a user
    question: How do I give a user several security profiles?
  - id: ListSecurityProfiles
    intent: List security profiles for an instance
    question: Which security profiles exist in my Connect instance?
  phrasing_ops: 6
  slug: amazon-connect-security-profiles-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for tagging Amazon Connect resources
  name: Amazon Connect Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Connect resource
    question: What tags are on a Connect instance or queue?
  - id: TagResource
    intent: Tag a Connect resource
    question: How do I tag a Connect queue or flow with a key and value?
  - id: UntagResource
    intent: Remove tags from a Connect resource
    question: How do I remove a tag from a Connect queue?
  - id: ListTagsForResource
    intent: List tags on a resource (legacy path)
    question: What tags exist on a resource using the older /tags path?
  - id: TagResource
    intent: Tag a resource (legacy path)
    question: How do I tag a resource using the older /tags path?
  - id: UntagResource
    intent: Remove tags from a resource (legacy path)
    question: How do I remove tags from a resource using the older /tags path?
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are on an Amazon Connect instance or flow?
  - id: TagResource
    intent: Tag a resource with key-value pairs
    question: How do I label an Amazon Connect resource?
  phrasing_ops: 10
  slug: amazon-connect-tags-api
- baseURL: https://connect.amazonaws.com
  baseurl_source: declared
  description: Operations for managing Amazon Connect users and agents
  name: Amazon Connect Users API
  phrasing_intents:
  - id: AssociateTrafficDistributionGroupUser
    intent: Add an agent to a traffic distribution group
    question: How do I put an agent into a traffic distribution group?
  - id: DisassociateTrafficDistributionGroupUser
    intent: Remove an agent from a traffic distribution group
    question: How do I take an agent out of a traffic distribution group?
  - id: ListTrafficDistributionGroupUsers
    intent: List users in a traffic distribution group
    question: Which agents are assigned to a traffic distribution group?
  - id: CreateUser
    intent: Create a user account in Connect Customer
    question: How do I add a new agent to Connect Customer?
  - id: DeleteUser
    intent: Delete a user account
    question: How do I remove an agent from Connect Customer?
  - id: DescribeUser
    intent: Get a user's details
    question: What routing profile and security profile does a user have?
  - id: GetFederationToken
    intent: Get a SAML federation token
    question: How do I get a federation token for SAML sign-in?
  - id: UpdateUserRoutingProfile
    intent: Change a user's routing profile
    question: How do I assign a different routing profile to an agent?
  phrasing_ops: 11
  slug: amazon-connect-users-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Agent Status API from Amazon Connect — 2 operation(s) for connect agent status.
  name: Amazon Connect Connect Agent Status API
  phrasing_intents:
  - id: CreateAgentStatus
    intent: Create an agent status
    question: How do I add a new agent status like On Break or Away?
  - id: ListAgentStatuses
    intent: List agent statuses
    question: What agent statuses are available in my contact center?
  - id: DescribeAgentStatus
    intent: Describe an agent status
    question: What state and display order does a specific agent status have?
  - id: UpdateAgentStatus
    intent: Update an agent status
    question: How do I rename an existing agent status?
  phrasing_ops: 4
  slug: amazon-connect-agent-status-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Alias API from Amazon Connect — 4 operation(s) for connect alias.
  name: Amazon Connect Connect Alias API
  phrasing_intents:
  - id: CreateContactFlowAlias
    intent: Create an alias for a contact flow
    question: How do I point a named alias at a specific version of a contact flow?
  - id: CreateContactFlowModuleAlias
    intent: Create an alias for a contact flow module
    question: How do I create a named alias for a contact flow module?
  - id: DeleteContactFlowAlias
    intent: Delete a contact flow alias
    question: Does deleting a flow alias remove the flow version it points to?
  - id: DescribeContactFlowAlias
    intent: Look up a contact flow alias
    question: Which flow version does a given flow alias point to?
  - id: UpdateContactFlowAlias
    intent: Change a contact flow alias
    question: Can I change which flow version an alias points to?
  - id: DeleteContactFlowModuleAlias
    intent: Remove a flow module alias
    question: Can I delete an alias without removing the module version it points to?
  - id: DescribeContactFlowModuleAlias
    intent: Look up a flow module alias
    question: Which version of a flow module does an alias point to?
  - id: UpdateContactFlowModuleAlias
    intent: Change a contact flow module alias
    question: Can I change which module version a flow module alias points to?
  phrasing_ops: 8
  slug: amazon-connect-alias-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Association API from Amazon Connect — 1 operation(s) for connect association.
  name: Amazon Connect Connect Association API
  phrasing_intents:
  - id: AssociateAnalyticsDataSet
    intent: Associate an analytics dataset with an instance
    question: How do I associate a dataset with my analytics data instance?
  - id: DisassociateAnalyticsDataSet
    intent: Disassociate an analytics dataset from an instance
    question: How do I remove a dataset association from my analytics data instance?
  - id: ListAnalyticsDataAssociations
    intent: List analytics data associations for an instance
    question: Which datasets are associated with my analytics data instance?
  - id: BatchAssociateAnalyticsDataSet
    intent: Associate several analytics datasets with an instance
    question: Can I associate multiple datasets with an analytics data instance in one call?
  - id: BatchDisassociateAnalyticsDataSet
    intent: Disassociate several analytics datasets from an instance
    question: Can I remove several datasets from my analytics data instance at once?
  - id: CreateDataIntegrationAssociation
    intent: Create a data integration association
    question: How do I create a data integration association for a data destination?
  - id: ListDataIntegrationAssociations
    intent: List data integration associations in the account
    question: Which data integrations are associated in my account?
  - id: ListApplicationAssociations
    intent: List application associations for an application
    question: Which applications are associated with my application?
  phrasing_ops: 10
  slug: amazon-connect-association-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Attached Files API from Amazon Connect — 2 operation(s) for connect attached files.
  name: Amazon Connect Connect Attached Files API
  phrasing_intents:
  - id: BatchGetAttachedFileMetadata
    intent: Get metadata for several attachments
    question: Can I fetch metadata for multiple attachments at once?
  - id: StartAttachedFileUpload
    intent: Start an attachment upload to a case or email
    question: How do I upload a file attachment to a Connect customer case or email?
  - id: CompleteAttachedFileUpload
    intent: Confirm an attachment upload is complete
    question: How do I mark an attachment upload as finished?
  - id: DeleteAttachedFile
    intent: Delete an attachment and its S3 object
    question: How do I permanently delete an attachment?
  - id: GetAttachedFile
    intent: Download an approved attachment
    question: How do I download an attachment that has been approved?
  phrasing_ops: 5
  slug: amazon-connect-attached-files-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Attached Files Configurations API from Amazon Connect — 2 operation(s) for connect attached files configurations.
  name: Amazon Connect Connect Attached Files Configurations API
  phrasing_intents:
  - id: DescribeAttachedFilesConfiguration
    intent: Get the attached files config for a scope
    question: What is the maximum file size allowed for attachments in a chat scope?
  - id: UpdateAttachedFilesConfiguration
    intent: Update the attached files config for a scope
    question: How do I raise the maximum file size for chat attachments?
  - id: ListAttachedFilesConfigurations
    intent: List attached files configs for an instance
    question: Which attachment scopes exist on my instance and what are their settings?
  phrasing_ops: 3
  slug: amazon-connect-attached-files-configurations-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Attributes API from Amazon Connect — 3 operation(s) for connect attributes.
  name: Amazon Connect Connect Attributes API
  phrasing_intents:
  - id: CreateDataTableAttribute
    intent: Add an attribute to a data table
    question: How do I add a new column to a data table?
  - id: ListDataTableAttributes
    intent: List attributes of a data table
    question: What attributes exist on a data table?
  - id: DeleteDataTableAttribute
    intent: Delete a data table attribute
    question: How do I remove an attribute from a data table?
  - id: DescribeDataTableAttribute
    intent: Get a data table attribute's details
    question: What type and validation does a data table attribute have?
  - id: UpdateDataTableAttribute
    intent: Replace a data table attribute's properties
    question: How do I rename a data table attribute?
  - id: DescribeInstanceAttribute
    intent: Get an instance attribute's value
    question: What is the current value of an instance attribute?
  - id: UpdateInstanceAttribute
    intent: Update an instance attribute
    question: How do I change an instance-level attribute value?
  - id: ListInstanceAttributes
    intent: List instance attributes
    question: Which instance attributes are set on my instance?
  phrasing_ops: 9
  slug: amazon-connect-attributes-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Contact Evaluations API from Amazon Connect — 2 operation(s) for connect contact evaluations.
  name: Amazon Connect Connect Contact Evaluations API
  phrasing_intents:
  - id: DeleteContactEvaluation
    intent: Delete a contact evaluation
    question: Can I delete a contact evaluation?
  - id: DescribeContactEvaluation
    intent: Get a contact evaluation
    question: What questions and scores are on a contact evaluation?
  - id: UpdateContactEvaluation
    intent: Update a contact evaluation
    question: Can I change the answers on a contact evaluation?
  - id: ListContactEvaluations
    intent: List evaluations for a contact
    question: Which evaluations exist for a particular contact?
  - id: StartContactEvaluation
    intent: Start an evaluation for a contact
    question: How do I start an evaluation for a contact using a form?
  phrasing_ops: 5
  slug: amazon-connect-contact-evaluations-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Contact Flow Modules API from Amazon Connect — 2 operation(s) for connect contact flow modules.
  name: Amazon Connect Connect Contact Flow Modules API
  phrasing_intents:
  - id: CreateContactFlowModule
    intent: Create a reusable contact flow module
    question: How do I create a reusable module of steps for my contact flows?
  - id: DeleteContactFlowModule
    intent: Delete a contact flow module
    question: How do I remove a flow module I no longer use?
  - id: DescribeContactFlowModule
    intent: Get a contact flow module
    question: What steps and settings does a specific flow module contain?
  phrasing_ops: 3
  slug: amazon-connect-contact-flow-modules-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Content API from Amazon Connect — 3 operation(s) for connect content.
  name: Amazon Connect Connect Content API
  phrasing_intents:
  - id: UpdateContactFlowContent
    intent: Update a contact flow's content
    question: How do I change the steps in an existing contact flow?
  - id: UpdateContactFlowModuleContent
    intent: Update a contact flow module's content
    question: How do I edit a reusable contact flow module?
  - id: UpdateMetricContent
    intent: Update a custom metric's calculation or unit
    question: How do I change how a custom metric is calculated?
  phrasing_ops: 3
  slug: amazon-connect-content-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Data Tables API from Amazon Connect — 2 operation(s) for connect data tables.
  name: Amazon Connect Connect Data Tables API
  phrasing_intents:
  - id: CreateDataTable
    intent: Create a data table
    question: How do I create a new data table for storing values?
  - id: ListDataTables
    intent: List data tables in an instance
    question: Which data tables are defined in my Amazon Connect instance?
  - id: DeleteDataTable
    intent: Delete a data table
    question: How do I delete a data table and everything in it?
  - id: DescribeDataTable
    intent: Get a data table's properties
    question: What properties does a data table have, excluding its attributes and values?
  - id: UpdateDataTableMetadata
    intent: Update a data table's metadata
    question: How do I rename a data table or change its time zone?
  phrasing_ops: 5
  slug: amazon-connect-data-tables-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Email Addresses API from Amazon Connect — 3 operation(s) for connect email addresses.
  name: Amazon Connect Connect Email Addresses API
  phrasing_intents:
  - id: CreateEmailAddress
    intent: Create an email address for a queue
    question: How do I add a new email address so agents can reply from it?
  - id: DeleteEmailAddress
    intent: Delete an email address
    question: How do I remove an email address from a queue?
  - id: DescribeEmailAddress
    intent: Get an email address's details
    question: What display name and description does a given email address have?
  - id: UpdateEmailAddressMetadata
    intent: Update an email address's metadata
    question: Can I change the display name of an email address agents use?
  - id: ListQueueEmailAddresses
    intent: List email addresses a queue can use
    question: Which email addresses can agents select when replying to a queue's emails?
  phrasing_ops: 5
  slug: amazon-connect-email-addresses-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Evaluation Forms API from Amazon Connect — 2 operation(s) for connect evaluation forms.
  name: Amazon Connect Connect Evaluation Forms API
  phrasing_intents:
  - id: CreateEvaluationForm
    intent: Create an agent evaluation form
    question: How do I create a form with questions and sections to score agent performance?
  - id: ListEvaluationForms
    intent: List evaluation forms in an instance
    question: Which evaluation forms are available in my Amazon Connect instance?
  - id: DeleteEvaluationForm
    intent: Delete an evaluation form
    question: How do I delete an evaluation form?
  - id: DescribeEvaluationForm
    intent: Get an evaluation form
    question: What questions and scoring strategy does a particular evaluation form have?
  - id: UpdateEvaluationForm
    intent: Update an evaluation form version
    question: Can I change the questions on an evaluation form without creating a new version?
  phrasing_ops: 5
  slug: amazon-connect-evaluation-forms-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Extraction Definitions API from Amazon Connect — 2 operation(s) for connect extraction definitions.
  name: Amazon Connect Connect Extraction Definitions API
  phrasing_intents:
  - id: CreateExtractionDefinition
    intent: Create an extraction definition
    question: How do I extract structured data from call transcripts with generative AI?
  - id: ListExtractionDefinitions
    intent: List extraction definitions in a contact center
    question: Which extraction definitions are set up in my Amazon Connect instance?
  - id: DeleteExtractionDefinition
    intent: Delete an extraction definition
    question: How do I remove an extraction definition I no longer use?
  - id: DescribeExtractionDefinition
    intent: Describe an extraction definition
    question: What configuration does one extraction definition use?
  - id: UpdateExtractionDefinition
    intent: Update an extraction definition
    question: Can I change the prompt hint on an existing extraction definition?
  phrasing_ops: 5
  slug: amazon-connect-extraction-definitions-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Flow Associations API from Amazon Connect — 2 operation(s) for connect flow associations.
  name: Amazon Connect Connect Flow Associations API
  phrasing_intents:
  - id: AssociateFlow
    intent: Associate a resource with a flow
    question: How do I attach a flow to a phone number or other resource?
  - id: DisassociateFlow
    intent: Remove a flow from a resource
    question: How do I unlink a flow from a phone number?
  - id: GetFlowAssociation
    intent: Get the flow associated with a resource
    question: Which flow is attached to a given phone number?
  phrasing_ops: 3
  slug: amazon-connect-flow-associations-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Integration Associations API from Amazon Connect — 2 operation(s) for connect integration associations.
  name: Amazon Connect Connect Integration Associations API
  phrasing_intents:
  - id: CreateIntegrationAssociation
    intent: Associate a resource with a Connect instance
    question: How do I connect an external application to my Connect instance?
  - id: ListIntegrationAssociations
    intent: List resource associations for a Connect instance
    question: Which Amazon Web Services resources are associated with my Connect instance?
  - id: DeleteIntegrationAssociation
    intent: Remove a resource association from a Connect instance
    question: How do I disconnect a resource from my Connect instance?
  phrasing_ops: 3
  slug: amazon-connect-integration-associations-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Media API from Amazon Connect — 1 operation(s) for connect media.
  name: Amazon Connect Connect Media API
  phrasing_intents:
  - id: DeleteWorkspaceMedia
    intent: Delete a workspace logo or favicon
    question: How do I remove a favicon from my workspace?
  - id: ImportWorkspaceMedia
    intent: Upload a logo or favicon to a workspace
    question: How do I upload a company logo to my Connect workspace?
  - id: ListWorkspaceMedia
    intent: List a workspace's media assets
    question: What logos and favicons are uploaded to my Amazon Connect workspace?
  phrasing_ops: 3
  slug: amazon-connect-media-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Metadata API from Amazon Connect — 6 operation(s) for connect metadata.
  name: Amazon Connect Connect Metadata API
  phrasing_intents:
  - id: UpdateContactFlowMetadata
    intent: Update a contact flow's metadata
    question: How do I rename or describe a contact flow?
  - id: UpdateContactFlowModuleMetadata
    intent: Update a contact flow module's metadata
    question: How do I give a contact flow module a new name or description?
  - id: UpdateMetricMetadata
    intent: Update a custom metric's name or description
    question: How do I rename a custom metric in my instance?
  - id: UpdatePhoneNumberMetadata
    intent: Update a phone number's metadata
    question: How do I add a description to a phone number?
  - id: UpdateViewMetadata
    intent: Update a view's metadata
    question: Can I rename a view or change its description?
  - id: UpdateWorkspaceMetadata
    intent: Update a workspace's metadata
    question: How do I rename a workspace or change its title?
  phrasing_ops: 6
  slug: amazon-connect-metadata-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Name API from Amazon Connect — 5 operation(s) for connect name.
  name: Amazon Connect Connect Name API
  phrasing_intents:
  - id: UpdateContactFlowName
    intent: Rename a contact flow
    question: How do I rename a contact flow in Amazon Connect?
  - id: UpdateQueueName
    intent: Rename a queue
    question: How do I rename a queue in Amazon Connect?
  - id: UpdateQuickConnectName
    intent: Rename a quick connect
    question: How do I rename a quick connect in Amazon Connect?
  - id: UpdateRoutingProfileName
    intent: Rename a routing profile
    question: How do I rename a routing profile in Amazon Connect?
  - id: UpdateUserHierarchyGroupName
    intent: Rename a user hierarchy group
    question: How do I rename a user hierarchy group?
  - id: UpdateCampaignName
    intent: Rename a campaign (legacy path)
    question: How do I rename a campaign using the older campaigns path?
  - id: UpdateCampaignName
    intent: Rename a campaign (v2 path)
    question: How do I rename a campaign with the v2 campaigns endpoint?
  phrasing_ops: 7
  slug: amazon-connect-name-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Notifications API from Amazon Connect — 4 operation(s) for connect notifications.
  name: Amazon Connect Connect Notifications API
  phrasing_intents:
  - id: CreateNotification
    intent: Send a notification to users
    question: How do I send a banner-style notification to all users in my instance?
  - id: ListNotifications
    intent: List notifications in an instance
    question: What notifications have been sent across my Amazon Connect instance?
  - id: DeleteNotification
    intent: Delete a notification
    question: How do I remove a notification so it's no longer visible?
  - id: DescribeNotification
    intent: Get a notification's details
    question: Who received a particular notification and what does it say?
  - id: UpdateNotificationContent
    intent: Change a notification's message text
    question: Can I change the text of a notification that's already been sent?
  - id: ListUserNotifications
    intent: List notifications for one user
    question: Which notifications have been sent to a specific user?
  - id: UpdateUserNotificationStatus
    intent: Mark a notification read or hidden for a user
    question: How does a user mark a notification as read or hidden?
  phrasing_ops: 7
  slug: amazon-connect-notifications-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Operations API from Amazon Connect — 133 operation(s) for connect operations.
  name: Amazon Connect Connect Operations API
  slug: amazon-connect-operations-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Overrides API from Amazon Connect — 2 operation(s) for connect overrides.
  name: Amazon Connect Connect Overrides API
  phrasing_intents:
  - id: CreateHoursOfOperationOverride
    intent: Override hours of operation for a date
    question: How do I close the contact center on a holiday?
  - id: ListHoursOfOperationOverrides
    intent: List hours of operation overrides
    question: Which days and times are my hours of operation overridden?
  - id: DeleteHoursOfOperationOverride
    intent: Delete an hours of operation override
    question: How do I remove a holiday override?
  - id: DescribeHoursOfOperationOverride
    intent: Get one hours of operation override
    question: What start and end times does a specific override use?
  - id: UpdateHoursOfOperationOverride
    intent: Change an hours of operation override
    question: Can I extend an override's end date?
  phrasing_ops: 5
  slug: amazon-connect-overrides-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Pages API from Amazon Connect — 2 operation(s) for connect pages.
  name: Amazon Connect Connect Pages API
  phrasing_intents:
  - id: CreateWorkspacePage
    intent: Add a view to a workspace page
    question: How do I show a view when users navigate to a page?
  - id: ListWorkspacePages
    intent: List pages in a workspace
    question: Which pages are configured in my Amazon Connect workspace?
  - id: DeleteWorkspacePage
    intent: Remove a view from a workspace page
    question: What happens to a page when its view is removed?
  - id: UpdateWorkspacePage
    intent: Update a workspace page's view
    question: Can I change which view a page shows?
  phrasing_ops: 4
  slug: amazon-connect-pages-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Phone Number API from Amazon Connect — 5 operation(s) for connect phone number.
  name: Amazon Connect Connect Phone Number API
  phrasing_intents:
  - id: ClaimPhoneNumber
    intent: Claim a phone number for a contact center
    question: How do I claim a phone number for my Connect instance?
  - id: DescribePhoneNumber
    intent: Get a claimed phone number's status
    question: Is my claimed phone number still attached to its instance?
  - id: ReleasePhoneNumber
    intent: Release a claimed phone number
    question: How do I release a phone number I no longer need?
  - id: UpdatePhoneNumber
    intent: Move a claimed phone number to another instance
    question: How do I move a phone number I already claimed to a different instance?
  - id: ImportPhoneNumber
    intent: Import a phone number from an external service
    question: How do I bring a phone number I already claimed elsewhere into Connect?
  - id: ListPhoneNumbersV2
    intent: List phone numbers claimed to an instance
    question: Which phone numbers are claimed to my Connect instance?
  - id: SearchAvailablePhoneNumbers
    intent: Find phone numbers I can claim
    question: What phone numbers are still available to claim?
  phrasing_ops: 7
  slug: amazon-connect-phone-number-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Predefined Attributes API from Amazon Connect — 2 operation(s) for connect predefined attributes.
  name: Amazon Connect Connect Predefined Attributes API
  phrasing_intents:
  - id: CreatePredefinedAttribute
    intent: Create a predefined attribute
    question: How do I add a new predefined attribute like agent certification?
  - id: ListPredefinedAttributes
    intent: List predefined attributes
    question: What predefined attributes are set up in my instance?
  - id: DeletePredefinedAttribute
    intent: Delete a predefined attribute
    question: How do I remove a predefined attribute from my instance?
  - id: DescribePredefinedAttribute
    intent: Describe a predefined attribute
    question: What values does a particular predefined attribute have?
  - id: UpdatePredefinedAttribute
    intent: Update a predefined attribute
    question: Can I change the values of an existing predefined attribute?
  phrasing_ops: 5
  slug: amazon-connect-predefined-attributes-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Prompts API from Amazon Connect — 2 operation(s) for connect prompts.
  name: Amazon Connect Connect Prompts API
  phrasing_intents:
  - id: CreatePrompt
    intent: Create a prompt for voice prompts
    question: How do I upload a prompt file for IVR prompts?
  - id: DeletePrompt
    intent: Delete a prompt
    question: How do I remove a prompt I no longer use?
  - id: DescribePrompt
    intent: Get a prompt's details
    question: What S3 URI and description does a prompt have?
  - id: UpdatePrompt
    intent: Update a prompt
    question: Can I change the S3 URI of an existing prompt?
  phrasing_ops: 4
  slug: amazon-connect-prompts-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Quick Connects API from Amazon Connect — 3 operation(s) for connect quick connects.
  name: Amazon Connect Connect Quick Connects API
  phrasing_intents:
  - id: CreateQuickConnect
    intent: Create a quick connect
    question: How do I add a new quick connect to my instance?
  - id: ListQuickConnects
    intent: List quick connects
    question: What quick connects are available for my instance?
  - id: DeleteQuickConnect
    intent: Delete a quick connect
    question: How do I remove a quick connect I no longer need?
  - id: DescribeQuickConnect
    intent: Describe a quick connect
    question: What type and configuration does a specific quick connect have?
  - id: ListQueueQuickConnects
    intent: List quick connects attached to a queue
    question: Which quick connects are linked to a specific queue?
  phrasing_ops: 5
  slug: amazon-connect-quick-connects-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Rules API from Amazon Connect — 2 operation(s) for connect rules.
  name: Amazon Connect Connect Rules API
  phrasing_intents:
  - id: CreateRule
    intent: Create a rule in a Connect instance
    question: How do I create a rule that runs when a Zendesk ticket is created?
  - id: ListRules
    intent: List rules in a Connect instance
    question: What rules are configured in my Amazon Connect instance?
  - id: DeleteRule
    intent: Delete a rule from a Connect instance
    question: How do I remove a rule I no longer need?
  - id: DescribeRule
    intent: Describe a rule in a Connect instance
    question: What conditions and actions does a specific rule have?
  - id: UpdateRule
    intent: Update a rule in a Connect instance
    question: How do I change the actions a rule runs when triggered?
  phrasing_ops: 5
  slug: amazon-connect-rules-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Storage Config API from Amazon Connect — 2 operation(s) for connect storage config.
  name: Amazon Connect Connect Storage Config API
  phrasing_intents:
  - id: AssociateInstanceStorageConfig
    intent: Associate a storage type with an instance
    question: How do I store chat transcripts in an S3 bucket for my instance?
  - id: DescribeInstanceStorageConfig
    intent: Describe an instance's storage configuration
    question: What storage configuration is attached to my instance for a given resource type?
  - id: DisassociateInstanceStorageConfig
    intent: Remove an instance's storage configuration
    question: How do I stop storing chat transcripts by removing the storage type?
  - id: UpdateInstanceStorageConfig
    intent: Update an instance's storage configuration
    question: How do I change the S3 bucket used for storing chat transcripts?
  - id: ListInstanceStorageConfigs
    intent: List an instance's storage configurations
    question: Which storage types are attached to my instance?
  phrasing_ops: 5
  slug: amazon-connect-storage-config-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Task API from Amazon Connect — 2 operation(s) for connect task.
  name: Amazon Connect Connect Task API
  phrasing_intents:
  - id: CreateTaskTemplate
    intent: Create a task template
    question: How do I create a reusable template for tasks in Connect?
  - id: ListTaskTemplates
    intent: List task templates in an instance
    question: Which task templates are defined in my Amazon Connect instance?
  - id: DeleteTaskTemplate
    intent: Delete a task template
    question: How do I delete a task template I no longer use?
  - id: GetTaskTemplate
    intent: Get a task template
    question: What fields and status does a specific task template have?
  - id: UpdateTaskTemplate
    intent: Update a task template
    question: Can I change the fields or status of an existing task template?
  phrasing_ops: 5
  slug: amazon-connect-task-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Test Cases API from Amazon Connect — 2 operation(s) for connect test cases.
  name: Amazon Connect Connect Test Cases API
  phrasing_intents:
  - id: CreateTestCase
    intent: Create a test case for a contact flow
    question: How do I create a test case with its content and metadata for an Amazon Connect instance?
  - id: DeleteTestCase
    intent: Delete a test case
    question: How do I delete a test case I created for an instance?
  - id: DescribeTestCase
    intent: Get a test case's content and metadata
    question: What does a specific test case contain and what status is it in?
  - id: UpdateTestCase
    intent: Update a test case's metadata or content
    question: How do I change the name or description of an existing test case?
  phrasing_ops: 4
  slug: amazon-connect-test-cases-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Traffic Distribution Group API from Amazon Connect — 2 operation(s) for connect traffic distribution group.
  name: Amazon Connect Connect Traffic Distribution Group API
  phrasing_intents:
  - id: CreateTrafficDistributionGroup
    intent: Create a traffic distribution group
    question: How do I create a traffic distribution group for my replicated Connect instance?
  - id: DeleteTrafficDistributionGroup
    intent: Delete a traffic distribution group
    question: How do I delete a traffic distribution group?
  - id: DescribeTrafficDistributionGroup
    intent: Get a traffic distribution group's details
    question: What are the details and status of a traffic distribution group?
  - id: ListTrafficDistributionGroups
    intent: List traffic distribution groups
    question: Which traffic distribution groups exist in my instance?
  phrasing_ops: 4
  slug: amazon-connect-traffic-distribution-group-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Use Cases API from Amazon Connect — 2 operation(s) for connect use cases.
  name: Amazon Connect Connect Use Cases API
  phrasing_intents:
  - id: CreateUseCase
    intent: Create a use case for an integration association
    question: How do I add a use case to an integration association?
  - id: ListUseCases
    intent: List use cases for an integration
    question: Which use cases are configured for an integration association?
  - id: DeleteUseCase
    intent: Delete a use case from an integration association
    question: How do I remove a use case from an integration association?
  phrasing_ops: 3
  slug: amazon-connect-use-cases-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect User Hierarchy Groups API from Amazon Connect — 2 operation(s) for connect user hierarchy groups.
  name: Amazon Connect Connect User Hierarchy Groups API
  phrasing_intents:
  - id: CreateUserHierarchyGroup
    intent: Create a user hierarchy group
    question: How do I create a new agent group in a hierarchy?
  - id: DeleteUserHierarchyGroup
    intent: Delete a user hierarchy group
    question: Can I delete a group that still has agents assigned?
  - id: DescribeUserHierarchyGroup
    intent: Describe a user hierarchy group
    question: What parent and child groups does a hierarchy group have?
  phrasing_ops: 3
  slug: amazon-connect-user-hierarchy-groups-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Values API from Amazon Connect — 8 operation(s) for connect values.
  name: Amazon Connect Connect Values API
  phrasing_intents:
  - id: BatchCreateDataTableValue
    intent: Create values in a data table
    question: How do I load several values into a data table at once?
  - id: BatchDeleteDataTableValue
    intent: Delete values from a data table
    question: Can I remove several values from a data table in one call?
  - id: BatchDescribeDataTableValue
    intent: Read raw values from a data table
    question: How do I fetch the stored values behind a data table without evaluating expressions?
  - id: BatchUpdateDataTableValue
    intent: Update values in a data table
    question: How do I change several values in a data table in one request?
  - id: EvaluateDataTableValues
    intent: Evaluate data table values at request time
    question: How do I get the current value of a data table attribute right now?
  - id: ListDataTablePrimaryValues
    intent: List primary value combinations of a data table
    question: What primary value combinations exist in a data table?
  - id: ListDataTableValues
    intent: List values stored in a data table
    question: How do I list the values stored in a data table?
  - id: UpdateDataTablePrimaryValues
    intent: Change a record's primary values
    question: How do I change the primary values of a record?
  phrasing_ops: 10
  slug: amazon-connect-values-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Version API from Amazon Connect — 4 operation(s) for connect version.
  name: Amazon Connect Connect Version API
  phrasing_intents:
  - id: CreateContactFlowModuleVersion
    intent: Publish a new version of a contact flow module
    question: How do I publish a new version of a contact flow module for version control?
  - id: CreateContactFlowVersion
    intent: Publish a new version of a contact flow
    question: Can I publish a new version of a contact flow with a description?
  - id: CreateViewVersion
    intent: Publish a new version of a view
    question: How do I publish a new version of a custom view?
  - id: ListViewVersions
    intent: List all versions of a view
    question: What versions exist for a view in my instance?
  - id: DeleteContactFlowModuleVersion
    intent: Delete a version of a contact flow module
    question: How do I delete an old version of a contact flow module?
  - id: DeleteContactFlowVersion
    intent: Delete a contact flow version
    question: Can I permanently delete an old version of a contact flow, not a module?
  - id: DeleteViewVersion
    intent: Delete a version of a view
    question: How do I delete an old version of a view?
  - id: ListContactFlowModuleVersions
    intent: List versions of a contact flow module
    question: What versions exist for a contact flow module?
  phrasing_ops: 10
  slug: amazon-connect-version-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Views API from Amazon Connect — 2 operation(s) for connect views.
  name: Amazon Connect Connect Views API
  phrasing_intents:
  - id: CreateView
    intent: Create or publish a view
    question: How do I save a dashboard or filter as a view?
  - id: ListViews
    intent: List views in a contact center
    question: What views exist in our Amazon Connect instance?
  - id: DeleteView
    intent: Delete a view
    question: How do I delete a view from my instance?
  - id: DescribeView
    intent: Get a view's content
    question: What content does a particular view contain?
  - id: UpdateViewContent
    intent: Update a view's content
    question: How do I change the content of an existing view?
  phrasing_ops: 5
  slug: amazon-connect-views-api
- baseURL: https://connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Workspaces API from Amazon Connect — 2 operation(s) for connect workspaces.
  name: Amazon Connect Connect Workspaces API
  phrasing_intents:
  - id: CreateWorkspace
    intent: Create a workspace
    question: How do I create a workspace for my users?
  - id: ListWorkspaces
    intent: List workspaces in an instance
    question: Which workspaces exist in my Amazon Connect instance?
  - id: DeleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace and its view assignments?
  - id: DescribeWorkspace
    intent: Get a workspace's details
    question: What views and resources are assigned to a workspace?
  phrasing_ops: 4
  slug: amazon-connect-workspaces-api
- baseURL: https://app-integrations.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Applications API from Amazon Connect — 2 operation(s) for connect applications.
  name: Amazon Connect Connect Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create an application
    question: How do I create a new application in Connect Service Applications?
  - id: ListApplications
    intent: List applications in the account
    question: Which applications have been created in my Amazon Connect account?
  - id: DeleteApplication
    intent: Delete an application
    question: How do I delete an application that still has associations?
  - id: GetApplication
    intent: Get an application
    question: What source configuration and permissions does a particular application have?
  - id: UpdateApplication
    intent: Update an application
    question: Can I change the permissions or initialization timeout of an existing application?
  phrasing_ops: 5
  slug: amazon-connect-applications-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Calculated Attributes API from Amazon Connect — 4 operation(s) for connect calculated attributes.
  name: Amazon Connect Connect Calculated Attributes API
  phrasing_intents:
  - id: CreateCalculatedAttributeDefinition
    intent: Create a calculated attribute definition
    question: How do I create a calculated attribute that counts a profile's events?
  - id: DeleteCalculatedAttributeDefinition
    intent: Delete a calculated attribute definition
    question: Can I delete a calculated attribute definition I no longer use?
  - id: GetCalculatedAttributeDefinition
    intent: Get a calculated attribute definition
    question: What conditions and statistic does a calculated attribute use?
  - id: UpdateCalculatedAttributeDefinition
    intent: Update a calculated attribute definition
    question: Can I change the conditions of an existing calculated attribute?
  - id: GetCalculatedAttributeForProfile
    intent: Get a calculated attribute value for a profile
    question: What is the value of a calculated attribute for one customer profile?
  - id: ListCalculatedAttributeDefinitions
    intent: List calculated attribute definitions in a domain
    question: Which calculated attributes exist in a domain?
  - id: ListCalculatedAttributesForProfile
    intent: List calculated attributes for a profile
    question: What calculated attributes are set on a customer profile?
  phrasing_ops: 7
  slug: amazon-connect-calculated-attributes-api
- baseURL: https://connect-campaigns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Campaigns API from Amazon Connect — 4 operation(s) for connect campaigns.
  name: Amazon Connect Connect Campaigns API
  phrasing_intents:
  - id: CreateCampaign
    intent: Create a dialer campaign
    question: How do I set up a dialer campaign for outbound calling?
  - id: DeleteCampaign
    intent: Delete an account-level campaign
    question: How do I delete a campaign the account created?
  - id: DescribeCampaign
    intent: Describe a dialer campaign
    question: What dialer config and call settings does a dialer campaign have?
  - id: CreateCampaign
    intent: Create a v2 campaign
    question: How do I create a v2 campaign with a source and schedule?
  - id: DeleteCampaign
    intent: Delete a campaign (v2)
    question: Which call removes a campaign under the v2 API?
  - id: DescribeCampaign
    intent: Describe a v2 campaign
    question: What are the settings of a v2 campaign?
  phrasing_ops: 6
  slug: amazon-connect-campaigns-api
- baseURL: https://cases.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Case Rules API from Amazon Connect — 2 operation(s) for connect case rules.
  name: Amazon Connect Connect Case Rules API
  phrasing_intents:
  - id: CreateCaseRule
    intent: Create a case rule
    question: How do I create a case rule in a Cases domain?
  - id: UpdateCaseRule
    intent: Update a case rule
    question: How do I change an existing case rule?
  - id: DeleteCaseRule
    intent: Delete a case rule
    question: How do I remove a case rule?
  phrasing_ops: 3
  slug: amazon-connect-case-rules-api
- baseURL: https://cases.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Cases API from Amazon Connect — 2 operation(s) for connect cases.
  name: Amazon Connect Connect Cases API
  phrasing_intents:
  - id: CreateCase
    intent: Create a case in a Cases domain
    question: How do I open a new case in a Connect Cases domain?
  - id: GetCase
    intent: Get field values for a case
    question: How do I read the values of specific fields on a case?
  - id: UpdateCase
    intent: Update fields on an existing case
    question: How do I change the values of fields on a case?
  - id: DeleteCase
    intent: Delete a case and its resources
    question: How do I permanently delete a case and its data?
  phrasing_ops: 4
  slug: amazon-connect-cases-api
- baseURL: https://connect-campaigns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Communication Limits API from Amazon Connect — 2 operation(s) for connect communication limits.
  name: Amazon Connect Connect Communication Limits API
  phrasing_intents:
  - id: DeleteCampaignCommunicationLimits
    intent: Remove a campaign's communication limits
    question: How do I reset a campaign's communication limits back to the instance defaults?
  - id: UpdateCampaignCommunicationLimits
    intent: Override a campaign's communication limits
    question: How do I change the daily message limits for an outbound campaign?
  - id: GetInstanceCommunicationLimits
    intent: Get the instance's communication limits
    question: What are the default daily message limits for my instance?
  - id: PutInstanceCommunicationLimits
    intent: Set the instance's communication limits
    question: How do I change the default daily message limits for my instance?
  phrasing_ops: 4
  slug: amazon-connect-communication-limits-api
- baseURL: https://connect-campaigns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Config API from Amazon Connect — 2 operation(s) for connect config.
  name: Amazon Connect Connect Config API
  phrasing_intents:
  - id: UpdateQuickConnectConfig
    intent: Update a quick connect's settings
    question: How do I change the routing settings of a quick connect?
  - id: UpdateUserConfig
    intent: Update a user's per-channel settings
    question: How do I set different auto-accept and after-contact work timeouts for each channel type?
  - id: DeleteConnectInstanceConfig
    intent: Delete a legacy connect instance config
    question: How do I remove the legacy connect instance config?
  - id: GetConnectInstanceConfig
    intent: Get a legacy connect instance config
    question: What does the legacy connect instance config contain?
  - id: DeleteConnectInstanceConfig
    intent: Delete a v2 connect instance config
    question: How do I remove the v2 connect instance config?
  - id: GetConnectInstanceConfig
    intent: Get the v2 connect instance config
    question: What does the v2 connect instance config contain?
  phrasing_ops: 6
  slug: amazon-connect-config-api
- baseURL: https://app-integrations.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Dataintegrations API from Amazon Connect — 3 operation(s) for connect dataintegrations.
  name: Amazon Connect Connect Dataintegrations API
  phrasing_intents:
  - id: CreateDataIntegration
    intent: Create a data integration
    question: How do I import data from a file into Amazon Connect?
  - id: ListDataIntegrations
    intent: List data integrations
    question: Which data integrations exist in my Amazon Connect account?
  - id: DeleteDataIntegration
    intent: Delete a data integration
    question: Can I delete a data integration that is still associated with flows?
  - id: GetDataIntegration
    intent: Get a data integration
    question: What source and schedule does a data integration use?
  - id: UpdateDataIntegration
    intent: Update a data integration's description
    question: Can I rename an existing data integration?
  phrasing_ops: 5
  slug: amazon-connect-dataintegrations-api
- baseURL: https://voiceid.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Domain API from Amazon Connect — 5 operation(s) for connect domain.
  name: Amazon Connect Connect Domain API
  phrasing_intents:
  - id: CreateDomain
    intent: Create a Cases domain
    question: How do I create a Cases domain to hold case data?
  - id: ListDomains
    intent: List my Cases domains
    question: Which Cases domains have been created in my AWS account?
  - id: GetDomain
    intent: Get a Cases domain by ID
    question: What are the details of a specific Cases domain?
  - id: DeleteDomain
    intent: Delete a Cases domain
    question: How do I delete a Cases domain?
  - id: CreateDomain
    intent: Create a domain with a name
    question: Can I create a domain by its name instead of its ID?
  - id: DeleteDomain
    intent: Delete a domain by name
    question: Can I delete a domain using its name rather than its ID?
  - id: GetDomain
    intent: Get a Customer Profiles domain by name
    question: Can I look up a Customer Profiles domain by its name?
  - id: UpdateDomain
    intent: Update a Customer Profiles domain
    question: Can I change the default data expiration of a Customer Profiles domain?
  phrasing_ops: 13
  slug: amazon-connect-domain-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Domain Object Types API from Amazon Connect — 2 operation(s) for connect domain object types.
  name: Amazon Connect Connect Domain Object Types API
  phrasing_intents:
  - id: DeleteDomainObjectType
    intent: Delete a domain object type
    question: Can I remove an object type from a domain?
  - id: GetDomainObjectType
    intent: Get a domain object type
    question: What fields does a particular domain object type have?
  - id: PutDomainObjectType
    intent: Create or update a domain object type
    question: How do I add a new object type to a Customer Profiles domain?
  - id: ListDomainObjectTypes
    intent: List object types in a domain
    question: Which object types exist in my Customer Profiles domain?
  phrasing_ops: 4
  slug: amazon-connect-domain-object-types-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Domains API from Amazon Connect — 3 operation(s) for connect domains.
  name: Amazon Connect Connect Domains API
  phrasing_intents:
  - id: ListDomains
    intent: List service domains
    question: Which service domains exist in my AWS account?
  - id: ListDomains
    intent: List service domains (Smithy)
    question: Can I list service domains using the Smithy target header?
  phrasing_ops: 2
  slug: amazon-connect-domains-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Event Streams API from Amazon Connect — 2 operation(s) for connect event streams.
  name: Amazon Connect Connect Event Streams API
  phrasing_intents:
  - id: CreateEventStream
    intent: Create a customer profiles event stream
    question: How do I send customer profile events to a Kinesis stream in real time?
  - id: DeleteEventStream
    intent: Delete a customer profiles event stream
    question: How do I stop and remove an event stream?
  - id: GetEventStream
    intent: Get a customer profiles event stream
    question: Which Kinesis stream is a given event stream sending profile events to?
  - id: ListEventStreams
    intent: List customer profiles event streams
    question: What event streams exist in my customer profiles domain?
  phrasing_ops: 4
  slug: amazon-connect-event-streams-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Event Triggers API from Amazon Connect — 2 operation(s) for connect event triggers.
  name: Amazon Connect Connect Event Triggers API
  phrasing_intents:
  - id: CreateEventTrigger
    intent: Create an event trigger
    question: How do I fire a destination when a customer profile matches certain conditions?
  - id: DeleteEventTrigger
    intent: Delete an event trigger
    question: How do I delete an event trigger?
  - id: GetEventTrigger
    intent: Get an event trigger
    question: How do I read the conditions of one event trigger?
  - id: UpdateEventTrigger
    intent: Update an event trigger
    question: How do I change the conditions of an existing event trigger?
  - id: ListEventTriggers
    intent: List event triggers in a domain
    question: Which event triggers exist in my domain?
  phrasing_ops: 5
  slug: amazon-connect-event-triggers-api
- baseURL: https://app-integrations.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Eventintegrations API from Amazon Connect — 2 operation(s) for connect eventintegrations.
  name: Amazon Connect Connect Eventintegrations API
  phrasing_intents:
  - id: CreateEventIntegration
    intent: Create an event integration
    question: How do I send events from an external source into Connect?
  - id: ListEventIntegrations
    intent: List event integrations
    question: Which event integrations exist in my Amazon Connect instance?
  - id: DeleteEventIntegration
    intent: Delete an event integration
    question: Can I delete an event integration that clients are still using?
  - id: GetEventIntegration
    intent: Get an event integration
    question: What bus and filter does a given event integration use?
  - id: UpdateEventIntegration
    intent: Update an event integration's description
    question: Can I change the description of an event integration?
  phrasing_ops: 5
  slug: amazon-connect-eventintegrations-api
- baseURL: https://cases.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Fields API from Amazon Connect — 2 operation(s) for connect fields.
  name: Amazon Connect Connect Fields API
  phrasing_intents:
  - id: CreateField
    intent: Create a field in a Cases domain
    question: How do I add a new field to a Cases domain?
  - id: UpdateField
    intent: Update a field in a Cases domain
    question: Can I rename an existing field in a Cases domain?
  - id: DeleteField
    intent: Delete a field from a Cases domain
    question: How do I remove a field from a Cases domain?
  phrasing_ops: 3
  slug: amazon-connect-fields-api
- baseURL: https://voiceid.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Fraudster API from Amazon Connect — 5 operation(s) for connect fraudster.
  name: Amazon Connect Connect Fraudster API
  phrasing_intents:
  - id: AssociateFraudster
    intent: Add a fraudster to a watchlist
    question: How do I put a known fraudster on a watchlist?
  - id: DeleteFraudster
    intent: Delete a fraudster from Voice ID
    question: How do I remove a fraudster from Voice ID entirely?
  - id: DescribeFraudster
    intent: Describe a fraudster
    question: What details are stored for a particular fraudster?
  - id: DisassociateFraudster
    intent: Remove a fraudster from a watchlist
    question: How do I take a fraudster off a watchlist?
  - id: ListFraudsters
    intent: List fraudsters in a watchlist or domain
    question: Which fraudsters are on a particular watchlist?
  phrasing_ops: 5
  slug: amazon-connect-fraudster-api
- baseURL: https://voiceid.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Fraudster Registration Job API from Amazon Connect — 3 operation(s) for connect fraudster registration job.
  name: Amazon Connect Connect Fraudster Registration Job API
  phrasing_intents:
  - id: DescribeFraudsterRegistrationJob
    intent: Get a fraudster registration job
    question: What status is my batch fraudster registration job in?
  - id: ListFraudsterRegistrationJobs
    intent: List fraudster registration jobs
    question: Which fraudster registration jobs are still running in my domain?
  - id: StartFraudsterRegistrationJob
    intent: Start a batch fraudster registration job
    question: How do I register many fraudsters in one batch?
  phrasing_ops: 3
  slug: amazon-connect-fraudster-registration-job-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Identity Resolution Jobs API from Amazon Connect — 3 operation(s) for connect identity resolution jobs.
  name: Amazon Connect Connect Identity Resolution Jobs API
  phrasing_intents:
  - id: GetAutoMergingPreview
    intent: Preview auto-merging results
    question: How many profiles would auto-merging merge in my identity resolution job?
  - id: GetIdentityResolutionJob
    intent: Get an identity resolution job
    question: What's the status of a specific identity resolution job?
  - id: ListIdentityResolutionJobs
    intent: List identity resolution jobs
    question: Which identity resolution jobs have run in my domain?
  phrasing_ops: 3
  slug: amazon-connect-identity-resolution-jobs-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Integrations API from Amazon Connect — 5 operation(s) for connect integrations.
  name: Amazon Connect Connect Integrations API
  phrasing_intents:
  - id: DeleteConnectInstanceIntegration
    intent: Delete an integration from a Connect instance
    question: How do I remove an integration from my Amazon Connect instance?
  - id: ListConnectInstanceIntegrations
    intent: List integrations on a Connect instance
    question: Which integrations are configured on my Amazon Connect instance?
  - id: PutConnectInstanceIntegration
    intent: Add or update a Connect instance integration
    question: How do I set up an integration on my Amazon Connect instance?
  - id: DeleteIntegration
    intent: Delete an integration from a domain
    question: How do I remove an integration from my Customer Profiles domain?
  - id: GetIntegration
    intent: Get an integration in a domain
    question: What configuration does a specific integration in my domain have?
  - id: ListIntegrations
    intent: List integrations in a domain
    question: What integrations exist in my Customer Profiles domain?
  - id: PutIntegration
    intent: Add an integration to a domain
    question: How do I connect Amazon AppFlow or another service to a domain?
  - id: ListAccountIntegrations
    intent: List integrations for a URI across the account
    question: Which integrations in my whole account use a given S3 bucket URI?
  phrasing_ops: 8
  slug: amazon-connect-integrations-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Layouts API from Amazon Connect — 4 operation(s) for connect layouts.
  name: Amazon Connect Connect Layouts API
  phrasing_intents:
  - id: CreateLayout
    intent: Create a layout in a Cases domain
    question: How do I define which fields appear in the top section of the Cases UI?
  - id: GetLayout
    intent: Get a Cases layout's details
    question: What fields does a particular Cases layout include?
  - id: UpdateLayout
    intent: Update an existing Cases layout
    question: Can I change the fields shown in an existing Cases layout?
  - id: DeleteLayout
    intent: Delete a Cases layout
    question: How do I remove a layout from a Cases domain?
  - id: CreateDomainLayout
    intent: Create a domain's default layout
    question: How do I create a default layout for a domain?
  - id: DeleteDomainLayout
    intent: Delete a domain's default layout
    question: How do I delete the default layout of a domain?
  - id: GetDomainLayout
    intent: Get a domain's default layout
    question: Which layout is used by default to view data in a domain?
  - id: UpdateDomainLayout
    intent: Update a domain's default layout
    question: Can I change which layout is used by default to view a domain's data?
  phrasing_ops: 9
  slug: amazon-connect-layouts-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Object Types API from Amazon Connect — 2 operation(s) for connect object types.
  name: Amazon Connect Connect Object Types API
  phrasing_intents:
  - id: DeleteProfileObjectType
    intent: Delete a profile object type
    question: Does deleting a profile object type also remove all the profiles of that type?
  - id: GetProfileObjectType
    intent: Get a profile object type
    question: What fields and keys does a profile object type have?
  - id: PutProfileObjectType
    intent: Create or update a profile object type
    question: How do I define a new object type for storing profile data?
  - id: ListProfileObjectTypes
    intent: List profile object types in a domain
    question: Which object types are defined in my Connect domain?
  phrasing_ops: 4
  slug: amazon-connect-object-types-api
- baseURL: https://connect-campaigns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Onboarding API from Amazon Connect — 2 operation(s) for connect onboarding.
  name: Amazon Connect Connect Onboarding API
  phrasing_intents:
  - id: DeleteInstanceOnboardingJob
    intent: Delete an onboarding job (v1)
    question: Can the v1 endpoint delete an onboarding job?
  - id: GetInstanceOnboardingJobStatus
    intent: Check an instance's onboarding job progress
    question: Has the onboarding job for my Amazon Connect instance finished yet?
  - id: StartInstanceOnboardingJob
    intent: Onboard to Connect Campaigns (v1)
    question: Can the v1 endpoint start onboarding with an encryption config?
  - id: DeleteInstanceOnboardingJob
    intent: Delete a Connect Campaigns onboarding job
    question: Can I cancel the Connect Campaigns onboarding job?
  - id: GetInstanceOnboardingJobStatus
    intent: Check Connect Campaigns onboarding status
    question: Is my Amazon Connect instance onboarded to Connect Campaigns?
  - id: StartInstanceOnboardingJob
    intent: Onboard an instance to Connect Campaigns
    question: How do I onboard my Amazon Connect instance to Connect Campaigns?
  phrasing_ops: 6
  slug: amazon-connect-onboarding-api
- baseURL: https://participant.connect.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Participant API from Amazon Connect — 10 operation(s) for connect participant.
  name: Amazon Connect Connect Participant API
  phrasing_intents:
  - id: CancelParticipantAuthentication
    intent: Cancel a customer's authentication session
    question: How do I end a customer's authentication session in a chat?
  - id: CompleteAttachmentUpload
    intent: Confirm an attachment upload is complete
    question: How do I mark an attachment upload as finished?
  - id: CreateParticipantConnection
    intent: Create a participant's chat connection
    question: How do I create a connection for a chat participant?
  - id: DescribeView
    intent: Get a chat view by its token
    question: How do I retrieve the view a customer is seeing in a chat?
  - id: DisconnectParticipant
    intent: Disconnect a chat participant
    question: How do I disconnect a participant from a chat?
  - id: GetAttachment
    intent: Get a download URL for an uploaded attachment
    question: How do I download an attachment a customer uploaded?
  - id: GetAuthenticationUrl
    intent: Get the authentication URL for a customer session
    question: How do I get the sign-in URL for a customer's authentication session?
  - id: GetTranscript
    intent: Get a chat transcript
    question: How do I get the transcript of a chat session?
  phrasing_ops: 11
  slug: amazon-connect-participant-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Profiles API from Amazon Connect — 11 operation(s) for connect profiles.
  name: Amazon Connect Connect Profiles API
  phrasing_intents:
  - id: AddProfileKey
    intent: Add a searchable key to a profile
    question: How do I add a phone number as a key so I can find a profile later?
  - id: BatchPutProfileObject
    intent: Add many profile objects in one call
    question: Can I add a batch of contact records to a domain in a single request?
  - id: CreateProfile
    intent: Create a standard customer profile
    question: How do I create a new customer profile with a name and email?
  - id: UpdateProfile
    intent: Update a customer profile
    question: How do I change a customer's email or address on their profile?
  - id: DeleteProfile
    intent: Delete a customer profile
    question: How do I delete a customer's profile and all its data?
  - id: DeleteProfileKey
    intent: Remove a searchable key from a profile
    question: How do I stop a phone number from being a searchable key on a profile?
  - id: DeleteProfileObject
    intent: Remove an object from a profile
    question: How do I remove a contact record from a customer profile?
  - id: ListProfileHistoryRecords
    intent: List history records for a profile
    question: Who changed a customer's profile and when?
  phrasing_ops: 13
  slug: amazon-connect-profiles-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Recommender Filters API from Amazon Connect — 2 operation(s) for connect recommender filters.
  name: Amazon Connect Connect Recommender Filters API
  phrasing_intents:
  - id: CreateRecommenderFilter
    intent: Create a recommender filter
    question: How do I include or exclude items from recommendations with a filter?
  - id: DeleteRecommenderFilter
    intent: Delete a recommender filter
    question: Can I remove a recommender filter from a domain?
  - id: GetRecommenderFilter
    intent: Get a recommender filter
    question: What items does a specific recommender filter include or exclude?
  - id: ListRecommenderFilters
    intent: List recommender filters
    question: Which filters are used to shape recommendations in a domain?
  phrasing_ops: 4
  slug: amazon-connect-recommender-filters-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Recommender Schemas API from Amazon Connect — 2 operation(s) for connect recommender schemas.
  name: Amazon Connect Connect Recommender Schemas API
  phrasing_intents:
  - id: CreateRecommenderSchema
    intent: Create a recommender schema
    question: How do I define which columns a recommender can train on?
  - id: DeleteRecommenderSchema
    intent: Delete a recommender schema
    question: Can I remove a recommender schema from a domain?
  - id: GetRecommenderSchema
    intent: Get a recommender schema
    question: What columns does a recommender schema define for training?
  - id: ListRecommenderSchemas
    intent: List recommender schemas in a domain
    question: Which recommender schemas exist in my domain?
  phrasing_ops: 4
  slug: amazon-connect-recommender-schemas-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Recommenders API from Amazon Connect — 2 operation(s) for connect recommenders.
  name: Amazon Connect Connect Recommenders API
  phrasing_intents:
  - id: CreateRecommender
    intent: Create a recommender
    question: How do I create a recommender from a recipe in a domain?
  - id: DeleteRecommender
    intent: Delete a recommender
    question: How do I delete a recommender from a domain?
  - id: GetRecommender
    intent: Get a recommender
    question: How do I see the configuration of one recommender in a domain?
  - id: UpdateRecommender
    intent: Update a recommender
    question: How do I change the configuration of an existing recommender?
  - id: ListRecommenders
    intent: List recommenders in a domain
    question: Which recommenders exist in my domain?
  phrasing_ops: 5
  slug: amazon-connect-recommenders-api
- baseURL: https://cases.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Related Items API from Amazon Connect — 2 operation(s) for connect related items.
  name: Amazon Connect Connect Related Items API
  phrasing_intents:
  - id: CreateRelatedItem
    intent: Add a comment, task or contact to a case
    question: How do I attach a chat transcript or email to a case?
  - id: UpdateRelatedItem
    intent: Edit the content of a related item
    question: Can I change the text of a comment on a case?
  - id: DeleteRelatedItem
    intent: Delete a related item from a case
    question: How do I remove a comment from a case?
  phrasing_ops: 3
  slug: amazon-connect-related-items-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Segment Definitions API from Amazon Connect — 2 operation(s) for connect segment definitions.
  name: Amazon Connect Connect Segment Definitions API
  phrasing_intents:
  - id: CreateSegmentDefinition
    intent: Create a segment definition
    question: How do I define a new segment of contacts in Amazon Connect?
  - id: DeleteSegmentDefinition
    intent: Delete a segment definition
    question: How do I remove a segment definition I no longer use?
  - id: GetSegmentDefinition
    intent: Get a segment definition
    question: How do I look up a segment definition in my Amazon Connect instance?
  - id: ListSegmentDefinitions
    intent: List segment definitions
    question: Which segments are defined in my Amazon Connect instance?
  phrasing_ops: 4
  slug: amazon-connect-segment-definitions-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Segment Streams API from Amazon Connect — 1 operation(s) for connect segment streams.
  name: Amazon Connect Connect Segment Streams API
  phrasing_intents:
  - id: AssociateStreamForSegments
    intent: Stream segment membership events to Kinesis
    question: How do I send segment membership events to a Kinesis stream?
  - id: DisassociateStreamForSegments
    intent: Stop streaming segment events
    question: How do I stop segment membership events from going to a Kinesis stream?
  - id: GetStreamForSegments
    intent: Get the segment membership stream
    question: Which Kinesis stream is receiving segment membership events for my domain?
  phrasing_ops: 3
  slug: amazon-connect-segment-streams-api
- baseURL: https://voiceid.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Speaker API from Amazon Connect — 3 operation(s) for connect speaker.
  name: Amazon Connect Connect Speaker API
  phrasing_intents:
  - id: DeleteSpeaker
    intent: Delete a speaker from Voice ID
    question: How do I remove a speaker from Voice ID?
  - id: DescribeSpeaker
    intent: Describe a speaker in Voice ID
    question: What details are stored for a speaker in Voice ID?
  - id: ListSpeakers
    intent: List speakers in a Voice ID domain
    question: Which speakers are in my Voice ID domain?
  phrasing_ops: 3
  slug: amazon-connect-speaker-api
- baseURL: https://voiceid.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Speaker Enrollment Job API from Amazon Connect — 3 operation(s) for connect speaker enrollment job.
  name: Amazon Connect Connect Speaker Enrollment Job API
  phrasing_intents:
  - id: DescribeSpeakerEnrollmentJob
    intent: Get details of a speaker enrollment job
    question: How do I check the status of a speaker enrollment job?
  - id: ListSpeakerEnrollmentJobs
    intent: List speaker enrollment jobs in a domain
    question: Which speaker enrollment jobs have finished in my domain?
  - id: StartSpeakerEnrollmentJob
    intent: Start a batch speaker enrollment job
    question: How do I enroll many speakers in one batch?
  phrasing_ops: 3
  slug: amazon-connect-speaker-enrollment-job-api
- baseURL: https://connect-campaigns.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Start API from Amazon Connect — 3 operation(s) for connect start.
  name: Amazon Connect Connect Start API
  phrasing_intents:
  - id: StartCampaign
    intent: Start a campaign (v1)
    question: How do I kick off a campaign using the v1 API?
  - id: StartCampaign
    intent: Start a campaign (v2)
    question: How do I start a campaign with the v2 API?
  - id: StartRecommender
    intent: Start a stopped recommender
    question: How do I resume a recommender that was stopped?
  phrasing_ops: 3
  slug: amazon-connect-start-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Stop API from Amazon Connect — 4 operation(s) for connect stop.
  name: Amazon Connect Connect Stop API
  phrasing_intents:
  - id: StopCampaign
    intent: Stop a campaign
    question: How do I stop a campaign in Amazon Connect?
  - id: StopCampaign
    intent: Stop a running campaign
    question: Can I halt a campaign that's still running?
  - id: StopRecommender
    intent: Stop a recommender
    question: How do I stop a recommender so it stops generating recommendations?
  - id: StopUploadJob
    intent: Stop an upload job
    question: How do I stop an upload job that is still processing?
  phrasing_ops: 4
  slug: amazon-connect-stop-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Subscriptions API from Amazon Connect — 1 operation(s) for connect subscriptions.
  name: Amazon Connect Connect Subscriptions API
  phrasing_intents:
  - id: DeleteSegmentSubscription
    intent: Stop a segment membership event subscription
    question: How do I stop membership event notifications for a segment?
  - id: GetSegmentSubscription
    intent: Get a segment membership event subscription
    question: Is my segment membership event subscription currently running?
  - id: PutSegmentSubscription
    intent: Subscribe a segment to membership event notifications
    question: How do I get notified when a contact joins a segment?
  phrasing_ops: 3
  slug: amazon-connect-subscriptions-api
- baseURL: https://cases.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Templates API from Amazon Connect — 4 operation(s) for connect templates.
  name: Amazon Connect Connect Templates API
  phrasing_intents:
  - id: CreateTemplate
    intent: Create a Cases template
    question: How do I define the fields and layout of a case in Amazon Connect Cases?
  - id: GetTemplate
    intent: Get a Cases template
    question: What fields and layout does a specific template use?
  - id: UpdateTemplate
    intent: Update a Cases template
    question: Can I deactivate a template I already created?
  - id: DeleteTemplate
    intent: Delete a Cases template
    question: How do I remove a template I no longer use?
  - id: GetProfileObjectTypeTemplate
    intent: Get a profile object type template
    question: What mappings does a predefined object type template use?
  - id: ListProfileObjectTypeTemplates
    intent: List profile object type templates
    question: Which object type templates are available for my profiles?
  phrasing_ops: 6
  slug: amazon-connect-templates-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Upload Jobs API from Amazon Connect — 2 operation(s) for connect upload jobs.
  name: Amazon Connect Connect Upload Jobs API
  phrasing_intents:
  - id: CreateUploadJob
    intent: Create a profile import job
    question: How do I import a CSV of profile data into a domain?
  - id: ListUploadJobs
    intent: List profile upload jobs
    question: Which profile import jobs have run in my domain?
  - id: GetUploadJob
    intent: Get a profile import job
    question: What are the details of one profile import job?
  - id: StartUploadJob
    intent: Start a profile import job
    question: How do I kick off an import job that's already created?
  phrasing_ops: 4
  slug: amazon-connect-upload-jobs-api
- baseURL: https://voiceid.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Watchlist API from Amazon Connect — 5 operation(s) for connect watchlist.
  name: Amazon Connect Connect Watchlist API
  phrasing_intents:
  - id: CreateWatchlist
    intent: Create a fraudster watchlist
    question: How do I create a watchlist to group fraudsters?
  - id: DeleteWatchlist
    intent: Delete a watchlist
    question: How do I remove a watchlist that still has fraudsters in it?
  - id: DescribeWatchlist
    intent: Describe a watchlist
    question: What are the details of a particular watchlist?
  - id: ListWatchlists
    intent: List watchlists in a domain
    question: Which fraudster watchlists exist in my Voice ID domain?
  - id: UpdateWatchlist
    intent: Update a watchlist
    question: How do I rename an existing watchlist?
  phrasing_ops: 5
  slug: amazon-connect-watchlist-api
- baseURL: https://profile.{region}.amazonaws.com
  baseurl_source: declared
  description: The Connect Workflows API from Amazon Connect — 3 operation(s) for connect workflows.
  name: Amazon Connect Connect Workflows API
  phrasing_intents:
  - id: CreateIntegrationWorkflow
    intent: Create an integration workflow
    question: How do I set up an ongoing sync of Salesforce or ServiceNow data into Customer Profiles?
  - id: DeleteWorkflow
    intent: Delete a workflow
    question: How do I remove an integration workflow and its resources?
  - id: GetWorkflow
    intent: Get a workflow
    question: What type and status is a given workflow?
  - id: ListWorkflows
    intent: List workflows in a domain
    question: Which integration workflows exist in my domain?
  phrasing_ops: 4
  slug: amazon-connect-workflows-api
arazzos:
- description: Create a queue against an hours schedule, confirm it, and place an outbound call into it.
  name: Amazon Connect Create Queue and Place Outbound Call
  slug: amazon-connect-create-queue-and-place-call-workflow
- description: Create a routing profile with media concurrencies and assign it to an existing agent.
  name: Amazon Connect Create Routing Profile and Assign to User
  slug: amazon-connect-create-routing-profile-and-assign-workflow
- description: Describe an instance, then inventory its contact flows and queues once it is active.
  name: Amazon Connect Instance Configuration Overview
  slug: amazon-connect-instance-overview-workflow
- description: Create an hours-of-operation schedule, build a queue that uses it, and verify the queue.
  name: Amazon Connect Provision Queue with Hours of Operation
  slug: amazon-connect-provision-queue-with-hours-workflow
- description: Create an agent user, assign a routing profile, and confirm the final account state.
  name: Amazon Connect Provision Agent User
  slug: amazon-connect-provision-user-workflow
- description: Create a contact flow from flow-language content and read it back to verify it published.
  name: Amazon Connect Publish and Verify Contact Flow
  slug: amazon-connect-publish-contact-flow-workflow
- description: Confirm a queue is enabled, then pull live agent and in-queue metrics for it.
  name: Amazon Connect Queue Real-Time Health
  slug: amazon-connect-queue-realtime-health-workflow
- description: Search contacts in a time range, then describe and read the attributes of the first match.
  name: Amazon Connect Search and Inspect Contact
  slug: amazon-connect-search-and-inspect-contact-workflow
- description: Start a customer chat, confirm the contact, and attach routing attributes.
  name: Amazon Connect Start Chat Contact and Set Attributes
  slug: amazon-connect-start-chat-and-set-attributes-workflow
- description: Place an outbound voice call, then describe the contact and tag it with attributes.
  name: Amazon Connect Start Outbound Voice Contact and Track
  slug: amazon-connect-start-outbound-contact-and-track-workflow
- description: Create a task contact, confirm it through describe, then end the contact.
  name: Amazon Connect Start Task Contact and Stop It
  slug: amazon-connect-start-task-and-stop-workflow
- description: Read a user, update their identity information, then re-read to confirm the change.
  name: Amazon Connect Update User Identity Info
  slug: amazon-connect-update-user-identity-workflow
artifact_total: 876
collections:
- collection_type: postman
  name: Amazon Connect Service API
  slug: postman-amazon-connect
- collection_type: open
  name: Amazon Connect Service Agent Statuses API
  slug: open-amazon-connect-agent-statuses-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Authentication API
  slug: open-amazon-connect-authentication-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Contact Flows API
  slug: open-amazon-connect-contact-flows-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Contacts API
  slug: open-amazon-connect-contacts-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Hours of Operations API
  slug: open-amazon-connect-hours-of-operations-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Instances API
  slug: open-amazon-connect-instances-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Metrics API
  slug: open-amazon-connect-metrics-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Queues API
  slug: open-amazon-connect-queues-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Routing Profiles API
  slug: open-amazon-connect-routing-profiles-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Security Profiles API
  slug: open-amazon-connect-security-profiles-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Tags API
  slug: open-amazon-connect-tags-api
- collection_type: open
  name: Amazon Connect Service Agent Statuses Users API
  slug: open-amazon-connect-users-api
- collection_type: open
  name: Amazon Connect Service API
  slug: open-amazon-connect
common:
- group: other
  href: https://artifacts.apis.io/amazon-connect/capabilities/amazon-connect-capability-edges.yml
  title: Amazon Connect Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-connect-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-connect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/components/amazon-connect-components.yml
  title: ''
  type: Components
  url: components/amazon-connect-components.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/errors/amazon-connect-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-connect-error-codes.yml
- group: other
  href: https://artifacts.apis.io/amazon-connect/overlays/amazon-connect-agent-status-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-connect-agent-status-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/amazon-connect/mcp/amazon-connect-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-connect-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-connect/mcp/amazon-connect-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-connect-mcp.yml
- group: build
  href: https://artifacts.apis.io/amazon-connect/integrations/amazon-connect-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-connect-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: design
  href: https://artifacts.apis.io/amazon-connect/rules/amazon-connect-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-connect-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/rules/amazon-connect-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-connect-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/rules/amazon-connect-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-connect-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/vocabulary/amazon-connect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-connect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/data-model/amazon-connect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-connect-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-connect/cli/amazon-connect-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-connect-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-connect/changelog/amazon-connect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-connect-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/conventions/amazon-connect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-connect-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/conventions/amazon-connect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-connect-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/lifecycle/amazon-connect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-connect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/errors/amazon-connect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-connect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/conformance/amazon-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-connect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-connect/llms/amazon-connect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-connect-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-connect/well-known/amazon-connect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-connect-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-connect/well-known/amazon-connect-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-connect-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-connect/well-known/amazon-connect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-connect-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-connect/hosts/amazon-connect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-connect-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-connect/vendors/amazon-connect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-connect-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-connect/packages/amazon-connect-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-connect-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/connect/latest/adminguide/amazon-connect-get-started.html
- group: operate
  href: https://artifacts.apis.io/amazon-connect/rate-limits/amazon-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-connect/finops/amazon-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-connect-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-connect/plans/amazon-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-connect-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/products/connect/
- group: agent
  href: https://artifacts.apis.io/amazon-connect/agentic-access/amazon-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-connect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-connect/security/amazon-connect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-connect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-connect/security/amazon-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-connect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-connect/security/amazon-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-connect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-connect/authentication/amazon-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-connect-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-connect/overview
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-create-queue-and-place-call-workflow.yml
  title: Amazon Connect Create Queue and Place Outbound Call
  type: Arazzo
  url: arazzo/amazon-connect-create-queue-and-place-call-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-create-routing-profile-and-assign-workflow.yml
  title: Amazon Connect Create Routing Profile and Assign to User
  type: Arazzo
  url: arazzo/amazon-connect-create-routing-profile-and-assign-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-instance-overview-workflow.yml
  title: Amazon Connect Instance Configuration Overview
  type: Arazzo
  url: arazzo/amazon-connect-instance-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-provision-queue-with-hours-workflow.yml
  title: Amazon Connect Provision Queue with Hours of Operation
  type: Arazzo
  url: arazzo/amazon-connect-provision-queue-with-hours-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-provision-user-workflow.yml
  title: Amazon Connect Provision Agent User
  type: Arazzo
  url: arazzo/amazon-connect-provision-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-publish-contact-flow-workflow.yml
  title: Amazon Connect Publish and Verify Contact Flow
  type: Arazzo
  url: arazzo/amazon-connect-publish-contact-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-queue-realtime-health-workflow.yml
  title: Amazon Connect Queue Real-Time Health
  type: Arazzo
  url: arazzo/amazon-connect-queue-realtime-health-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-search-and-inspect-contact-workflow.yml
  title: Amazon Connect Search and Inspect Contact
  type: Arazzo
  url: arazzo/amazon-connect-search-and-inspect-contact-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-start-chat-and-set-attributes-workflow.yml
  title: Amazon Connect Start Chat Contact and Set Attributes
  type: Arazzo
  url: arazzo/amazon-connect-start-chat-and-set-attributes-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-start-outbound-contact-and-track-workflow.yml
  title: Amazon Connect Start Outbound Voice Contact and Track
  type: Arazzo
  url: arazzo/amazon-connect-start-outbound-contact-and-track-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-start-task-and-stop-workflow.yml
  title: Amazon Connect Start Task Contact and Stop It
  type: Arazzo
  url: arazzo/amazon-connect-start-task-and-stop-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/arazzo/amazon-connect-update-user-identity-workflow.yml
  title: Amazon Connect Update User Identity Info
  type: Arazzo
  url: arazzo/amazon-connect-update-user-identity-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aws.amazon.com/connect/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/connect/latest/adminguide/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/contact-center/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amazon-connect
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/connect/
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-connect
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/products/connect/customer/pricing/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/connect/latest/APIReference/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.aws.amazon.com/connect/latest/adminguide/amazon-connect-release-notes.html
- group: design
  href: https://artifacts.apis.io/amazon-connect/rules/amazon-connect-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-connect-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-connect/vocabulary/amazon-connect-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-connect-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-connect/terms/amazon-connect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-connect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-connect/compliance/amazon-connect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-connect-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-connect/eligibility/amazon-connect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-connect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-connect/ai-preferences/amazon-connect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-connect-ai-preferences.yml
created: '2024-01-15'
description: Amazon Connect is the Amazon Web Services (AWS) family of agentic AI customer-experience applications. Its contact center product, marketed as Amazon Connect Customer, is a pay-as-you-go cloud contact center with omnichannel voice, chat, email, SMS and task routing, AI agents and agent assistance (Amazon Q in Connect), Contact Lens conversational analytics, Customer Profiles, Cases, Voice ID and outbound campaigns, all programmable through the Amazon Connect service APIs, the AWS SDKs and CLI, and the Streams and ChatJS client SDKs.
examples:
- key_count: 4
  name: Agent Status Summary Example
  slug: agent-status-summary-example
- key_count: 6
  name: Amazon Connect Createcontactflow Example
  slug: amazon-connect-createcontactflow-example
- key_count: 6
  name: Amazon Connect Createhoursofoperation Example
  slug: amazon-connect-createhoursofoperation-example
- key_count: 6
  name: Amazon Connect Createinstance Example
  slug: amazon-connect-createinstance-example
- key_count: 6
  name: Amazon Connect Createqueue Example
  slug: amazon-connect-createqueue-example
- key_count: 6
  name: Amazon Connect Createroutingprofile Example
  slug: amazon-connect-createroutingprofile-example
- key_count: 6
  name: Amazon Connect Createuser Example
  slug: amazon-connect-createuser-example
- key_count: 6
  name: Amazon Connect Describecontact Example
  slug: amazon-connect-describecontact-example
- key_count: 6
  name: Amazon Connect Describecontactflow Example
  slug: amazon-connect-describecontactflow-example
- key_count: 6
  name: Amazon Connect Describeinstance Example
  slug: amazon-connect-describeinstance-example
- key_count: 6
  name: Amazon Connect Describequeue Example
  slug: amazon-connect-describequeue-example
- key_count: 6
  name: Amazon Connect Describeroutingprofile Example
  slug: amazon-connect-describeroutingprofile-example
- key_count: 6
  name: Amazon Connect Describeuser Example
  slug: amazon-connect-describeuser-example
- key_count: 6
  name: Amazon Connect Getcontactattributes Example
  slug: amazon-connect-getcontactattributes-example
- key_count: 6
  name: Amazon Connect Getcurrentmetricdata Example
  slug: amazon-connect-getcurrentmetricdata-example
- key_count: 6
  name: Amazon Connect Getmetricdata Example
  slug: amazon-connect-getmetricdata-example
- key_count: 11
  name: Amazon Connect Instance Example
  slug: amazon-connect-instance-example
- key_count: 6
  name: Amazon Connect Listagentstatuses Example
  slug: amazon-connect-listagentstatuses-example
- key_count: 6
  name: Amazon Connect Listcontactflows Example
  slug: amazon-connect-listcontactflows-example
- key_count: 6
  name: Amazon Connect Listhoursofoperations Example
  slug: amazon-connect-listhoursofoperations-example
- key_count: 6
  name: Amazon Connect Listinstances Example
  slug: amazon-connect-listinstances-example
- key_count: 6
  name: Amazon Connect Listqueues Example
  slug: amazon-connect-listqueues-example
- key_count: 6
  name: Amazon Connect Listroutingprofiles Example
  slug: amazon-connect-listroutingprofiles-example
- key_count: 6
  name: Amazon Connect Listsecurityprofiles Example
  slug: amazon-connect-listsecurityprofiles-example
- key_count: 6
  name: Amazon Connect Listtagsforresource Example
  slug: amazon-connect-listtagsforresource-example
- key_count: 6
  name: Amazon Connect Listusers Example
  slug: amazon-connect-listusers-example
- key_count: 6
  name: Amazon Connect Searchcontacts Example
  slug: amazon-connect-searchcontacts-example
- key_count: 6
  name: Amazon Connect Startchatcontact Example
  slug: amazon-connect-startchatcontact-example
- key_count: 6
  name: Amazon Connect Startoutboundvoicecontact Example
  slug: amazon-connect-startoutboundvoicecontact-example
- key_count: 6
  name: Amazon Connect Starttaskcontact Example
  slug: amazon-connect-starttaskcontact-example
- key_count: 6
  name: Amazon Connect Stopcontact Example
  slug: amazon-connect-stopcontact-example
- key_count: 6
  name: Amazon Connect Tagresource Example
  slug: amazon-connect-tagresource-example
- key_count: 6
  name: Amazon Connect Updatecontactattributes Example
  slug: amazon-connect-updatecontactattributes-example
- key_count: 6
  name: Amazon Connect Updateuseridentityinfo Example
  slug: amazon-connect-updateuseridentityinfo-example
- key_count: 11
  name: Contact Example
  slug: contact-example
- key_count: 8
  name: Contact Flow Example
  slug: contact-flow-example
- key_count: 5
  name: Contact Flow Summary Example
  slug: contact-flow-summary-example
- key_count: 6
  name: Contact Summary Example
  slug: contact-summary-example
- key_count: 5
  name: Create Contact Flow Request Example
  slug: create-contact-flow-request-example
- key_count: 2
  name: Create Contact Flow Response Example
  slug: create-contact-flow-response-example
- key_count: 5
  name: Create Hours Of Operation Request Example
  slug: create-hours-of-operation-request-example
- key_count: 2
  name: Create Hours Of Operation Response Example
  slug: create-hours-of-operation-response-example
- key_count: 7
  name: Create Instance Request Example
  slug: create-instance-request-example
- key_count: 2
  name: Create Instance Response Example
  slug: create-instance-response-example
- key_count: 6
  name: Create Queue Request Example
  slug: create-queue-request-example
- key_count: 2
  name: Create Queue Response Example
  slug: create-queue-response-example
- key_count: 6
  name: Create Routing Profile Request Example
  slug: create-routing-profile-request-example
- key_count: 2
  name: Create Routing Profile Response Example
  slug: create-routing-profile-response-example
- key_count: 9
  name: Create User Request Example
  slug: create-user-request-example
- key_count: 2
  name: Create User Response Example
  slug: create-user-response-example
- key_count: 1
  name: Describe Contact Flow Response Example
  slug: describe-contact-flow-response-example
- key_count: 1
  name: Describe Contact Response Example
  slug: describe-contact-response-example
- key_count: 1
  name: Describe Instance Response Example
  slug: describe-instance-response-example
- key_count: 1
  name: Describe Queue Response Example
  slug: describe-queue-response-example
- key_count: 1
  name: Describe Routing Profile Response Example
  slug: describe-routing-profile-response-example
- key_count: 1
  name: Describe User Response Example
  slug: describe-user-response-example
- key_count: 5
  name: Get Current Metric Data Request Example
  slug: get-current-metric-data-request-example
- key_count: 3
  name: Get Current Metric Data Response Example
  slug: get-current-metric-data-response-example
- key_count: 7
  name: Get Metric Data Request Example
  slug: get-metric-data-request-example
- key_count: 2
  name: Get Metric Data Response Example
  slug: get-metric-data-response-example
- key_count: 3
  name: Hours Of Operation Config Example
  slug: hours-of-operation-config-example
- key_count: 3
  name: Hours Of Operation Summary Example
  slug: hours-of-operation-summary-example
- key_count: 2
  name: Hours Of Operation Time Slice Example
  slug: hours-of-operation-time-slice-example
- key_count: 9
  name: Instance Example
  slug: instance-example
- key_count: 7
  name: Instance Summary Example
  slug: instance-summary-example
- key_count: 2
  name: List Agent Statuses Response Example
  slug: list-agent-statuses-response-example
- key_count: 2
  name: List Contact Flows Response Example
  slug: list-contact-flows-response-example
- key_count: 2
  name: List Hours Of Operations Response Example
  slug: list-hours-of-operations-response-example
- key_count: 2
  name: List Instances Response Example
  slug: list-instances-response-example
- key_count: 2
  name: List Queues Response Example
  slug: list-queues-response-example
- key_count: 2
  name: List Routing Profiles Response Example
  slug: list-routing-profiles-response-example
- key_count: 2
  name: List Security Profiles Response Example
  slug: list-security-profiles-response-example
- key_count: 2
  name: List Users Response Example
  slug: list-users-response-example
- key_count: 2
  name: Media Concurrency Example
  slug: media-concurrency-example
- key_count: 9
  name: Queue Example
  slug: queue-example
- key_count: 4
  name: Queue Summary Example
  slug: queue-summary-example
- key_count: 10
  name: Routing Profile Example
  slug: routing-profile-example
- key_count: 3
  name: Routing Profile Summary Example
  slug: routing-profile-summary-example
- key_count: 6
  name: Search Contacts Request Example
  slug: search-contacts-request-example
- key_count: 3
  name: Search Contacts Response Example
  slug: search-contacts-response-example
- key_count: 3
  name: Security Profile Summary Example
  slug: security-profile-summary-example
- key_count: 7
  name: Start Chat Contact Request Example
  slug: start-chat-contact-request-example
- key_count: 3
  name: Start Chat Contact Response Example
  slug: start-chat-contact-response-example
- key_count: 7
  name: Start Outbound Voice Contact Request Example
  slug: start-outbound-voice-contact-request-example
- key_count: 12
  name: Start Task Contact Request Example
  slug: start-task-contact-request-example
- key_count: 1
  name: Update User Identity Info Request Example
  slug: update-user-identity-info-request-example
- key_count: 10
  name: User Example
  slug: user-example
- key_count: 5
  name: User Identity Info Example
  slug: user-identity-info-example
- key_count: 4
  name: User Phone Config Example
  slug: user-phone-config-example
- key_count: 3
  name: User Summary Example
  slug: user-summary-example
features:
- description: Unified routing across voice, chat, email, and tasks through a single platform with skills-based routing and priority queuing.
  name: Omnichannel Routing
- description: Amazon Q in Connect provides real-time AI-generated recommendations and answers to help agents resolve customer issues faster.
  name: AI-Powered Agent Assist
- description: Drag-and-drop contact flow designer for building IVR, chatbot, and agent guidance workflows without extensive coding.
  name: Contact Flows
- description: Contact Lens provides speech transcription, sentiment analysis, and NLP-powered insights across all customer interactions.
  name: Conversational Analytics
- description: Unified customer profile combining CRM, ITSM, ERP, and contact history data for context-aware agent interactions.
  name: Customer Profiles
- description: High-volume multi-channel outbound campaigns with predictive dialer, answering machine detection, and multiple dialing modes.
  name: Outbound Campaigns
- description: Structured case tracking for customer issues requiring multiple interactions, follow-up tasks, and cross-team coordination.
  name: Cases Management
- description: In-app, web, and video calling with screen share capabilities using 16kHz high-quality audio with packet loss resistance.
  name: Voice and Video Calling
- description: Real-time and asynchronous messaging including SMS, WhatsApp Business, and Apple Messages for Business integration.
  name: Chat and Messaging
- description: Comprehensive dashboards and reporting for contact center performance optimization and workforce planning.
  name: Real-Time and Historical Metrics
finops:
- has_sources: true
  method: derived
  name: Amazon Connect Finops
  primary_unit: message sent or received
  service_category: ''
  slug: amazon-connect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-connect.png
integrations:
- description: Pre-built AppFlow connector to sync Salesforce customer data into Amazon Connect Customer Profiles.
  name: Salesforce CRM
- description: ITSM integration via AppFlow to bring ServiceNow customer and case data into the Amazon Connect agent workspace.
  name: ServiceNow
- description: Native integration with AWS Lambda for custom automation within contact flows and agent events.
  name: AWS Lambda
- description: Built-in integration with Amazon Lex for building conversational AI bots for voice and chat self-service.
  name: Amazon Lex
- description: Foundation for Amazon Q in Connect generative AI features, providing real-time agent recommendations and answers.
  name: Amazon Bedrock
- description: Storage integration for call recordings, contact transcripts, exported reports, and Contact Lens output data.
  name: Amazon S3
- description: Real-time streaming of contact trace records (CTRs) and agent events to data lakes and analytics pipelines.
  name: Amazon Kinesis
- description: Native channel integration to handle customer messaging through WhatsApp Business within the Amazon Connect platform.
  name: WhatsApp Business
json_schemas:
- name: AgentStatusSummary
  property_count: 4
  slug: agent-status-summary
- name: AddProfileKeyRequest
  property_count: 4
  slug: amazon-connect-add-profile-key-request
- name: AgentStatusSummary
  property_count: 4
  slug: amazon-connect-agentstatussummary
- name: AssociateAnalyticsDataSetRequest
  property_count: 3
  slug: amazon-connect-associate-analytics-data-set-request
- name: AssociateFlowRequest
  property_count: 4
  slug: amazon-connect-associate-flow-request
- name: AssociateFlowResponse
  property_count: 0
  slug: amazon-connect-associate-flow-response
- name: AssociateFraudsterRequest
  property_count: 3
  slug: amazon-connect-associate-fraudster-request
- name: AssociateInstanceStorageConfigRequest
  property_count: 4
  slug: amazon-connect-associate-instance-storage-config-request
- name: AssociateStreamForSegmentsRequest
  property_count: 3
  slug: amazon-connect-associate-stream-for-segments-request
- name: AssociateStreamForSegmentsResponse
  property_count: 0
  slug: amazon-connect-associate-stream-for-segments-response
- name: BatchAssociateAnalyticsDataSetRequest
  property_count: 3
  slug: amazon-connect-batch-associate-analytics-data-set-request
- name: BatchAssociateAnalyticsDataSetResponse
  property_count: 2
  slug: amazon-connect-batch-associate-analytics-data-set-response
- name: BatchCreateDataTableValueRequest
  property_count: 3
  slug: amazon-connect-batch-create-data-table-value-request
- name: BatchDisassociateAnalyticsDataSetRequest
  property_count: 3
  slug: amazon-connect-batch-disassociate-analytics-data-set-request
- name: BatchGetAttachedFileMetadataRequest
  property_count: 3
  slug: amazon-connect-batch-get-attached-file-metadata-request
- name: BatchUpdateCaseRequest
  property_count: 8
  slug: amazon-connect-batch-update-case-request
- name: ClaimPhoneNumberRequest
  property_count: 6
  slug: amazon-connect-claim-phone-number-request
- name: CompleteAttachedFileUploadRequest
  property_count: 3
  slug: amazon-connect-complete-attached-file-upload-request
- name: ConnectCampaignsCreateCampaignRequest
  property_count: 11
  slug: amazon-connect-connect-campaigns-create-campaign-request
- name: ConnectCampaignsDeleteConnectInstanceConfigRequest
  property_count: 2
  slug: amazon-connect-connect-campaigns-delete-connect-instance-config-request
- name: ConnectCampaignsDescribeCampaignResponse
  property_count: 1
  slug: amazon-connect-connect-campaigns-describe-campaign-response
- name: ConnectCampaignsStartInstanceOnboardingJobRequest
  property_count: 2
  slug: amazon-connect-connect-campaigns-start-instance-onboarding-job-request
- name: Contact
  property_count: 11
  slug: amazon-connect-contact
- name: ContactFlow
  property_count: 8
  slug: amazon-connect-contactflow
- name: ContactFlowSummary
  property_count: 5
  slug: amazon-connect-contactflowsummary
- name: ContactSummary
  property_count: 6
  slug: amazon-connect-contactsummary
- name: CreateAgentStatusRequest
  property_count: 6
  slug: amazon-connect-create-agent-status-request
- name: CreateAgentStatusResponse
  property_count: 2
  slug: amazon-connect-create-agent-status-response
- name: CreateApplicationRequest
  property_count: 15
  slug: amazon-connect-create-application-request
- name: CreateCalculatedAttributeDefinitionRequest
  property_count: 10
  slug: amazon-connect-create-calculated-attribute-definition-request
- name: CreateCalculatedAttributeDefinitionResponse
  property_count: 13
  slug: amazon-connect-create-calculated-attribute-definition-response
- name: CreateCampaignRequest
  property_count: 5
  slug: amazon-connect-create-campaign-request
- name: CreateCampaignResponse
  property_count: 3
  slug: amazon-connect-create-campaign-response
- name: CreateCaseRequest
  property_count: 6
  slug: amazon-connect-create-case-request
- name: CreateCaseResponse
  property_count: 2
  slug: amazon-connect-create-case-response
- name: CreateCaseRuleRequest
  property_count: 4
  slug: amazon-connect-create-case-rule-request
- name: CreateCaseRuleResponse
  property_count: 2
  slug: amazon-connect-create-case-rule-response
- name: CreateContactFlowAliasRequest
  property_count: 5
  slug: amazon-connect-create-contact-flow-alias-request
- name: CreateContactFlowModuleAliasRequest
  property_count: 5
  slug: amazon-connect-create-contact-flow-module-alias-request
- name: CreateContactFlowModuleRequest
  property_count: 8
  slug: amazon-connect-create-contact-flow-module-request
- name: CreateContactFlowModuleResponse
  property_count: 2
  slug: amazon-connect-create-contact-flow-module-response
- name: CreateContactFlowModuleVersionRequest
  property_count: 4
  slug: amazon-connect-create-contact-flow-module-version-request
- name: CreateContactFlowVersionRequest
  property_count: 7
  slug: amazon-connect-create-contact-flow-version-request
- name: CreateDataIntegrationRequest
  property_count: 9
  slug: amazon-connect-create-data-integration-request
- name: CreateDataIntegrationResponse
  property_count: 11
  slug: amazon-connect-create-data-integration-response
- name: CreateDataTableAttributeRequest
  property_count: 7
  slug: amazon-connect-create-data-table-attribute-request
- name: CreateDataTableRequest
  property_count: 7
  slug: amazon-connect-create-data-table-request
- name: CreateDataTableResponse
  property_count: 3
  slug: amazon-connect-create-data-table-response
- name: CreateDomainLayoutRequest
  property_count: 8
  slug: amazon-connect-create-domain-layout-request
- name: CreateDomainLayoutResponse
  property_count: 10
  slug: amazon-connect-create-domain-layout-response
- name: CreateEmailAddressRequest
  property_count: 6
  slug: amazon-connect-create-email-address-request
- name: CreateEvaluationFormRequest
  property_count: 13
  slug: amazon-connect-create-evaluation-form-request
- name: CreateEventIntegrationRequest
  property_count: 6
  slug: amazon-connect-create-event-integration-request
- name: CreateEventIntegrationResponse
  property_count: 1
  slug: amazon-connect-create-event-integration-response
- name: CreateEventStreamRequest
  property_count: 4
  slug: amazon-connect-create-event-stream-request
- name: CreateEventStreamResponse
  property_count: 2
  slug: amazon-connect-create-event-stream-response
- name: CreateEventTriggerRequest
  property_count: 8
  slug: amazon-connect-create-event-trigger-request
- name: CreateEventTriggerResponse
  property_count: 9
  slug: amazon-connect-create-event-trigger-response
- name: CreateExtractionDefinitionRequest
  property_count: 6
  slug: amazon-connect-create-extraction-definition-request
- name: CreateFieldRequest
  property_count: 5
  slug: amazon-connect-create-field-request
- name: CreateFieldResponse
  property_count: 2
  slug: amazon-connect-create-field-response
- name: CreateIntegrationAssociationRequest
  property_count: 7
  slug: amazon-connect-create-integration-association-request
- name: CreateIntegrationAssociationResponse
  property_count: 2
  slug: amazon-connect-create-integration-association-response
- name: CreateIntegrationWorkflowRequest
  property_count: 6
  slug: amazon-connect-create-integration-workflow-request
- name: CreateIntegrationWorkflowResponse
  property_count: 2
  slug: amazon-connect-create-integration-workflow-response
- name: CreateNotificationRequest
  property_count: 8
  slug: amazon-connect-create-notification-request
- name: CreateParticipantConnectionRequest
  property_count: 3
  slug: amazon-connect-create-participant-connection-request
- name: CreatePredefinedAttributeRequest
  property_count: 5
  slug: amazon-connect-create-predefined-attribute-request
- name: CreateProfileRequest
  property_count: 26
  slug: amazon-connect-create-profile-request
- name: CreatePromptRequest
  property_count: 5
  slug: amazon-connect-create-prompt-request
- name: CreatePromptResponse
  property_count: 2
  slug: amazon-connect-create-prompt-response
- name: CreateQuickConnectRequest
  property_count: 5
  slug: amazon-connect-create-quick-connect-request
- name: CreateRecommenderFilterRequest
  property_count: 6
  slug: amazon-connect-create-recommender-filter-request
- name: CreateRecommenderFilterResponse
  property_count: 2
  slug: amazon-connect-create-recommender-filter-response
- name: CreateRecommenderRequest
  property_count: 7
  slug: amazon-connect-create-recommender-request
- name: CreateRecommenderSchemaRequest
  property_count: 4
  slug: amazon-connect-create-recommender-schema-request
- name: CreateRecommenderSchemaResponse
  property_count: 6
  slug: amazon-connect-create-recommender-schema-response
- name: CreateRelatedItemRequest
  property_count: 5
  slug: amazon-connect-create-related-item-request
- name: CreateRelatedItemResponse
  property_count: 2
  slug: amazon-connect-create-related-item-response
- name: CreateRuleRequest
  property_count: 9
  slug: amazon-connect-create-rule-request
- name: CreateSegmentDefinitionRequest
  property_count: 8
  slug: amazon-connect-create-segment-definition-request
- name: CreateSegmentDefinitionResponse
  property_count: 6
  slug: amazon-connect-create-segment-definition-response
- name: CreateTaskTemplateRequest
  property_count: 11
  slug: amazon-connect-create-task-template-request
- name: CreateTemplateRequest
  property_count: 8
  slug: amazon-connect-create-template-request
- name: CreateTestCaseRequest
  property_count: 11
  slug: amazon-connect-create-test-case-request
- name: CreateTestCaseResponse
  property_count: 2
  slug: amazon-connect-create-test-case-response
- name: CreateTrafficDistributionGroupRequest
  property_count: 5
  slug: amazon-connect-create-traffic-distribution-group-request
- name: CreateTrafficDistributionGroupResponse
  property_count: 2
  slug: amazon-connect-create-traffic-distribution-group-response
- name: CreateUploadJobRequest
  property_count: 5
  slug: amazon-connect-create-upload-job-request
- name: CreateUseCaseRequest
  property_count: 4
  slug: amazon-connect-create-use-case-request
- name: CreateUseCaseResponse
  property_count: 2
  slug: amazon-connect-create-use-case-response
- name: CreateUserHierarchyGroupRequest
  property_count: 4
  slug: amazon-connect-create-user-hierarchy-group-request
- name: CreateUserHierarchyGroupResponse
  property_count: 2
  slug: amazon-connect-create-user-hierarchy-group-response
- name: CreateViewRequest
  property_count: 7
  slug: amazon-connect-create-view-request
- name: CreateViewVersionRequest
  property_count: 4
  slug: amazon-connect-create-view-version-request
- name: CreateVocabularyRequest
  property_count: 6
  slug: amazon-connect-create-vocabulary-request
- name: CreateWatchlistRequest
  property_count: 4
  slug: amazon-connect-create-watchlist-request
- name: CreateWorkspacePageRequest
  property_count: 6
  slug: amazon-connect-create-workspace-page-request
- name: CreateWorkspacePageResponse
  property_count: 0
  slug: amazon-connect-create-workspace-page-response
- name: CreateWorkspaceRequest
  property_count: 6
  slug: amazon-connect-create-workspace-request
- name: CreateWorkspaceResponse
  property_count: 2
  slug: amazon-connect-create-workspace-response
- name: CreateContactFlowRequest
  property_count: 5
  slug: amazon-connect-createcontactflowrequest
- name: CreateContactFlowResponse
  property_count: 2
  slug: amazon-connect-createcontactflowresponse
- name: CreateHoursOfOperationRequest
  property_count: 5
  slug: amazon-connect-createhoursofoperationrequest
- name: CreateHoursOfOperationResponse
  property_count: 2
  slug: amazon-connect-createhoursofoperationresponse
- name: CreateInstanceRequest
  property_count: 7
  slug: amazon-connect-createinstancerequest
- name: CreateInstanceResponse
  property_count: 2
  slug: amazon-connect-createinstanceresponse
- name: CreateQueueRequest
  property_count: 6
  slug: amazon-connect-createqueuerequest
- name: CreateQueueResponse
  property_count: 2
  slug: amazon-connect-createqueueresponse
- name: CreateRoutingProfileRequest
  property_count: 6
  slug: amazon-connect-createroutingprofilerequest
- name: CreateRoutingProfileResponse
  property_count: 2
  slug: amazon-connect-createroutingprofileresponse
- name: CreateUserRequest
  property_count: 9
  slug: amazon-connect-createuserrequest
- name: CreateUserResponse
  property_count: 2
  slug: amazon-connect-createuserresponse
- name: DeleteApplicationRequest
  property_count: 2
  slug: amazon-connect-delete-application-request
- name: DeleteCampaignCommunicationLimitsRequest
  property_count: 2
  slug: amazon-connect-delete-campaign-communication-limits-request
- name: DeleteCampaignRequest
  property_count: 1
  slug: amazon-connect-delete-campaign-request
- name: DeleteCaseRequest
  property_count: 2
  slug: amazon-connect-delete-case-request
- name: DeleteCaseRuleRequest
  property_count: 2
  slug: amazon-connect-delete-case-rule-request
- name: DeleteCaseRuleResponse
  property_count: 0
  slug: amazon-connect-delete-case-rule-response
- name: DeleteConnectInstanceConfigRequest
  property_count: 1
  slug: amazon-connect-delete-connect-instance-config-request
- name: DeleteContactEvaluationRequest
  property_count: 2
  slug: amazon-connect-delete-contact-evaluation-request
- name: DeleteContactFlowModuleAliasRequest
  property_count: 3
  slug: amazon-connect-delete-contact-flow-module-alias-request
- name: DeleteContactFlowModuleRequest
  property_count: 2
  slug: amazon-connect-delete-contact-flow-module-request
- name: DeleteContactFlowModuleResponse
  property_count: 0
  slug: amazon-connect-delete-contact-flow-module-response
- name: DeleteDomainObjectTypeRequest
  property_count: 2
  slug: amazon-connect-delete-domain-object-type-request
- name: DeleteEmailAddressRequest
  property_count: 2
  slug: amazon-connect-delete-email-address-request
- name: DeleteEvaluationFormRequest
  property_count: 3
  slug: amazon-connect-delete-evaluation-form-request
- name: DeleteExtractionDefinitionRequest
  property_count: 2
  slug: amazon-connect-delete-extraction-definition-request
- name: DeleteFraudsterRequest
  property_count: 2
  slug: amazon-connect-delete-fraudster-request
- name: DeleteInstanceOnboardingJobRequest
  property_count: 1
  slug: amazon-connect-delete-instance-onboarding-job-request
- name: DeleteIntegrationAssociationRequest
  property_count: 2
  slug: amazon-connect-delete-integration-association-request
- name: DeleteNotificationRequest
  property_count: 2
  slug: amazon-connect-delete-notification-request
- name: DeletePredefinedAttributeRequest
  property_count: 2
  slug: amazon-connect-delete-predefined-attribute-request
- name: DeleteProfileObjectTypeRequest
  property_count: 2
  slug: amazon-connect-delete-profile-object-type-request
- name: DeletePromptRequest
  property_count: 2
  slug: amazon-connect-delete-prompt-request
- name: DeleteQuickConnectRequest
  property_count: 2
  slug: amazon-connect-delete-quick-connect-request
- name: DeleteRelatedItemRequest
  property_count: 3
  slug: amazon-connect-delete-related-item-request
- name: DeleteRelatedItemResponse
  property_count: 0
  slug: amazon-connect-delete-related-item-response
- name: DeleteRuleRequest
  property_count: 2
  slug: amazon-connect-delete-rule-request
- name: DeleteSegmentDefinitionRequest
  property_count: 2
  slug: amazon-connect-delete-segment-definition-request
- name: DeleteSegmentSubscriptionRequest
  property_count: 2
  slug: amazon-connect-delete-segment-subscription-request
- name: DeleteSegmentSubscriptionResponse
  property_count: 1
  slug: amazon-connect-delete-segment-subscription-response
- name: DeleteSpeakerRequest
  property_count: 2
  slug: amazon-connect-delete-speaker-request
- name: DeleteTestCaseRequest
  property_count: 2
  slug: amazon-connect-delete-test-case-request
- name: DeleteTrafficDistributionGroupRequest
  property_count: 1
  slug: amazon-connect-delete-traffic-distribution-group-request
- name: DeleteUseCaseRequest
  property_count: 3
  slug: amazon-connect-delete-use-case-request
- name: DeleteUserHierarchyGroupRequest
  property_count: 2
  slug: amazon-connect-delete-user-hierarchy-group-request
- name: DeleteViewRequest
  property_count: 2
  slug: amazon-connect-delete-view-request
- name: DeleteViewVersionRequest
  property_count: 3
  slug: amazon-connect-delete-view-version-request
- name: DeleteWatchlistRequest
  property_count: 2
  slug: amazon-connect-delete-watchlist-request
- name: DeleteWorkflowRequest
  property_count: 2
  slug: amazon-connect-delete-workflow-request
- name: DeleteWorkspaceMediaRequest
  property_count: 3
  slug: amazon-connect-delete-workspace-media-request
- name: DeleteWorkspaceMediaResponse
  property_count: 0
  slug: amazon-connect-delete-workspace-media-response
- name: DeleteWorkspacePageRequest
  property_count: 3
  slug: amazon-connect-delete-workspace-page-request
- name: DeleteWorkspaceRequest
  property_count: 2
  slug: amazon-connect-delete-workspace-request
- name: DescribeAgentStatusRequest
  property_count: 2
  slug: amazon-connect-describe-agent-status-request
- name: DescribeAttachedFilesConfigurationRequest
  property_count: 2
  slug: amazon-connect-describe-attached-files-configuration-request
- name: DescribeAttachedFilesConfigurationResponse
  property_count: 1
  slug: amazon-connect-describe-attached-files-configuration-response
- name: DescribeCampaignResponse
  property_count: 1
  slug: amazon-connect-describe-campaign-response
- name: DescribeContactEvaluationRequest
  property_count: 2
  slug: amazon-connect-describe-contact-evaluation-request
- name: DescribeContactFlowModuleAliasRequest
  property_count: 3
  slug: amazon-connect-describe-contact-flow-module-alias-request
- name: DescribeContactFlowModuleRequest
  property_count: 2
  slug: amazon-connect-describe-contact-flow-module-request
- name: DescribeContactFlowModuleResponse
  property_count: 1
  slug: amazon-connect-describe-contact-flow-module-response
- name: DescribeDataTableRequest
  property_count: 2
  slug: amazon-connect-describe-data-table-request
- name: DescribeDomainRequest
  property_count: 1
  slug: amazon-connect-describe-domain-request
- name: DescribeEmailAddressResponse
  property_count: 9
  slug: amazon-connect-describe-email-address-response
- name: DescribeEvaluationFormRequest
  property_count: 3
  slug: amazon-connect-describe-evaluation-form-request
- name: DescribeExtractionDefinitionRequest
  property_count: 2
  slug: amazon-connect-describe-extraction-definition-request
- name: DescribeFraudsterRegistrationJobRequest
  property_count: 2
  slug: amazon-connect-describe-fraudster-registration-job-request
- name: DescribeFraudsterRegistrationJobResponse
  property_count: 1
  slug: amazon-connect-describe-fraudster-registration-job-response
- name: DescribeFraudsterRequest
  property_count: 2
  slug: amazon-connect-describe-fraudster-request
- name: DescribeInstanceAttributeRequest
  property_count: 2
  slug: amazon-connect-describe-instance-attribute-request
- name: DescribeInstanceStorageConfigRequest
  property_count: 3
  slug: amazon-connect-describe-instance-storage-config-request
- name: DescribePredefinedAttributeRequest
  property_count: 2
  slug: amazon-connect-describe-predefined-attribute-request
- name: DescribePromptRequest
  property_count: 2
  slug: amazon-connect-describe-prompt-request
- name: DescribeQuickConnectRequest
  property_count: 2
  slug: amazon-connect-describe-quick-connect-request
- name: DescribeRuleRequest
  property_count: 2
  slug: amazon-connect-describe-rule-request
- name: DescribeSpeakerEnrollmentJobRequest
  property_count: 2
  slug: amazon-connect-describe-speaker-enrollment-job-request
- name: DescribeSpeakerEnrollmentJobResponse
  property_count: 1
  slug: amazon-connect-describe-speaker-enrollment-job-response
- name: DescribeSpeakerRequest
  property_count: 2
  slug: amazon-connect-describe-speaker-request
- name: DescribeSpeakerResponse
  property_count: 1
  slug: amazon-connect-describe-speaker-response
- name: DescribeTestCaseRequest
  property_count: 3
  slug: amazon-connect-describe-test-case-request
- name: DescribeTestCaseResponse
  property_count: 1
  slug: amazon-connect-describe-test-case-response
- name: DescribeTrafficDistributionGroupRequest
  property_count: 1
  slug: amazon-connect-describe-traffic-distribution-group-request
- name: DescribeUserHierarchyGroupRequest
  property_count: 2
  slug: amazon-connect-describe-user-hierarchy-group-request
- name: DescribeUserHierarchyGroupResponse
  property_count: 1
  slug: amazon-connect-describe-user-hierarchy-group-response
- name: DescribeViewRequest
  property_count: 2
  slug: amazon-connect-describe-view-request
- name: DescribeWatchlistRequest
  property_count: 2
  slug: amazon-connect-describe-watchlist-request
- name: DescribeWorkspaceRequest
  property_count: 2
  slug: amazon-connect-describe-workspace-request
- name: DescribeContactFlowResponse
  property_count: 1
  slug: amazon-connect-describecontactflowresponse
- name: DescribeContactResponse
  property_count: 1
  slug: amazon-connect-describecontactresponse
- name: DescribeInstanceResponse
  property_count: 1
  slug: amazon-connect-describeinstanceresponse
- name: DescribeQueueResponse
  property_count: 1
  slug: amazon-connect-describequeueresponse
- name: DescribeRoutingProfileResponse
  property_count: 1
  slug: amazon-connect-describeroutingprofileresponse
- name: DescribeUserResponse
  property_count: 1
  slug: amazon-connect-describeuserresponse
- name: DisassociateAnalyticsDataSetRequest
  property_count: 3
  slug: amazon-connect-disassociate-analytics-data-set-request
- name: DisassociateFlowRequest
  property_count: 3
  slug: amazon-connect-disassociate-flow-request
- name: DisassociateFlowResponse
  property_count: 0
  slug: amazon-connect-disassociate-flow-response
- name: DisassociateFraudsterRequest
  property_count: 3
  slug: amazon-connect-disassociate-fraudster-request
- name: DisassociateInstanceStorageConfigRequest
  property_count: 4
  slug: amazon-connect-disassociate-instance-storage-config-request
- name: DisassociateStreamForSegmentsRequest
  property_count: 1
  slug: amazon-connect-disassociate-stream-for-segments-request
- name: DisassociateStreamForSegmentsResponse
  property_count: 1
  slug: amazon-connect-disassociate-stream-for-segments-response
- name: Error
  property_count: 2
  slug: amazon-connect-error
- name: EvaluateDataTableValuesRequest
  property_count: 6
  slug: amazon-connect-evaluate-data-table-values-request
- name: GetApplicationResponse
  property_count: 19
  slug: amazon-connect-get-application-response
- name: GetAttachedFileRequest
  property_count: 5
  slug: amazon-connect-get-attached-file-request
- name: GetAttachedFileResponse
  property_count: 11
  slug: amazon-connect-get-attached-file-response
- name: GetAttachmentRequest
  property_count: 4
  slug: amazon-connect-get-attachment-request
- name: GetAutoMergingPreviewRequest
  property_count: 4
  slug: amazon-connect-get-auto-merging-preview-request
- name: GetAutoMergingPreviewResponse
  property_count: 4
  slug: amazon-connect-get-auto-merging-preview-response
- name: GetCalculatedAttributeDefinitionResponse
  property_count: 13
  slug: amazon-connect-get-calculated-attribute-definition-response
- name: GetCalculatedAttributeForProfileResponse
  property_count: 5
  slug: amazon-connect-get-calculated-attribute-for-profile-response
- name: GetCaseRequest
  property_count: 4
  slug: amazon-connect-get-case-request
- name: GetCaseResponse
  property_count: 4
  slug: amazon-connect-get-case-response
- name: GetConnectInstanceConfigRequest
  property_count: 1
  slug: amazon-connect-get-connect-instance-config-request
- name: GetConnectInstanceConfigResponse
  property_count: 1
  slug: amazon-connect-get-connect-instance-config-response
- name: GetDataIntegrationResponse
  property_count: 10
  slug: amazon-connect-get-data-integration-response
- name: GetDomainLayoutResponse
  property_count: 10
  slug: amazon-connect-get-domain-layout-response
- name: GetDomainObjectTypeResponse
  property_count: 7
  slug: amazon-connect-get-domain-object-type-response
- name: GetDomainResponse
  property_count: 6
  slug: amazon-connect-get-domain-response
- name: GetEventIntegrationResponse
  property_count: 6
  slug: amazon-connect-get-event-integration-response
- name: GetEventStreamRequest
  property_count: 2
  slug: amazon-connect-get-event-stream-request
- name: GetEventStreamResponse
  property_count: 7
  slug: amazon-connect-get-event-stream-response
- name: GetEventTriggerResponse
  property_count: 9
  slug: amazon-connect-get-event-trigger-response
- name: GetFlowAssociationRequest
  property_count: 3
  slug: amazon-connect-get-flow-association-request
- name: GetFlowAssociationResponse
  property_count: 3
  slug: amazon-connect-get-flow-association-response
- name: GetIdentityResolutionJobRequest
  property_count: 2
  slug: amazon-connect-get-identity-resolution-job-request
- name: GetIdentityResolutionJobResponse
  property_count: 11
  slug: amazon-connect-get-identity-resolution-job-response
- name: GetInstanceCommunicationLimitsRequest
  property_count: 1
  slug: amazon-connect-get-instance-communication-limits-request
- name: GetInstanceCommunicationLimitsResponse
  property_count: 1
  slug: amazon-connect-get-instance-communication-limits-response
- name: GetInstanceOnboardingJobStatusRequest
  property_count: 1
  slug: amazon-connect-get-instance-onboarding-job-status-request
- name: GetInstanceOnboardingJobStatusResponse
  property_count: 1
  slug: amazon-connect-get-instance-onboarding-job-status-response
- name: GetIntegrationResponse
  property_count: 12
  slug: amazon-connect-get-integration-response
- name: GetLayoutResponse
  property_count: 8
  slug: amazon-connect-get-layout-response
- name: GetProfileObjectTypeResponse
  property_count: 15
  slug: amazon-connect-get-profile-object-type-response
- name: GetProfileObjectTypeTemplateResponse
  property_count: 10
  slug: amazon-connect-get-profile-object-type-template-response
- name: GetProfileRecommendationsRequest
  property_count: 10
  slug: amazon-connect-get-profile-recommendations-request
- name: GetRecommenderFilterRequest
  property_count: 2
  slug: amazon-connect-get-recommender-filter-request
- name: GetRecommenderFilterResponse
  property_count: 8
  slug: amazon-connect-get-recommender-filter-response
- name: GetRecommenderRequest
  property_count: 3
  slug: amazon-connect-get-recommender-request
- name: GetRecommenderResponse
  property_count: 13
  slug: amazon-connect-get-recommender-response
- name: GetRecommenderSchemaRequest
  property_count: 2
  slug: amazon-connect-get-recommender-schema-request
- name: GetRecommenderSchemaResponse
  property_count: 4
  slug: amazon-connect-get-recommender-schema-response
- name: GetSegmentDefinitionRequest
  property_count: 2
  slug: amazon-connect-get-segment-definition-request
- name: GetSegmentDefinitionResponse
  property_count: 10
  slug: amazon-connect-get-segment-definition-response
- name: GetSegmentSubscriptionRequest
  property_count: 2
  slug: amazon-connect-get-segment-subscription-request
- name: GetSegmentSubscriptionResponse
  property_count: 6
  slug: amazon-connect-get-segment-subscription-response
- name: GetStreamForSegmentsRequest
  property_count: 1
  slug: amazon-connect-get-stream-for-segments-request
- name: GetStreamForSegmentsResponse
  property_count: 8
  slug: amazon-connect-get-stream-for-segments-response
- name: GetTaskTemplateRequest
  property_count: 3
  slug: amazon-connect-get-task-template-request
- name: GetTaskTemplateResponse
  property_count: 15
  slug: amazon-connect-get-task-template-response
- name: GetTemplateResponse
  property_count: 13
  slug: amazon-connect-get-template-response
- name: GetTranscriptRequest
  property_count: 7
  slug: amazon-connect-get-transcript-request
- name: GetUploadJobRequest
  property_count: 2
  slug: amazon-connect-get-upload-job-request
- name: GetUploadJobResponse
  property_count: 10
  slug: amazon-connect-get-upload-job-response
- name: GetWorkflowResponse
  property_count: 8
  slug: amazon-connect-get-workflow-response
- name: GetCurrentMetricDataRequest
  property_count: 5
  slug: amazon-connect-getcurrentmetricdatarequest
- name: GetCurrentMetricDataResponse
  property_count: 3
  slug: amazon-connect-getcurrentmetricdataresponse
- name: GetMetricDataRequest
  property_count: 7
  slug: amazon-connect-getmetricdatarequest
- name: GetMetricDataResponse
  property_count: 2
  slug: amazon-connect-getmetricdataresponse
- name: HoursOfOperationConfig
  property_count: 3
  slug: amazon-connect-hoursofoperationconfig
- name: HoursOfOperationSummary
  property_count: 3
  slug: amazon-connect-hoursofoperationsummary
- name: HoursOfOperationTimeSlice
  property_count: 2
  slug: amazon-connect-hoursofoperationtimeslice
- name: ImportPhoneNumberRequest
  property_count: 5
  slug: amazon-connect-import-phone-number-request
- name: ImportWorkspaceMediaRequest
  property_count: 4
  slug: amazon-connect-import-workspace-media-request
- name: ImportWorkspaceMediaResponse
  property_count: 0
  slug: amazon-connect-import-workspace-media-response
- name: Amazon Connect Instance
  property_count: 11
  slug: amazon-connect-instance
- name: InstanceSummary
  property_count: 7
  slug: amazon-connect-instancesummary
- name: ListAccountIntegrationsRequest
  property_count: 4
  slug: amazon-connect-list-account-integrations-request
- name: ListAccountIntegrationsResponse
  property_count: 2
  slug: amazon-connect-list-account-integrations-response
- name: ListAgentStatusRequest
  property_count: 4
  slug: amazon-connect-list-agent-status-request
- name: ListAgentStatusResponse
  property_count: 2
  slug: amazon-connect-list-agent-status-response
- name: ListAnalyticsDataAssociationsRequest
  property_count: 4
  slug: amazon-connect-list-analytics-data-associations-request
- name: ListApplicationsRequest
  property_count: 3
  slug: amazon-connect-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-connect-list-applications-response
- name: ListAttachedFilesConfigurationsRequest
  property_count: 3
  slug: amazon-connect-list-attached-files-configurations-request
- name: ListAttachedFilesConfigurationsResponse
  property_count: 2
  slug: amazon-connect-list-attached-files-configurations-response
- name: ListContactEvaluationsRequest
  property_count: 3
  slug: amazon-connect-list-contact-evaluations-request
- name: ListContactEvaluationsResponse
  property_count: 2
  slug: amazon-connect-list-contact-evaluations-response
- name: ListContactFlowModuleVersionsRequest
  property_count: 4
  slug: amazon-connect-list-contact-flow-module-versions-request
- name: ListContactFlowVersionsRequest
  property_count: 4
  slug: amazon-connect-list-contact-flow-versions-request
- name: ListDataIntegrationsRequest
  property_count: 2
  slug: amazon-connect-list-data-integrations-request
- name: ListDataIntegrationsResponse
  property_count: 2
  slug: amazon-connect-list-data-integrations-response
- name: ListDataTableAttributesRequest
  property_count: 5
  slug: amazon-connect-list-data-table-attributes-request
- name: ListDataTablePrimaryValuesRequest
  property_count: 6
  slug: amazon-connect-list-data-table-primary-values-request
- name: ListDataTableValuesRequest
  property_count: 6
  slug: amazon-connect-list-data-table-values-request
- name: ListDataTablesRequest
  property_count: 3
  slug: amazon-connect-list-data-tables-request
- name: ListDataTablesResponse
  property_count: 2
  slug: amazon-connect-list-data-tables-response
- name: ListDomainObjectTypesRequest
  property_count: 3
  slug: amazon-connect-list-domain-object-types-request
- name: ListDomainObjectTypesResponse
  property_count: 2
  slug: amazon-connect-list-domain-object-types-response
- name: ListEvaluationFormVersionsRequest
  property_count: 4
  slug: amazon-connect-list-evaluation-form-versions-request
- name: ListEvaluationFormsRequest
  property_count: 3
  slug: amazon-connect-list-evaluation-forms-request
- name: ListEventIntegrationsRequest
  property_count: 2
  slug: amazon-connect-list-event-integrations-request
- name: ListEventIntegrationsResponse
  property_count: 2
  slug: amazon-connect-list-event-integrations-response
- name: ListEventStreamsRequest
  property_count: 3
  slug: amazon-connect-list-event-streams-request
- name: ListEventStreamsResponse
  property_count: 2
  slug: amazon-connect-list-event-streams-response
- name: ListEventTriggersRequest
  property_count: 3
  slug: amazon-connect-list-event-triggers-request
- name: ListExtractionDefinitionsRequest
  property_count: 3
  slug: amazon-connect-list-extraction-definitions-request
- name: ListExtractionDefinitionsResponse
  property_count: 2
  slug: amazon-connect-list-extraction-definitions-response
- name: ListFraudsterRegistrationJobsRequest
  property_count: 4
  slug: amazon-connect-list-fraudster-registration-jobs-request
- name: ListFraudsterRegistrationJobsResponse
  property_count: 2
  slug: amazon-connect-list-fraudster-registration-jobs-response
- name: ListFraudstersRequest
  property_count: 4
  slug: amazon-connect-list-fraudsters-request
- name: ListFraudstersResponse
  property_count: 2
  slug: amazon-connect-list-fraudsters-response
- name: ListIdentityResolutionJobsRequest
  property_count: 3
  slug: amazon-connect-list-identity-resolution-jobs-request
- name: ListIdentityResolutionJobsResponse
  property_count: 2
  slug: amazon-connect-list-identity-resolution-jobs-response
- name: ListInstanceAttributesRequest
  property_count: 3
  slug: amazon-connect-list-instance-attributes-request
- name: ListInstanceStorageConfigsRequest
  property_count: 4
  slug: amazon-connect-list-instance-storage-configs-request
- name: ListInstanceStorageConfigsResponse
  property_count: 2
  slug: amazon-connect-list-instance-storage-configs-response
- name: ListIntegrationAssociationsRequest
  property_count: 5
  slug: amazon-connect-list-integration-associations-request
- name: ListIntegrationAssociationsResponse
  property_count: 2
  slug: amazon-connect-list-integration-associations-response
- name: ListIntegrationsRequest
  property_count: 4
  slug: amazon-connect-list-integrations-request
- name: ListNotificationsRequest
  property_count: 3
  slug: amazon-connect-list-notifications-request
- name: ListObjectTypeAttributeValuesRequest
  property_count: 5
  slug: amazon-connect-list-object-type-attribute-values-request
- name: ListPhoneNumbersRequest
  property_count: 5
  slug: amazon-connect-list-phone-numbers-request
- name: ListPhoneNumbersV2Request
  property_count: 7
  slug: amazon-connect-list-phone-numbers-v2-request
- name: ListPredefinedAttributesRequest
  property_count: 3
  slug: amazon-connect-list-predefined-attributes-request
- name: ListPredefinedAttributesResponse
  property_count: 2
  slug: amazon-connect-list-predefined-attributes-response
- name: ListProfileHistoryRecordsRequest
  property_count: 7
  slug: amazon-connect-list-profile-history-records-request
- name: ListProfileObjectTypeTemplatesResponse
  property_count: 2
  slug: amazon-connect-list-profile-object-type-templates-response
- name: ListProfileObjectTypesRequest
  property_count: 3
  slug: amazon-connect-list-profile-object-types-request
- name: ListProfileObjectTypesResponse
  property_count: 2
  slug: amazon-connect-list-profile-object-types-response
- name: ListProfileObjectsRequest
  property_count: 6
  slug: amazon-connect-list-profile-objects-request
- name: ListQueueEmailAddressesRequest
  property_count: 4
  slug: amazon-connect-list-queue-email-addresses-request
- name: ListQueueEmailAddressesResponse
  property_count: 4
  slug: amazon-connect-list-queue-email-addresses-response
- name: ListQueueQuickConnectsRequest
  property_count: 4
  slug: amazon-connect-list-queue-quick-connects-request
- name: ListQueueQuickConnectsResponse
  property_count: 4
  slug: amazon-connect-list-queue-quick-connects-response
- name: ListQuickConnectsRequest
  property_count: 4
  slug: amazon-connect-list-quick-connects-request
- name: ListRecommenderFiltersRequest
  property_count: 3
  slug: amazon-connect-list-recommender-filters-request
- name: ListRecommenderFiltersResponse
  property_count: 2
  slug: amazon-connect-list-recommender-filters-response
- name: ListRecommenderSchemasRequest
  property_count: 3
  slug: amazon-connect-list-recommender-schemas-request
- name: ListRecommenderSchemasResponse
  property_count: 2
  slug: amazon-connect-list-recommender-schemas-response
- name: ListRecommendersRequest
  property_count: 3
  slug: amazon-connect-list-recommenders-request
- name: ListRecommendersResponse
  property_count: 2
  slug: amazon-connect-list-recommenders-response
- name: ListRulesRequest
  property_count: 5
  slug: amazon-connect-list-rules-request
- name: ListRulesResponse
  property_count: 2
  slug: amazon-connect-list-rules-response
- name: ListSegmentDefinitionsRequest
  property_count: 3
  slug: amazon-connect-list-segment-definitions-request
- name: ListSpeakerEnrollmentJobsRequest
  property_count: 4
  slug: amazon-connect-list-speaker-enrollment-jobs-request
- name: ListSpeakerEnrollmentJobsResponse
  property_count: 2
  slug: amazon-connect-list-speaker-enrollment-jobs-response
- name: ListSpeakersRequest
  property_count: 3
  slug: amazon-connect-list-speakers-request
- name: ListSpeakersResponse
  property_count: 2
  slug: amazon-connect-list-speakers-response
- name: ListTaskTemplatesRequest
  property_count: 5
  slug: amazon-connect-list-task-templates-request
- name: ListTrafficDistributionGroupsRequest
  property_count: 3
  slug: amazon-connect-list-traffic-distribution-groups-request
- name: ListTrafficDistributionGroupsResponse
  property_count: 2
  slug: amazon-connect-list-traffic-distribution-groups-response
- name: ListUploadJobsRequest
  property_count: 3
  slug: amazon-connect-list-upload-jobs-request
- name: ListUploadJobsResponse
  property_count: 2
  slug: amazon-connect-list-upload-jobs-response
- name: ListUseCasesRequest
  property_count: 4
  slug: amazon-connect-list-use-cases-request
- name: ListUseCasesResponse
  property_count: 2
  slug: amazon-connect-list-use-cases-response
- name: ListUserNotificationsRequest
  property_count: 4
  slug: amazon-connect-list-user-notifications-request
- name: ListViewVersionsRequest
  property_count: 4
  slug: amazon-connect-list-view-versions-request
- name: ListViewsRequest
  property_count: 4
  slug: amazon-connect-list-views-request
- name: ListViewsResponse
  property_count: 2
  slug: amazon-connect-list-views-response
- name: ListWatchlistsRequest
  property_count: 3
  slug: amazon-connect-list-watchlists-request
- name: ListWatchlistsResponse
  property_count: 2
  slug: amazon-connect-list-watchlists-response
- name: ListWorkflowsRequest
  property_count: 7
  slug: amazon-connect-list-workflows-request
- name: ListWorkflowsResponse
  property_count: 2
  slug: amazon-connect-list-workflows-response
- name: ListWorkspaceMediaRequest
  property_count: 2
  slug: amazon-connect-list-workspace-media-request
- name: ListWorkspaceMediaResponse
  property_count: 1
  slug: amazon-connect-list-workspace-media-response
- name: ListWorkspacePagesRequest
  property_count: 4
  slug: amazon-connect-list-workspace-pages-request
- name: ListWorkspacePagesResponse
  property_count: 2
  slug: amazon-connect-list-workspace-pages-response
- name: ListWorkspacesRequest
  property_count: 3
  slug: amazon-connect-list-workspaces-request
- name: ListWorkspacesResponse
  property_count: 2
  slug: amazon-connect-list-workspaces-response
- name: ListAgentStatusesResponse
  property_count: 2
  slug: amazon-connect-listagentstatusesresponse
- name: ListContactFlowsResponse
  property_count: 2
  slug: amazon-connect-listcontactflowsresponse
- name: ListHoursOfOperationsResponse
  property_count: 2
  slug: amazon-connect-listhoursofoperationsresponse
- name: ListInstancesResponse
  property_count: 2
  slug: amazon-connect-listinstancesresponse
- name: ListQueuesResponse
  property_count: 2
  slug: amazon-connect-listqueuesresponse
- name: ListRoutingProfilesResponse
  property_count: 2
  slug: amazon-connect-listroutingprofilesresponse
- name: ListSecurityProfilesResponse
  property_count: 2
  slug: amazon-connect-listsecurityprofilesresponse
- name: ListUsersResponse
  property_count: 2
  slug: amazon-connect-listusersresponse
- name: MediaConcurrency
  property_count: 2
  slug: amazon-connect-mediaconcurrency
- name: ProfileCreateDomainRequest
  property_count: 8
  slug: amazon-connect-profile-create-domain-request
- name: ProfileCreateDomainResponse
  property_count: 10
  slug: amazon-connect-profile-create-domain-response
- name: ProfileGetDomainResponse
  property_count: 11
  slug: amazon-connect-profile-get-domain-response
- name: PutDomainObjectTypeRequest
  property_count: 6
  slug: amazon-connect-put-domain-object-type-request
- name: PutDomainObjectTypeResponse
  property_count: 7
  slug: amazon-connect-put-domain-object-type-response
- name: PutInstanceCommunicationLimitsRequest
  property_count: 2
  slug: amazon-connect-put-instance-communication-limits-request
- name: PutIntegrationRequest
  property_count: 9
  slug: amazon-connect-put-integration-request
- name: PutIntegrationResponse
  property_count: 12
  slug: amazon-connect-put-integration-response
- name: PutProfileObjectTypeRequest
  property_count: 13
  slug: amazon-connect-put-profile-object-type-request
- name: PutProfileObjectTypeResponse
  property_count: 15
  slug: amazon-connect-put-profile-object-type-response
- name: PutSegmentSubscriptionRequest
  property_count: 3
  slug: amazon-connect-put-segment-subscription-request
- name: PutSegmentSubscriptionResponse
  property_count: 3
  slug: amazon-connect-put-segment-subscription-response
- name: Queue
  property_count: 9
  slug: amazon-connect-queue
- name: QueueSummary
  property_count: 4
  slug: amazon-connect-queuesummary
- name: ReleasePhoneNumberRequest
  property_count: 2
  slug: amazon-connect-release-phone-number-request
- name: RoutingProfile
  property_count: 10
  slug: amazon-connect-routingprofile
- name: RoutingProfileSummary
  property_count: 3
  slug: amazon-connect-routingprofilesummary
- name: SearchAvailablePhoneNumbersRequest
  property_count: 7
  slug: amazon-connect-search-available-phone-numbers-request
- name: SearchProfilesRequest
  property_count: 7
  slug: amazon-connect-search-profiles-request
- name: SearchContactsRequest
  property_count: 6
  slug: amazon-connect-searchcontactsrequest
- name: SearchContactsResponse
  property_count: 3
  slug: amazon-connect-searchcontactsresponse
- name: SecurityProfileSummary
  property_count: 3
  slug: amazon-connect-securityprofilesummary
- name: SendEventRequest
  property_count: 4
  slug: amazon-connect-send-event-request
- name: SendMessageRequest
  property_count: 4
  slug: amazon-connect-send-message-request
- name: StartAttachedFileUploadRequest
  property_count: 9
  slug: amazon-connect-start-attached-file-upload-request
- name: StartAttachedFileUploadResponse
  property_count: 6
  slug: amazon-connect-start-attached-file-upload-response
- name: StartAttachmentUploadRequest
  property_count: 5
  slug: amazon-connect-start-attachment-upload-request
- name: StartCampaignRequest
  property_count: 1
  slug: amazon-connect-start-campaign-request
- name: StartContactEvaluationRequest
  property_count: 6
  slug: amazon-connect-start-contact-evaluation-request
- name: StartFraudsterRegistrationJobRequest
  property_count: 7
  slug: amazon-connect-start-fraudster-registration-job-request
- name: StartFraudsterRegistrationJobResponse
  property_count: 1
  slug: amazon-connect-start-fraudster-registration-job-response
- name: StartInstanceOnboardingJobRequest
  property_count: 2
  slug: amazon-connect-start-instance-onboarding-job-request
- name: StartInstanceOnboardingJobResponse
  property_count: 1
  slug: amazon-connect-start-instance-onboarding-job-response
- name: StartRecommenderRequest
  property_count: 2
  slug: amazon-connect-start-recommender-request
- name: StartRecommenderResponse
  property_count: 0
  slug: amazon-connect-start-recommender-response
- name: StartSpeakerEnrollmentJobRequest
  property_count: 7
  slug: amazon-connect-start-speaker-enrollment-job-request
- name: StartSpeakerEnrollmentJobResponse
  property_count: 1
  slug: amazon-connect-start-speaker-enrollment-job-response
- name: StartUploadJobRequest
  property_count: 2
  slug: amazon-connect-start-upload-job-request
- name: StartChatContactRequest
  property_count: 7
  slug: amazon-connect-startchatcontactrequest
- name: StartChatContactResponse
  property_count: 3
  slug: amazon-connect-startchatcontactresponse
- name: StartOutboundVoiceContactRequest
  property_count: 7
  slug: amazon-connect-startoutboundvoicecontactrequest
- name: StartTaskContactRequest
  property_count: 12
  slug: amazon-connect-starttaskcontactrequest
- name: StopCampaignRequest
  property_count: 1
  slug: amazon-connect-stop-campaign-request
- name: StopRecommenderRequest
  property_count: 2
  slug: amazon-connect-stop-recommender-request
- name: StopRecommenderResponse
  property_count: 0
  slug: amazon-connect-stop-recommender-response
- name: StopUploadJobRequest
  property_count: 2
  slug: amazon-connect-stop-upload-job-request
- name: StopUploadJobResponse
  property_count: 0
  slug: amazon-connect-stop-upload-job-response
- name: UpdateAgentStatusRequest
  property_count: 7
  slug: amazon-connect-update-agent-status-request
- name: UpdateApplicationRequest
  property_count: 13
  slug: amazon-connect-update-application-request
- name: UpdateAttachedFilesConfigurationRequest
  property_count: 4
  slug: amazon-connect-update-attached-files-configuration-request
- name: UpdateAttachedFilesConfigurationResponse
  property_count: 5
  slug: amazon-connect-update-attached-files-configuration-response
- name: UpdateAuthenticationProfileRequest
  property_count: 9
  slug: amazon-connect-update-authentication-profile-request
- name: UpdateCalculatedAttributeDefinitionRequest
  property_count: 5
  slug: amazon-connect-update-calculated-attribute-definition-request
- name: UpdateCalculatedAttributeDefinitionResponse
  property_count: 12
  slug: amazon-connect-update-calculated-attribute-definition-response
- name: UpdateCampaignCommunicationLimitsRequest
  property_count: 2
  slug: amazon-connect-update-campaign-communication-limits-request
- name: UpdateCampaignNameRequest
  property_count: 2
  slug: amazon-connect-update-campaign-name-request
- name: UpdateCaseRequest
  property_count: 4
  slug: amazon-connect-update-case-request
- name: UpdateCaseRuleRequest
  property_count: 5
  slug: amazon-connect-update-case-rule-request
- name: UpdateCaseRuleResponse
  property_count: 0
  slug: amazon-connect-update-case-rule-response
- name: UpdateContactEvaluationRequest
  property_count: 5
  slug: amazon-connect-update-contact-evaluation-request
- name: UpdateContactFlowAliasRequest
  property_count: 6
  slug: amazon-connect-update-contact-flow-alias-request
- name: UpdateContactFlowContentRequest
  property_count: 3
  slug: amazon-connect-update-contact-flow-content-request
- name: UpdateContactFlowContentResponse
  property_count: 0
  slug: amazon-connect-update-contact-flow-content-response
- name: UpdateContactFlowMetadataRequest
  property_count: 5
  slug: amazon-connect-update-contact-flow-metadata-request
- name: UpdateContactFlowModuleAliasRequest
  property_count: 6
  slug: amazon-connect-update-contact-flow-module-alias-request
- name: UpdateContactFlowModuleContentRequest
  property_count: 4
  slug: amazon-connect-update-contact-flow-module-content-request
- name: UpdateContactFlowModuleContentResponse
  property_count: 0
  slug: amazon-connect-update-contact-flow-module-content-response
- name: UpdateContactFlowModuleMetadataRequest
  property_count: 5
  slug: amazon-connect-update-contact-flow-module-metadata-request
- name: UpdateContactFlowNameRequest
  property_count: 4
  slug: amazon-connect-update-contact-flow-name-request
- name: UpdateDataIntegrationRequest
  property_count: 3
  slug: amazon-connect-update-data-integration-request
- name: UpdateDataTableAttributeRequest
  property_count: 8
  slug: amazon-connect-update-data-table-attribute-request
- name: UpdateDataTableMetadataRequest
  property_count: 6
  slug: amazon-connect-update-data-table-metadata-request
- name: UpdateDataTablePrimaryValuesRequest
  property_count: 5
  slug: amazon-connect-update-data-table-primary-values-request
- name: UpdateDomainLayoutRequest
  property_count: 7
  slug: amazon-connect-update-domain-layout-request
- name: UpdateDomainLayoutResponse
  property_count: 10
  slug: amazon-connect-update-domain-layout-response
- name: UpdateDomainRequest
  property_count: 8
  slug: amazon-connect-update-domain-request
- name: UpdateDomainResponse
  property_count: 10
  slug: amazon-connect-update-domain-response
- name: UpdateEmailAddressMetadataRequest
  property_count: 5
  slug: amazon-connect-update-email-address-metadata-request
- name: UpdateEvaluationFormRequest
  property_count: 15
  slug: amazon-connect-update-evaluation-form-request
- name: UpdateEvaluationFormResponse
  property_count: 3
  slug: amazon-connect-update-evaluation-form-response
- name: UpdateEventIntegrationRequest
  property_count: 2
  slug: amazon-connect-update-event-integration-request
- name: UpdateEventTriggerRequest
  property_count: 7
  slug: amazon-connect-update-event-trigger-request
- name: UpdateEventTriggerResponse
  property_count: 9
  slug: amazon-connect-update-event-trigger-response
- name: UpdateExtractionDefinitionRequest
  property_count: 6
  slug: amazon-connect-update-extraction-definition-request
- name: UpdateFieldRequest
  property_count: 5
  slug: amazon-connect-update-field-request
- name: UpdateHoursOfOperationOverrideRequest
  property_count: 10
  slug: amazon-connect-update-hours-of-operation-override-request
- name: UpdateInstanceAttributeRequest
  property_count: 4
  slug: amazon-connect-update-instance-attribute-request
- name: UpdateInstanceStorageConfigRequest
  property_count: 5
  slug: amazon-connect-update-instance-storage-config-request
- name: UpdateMetricContentRequest
  property_count: 5
  slug: amazon-connect-update-metric-content-request
- name: UpdateMetricContentResponse
  property_count: 0
  slug: amazon-connect-update-metric-content-response
- name: UpdateMetricMetadataRequest
  property_count: 4
  slug: amazon-connect-update-metric-metadata-request
- name: UpdateNotificationContentRequest
  property_count: 3
  slug: amazon-connect-update-notification-content-request
- name: UpdatePhoneNumberMetadataRequest
  property_count: 3
  slug: amazon-connect-update-phone-number-metadata-request
- name: UpdatePhoneNumberRequest
  property_count: 4
  slug: amazon-connect-update-phone-number-request
- name: UpdatePredefinedAttributeRequest
  property_count: 5
  slug: amazon-connect-update-predefined-attribute-request
- name: UpdateProfileRequest
  property_count: 27
  slug: amazon-connect-update-profile-request
- name: UpdatePromptRequest
  property_count: 5
  slug: amazon-connect-update-prompt-request
- name: UpdatePromptResponse
  property_count: 2
  slug: amazon-connect-update-prompt-response
- name: UpdateQueueNameRequest
  property_count: 4
  slug: amazon-connect-update-queue-name-request
- name: UpdateQuickConnectNameRequest
  property_count: 4
  slug: amazon-connect-update-quick-connect-name-request
- name: UpdateRecommenderRequest
  property_count: 5
  slug: amazon-connect-update-recommender-request
- name: UpdateRelatedItemRequest
  property_count: 5
  slug: amazon-connect-update-related-item-request
- name: UpdateRelatedItemResponse
  property_count: 8
  slug: amazon-connect-update-related-item-response
- name: UpdateRoutingProfileNameRequest
  property_count: 4
  slug: amazon-connect-update-routing-profile-name-request
- name: UpdateRuleRequest
  property_count: 7
  slug: amazon-connect-update-rule-request
- name: UpdateTaskTemplateRequest
  property_count: 11
  slug: amazon-connect-update-task-template-request
- name: UpdateTaskTemplateResponse
  property_count: 14
  slug: amazon-connect-update-task-template-response
- name: UpdateTemplateRequest
  property_count: 9
  slug: amazon-connect-update-template-request
- name: UpdateTestCaseRequest
  property_count: 10
  slug: amazon-connect-update-test-case-request
- name: UpdateUserConfigRequest
  property_count: 7
  slug: amazon-connect-update-user-config-request
- name: UpdateUserHierarchyGroupNameRequest
  property_count: 3
  slug: amazon-connect-update-user-hierarchy-group-name-request
- name: UpdateUserNotificationStatusRequest
  property_count: 6
  slug: amazon-connect-update-user-notification-status-request
- name: UpdateViewContentRequest
  property_count: 4
  slug: amazon-connect-update-view-content-request
- name: UpdateViewMetadataRequest
  property_count: 4
  slug: amazon-connect-update-view-metadata-request
- name: UpdateWatchlistRequest
  property_count: 4
  slug: amazon-connect-update-watchlist-request
- name: UpdateWorkspaceMetadataRequest
  property_count: 5
  slug: amazon-connect-update-workspace-metadata-request
- name: UpdateWorkspacePageRequest
  property_count: 7
  slug: amazon-connect-update-workspace-page-request
- name: UpdateUserIdentityInfoRequest
  property_count: 1
  slug: amazon-connect-updateuseridentityinforequest
- name: User
  property_count: 10
  slug: amazon-connect-user
- name: UserIdentityInfo
  property_count: 5
  slug: amazon-connect-useridentityinfo
- name: UserPhoneConfig
  property_count: 4
  slug: amazon-connect-userphoneconfig
- name: UserSummary
  property_count: 3
  slug: amazon-connect-usersummary
- name: VoiceidCreateDomainRequest
  property_count: 5
  slug: amazon-connect-voiceid-create-domain-request
- name: VoiceidDeleteDomainRequest
  property_count: 1
  slug: amazon-connect-voiceid-delete-domain-request
- name: VoiceidListDomainsRequest
  property_count: 2
  slug: amazon-connect-voiceid-list-domains-request
- name: VoiceidListDomainsResponse
  property_count: 2
  slug: amazon-connect-voiceid-list-domains-response
- name: VoiceidUpdateDomainRequest
  property_count: 4
  slug: amazon-connect-voiceid-update-domain-request
- name: ContactFlow
  property_count: 8
  slug: contact-flow
- name: ContactFlowSummary
  property_count: 5
  slug: contact-flow-summary
- name: Contact
  property_count: 11
  slug: contact
- name: ContactSummary
  property_count: 6
  slug: contact-summary
- name: CreateContactFlowRequest
  property_count: 5
  slug: create-contact-flow-request
- name: CreateContactFlowResponse
  property_count: 2
  slug: create-contact-flow-response
- name: CreateHoursOfOperationRequest
  property_count: 5
  slug: create-hours-of-operation-request
- name: CreateHoursOfOperationResponse
  property_count: 2
  slug: create-hours-of-operation-response
- name: CreateInstanceRequest
  property_count: 7
  slug: create-instance-request
- name: CreateInstanceResponse
  property_count: 2
  slug: create-instance-response
- name: CreateQueueRequest
  property_count: 6
  slug: create-queue-request
- name: CreateQueueResponse
  property_count: 2
  slug: create-queue-response
- name: CreateRoutingProfileRequest
  property_count: 6
  slug: create-routing-profile-request
- name: CreateRoutingProfileResponse
  property_count: 2
  slug: create-routing-profile-response
- name: CreateUserRequest
  property_count: 9
  slug: create-user-request
- name: CreateUserResponse
  property_count: 2
  slug: create-user-response
- name: DescribeContactFlowResponse
  property_count: 1
  slug: describe-contact-flow-response
- name: DescribeContactResponse
  property_count: 1
  slug: describe-contact-response
- name: DescribeInstanceResponse
  property_count: 1
  slug: describe-instance-response
- name: DescribeQueueResponse
  property_count: 1
  slug: describe-queue-response
- name: DescribeRoutingProfileResponse
  property_count: 1
  slug: describe-routing-profile-response
- name: DescribeUserResponse
  property_count: 1
  slug: describe-user-response
- name: GetCurrentMetricDataRequest
  property_count: 5
  slug: get-current-metric-data-request
- name: GetCurrentMetricDataResponse
  property_count: 3
  slug: get-current-metric-data-response
- name: GetMetricDataRequest
  property_count: 7
  slug: get-metric-data-request
- name: GetMetricDataResponse
  property_count: 2
  slug: get-metric-data-response
- name: HoursOfOperationConfig
  property_count: 3
  slug: hours-of-operation-config
- name: HoursOfOperationSummary
  property_count: 3
  slug: hours-of-operation-summary
- name: HoursOfOperationTimeSlice
  property_count: 2
  slug: hours-of-operation-time-slice
- name: Instance
  property_count: 9
  slug: instance
- name: InstanceSummary
  property_count: 7
  slug: instance-summary
- name: ListAgentStatusesResponse
  property_count: 2
  slug: list-agent-statuses-response
- name: ListContactFlowsResponse
  property_count: 2
  slug: list-contact-flows-response
- name: ListHoursOfOperationsResponse
  property_count: 2
  slug: list-hours-of-operations-response
- name: ListInstancesResponse
  property_count: 2
  slug: list-instances-response
- name: ListQueuesResponse
  property_count: 2
  slug: list-queues-response
- name: ListRoutingProfilesResponse
  property_count: 2
  slug: list-routing-profiles-response
- name: ListSecurityProfilesResponse
  property_count: 2
  slug: list-security-profiles-response
- name: ListUsersResponse
  property_count: 2
  slug: list-users-response
- name: MediaConcurrency
  property_count: 2
  slug: media-concurrency
- name: Queue
  property_count: 9
  slug: queue
- name: QueueSummary
  property_count: 4
  slug: queue-summary
- name: RoutingProfile
  property_count: 10
  slug: routing-profile
- name: RoutingProfileSummary
  property_count: 3
  slug: routing-profile-summary
- name: SearchContactsRequest
  property_count: 6
  slug: search-contacts-request
- name: SearchContactsResponse
  property_count: 3
  slug: search-contacts-response
- name: SecurityProfileSummary
  property_count: 3
  slug: security-profile-summary
- name: StartChatContactRequest
  property_count: 7
  slug: start-chat-contact-request
- name: StartChatContactResponse
  property_count: 3
  slug: start-chat-contact-response
- name: StartOutboundVoiceContactRequest
  property_count: 7
  slug: start-outbound-voice-contact-request
- name: StartTaskContactRequest
  property_count: 12
  slug: start-task-contact-request
- name: UpdateUserIdentityInfoRequest
  property_count: 1
  slug: update-user-identity-info-request
- name: UserIdentityInfo
  property_count: 5
  slug: user-identity-info
- name: UserPhoneConfig
  property_count: 4
  slug: user-phone-config
- name: User
  property_count: 10
  slug: user
- name: UserSummary
  property_count: 3
  slug: user-summary
json_structures:
- name: Agent Status Summary Structure
  property_count: 4
  slug: agent-status-summary-structure
- name: Amazon Connect Instance Structure
  property_count: 11
  slug: amazon-connect-instance-structure
- name: Amazon Connect Structure
  property_count: 0
  slug: amazon-connect-structure
- name: Contact Flow Structure
  property_count: 8
  slug: contact-flow-structure
- name: Contact Flow Summary Structure
  property_count: 5
  slug: contact-flow-summary-structure
- name: Contact Structure
  property_count: 11
  slug: contact-structure
- name: Contact Summary Structure
  property_count: 6
  slug: contact-summary-structure
- name: Create Contact Flow Request Structure
  property_count: 5
  slug: create-contact-flow-request-structure
- name: Create Contact Flow Response Structure
  property_count: 2
  slug: create-contact-flow-response-structure
- name: Create Hours Of Operation Request Structure
  property_count: 5
  slug: create-hours-of-operation-request-structure
- name: Create Hours Of Operation Response Structure
  property_count: 2
  slug: create-hours-of-operation-response-structure
- name: Create Instance Request Structure
  property_count: 7
  slug: create-instance-request-structure
- name: Create Instance Response Structure
  property_count: 2
  slug: create-instance-response-structure
- name: Create Queue Request Structure
  property_count: 6
  slug: create-queue-request-structure
- name: Create Queue Response Structure
  property_count: 2
  slug: create-queue-response-structure
- name: Create Routing Profile Request Structure
  property_count: 6
  slug: create-routing-profile-request-structure
- name: Create Routing Profile Response Structure
  property_count: 2
  slug: create-routing-profile-response-structure
- name: Create User Request Structure
  property_count: 9
  slug: create-user-request-structure
- name: Create User Response Structure
  property_count: 2
  slug: create-user-response-structure
- name: Describe Contact Flow Response Structure
  property_count: 1
  slug: describe-contact-flow-response-structure
- name: Describe Contact Response Structure
  property_count: 1
  slug: describe-contact-response-structure
- name: Describe Instance Response Structure
  property_count: 1
  slug: describe-instance-response-structure
- name: Describe Queue Response Structure
  property_count: 1
  slug: describe-queue-response-structure
- name: Describe Routing Profile Response Structure
  property_count: 1
  slug: describe-routing-profile-response-structure
- name: Describe User Response Structure
  property_count: 1
  slug: describe-user-response-structure
- name: Get Current Metric Data Request Structure
  property_count: 5
  slug: get-current-metric-data-request-structure
- name: Get Current Metric Data Response Structure
  property_count: 3
  slug: get-current-metric-data-response-structure
- name: Get Metric Data Request Structure
  property_count: 7
  slug: get-metric-data-request-structure
- name: Get Metric Data Response Structure
  property_count: 2
  slug: get-metric-data-response-structure
- name: Hours Of Operation Config Structure
  property_count: 3
  slug: hours-of-operation-config-structure
- name: Hours Of Operation Summary Structure
  property_count: 3
  slug: hours-of-operation-summary-structure
- name: Hours Of Operation Time Slice Structure
  property_count: 2
  slug: hours-of-operation-time-slice-structure
- name: Instance Structure
  property_count: 9
  slug: instance-structure
- name: Instance Summary Structure
  property_count: 7
  slug: instance-summary-structure
- name: List Agent Statuses Response Structure
  property_count: 2
  slug: list-agent-statuses-response-structure
- name: List Contact Flows Response Structure
  property_count: 2
  slug: list-contact-flows-response-structure
- name: List Hours Of Operations Response Structure
  property_count: 2
  slug: list-hours-of-operations-response-structure
- name: List Instances Response Structure
  property_count: 2
  slug: list-instances-response-structure
- name: List Queues Response Structure
  property_count: 2
  slug: list-queues-response-structure
- name: List Routing Profiles Response Structure
  property_count: 2
  slug: list-routing-profiles-response-structure
- name: List Security Profiles Response Structure
  property_count: 2
  slug: list-security-profiles-response-structure
- name: List Users Response Structure
  property_count: 2
  slug: list-users-response-structure
- name: Media Concurrency Structure
  property_count: 2
  slug: media-concurrency-structure
- name: Queue Structure
  property_count: 9
  slug: queue-structure
- name: Queue Summary Structure
  property_count: 4
  slug: queue-summary-structure
- name: Routing Profile Structure
  property_count: 10
  slug: routing-profile-structure
- name: Routing Profile Summary Structure
  property_count: 3
  slug: routing-profile-summary-structure
- name: Search Contacts Request Structure
  property_count: 6
  slug: search-contacts-request-structure
- name: Search Contacts Response Structure
  property_count: 3
  slug: search-contacts-response-structure
- name: Security Profile Summary Structure
  property_count: 3
  slug: security-profile-summary-structure
- name: Start Chat Contact Request Structure
  property_count: 7
  slug: start-chat-contact-request-structure
- name: Start Chat Contact Response Structure
  property_count: 3
  slug: start-chat-contact-response-structure
- name: Start Outbound Voice Contact Request Structure
  property_count: 7
  slug: start-outbound-voice-contact-request-structure
- name: Start Task Contact Request Structure
  property_count: 12
  slug: start-task-contact-request-structure
- name: Update User Identity Info Request Structure
  property_count: 1
  slug: update-user-identity-info-request-structure
- name: User Identity Info Structure
  property_count: 5
  slug: user-identity-info-structure
- name: User Phone Config Structure
  property_count: 4
  slug: user-phone-config-structure
- name: User Structure
  property_count: 10
  slug: user-structure
- name: User Summary Structure
  property_count: 3
  slug: user-summary-structure
jsonld:
- class_count: 61
  name: Amazon Connect Context
  property_count: 132
  slug: amazon-connect-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws requiring an API key; 8 tools listed.
  name: AWSMCP
  slug: awsmcp
modified: '2026-11-11'
name: Amazon Connect
nav: Providers
network: true
overview: 'Amazon Connect is listed with 98 APIs on the [APIs.io](https://apis.io/) network, including Agent Statuses API, Authentication API, Contact Flows API, and 95 more. Tagged areas include Amazon Web Services, Chat, Contact Center, Customer Service, and Voice.


  The Amazon Connect catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Connect''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 73 more developer resources.'
plans:
- name: Amazon Connect Plans Pricing
  plan_count: 4
  slug: amazon-connect-plans-pricing
- name: Amazon Connect Price Estimates
  plan_count: 0
  slug: amazon-connect-price-estimates
random_paper: 37
rate_limits:
- limit_count: 15
  name: Amazon Connect Rate Limits
  slug: amazon-connect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Connect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-connect-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon Connect API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: amazon-connect-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Amazon Connect API Rules
  rule_count: 42
  severity_counts:
    error: 16
    hint: 0
    info: 3
    warn: 23
  slug: amazon-connect-spectral-rules
score:
  band: exemplar
  composite: 86.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 80.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 86.61
  coverage:
    artifact_dirs: 51
    catalog_earned: 96.0
    catalog_earned_first_party: 24.0
    catalog_gap: 19.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 85.3
    developer_ergonomics: 91.3
    discoverability: 91.7
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 86.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 88
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/amazon-connect/amazon-connect-2026-06-20T171608.png
security:
- kind: authentication
  name: Amazon Connect Authentication
  slug: amazon-connect-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Amazon Connect Domain Security
  slug: amazon-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Connect Vulnerability Disclosure
  slug: amazon-connect-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Connect Trust Center
  slug: amazon-connect-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 12
skills:
- name: amazon-connect-create-queue-and-place-call
  slug: amazon-connect-create-queue-and-place-call
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-create-queue-and-place-call.md
- name: amazon-connect-create-routing-profile-and-assign
  slug: amazon-connect-create-routing-profile-and-assign
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-create-routing-profile-and-assign.md
- name: amazon-connect-instance-overview
  slug: amazon-connect-instance-overview
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-instance-overview.md
- name: amazon-connect-provision-queue-with-hours
  slug: amazon-connect-provision-queue-with-hours
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-provision-queue-with-hours.md
- name: amazon-connect-provision-user
  slug: amazon-connect-provision-user
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-provision-user.md
- name: amazon-connect-publish-contact-flow
  slug: amazon-connect-publish-contact-flow
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-publish-contact-flow.md
- name: amazon-connect-queue-realtime-health
  slug: amazon-connect-queue-realtime-health
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-queue-realtime-health.md
- name: amazon-connect-search-and-inspect-contact
  slug: amazon-connect-search-and-inspect-contact
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-search-and-inspect-contact.md
- name: amazon-connect-start-chat-and-set-attributes
  slug: amazon-connect-start-chat-and-set-attributes
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-start-chat-and-set-attributes.md
- name: amazon-connect-start-outbound-contact-and-track
  slug: amazon-connect-start-outbound-contact-and-track
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-start-outbound-contact-and-track.md
- name: amazon-connect-start-task-and-stop
  slug: amazon-connect-start-task-and-stop
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-start-task-and-stop.md
- name: amazon-connect-update-user-identity
  slug: amazon-connect-update-user-identity
  url: https://artifacts.apis.io/amazon-connect/skills/amazon-connect-update-user-identity.md
slug: amazon-connect
tags:
- Amazon Web Services
- Chat
- Contact Center
- Customer Service
- Voice
- Artificial Intelligence
- Omnichannel
use_cases:
- description: Deploy an omnichannel contact center handling voice, chat, email, and messaging with intelligent routing to the right agents.
  name: Customer Support Contact Center
- description: Build conversational AI flows that handle common customer requests in 30+ languages without agent involvement.
  name: AI-Powered Self-Service
- description: Reduce average handle time with real-time AI guidance, unified agent workspace, and automated post-contact work.
  name: Agent Productivity Improvement
- description: Run appointment reminders, subscription renewals, payment notifications, and telemarketing campaigns at scale.
  name: Outbound Customer Engagement
- description: Use Voice ID for real-time caller authentication and fraud risk detection in voice contact center interactions.
  name: Fraud Prevention
- description: Analyze 100% of customer interactions with Contact Lens for regulatory compliance and quality assurance.
  name: Compliance and Quality Monitoring
website: https://aws.amazon.com/products/connect/
---
