---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 251
  human_in_the_loop: 2
  name: Mavenlink Agentic Access
  operation_count: 419
  slug: mavenlink-agentic-access
  summary_line: 419 operations · 251 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server operated by Kantata on the Mavenlink API host. Advertised anonymously through RFC 9728 protected-resource metadata at https://api.mavenlink.com/.well-known/oauth-p
  name: Kantata OX MCP Server
  slug: kantata-ox-mcp-server
- description: Agent surface published on the Kantata developer portal. Serves an A2A agent card at /.well-known/agent-card.json (protocolVersion 0.3.0) that advertises an MCP extension, and an anonymous documentati
  name: Kantata OX Developer Documentation Agent
  slug: kantata-ox-developer-documentation-agent
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Access Groups allow you to manage product access for users. An Access Group Membership represents the connection of a user to an Access Group.
  name: Mavenlink Access Group Memberships API
  phrasing_intents:
  - id: GetAccessGroupMemberships
    intent: List access group memberships
    question: Which users belong to a given access group?
  - id: CreateAccessGroupMembership
    intent: Add a user to an access group
    question: How do I give a user access to an access group?
  - id: GetAccessGroupMembership
    intent: Get an access group membership
    question: What access group and user does a membership record link?
  - id: DeleteAccessGroupMembership
    intent: Remove a user from an access group
    question: How do I take a user out of an access group?
  phrasing_ops: 4
  slug: mavenlink-access-group-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Account Colors are the colors available on a user's account that can be used to style workspaces.
  name: Mavenlink Account Colors API
  phrasing_intents:
  - id: GetAccountColors
    intent: List project colors available to the account
    question: Which colors can I tag projects with at the account level?
  phrasing_ops: 1
  slug: mavenlink-account-colors-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Account Invitations represent invitations for non-users to join a Kantata OX account.
  name: Mavenlink Account Invitations API
  phrasing_intents:
  - id: GetAccountInvitations
    intent: List account invitations
    question: Which users have been invited to my account?
  - id: CreateAccountInvitation
    intent: Invite a user to the account
    question: How do I invite a new person to my account?
  - id: GetAccountInvitation
    intent: Get an account invitation
    question: Has a particular account invitation been sent?
  - id: UpdateAccountInvitation
    intent: Update an account invitation
    question: Can I change the details of an account invitation?
  - id: DeleteAccountInvitation
    intent: Cancel an account invitation
    question: How do I cancel an invitation sent to the wrong person?
  - id: ResendAccountInvitation
    intent: Resend an account invitation email
    question: The invited user never got their account invitation email, can I send it again?
  phrasing_ops: 6
  slug: mavenlink-account-invitations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Represents a location associated with an account.
  name: Mavenlink Account Locations API
  phrasing_intents:
  - id: GetAccountLocations
    intent: List account locations
    question: Which account locations exist in my workspace?
  - id: CreateAccountLocation
    intent: Create an account location
    question: How do I add a new account location?
  - id: UpdateAccountLocation
    intent: Update an account location
    question: Can I rename an existing account location?
  - id: DeleteAccountLocation
    intent: Delete an account location
    question: How do I delete an account location?
  phrasing_ops: 4
  slug: mavenlink-account-locations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Each user on an account will have an account membership that describes their relationship to the account. When you add a user to an account, create a new `account_membership`. When you remove a user f
  name: Mavenlink Account Memberships API
  phrasing_intents:
  - id: GetAccountMemberships
    intent: List users' account memberships
    question: Which users are members of my account?
  - id: GetAccountMembership
    intent: Get one account membership
    question: What are the details of a single account membership?
  - id: UpdateAccountMembership
    intent: Update an account membership
    question: How do I change a user's role or settings in an account membership?
  - id: DeleteAccountMembership
    intent: Remove a user from the account
    question: How do I remove a user from my account?
  - id: DeactivateAccountMembership
    intent: Make an account membership inactive
    question: How do I disable a user's account membership without removing them?
  - id: ActivateAccountMembership
    intent: Reactivate an account membership
    question: How do I reactivate a deactivated account membership?
  phrasing_ops: 6
  slug: mavenlink-account-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: The Rate Card activation endpoints allow you to check whether the Rate Cards feature has been activated on the user's account. It also allows you to activate the feature on the user's account.
  name: Mavenlink Activations API
  phrasing_intents:
  - id: GetActivationStatusRateCards
    intent: Check whether rate cards are activated
    question: Has the rate cards feature been activated on my account?
  - id: ActivateRateCards
    intent: Activate rate cards on an account
    question: How do I turn on rate cards for my account?
  phrasing_ops: 2
  slug: mavenlink-activations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: The Assignments object allows you to view and manage task assignments for named or [unnamed resources](https://mavenlink.zendesk.com/hc/en-us/articles/115004696493#Unnamed). **Note:** Because [Daily S
  name: Mavenlink Assignments API
  phrasing_intents:
  - id: GetAssignments
    intent: List task assignments
    question: Which tasks are assigned to a given resource across my projects?
  - id: CreateAssignment
    intent: Assign a resource to a task
    question: How do I assign a team member to a task?
  - id: GetAssignment
    intent: Get a task assignment
    question: What are the details of one assignment?
  - id: UpdateAssignment
    intent: Update a task assignment
    question: Can I change the assignee on an existing assignment?
  - id: DeleteAssignment
    intent: Unassign a resource from a task
    question: How do I remove a team member from a task?
  phrasing_ops: 5
  slug: mavenlink-assignments-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: An Attachment is a file asset that is attached to another Kantata OX object. Depending on the type of object, the file is used or displayed in different ways. The objects that Attachments can be attac
  name: Mavenlink Attachments API
  phrasing_intents:
  - id: CreateAttachment
    intent: Upload a file attachment
    question: How do I attach a file to a project or task?
  - id: UpdateAttachment
    intent: Update an existing attachment
    question: Can I change the details of an attachment I already uploaded?
  - id: DeleteAttachment
    intent: Delete an attachment
    question: How do I remove an attachment from its subject object?
  - id: SyncAttachment
    intent: Mark an uploaded attachment as complete
    question: How do I verify that an uploaded attachment exists on the CDN?
  phrasing_ops: 4
  slug: mavenlink-attachments-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Backup Approver Association represents the relationship of a delegated approver to a range of specific dates. Approval responsibilities are delegated to a backup approver.
  name: Mavenlink Backup Approver Associations API
  phrasing_intents:
  - id: GetBackupApproverAssociations
    intent: List backup approver associations
    question: Which backup approver associations are set up for my account?
  - id: CreateBackupApproverAssociation
    intent: Create a backup approver association
    question: How do I add a backup approver to a record?
  - id: GetBackupApproverAssociation
    intent: Get one backup approver association
    question: Who is the backup approver for a given record?
  - id: UpdateBackupApproverAssociation
    intent: Update a backup approver association
    question: How do I change the backup approver on an existing association?
  - id: DeleteBackupApproverAssociation
    intent: Delete a backup approver association
    question: How do I remove a backup approver association?
  phrasing_ops: 5
  slug: mavenlink-backup-approver-associations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Represents the billable utilization target for an account member. Each record has an effective date; the active billable utilization is the one with the most recent effective date. These endpoints are
  name: Mavenlink Billable Utilizations API
  phrasing_intents:
  - id: GetBillableUtilizations
    intent: List billable utilization records
    question: How do I see billable utilization entries for a project?
  - id: CreateBillableUtilization
    intent: Record a billable utilization
    question: How do I log billable hours worked on a project?
  - id: GetBillableUtilization
    intent: Get one billable utilization
    question: How do I look up a single billable utilization record?
  - id: UpdateBillableUtilization
    intent: Update a billable utilization
    question: How do I correct hours logged on a billable utilization?
  - id: DeleteBillableUtilization
    intent: Delete a billable utilization
    question: How do I remove a billable utilization entry?
  phrasing_ops: 5
  slug: mavenlink-billable-utilizations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Billing milestones allow you to set up billable items in a project that are separate from the Task Tracker work and have invoicing rules. A set of billing milestones in a project is known as the [Bill
  name: Mavenlink Billing Milestones API
  phrasing_intents:
  - id: GetBillingMilestones
    intent: List billing milestones
    question: Which billing milestones have been invoiced in a date range?
  - id: CreateBillingMilestone
    intent: Add billing milestones to a schedule
    question: How do I add a billing milestone to a customer's billing schedule?
  - id: GetBillingMilestone
    intent: Get a billing milestone
    question: What are the details of one billing milestone?
  - id: UpdateBillingMilestone
    intent: Edit an un-invoiced billing milestone
    question: Can I edit a billing milestone after it has been invoiced?
  - id: DeleteBillingMilestone
    intent: Delete an un-invoiced billing milestone
    question: Can I delete a billing milestone that has already been invoiced?
  phrasing_ops: 5
  slug: mavenlink-billing-milestones-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Represents the default configuration for presenting invoices to clients.
  name: Mavenlink Client Invoice Defaults API
  phrasing_intents:
  - id: GetClientInvoiceDefaults
    intent: List client invoice defaults
    question: What default invoice settings are configured for a client?
  - id: CreateClientInvoiceDefaults
    intent: Create client invoice defaults
    question: How do I set up default invoice settings for a client?
  - id: GetClientInvoiceDefaultsById
    intent: Get client invoice defaults
    question: What invoice defaults are set for a specific client?
  - id: UpdateClientInvoiceDefaultsById
    intent: Update client invoice defaults
    question: How do I change a client's default invoice settings?
  - id: DeleteClientInvoiceDefaultsById
    intent: Delete client invoice defaults
    question: How do I remove a client's default invoice settings?
  phrasing_ops: 5
  slug: mavenlink-client-invoice-defaults-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Cost Rate represents the hourly cost for an account member, specified in a specific currency. A cost rate with the same currency as the account default currency is called the `default cost rate`.
  name: Mavenlink Cost Rates API
  phrasing_intents:
  - id: GetCostRates
    intent: List cost rates
    question: What hourly rates are set for each account membership?
  - id: CreateCostRate
    intent: Set or override cost rates
    question: How do I set an hourly rate for a team member?
  - id: UpdateCostRate
    intent: Update a cost rate
    question: How do I change an existing cost rate?
  - id: DeleteCostRate
    intent: Delete a cost rate
    question: How do I remove a cost rate?
  phrasing_ops: 4
  slug: mavenlink-cost-rates-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This object allows you to view the [names, ISO codes, and symbols of currencies supported by Kantata OX](https://mavenlink.zendesk.com/hc/en-us/articles/360041576473).
  name: Mavenlink Currencies API
  phrasing_intents:
  - id: GetCurrencies
    intent: List currencies supported by Kantata OX
    question: Which currencies can I use for rates and billing?
  phrasing_ops: 1
  slug: mavenlink-currencies-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: The Custom Branding API from Mavenlink — 1 operation(s) for custom branding.
  name: Mavenlink Custom Branding API
  phrasing_intents:
  - id: GetCustomBrandingSettings
    intent: Get the account's custom branding settings
    question: What custom branding is configured for my account?
  phrasing_ops: 1
  slug: mavenlink-custom-branding-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Custom Field Choices are possible values for `'single'` and `'multi'` type custom fields.
  name: Mavenlink Custom Field Choices API
  phrasing_intents:
  - id: GetCustomFieldChoices
    intent: List custom field choices
    question: What are all the possible choices for single and multi custom fields?
  phrasing_ops: 1
  slug: mavenlink-custom-field-choices-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Custom Field Sets contain custom fields and definitions of each fields' subject type. The supported subjects are currently *Workspace*, *Story*, *User*, and *WorkspaceGroup*.
  name: Mavenlink Custom Field Sets API
  phrasing_intents:
  - id: GetCustomFieldSets
    intent: List custom field sets
    question: Which custom field sets are available for my workspaces?
  - id: CreateCustomFieldSet
    intent: Create a custom field set
    question: How do I create a custom field set for a workspace?
  - id: GetCustomFieldSet
    intent: Get a custom field set
    question: What fields does a particular custom field set contain?
  - id: UpdateCustomFieldSet
    intent: Update a custom field set
    question: Can I change the fields in an existing custom field set?
  - id: DeleteCustomFieldSet
    intent: Delete a custom field set
    question: How do I delete a custom field set?
  phrasing_ops: 5
  slug: mavenlink-custom-field-sets-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'If [Custom Fields](/tag/Custom-Fields) represent the fields themselves, Custom Field Values represent the values in/of those fields. The Custom Field Values object allows you to view, create, update, '
  name: Mavenlink Custom Field Values API
  phrasing_intents:
  - id: GetCustomFieldValues
    intent: List custom field values
    question: How do I read the values stored in custom fields on projects, tasks or users?
  - id: CreateCustomFieldValue
    intent: Create or override a custom field value
    question: How do I set a custom field value on an item?
  - id: DeleteCustomFieldValues
    intent: Bulk delete custom field values
    question: How do I delete several custom field values at once?
  - id: GetCustomFieldValue
    intent: Get a custom field value
    question: What value does a custom field currently hold?
  - id: UpdateCustomFieldValue
    intent: Update a custom field value
    question: How do I change what a custom field value is?
  - id: DeleteCustomFieldValue
    intent: Delete one custom field value
    question: How do I delete a single custom field value?
  phrasing_ops: 6
  slug: mavenlink-custom-field-values-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: The [Custom Fields](https://mavenlink.zendesk.com/hc/en-us/articles/202924760-Custom-Fields-Overview-#arrange) object allows you to view, create, update, and delete extra fields for additional Estimat
  name: Mavenlink Custom Fields API
  phrasing_intents:
  - id: GetCustomFields
    intent: List custom fields
    question: What custom fields exist in my Kantata OX account?
  - id: CreateCustomField
    intent: Create a custom field
    question: How do I add a new custom field to a workspace?
  - id: UpdateCustomField
    intent: Update a custom field
    question: How do I change the choices on an existing custom field?
  - id: DeleteCustomField
    intent: Delete a custom field
    question: How do I delete a custom field I no longer use?
  phrasing_ops: 4
  slug: mavenlink-custom-fields-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Daily Scheduled Hours (also called Story Allocation Days) is the allocation of time for a resource to spend on a specific task, on a specific day. Daily Scheduled Hours are part of [Assignments](/tag/
  name: Mavenlink Daily Scheduled Hours (Story Allocation Days) API
  phrasing_intents:
  - id: GetStoryAllocationDays
    intent: List daily scheduled hours on stories
    question: How do I see how much time was scheduled on a story each day?
  - id: CreateStoryAllocationDay
    intent: Add a daily scheduled hours entry to a story
    question: How do I record a team member's scheduled hours on a story for one day?
  - id: DeleteStoryAllocationDays
    intent: Delete several story allocation days
    question: How do I remove multiple story allocation days at once?
  - id: GetStoryAllocationDay
    intent: Get one story allocation day
    question: What hours were scheduled on a story for one specific day?
  - id: UpdateStoryAllocationDay
    intent: Update a story allocation day
    question: How do I change the hours scheduled on a story for a day?
  - id: DeleteStoryAllocationDay
    intent: Delete one story allocation day
    question: How do I remove a single scheduled day from a story?
  phrasing_ops: 6
  slug: mavenlink-daily-scheduled-hours-story-allocation-days-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This object allows you to export specific data sets from Kantata OX. You can view the full schema of available data sets using this endpoint. To use this endpoint, you need to be an [account administr
  name: Mavenlink Data Export Schema API
  phrasing_intents:
  - id: GetExportsAvailableDatasets
    intent: List data sets available for export
    question: Which data sets can I export from Kantata OX?
  phrasing_ops: 1
  slug: mavenlink-data-export-schema-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This object allows you to export specific data sets from Kantata OX. You can create or cancel exports. You can also view the full schema of available data sets, view details for all exports, and downl
  name: Mavenlink Data Exports API
  phrasing_intents:
  - id: GetExports
    intent: List data exports
    question: Which data exports have I requested and what status are they in?
  - id: CreateExport
    intent: Generate a data export
    question: How do I export a set of data sets with specific columns?
  - id: GetExport
    intent: Get a data export
    question: What status is a particular data export in?
  - id: UpdateExport
    intent: Cancel a queued data export
    question: How do I cancel a data export that is still queued?
  - id: DownloadExport
    intent: Download a generated data export
    question: Where do I download a data export once it's generated?
  phrasing_ops: 5
  slug: mavenlink-data-exports-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Estimate Scenario Resource Allocations contain time-related data for scenario resources, used for calculating estimated cost and scheduled hours.
  name: Mavenlink Estimate Scenario Resource Allocations API
  phrasing_intents:
  - id: UpdateEstimateScenarioResourceAllocation
    intent: Update a scenario resource allocation
    question: How do I change the hours or cost on a resource allocation in an estimate scenario?
  phrasing_ops: 1
  slug: mavenlink-estimate-scenario-resource-allocations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Estimate Scenario Resources represent placeholders for unnamed resources in a specific estimate scenario.
  name: Mavenlink Estimate Scenario Resources API
  phrasing_intents:
  - id: GetEstimateScenarioResources
    intent: List resources in an estimate scenario
    question: Which resources belong to an estimate scenario?
  - id: CreateEstimateScenarioResource
    intent: Create a resource in an estimate scenario
    question: How do I add a new resource to an estimate scenario?
  - id: GetEstimateScenarioResource
    intent: Get one estimate scenario resource
    question: What are the details of a single resource in an estimate scenario?
  - id: UpdateEstimateScenarioResource
    intent: Update an estimate scenario resource
    question: How do I change an existing resource in an estimate scenario?
  - id: DeleteEstimateScenarioResource
    intent: Delete an estimate scenario resource
    question: How do I remove a resource from an estimate scenario?
  phrasing_ops: 5
  slug: mavenlink-estimate-scenario-resources-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: An Estimate Scenario is a possible project configuration, consisting of an estimated budget, rate card, resources, and other related fields for a specified estimate.
  name: Mavenlink Estimate Scenarios API
  phrasing_intents:
  - id: GetEstimateScenarios
    intent: List estimate scenarios
    question: Which estimate scenarios exist in my Kantata OX workspace?
  - id: CreateEstimateScenario
    intent: Create an estimate scenario
    question: How do I create a new estimate scenario?
  - id: GetEstimateScenario
    intent: Get an estimate scenario
    question: What are the details of one estimate scenario?
  - id: UpdateEstimateScenario
    intent: Update an estimate scenario
    question: How do I edit an existing estimate scenario?
  - id: DeleteEstimateScenario
    intent: Delete an estimate scenario
    question: How do I delete an estimate scenario?
  phrasing_ops: 5
  slug: mavenlink-estimate-scenarios-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: An Estimate represents a potential project. Estimates allow you to plan out a project's budget, resources, and allocations through associated estimate scenarios.
  name: Mavenlink Estimates API
  phrasing_intents:
  - id: GetEstimates
    intent: List estimates
    question: Which estimates were created in a workspace group?
  - id: CreateEstimate
    intent: Create an estimate
    question: How do I create a new estimate?
  - id: GetEstimate
    intent: Get an estimate
    question: What are the details of one estimate?
  - id: UpdateEstimate
    intent: Update an estimate
    question: Can I edit an existing estimate?
  - id: DeleteEstimate
    intent: Delete an estimate
    question: Does deleting an estimate also remove its scenarios?
  phrasing_ops: 5
  slug: mavenlink-estimates-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'A change is called a [Subscribed Event](https://mavenlink.zendesk.com/hc/en-us/articles/4407962435227), and the type of change is called a *Subscribed Event Type*. *Note:* Only Account Administrators '
  name: Mavenlink Event Types API
  phrasing_intents:
  - id: GetSubscribedEventTypes
    intent: List event types tracked by subscribed events
    question: Which event types are tracked by Subscribed Events?
  phrasing_ops: 1
  slug: mavenlink-event-types-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Up to 9 days of trackable changes ("events") for an account can be accessed via the Subscribed Events API. For a list of all the event types tracked by Subscribed Events, please see the [Knowledge Bas
  name: Mavenlink Events API
  phrasing_intents:
  - id: GetSubscribedEvents
    intent: List events generated by my account
    question: What events has my account generated over the last 9 days?
  phrasing_ops: 1
  slug: mavenlink-events-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This object allows you to view or edit foreign currency exchange rates, depending on your [Foreign Exchange Access Group Set](https://mavenlink.zendesk.com/hc/en-us/articles/360047485453) permissions.
  name: Mavenlink Exchange Tables API
  phrasing_intents:
  - id: GetExchangeTables
    intent: List foreign exchange tables
    question: Which exchange tables are set up for currency conversion in my account?
  - id: CreateExchangeTable
    intent: Create a foreign exchange table
    question: How do I create a new exchange table for currency conversion?
  - id: GetExchangeTable
    intent: Get an exchange table's default settings
    question: What default settings does a specific exchange table have?
  - id: UpdateExchangeTable
    intent: Rename or change an exchange table's defaults
    question: Can I rename an existing exchange table?
  - id: ImportExchangeTables
    intent: Import exchange rates into a table
    question: How do I bulk import exchange rates into an exchange table?
  - id: GetExchangeRates
    intent: List exchange rates for a table
    question: What exchange rates are in a particular exchange table?
  phrasing_ops: 6
  slug: mavenlink-exchange-tables-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Expense budgets allow you to plan for non-labor expenses.
  name: Mavenlink Expense Budgets API
  phrasing_intents:
  - id: GetExpenseBudgets
    intent: List expense budgets
    question: Which expense budgets exist in a workspace?
  - id: CreateExpenseBudget
    intent: Create an expense budget
    question: How do I set up a fixed-fee expense budget?
  - id: GetExpenseBudget
    intent: Get an expense budget
    question: How do I look up one expense budget by ID?
  - id: UpdateExpenseBudget
    intent: Update an expense budget
    question: Can I change an existing expense budget?
  - id: DeleteExpenseBudget
    intent: Delete an expense budget
    question: Can I delete an expense budget?
  phrasing_ops: 5
  slug: mavenlink-expense-budgets-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: An Expense Category represents the type of expense that is being reported. Expense categories have no attributes and consist of just their name as a string. They can be changed by Account Administrato
  name: Mavenlink Expense Categories API
  phrasing_intents:
  - id: GetExpenseCategories
    intent: List expense categories
    question: What expense categories are set up for my company?
  - id: CreateExpenseCategory
    intent: Create an expense category
    question: How do I add a new expense category?
  - id: UpdateExpenseCategory
    intent: Update an expense category
    question: How do I rename an existing expense category?
  - id: DeleteExpenseCategory
    intent: Delete an expense category
    question: How do I remove an expense category?
  phrasing_ops: 4
  slug: mavenlink-expense-categories-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Expense report submissions contain a set of expense line items. These expenses must be approved through an expense report submission before they can be added to an invoice. All submission expenses mus
  name: Mavenlink Expense Report Submissions API
  phrasing_intents:
  - id: GetExpenseReportSubmissions
    intent: List expense report submissions
    question: Which expense reports have I submitted?
  - id: CreateExpenseReportSubmission
    intent: Submit an expense report
    question: How do I submit a new expense report?
  - id: GetExpenseReportSubmission
    intent: Get one expense report submission
    question: What are the details of a specific expense report submission?
  - id: ApproveExpenseReportSubmission
    intent: Approve an expense report submission
    question: How do I approve an employee's expense report?
  - id: CancelExpenseReportSubmission
    intent: Cancel an expense report submission
    question: Can I cancel an expense report submission that hasn't been approved yet?
  - id: RejectExpenseReportSubmission
    intent: Reject an expense report submission
    question: How do I reject an expense report that contains errors?
  phrasing_ops: 6
  slug: mavenlink-expense-report-submissions-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Expenses are defined as costs incurred as part of a project, but not related to time. Once created, expenses can be included in generated invoices.
  name: Mavenlink Expenses API
  phrasing_intents:
  - id: GetExpenses
    intent: List expenses
    question: How do I pull every expense I can see across my projects?
  - id: CreateExpense
    intent: Create an expense
    question: How do I record a new expense for a project?
  - id: DeleteExpenses
    intent: Delete several expenses at once
    question: How do I remove a batch of expenses by their IDs?
  - id: GetExpense
    intent: Get one expense
    question: How do I look up a single expense by its ID?
  - id: UpdateExpense
    intent: Update an existing expense
    question: How do I correct an amount on an expense I already recorded?
  - id: DeleteExpense
    intent: Delete one expense
    question: How do I delete a single expense?
  phrasing_ops: 6
  slug: mavenlink-expenses-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: An external payment is a manual record of a payment made outside of Kantata OX. An external payment can be applied to an invoice, or just recorded directly to a project.
  name: Mavenlink External Payments API
  phrasing_intents:
  - id: GetExternalPayments
    intent: List external payments
    question: Which external payments have been recorded in a workspace?
  - id: CreateExternalPayment
    intent: Record an external payment
    question: How do I record a payment received from a client?
  - id: GetExternalPayment
    intent: Get an external payment
    question: What are the details of one external payment?
  - id: DeleteExternalPayment
    intent: Delete an external payment
    question: How do I remove an external payment I recorded by mistake?
  phrasing_ops: 4
  slug: mavenlink-external-payments-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: External References allows users see which objects (one of `Assignment`, `BillingMilestone`, `CustomField`, `CustomFieldChoice`, `CustomFieldSet`, `CustomFieldValue`, `Estimate`, `EstimateScenario`, `
  name: Mavenlink External References API
  phrasing_intents:
  - id: GetExternalReferences
    intent: List external references synced with third-party systems
    question: Which assignments or billing milestones have external references synced from another system?
  - id: CreateOrUpdateExternalReference
    intent: Create or update an external reference
    question: How do I sync a Kantata OX object to an external system?
  - id: DeleteExternalReference
    intent: Delete an external reference
    question: How do I unlink an object from an external system?
  phrasing_ops: 3
  slug: mavenlink-external-references-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Story Follows allow users to follow a task to which they are not assigned.
  name: Mavenlink Followers API
  phrasing_intents:
  - id: GetStoryFollows
    intent: List story follows
    question: Which stories am I following?
  - id: CreateStoryFollow
    intent: Follow a story
    question: How do I follow a story so I get updates?
  - id: GetStoryFollow
    intent: Get a story follow
    question: How do I check whether I'm following a particular story?
  - id: DeleteStoryFollow
    intent: Unfollow a story
    question: How do I stop following a story?
  phrasing_ops: 4
  slug: mavenlink-followers-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Holiday Calendar Association represents the relationship between holiday objects and calendar objects. A Holiday can be associated with several different calendars. To associate a holiday with a cal
  name: Mavenlink Holiday Calendar Associations API
  phrasing_intents:
  - id: GetHolidayCalendarAssociations
    intent: List holiday calendar associations
    question: Which holidays are associated with a given holiday calendar?
  - id: CreateHolidayCalendarAssociation
    intent: Associate a holiday with a calendar
    question: How do I add a holiday to a holiday calendar?
  - id: GetHolidayCalendarAssociation
    intent: Get a holiday calendar association
    question: What does one holiday calendar association record contain?
  - id: DeleteHolidayCalendarAssociation
    intent: Remove a holiday calendar association
    question: How do I unlink a holiday from a calendar?
  phrasing_ops: 4
  slug: mavenlink-holiday-calendar-associations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A list of all calendars associated to an individual user.
  name: Mavenlink Holiday Calendar Memberships API
  phrasing_intents:
  - id: GetHolidayCalendarMemberships
    intent: List holiday calendar memberships
    question: Which users are members of a given holiday calendar?
  - id: CreateHolidayCalendarMembership
    intent: Add a user to a holiday calendar
    question: How do I add a user to a holiday calendar?
  - id: GetHolidayCalendarMembership
    intent: Get a holiday calendar membership
    question: What does one holiday calendar membership record contain?
  - id: UpdateHolidayCalendarMembership
    intent: Update a holiday calendar membership
    question: How do I change an existing holiday calendar membership?
  - id: DeleteHolidayCalendarMembership
    intent: Remove a user from a holiday calendar
    question: How do I unlink a user from a holiday calendar?
  phrasing_ops: 5
  slug: mavenlink-holiday-calendar-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Holiday Calendars define the days in which account members are unavailable to work due to company-wide days off.
  name: Mavenlink Holiday Calendars API
  phrasing_intents:
  - id: GetHolidayCalendars
    intent: List holiday calendars
    question: Which holiday calendars are set up in my Kantata OX workspace?
  - id: CreateHolidayCalendar
    intent: Create a holiday calendar
    question: How do I add a new holiday calendar to a workspace?
  - id: GetHolidayCalendar
    intent: Get a holiday calendar
    question: What are the details of one holiday calendar?
  - id: UpdateHolidayCalendar
    intent: Update a holiday calendar
    question: How do I change the name or dates of an existing holiday calendar?
  - id: DeleteHolidayCalendar
    intent: Delete a holiday calendar
    question: How do I remove a holiday calendar from a workspace?
  phrasing_ops: 5
  slug: mavenlink-holiday-calendars-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Holidays are the company-wide days off that have been added to a user's Kantata OX account.
  name: Mavenlink Holidays API
  phrasing_intents:
  - id: GetHolidays
    intent: List holidays
    question: What holidays are scheduled across our calendars?
  - id: CreateHoliday
    intent: Create a holiday
    question: How do I add a new holiday to a calendar?
  - id: GetHoliday
    intent: Get a holiday
    question: What are the details of one holiday?
  - id: UpdateHoliday
    intent: Update a holiday
    question: Can I change an existing holiday's date?
  - id: DeleteHoliday
    intent: Delete a holiday
    question: How do I remove a holiday from a calendar?
  phrasing_ops: 5
  slug: mavenlink-holidays-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: '[Insights Access Groups](https://mavenlink.zendesk.com/hc/en-us/articles/115002115073) allow you to manage classic Insights access for users. An Insights Access Group Membership represents the connect'
  name: Mavenlink Insights Access Group Memberships API
  phrasing_intents:
  - id: GetInsightsAccessGroupMemberships
    intent: List insights access group memberships
    question: Who has access to a given insights access group?
  - id: CreateInsightsAccessGroupMembership
    intent: Add a user to an insights access group
    question: How do I give a user access to an insights access group?
  - id: GetInsightsAccessGroupMembership
    intent: Get one insights access group membership
    question: What does a single insights access group membership record contain?
  - id: UpdateInsightsAccessGroupMembership
    intent: Update an insights access group membership
    question: Can I change an existing insights access group membership?
  - id: DeleteInsightsAccessGroupMembership
    intent: Remove a user from an insights access group
    question: How do I take a user out of an insights access group?
  phrasing_ops: 5
  slug: mavenlink-insights-access-group-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'Built with an easy-to-use, modern, and intuitive dashboard editor, Insights dynamic dashboards are based on the same powerful data engine as classic dashboards and help you make data-driven decisions '
  name: Mavenlink Insights Dynamic Dashboards API
  phrasing_intents:
  - id: ListInsightsMappingDashboards
    intent: List dynamic insights dashboards
    question: Which dynamic dashboards can I see in Account Insights?
  phrasing_ops: 1
  slug: mavenlink-insights-dynamic-dashboards-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This object allows you to manage scheduled exports of classic Insights reports from Kantata OX. An export of a classic Insights report that is scheduled to recur is called a scheduled job. You can cre
  name: Mavenlink Insights Report Exports API
  phrasing_intents:
  - id: GetScheduledReportExports
    intent: List scheduled Insights report exports
    question: Which classic Insights reports are scheduled to be exported?
  - id: CreateScheduledReportExport
    intent: Schedule an Insights report export
    question: How do I schedule a classic Insights report to be exported later?
  - id: GetScheduledReportExport
    intent: Get a scheduled Insights report export
    question: What are the details of one scheduled Insights report export?
  - id: UpdateScheduledReportExport
    intent: Update a scheduled Insights report export
    question: Can I change an existing scheduled Insights report export?
  - id: DeleteScheduledReportExport
    intent: Delete a scheduled Insights report export
    question: How do I stop a scheduled Insights report export?
  - id: GetLatestScheduledReportExport
    intent: Get the latest exported Insights report
    question: Where do I download the most recently exported classic Insights report?
  phrasing_ops: 6
  slug: mavenlink-insights-report-exports-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: View a list of classic Insights reports.
  name: Mavenlink Insights Reports API
  phrasing_intents:
  - id: GetInsightsReports
    intent: List classic Insights reports
    question: What classic Insights reports are set up on my account?
  phrasing_ops: 1
  slug: mavenlink-insights-reports-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Users can create Invoices in a Kantata OX project. An Invoice must have at least one line item (a time entry, expense, fixed fee item, or additional item). By default, the recipient of an invoice is t
  name: Mavenlink Invoices API
  phrasing_intents:
  - id: GetInvoices
    intent: List invoices
    question: Which invoices have been paid?
  - id: CreateInvoice
    intent: Create an invoice for a customer
    question: How do I issue a new invoice to a customer?
  - id: GetNextInvoiceNumber
    intent: Get the next invoice number
    question: What invoice number comes next?
  - id: GetInvoice
    intent: Get an invoice
    question: How do I look up one invoice?
  - id: UpdateInvoice
    intent: Update an invoice
    question: How do I change an invoice's details?
  - id: DeleteInvoice
    intent: Delete a draft invoice
    question: Can I delete a draft invoice?
  - id: CancelInvoice
    intent: Cancel an active invoice
    question: How do I cancel an invoice that's already sent?
  phrasing_ops: 7
  slug: mavenlink-invoices-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Line Item Locks provide a way for you to lock time in the past so that previous time entries cannot be edited or updated and new time entries cannot be created before the selected lock date. Line Item
  name: Mavenlink Line Item Locks API
  phrasing_intents:
  - id: GetLineItemLocks
    intent: List line item locks
    question: Which line item locks have been created on my account?
  - id: CreateLineItemLock
    intent: Lock a date for line items
    question: How do I lock a date so no one can edit line items?
  - id: GetLineItemLock
    intent: Get a line item lock
    question: Who created a particular line item lock?
  phrasing_ops: 3
  slug: mavenlink-line-item-locks-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: An Organization Membership represents the connection of a user and project to an organization.
  name: Mavenlink Organization Memberships API
  phrasing_intents:
  - id: GetOrganizationMemberships
    intent: List organization memberships
    question: Which users and workspaces belong to a given department?
  - id: CreateOrganizationMembership
    intent: Add an organization membership
    question: How do I add a user to an organization?
  - id: GetOrganizationMembership
    intent: Get an organization membership
    question: What department and geography is a specific organization membership in?
  - id: UpdateOrganizationMembership
    intent: Update an organization membership
    question: How do I change the department on an existing organization membership?
  - id: DeleteOrganizationMembership
    intent: Delete an organization membership
    question: How do I remove a user from an organization?
  phrasing_ops: 5
  slug: mavenlink-organization-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'The Organizations feature in Kantata OX is composed of two independent trees: Department and Geography. Each has its own hierarchy structure. Users and Workspaces are associated to exact positions in '
  name: Mavenlink Organizations API
  phrasing_intents:
  - id: GetOrganizations
    intent: List organizations
    question: Which organizations exist in Kantata OX?
  - id: CreateOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: GetOrganization
    intent: Get one organization
    question: What are the details of a single organization?
  - id: UpdateOrganization
    intent: Update an organization
    question: Can I rename an existing organization?
  - id: DeleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 5
  slug: mavenlink-organizations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A participation represents the relationship between a participant and a project, including a participant's permission level, whether they're a provider or client, and many other properties. See the 20
  name: Mavenlink Participations API
  phrasing_intents:
  - id: GetParticipations
    intent: List participants on a project
    question: Who is assigned to a project workspace?
  - id: CreateParticipation
    intent: Add a user to a project workspace
    question: How do I add a user to a project workspace in Kantata OX?
  - id: GetParticipation
    intent: Get a participant on a project
    question: What role does a specific participant hold on a workspace?
  - id: UpdateParticipation
    intent: Change a participant's role on a project
    question: How do I change a participant's role on a workspace?
  - id: DeleteParticipation
    intent: Remove a participant from a project
    question: How do I remove a participant from a workspace?
  phrasing_ops: 5
  slug: mavenlink-participations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Post represents a message written by participants in a project that appears in the project. Replies are only included if they are directly related to a post. Replies to events, such as Change Orders
  name: Mavenlink Posts API
  phrasing_intents:
  - id: GetPosts
    intent: List posts in a workspace
    question: How do I pull the activity feed posts from a project?
  - id: CreatePost
    intent: Post a message to a workspace
    question: How do I post a message to a project's activity feed?
  - id: GetPost
    intent: Get a single post
    question: How do I read one post from a workspace?
  - id: UpdatePost
    intent: Edit an existing post
    question: How do I edit a message that's already on the activity feed?
  - id: DeletePost
    intent: Delete a post
    question: How do I delete a post from the activity feed?
  phrasing_ops: 5
  slug: mavenlink-posts-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: The [Project Accounting](https://mavenlink.zendesk.com/hc/en-us/articles/4403832107419-Project-Accounting) Records object allows you to view, create, and delete financial records related to revenue re
  name: Mavenlink Project Accounting Records API
  phrasing_intents:
  - id: GetProjectAccountingRecords
    intent: List project accounting records
    question: How do I pull all earned value and forecasting records for a project?
  - id: CreateProjectAccountingRecord
    intent: Create project accounting records
    question: How do I import a new earned value record for a project?
  - id: SoftDeleteProjectAccountingRecord
    intent: Soft delete project accounting records
    question: How do I soft delete project accounting records without deleting them permanently?
  - id: ExportProjectAccountingRecordToCsv
    intent: Download project accounting records as CSV
    question: How do I export all project accounting records to a downloadable CSV file?
  - id: ImportProjectAccountingRecords
    intent: Import project accounting records from CSV
    question: Can I bulk import project accounting records from a CSV file?
  - id: GetProjectAccountingRecord
    intent: Get one project accounting record
    question: How do I fetch a single project accounting record by ID?
  phrasing_ops: 6
  slug: mavenlink-project-accounting-records-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Project snapshots capture the state of a project at a specific point in time. Snapshots are useful for gaining a historical perspective on a project, and for comparing the current state of a project t
  name: Mavenlink Project Snapshots API
  phrasing_intents:
  - id: GetProjectSnapshots
    intent: List project snapshots
    question: Which baseline snapshots exist for a project?
  - id: CreateProjectSnapshot
    intent: Create a project snapshot
    question: How do I take a snapshot of a project's financials?
  - id: UpdateProjectSnapshot
    intent: Update a project snapshot
    question: Can I rename an existing project snapshot?
  phrasing_ops: 3
  slug: mavenlink-project-snapshots-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Project Template Additional Tabs are additional tabs configured in a project template that are added to a project when the template is applied.
  name: Mavenlink Project Template Additional Tabs API
  phrasing_intents:
  - id: GetProjectTemplateAdditionalTabs
    intent: List additional tabs on project templates
    question: What extra tabs are defined on a project template?
  - id: CreateProjectTemplateAdditionalTab
    intent: Add an additional tab to a project template
    question: How do I add a new tab to a project template?
  - id: DeleteProjectTemplateAdditionalTab
    intent: Delete an additional tab from a project template
    question: How do I remove an extra tab from a project template?
  phrasing_ops: 3
  slug: mavenlink-project-template-additional-tabs-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Project Template Assignments(Project Template Resources) represent placeholders for task assignees in project templates. These assignments are mapped to project template stories and are assigned to re
  name: Mavenlink Project Template Assignments API
  phrasing_intents:
  - id: GetProjectTemplateAssignments
    intent: List project template assignments
    question: Which project template assignments are set up in my account?
  - id: CreateProjectTemplateAssignment
    intent: Assign a project template to a project
    question: How do I assign a project template to a new project?
  - id: GetProjectTemplateAssignment
    intent: Get one project template assignment
    question: What does a single project template assignment contain?
  - id: UpdateProjectTemplateAssignment
    intent: Update a project template assignment
    question: Can I change the settings of an existing template assignment?
  - id: DeleteProjectTemplateAssignment
    intent: Delete a project template assignment
    question: Can I remove a template assignment from a project?
  phrasing_ops: 5
  slug: mavenlink-project-template-assignments-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Project Template Expense Budgets are expense budgets configured in a project template that are added to a project when the template is applied.
  name: Mavenlink Project Template Expense Budgets API
  phrasing_intents:
  - id: GetProjectTemplateExpenseBudgets
    intent: List expense budgets on project templates
    question: What expense budgets are set up on a project template?
  - id: CreateProjectTemplateExpenseBudget
    intent: Add an expense budget to a template
    question: How do I add a budget line item to a project template?
  - id: GetProjectTemplateExpenseBudget
    intent: Get one project template expense budget
    question: What are the settings of a single project template expense budget?
  - id: UpdateProjectTemplateExpenseBudget
    intent: Update a project template expense budget
    question: How do I change an existing expense budget on a project template?
  - id: DeleteProjectTemplateExpenseBudget
    intent: Delete a project template expense budget
    question: How do I remove an expense budget from a project template?
  phrasing_ops: 5
  slug: mavenlink-project-template-expense-budgets-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Project Templates are sets of tasks and attributes that can be applied to new or existing projects. A single template can be used on any number of projects. A project template's tasks are all stored i
  name: Mavenlink Project Templates API
  phrasing_intents:
  - id: GetProjectTemplates
    intent: List project templates
    question: Which project templates have I saved?
  - id: CreateProjectTemplate
    intent: Create a project template
    question: How do I save a new project template?
  - id: GetProjectTemplate
    intent: Fetch a project template
    question: What are the details of one project template?
  - id: UpdateProjectTemplate
    intent: Update a project template
    question: How do I edit an existing project template?
  - id: DeleteProjectTemplate
    intent: Delete a project template
    question: How do I delete a project template?
  phrasing_ops: 5
  slug: mavenlink-project-templates-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Rate Card Roles belong to a Rate Card Version and represent the bill rate, in cents per hour, for a specific Role. For example, the rate for the role of Developer may be 2000 cents per hour. It is not
  name: Mavenlink Rate Card Role (Rate for a Role) API
  phrasing_intents:
  - id: GetRateCardRoles
    intent: List rate card roles
    question: Which roles are set up on my rate cards?
  - id: CreateRateCardRole
    intent: Create a rate card role
    question: How do I add a new role to a rate card?
  - id: GetRateCardRole
    intent: Get a rate card role
    question: What is the rate card role with a given ID?
  - id: UpdateRateCardRole
    intent: Update a rate card role
    question: How do I change an existing rate card role?
  - id: DeleteRateCardRole
    intent: Delete a rate card role
    question: Can I delete a rate card role?
  phrasing_ops: 5
  slug: mavenlink-rate-card-role-rate-for-a-role-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: In the Rate Card system, Rate Card Set Versions represent snapshots of a Rate Card Set, that take effect on the set published date. A Rate Card Set Version owns a copy of each Rate Card Version of a R
  name: Mavenlink Rate Card Set Version (Effective version by Date) API
  phrasing_intents:
  - id: GetRateCardSetVersions
    intent: List rate card set versions
    question: Which rate card set versions are effective on a given date?
  - id: CreateRateCardSetVersion
    intent: Create a rate card set version
    question: How do I create a new rate card set version?
  - id: GetRateCardSetVersion
    intent: Get a rate card set version
    question: What are the details of one rate card set version?
  - id: UpdateRateCardSetVersion
    intent: Update a rate card set version
    question: Can I change a rate card set version?
  - id: DeleteRateCardSetVersion
    intent: Delete a rate card set version
    question: How do I delete a rate card set version?
  - id: PublishRateCardSetVersion
    intent: Publish a rate card set version
    question: How do I activate a rate card set version?
  phrasing_ops: 6
  slug: mavenlink-rate-card-set-version-effective-version-by-date-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Rate Card Set represents a group of Rate Cards with multiple currencies that can be bundled together. A Rate Card Set belongs to an account and can have several Rate Card Set Versions, each represen
  name: Mavenlink Rate Card Sets (Group of Rate Cards) API
  phrasing_intents:
  - id: GetRateCardSets
    intent: List rate card sets
    question: Which rate card sets exist on my account?
  - id: CreateRateCardSet
    intent: Create a rate card set
    question: How do I create a new rate card set?
  - id: GetRateCardSet
    intent: Get a rate card set
    question: What does a particular rate card set contain?
  - id: UpdateRateCardSet
    intent: Update a rate card set
    question: How do I edit an existing rate card set?
  - id: DeleteRateCardSet
    intent: Delete a rate card set
    question: Can I delete a rate card set?
  phrasing_ops: 5
  slug: mavenlink-rate-card-sets-group-of-rate-cards-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Each Rate Card Table Row represents a role and its rates and currencies for a specific [Rate Card Set Version](/tag/Rate-Card-Set-Version-(Effective-version-by-Date)).
  name: Mavenlink Rate Card Table Rows API
  phrasing_intents:
  - id: GetRateCardTableRowsForSetVersion
    intent: List rate card table rows for a version
    question: What hourly rates are set for each role in a rate card version?
  - id: DeleteRateCardTableRow
    intent: Remove a role's rate from a rate card version
    question: How do I remove a role's rate from a rate card version?
  - id: CreateOrUpdateRateTableRow
    intent: Set a role's rate in a rate card version
    question: How do I set the hourly rate for a role in a rate card version?
  phrasing_ops: 3
  slug: mavenlink-rate-card-table-rows-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'Rate Card Versions represent a snapshot of a Rate Card at a specified point in time. They are used to set the default rate. Rate Card Versions belong to a Rate Card Set Version and own many Rate Card '
  name: Mavenlink Rate Card Versions API
  phrasing_intents:
  - id: GetRateCardVersions
    intent: List rate card versions
    question: Which rate card versions exist for a rate card?
  - id: GetRateCardVersion
    intent: Get a rate card version
    question: How do I look up one rate card version by ID?
  - id: UpdateRateCardVersion
    intent: Update a rate card version
    question: Can I change an existing rate card version?
  phrasing_ops: 3
  slug: mavenlink-rate-card-versions-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Rate Cards belong to a Rate Card Set and represent the currencies in that set. Rate Cards have many Rate Card Versions which represent the effective version of a Rate Card at a specified point of time
  name: Mavenlink Rate Cards (Multiple Currencies) API
  phrasing_intents:
  - id: GetRateCards
    intent: List rate cards
    question: Which rate cards are set up for my account?
  - id: CreateRateCard
    intent: Create a rate card
    question: How do I add a new rate card for a currency?
  - id: GetRateCard
    intent: Get a rate card
    question: What rates are on a specific rate card?
  - id: UpdateRateCard
    intent: Update a rate card
    question: Can I change the rates on an existing rate card?
  - id: DeleteRateCard
    intent: Delete a rate card
    question: How do I delete a rate card I no longer use?
  phrasing_ops: 5
  slug: mavenlink-rate-cards-multiple-currencies-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Recommendation suggests a User for an Unnamed Resource (or some other un-staffed position). The system recommends Users based on how well they match the attributes of a target resource. Attributes i
  name: Mavenlink Recommendations API
  phrasing_intents:
  - id: GetEstimateScenarioResourceRecommendations
    intent: Get resource recommendations for an estimate scenario
    question: What resources are recommended for an estimate scenario?
  phrasing_ops: 1
  slug: mavenlink-recommendations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Resource Requests are used as a method for a requestor to ask an approver to staff a resource. Resource Requests are associated to a workspace resource and must have an approver associated.
  name: Mavenlink Resource Requests API
  phrasing_intents:
  - id: GetResourceRequests
    intent: List resource requests
    question: Which resource requests have I made?
  - id: CreateResourceRequest
    intent: Request a resource
    question: How do I request a resource for a project?
  - id: GetResourceRequest
    intent: Get a resource request
    question: What is the status of one resource request?
  - id: UpdateResourceRequest
    intent: Update a resource request
    question: Can I edit a resource request after creating it?
  - id: UpdateResourceRequestApprover
    intent: Change the approver of a resource request
    question: Can I reassign who approves a resource request?
  phrasing_ops: 5
  slug: mavenlink-resource-requests-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Revenue recognition methods determine how revenue is recognized. Methods are configured at the account level, then each project can have an available method applied. Available only when the [early acc
  name: Mavenlink Revenue Recognition Methods API
  phrasing_intents:
  - id: GetRevenueRecognitionMethods
    intent: List revenue recognition methods
    question: What revenue recognition methods are available for projects?
  phrasing_ops: 1
  slug: mavenlink-revenue-recognition-methods-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Role represents the main position or title assigned to members on an account. Roles may be associated with account memberships, account invitations, participation, project template assignments, rate
  name: Mavenlink Roles API
  phrasing_intents:
  - id: GetRoles
    intent: List roles in the account
    question: Which roles exist in my Kantata OX account?
  - id: CreateRole
    intent: Create a role for team members
    question: How do I define a new role for a team member?
  - id: GetRole
    intent: Get a role
    question: What are the details of one role?
  - id: UpdateRole
    intent: Update a role
    question: How do I change an existing role?
  - id: DeleteRole
    intent: Delete a role
    question: How do I remove a role?
  phrasing_ops: 5
  slug: mavenlink-roles-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Skill Category represents the classification for a group of skills. Options are 'Skill', 'Language', 'Certification', and 'Other'. Skill categories are defined by Kantata OX and cannot be modified o
  name: Mavenlink Skill Categories API
  phrasing_intents:
  - id: GetSkillCategories
    intent: List skill categories
    question: What skill categories exist in Kantata OX?
  phrasing_ops: 1
  slug: mavenlink-skill-categories-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Skill Memberships represent skills that has been assigned to a specified user.
  name: Mavenlink Skill Memberships API
  phrasing_intents:
  - id: GetSkillMemberships
    intent: List skill memberships
    question: Which users hold a given skill across the account?
  - id: CreateSkillMembership
    intent: Add a skill to a user
    question: How do I assign an IT skill to an engineer?
  - id: GetSkillMembership
    intent: Get a skill membership
    question: What skill and user does a given skill membership link?
  - id: UpdateSkillMembership
    intent: Change a skill membership
    question: How do I change the skill or user on an existing skill membership?
  - id: DeleteSkillMembership
    intent: Remove a skill from a user
    question: How do I remove a skill from a user?
  phrasing_ops: 5
  slug: mavenlink-skill-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Skills are used in Kantata OX to describe capabilities of users for the purposes of resource planning. They can be associated with a user through a Skill Membership. A user can be associated with up t
  name: Mavenlink Skills API
  phrasing_intents:
  - id: GetSkills
    intent: List skills in the account
    question: What skills exist in my account?
  - id: CreateSkill
    intent: Create a skill
    question: How do I add a new skill to my account?
  - id: GetSkill
    intent: Get a skill
    question: What category and details does a particular skill belong to?
  - id: UpdateSkill
    intent: Update a skill
    question: How do I rename an existing skill?
  - id: DeleteSkill
    intent: Delete a skill
    question: How do I remove a skill from my account?
  phrasing_ops: 5
  slug: mavenlink-skills-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Status Report represents a snapshot of a Workspace's status across several categories at a moment in time. Status Reports are usually referred to as Health Reports in the UI.
  name: Mavenlink Status Reports API
  phrasing_intents:
  - id: GetStatusReports
    intent: List status reports
    question: Which status reports have been created in a workspace?
  - id: CreateStatusReport
    intent: Create a status report
    question: How do I create a new status report?
  - id: GetStatusReport
    intent: Get a status report
    question: What is the content of one status report?
  - id: UpdateStatusReport
    intent: Update a status report
    question: How do I edit an existing status report?
  - id: DeleteStatusReport
    intent: Delete a status report
    question: How do I delete a status report?
  phrasing_ops: 5
  slug: mavenlink-status-reports-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Stories are tasks, milestones, deliverables, or issues in Kantata OX. They belong to Workspaces, show up in the local and global task trackers, can be linked to Posts, can have sub-Stories and TaskLis
  name: Mavenlink Stories API
  phrasing_intents:
  - id: GetStories
    intent: List tasks and issues
    question: How do I list all the tasks in a project?
  - id: CreateStory
    intent: Create a task or issue
    question: How do I create a new task in a project?
  - id: GetStory
    intent: Get a task or issue
    question: How do I look up one task by its ID?
  - id: UpdateStory
    intent: Update a task or issue
    question: How do I change the title or due date of a task?
  - id: DeleteStory
    intent: Delete a task or issue
    question: How do I delete a task?
  phrasing_ops: 5
  slug: mavenlink-stories-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Story dependencies define relationships between tasks and the sequence in which they must be completed in order to close a project. A dependency is between two tasks (stories) in a project (workspace)
  name: Mavenlink Story Dependencies API
  phrasing_intents:
  - id: GetStoryDependencies
    intent: List story dependencies
    question: Which tasks depend on a given task?
  - id: GetStoryDependency
    intent: Get a story dependency
    question: What are the details of one story dependency?
  phrasing_ops: 2
  slug: mavenlink-story-dependencies-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Story State Changes in Kantata OX act as an audit trail for changes to the state of a Story. Story State Changes cannot be created directly. They will be created for you automatically when you set the
  name: Mavenlink Story State Changes API
  phrasing_intents:
  - id: GetStoryStateChanges
    intent: List state changes for a story
    question: What state changes has a story gone through?
  - id: GetStoryStateChange
    intent: Get one story state change
    question: What was the state of a story at a specific point?
  phrasing_ops: 2
  slug: mavenlink-story-state-changes-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Story Tasks are used in Kantata OX to track a list of checklist items within a Story. This model includes a completion boolean and a position integer.
  name: Mavenlink Story Tasks API
  phrasing_intents:
  - id: GetStoryTasks
    intent: List story tasks across my projects
    question: What story tasks do I have across the projects I'm in?
  - id: CreateStoryTask
    intent: Create a story task
    question: How do I add a new task to a story?
  - id: GetStoryTask
    intent: Get a story task
    question: What are the details of one story task?
  - id: UpdateStoryTask
    intent: Update a story task
    question: How do I edit an existing story task?
  - id: DeleteStoryTask
    intent: Delete a story task
    question: How do I remove a task from a story?
  phrasing_ops: 5
  slug: mavenlink-story-tasks-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Survey Answers (Legacy) appear on and can be responded to through surveys. Survey Answers (Legacy) are required to have a value for the answer (i.e. answers must have at least one choice selected or a
  name: Mavenlink Survey Answers (Legacy) API
  phrasing_intents:
  - id: GetSurveyAnswers
    intent: List survey answers
    question: Which answers were given in a particular survey response?
  - id: CreateSurveyAnswer
    intent: Submit a survey answer
    question: How do I record a participant's answer to a survey question?
  - id: UpdateSurveyAnswer
    intent: Update a survey answer
    question: Can I correct a participant's answer after it was submitted?
  - id: DeleteSurveyAnswer
    intent: Delete a survey answer
    question: Can I remove a survey answer that was submitted by mistake?
  phrasing_ops: 4
  slug: mavenlink-survey-answers-legacy-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'Survey Questions (Legacy) appear on and can be responded to through surveys. **Note**: This feature requires the Surveys (Legacy) account add-on. This feature is unrelated to Pulse surveys.'
  name: Mavenlink Survey Questions (Legacy) API
  phrasing_intents:
  - id: GetSurveyQuestions
    intent: List survey questions
    question: What survey questions are available for a customer?
  - id: CreateSurveyQuestion
    intent: Create a survey question
    question: How do I add a new survey question?
  - id: UpdateSurveyQuestion
    intent: Update a survey question
    question: How do I change an existing survey question?
  - id: DeleteSurveyQuestion
    intent: Delete a survey question
    question: How do I delete a survey question?
  phrasing_ops: 4
  slug: mavenlink-survey-questions-legacy-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'Survey Templates (Legacy) define a set of questions and defaults from which Survey Responses can be created. **Note**: This feature requires the Surveys (Legacy) account add-on. This feature is unrela'
  name: Mavenlink Survey Templates (Legacy) API
  phrasing_intents:
  - id: GetSurveyTemplates
    intent: List survey templates
    question: Which survey templates exist in Kantata OX?
  - id: CreateSurveyTemplate
    intent: Create a survey template
    question: How do I create a new survey template?
  - id: UpdateSurveyTemplate
    intent: Update a survey template
    question: How do I edit an existing survey template?
  - id: DeleteSurveyTemplate
    intent: Delete a survey template
    question: How do I delete a survey template?
  phrasing_ops: 4
  slug: mavenlink-survey-templates-legacy-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'Survey Response (Legacy) represents an instance of a particular survey that has been assigned for response. **Note**: This feature requires the Surveys (Legacy) account add-on. This feature is unrelat'
  name: Mavenlink Surveys Responses (Legacy) API
  phrasing_intents:
  - id: GetSurveyResponses
    intent: List survey responses
    question: How do I list survey responses from a survey template?
  - id: CreateSurveyResponse
    intent: Submit a survey response
    question: How do I record a client's response to a survey?
  - id: UpdateSurveyResponse
    intent: Update a survey response
    question: How do I edit an existing survey response?
  - id: DeleteSurveyResponse
    intent: Delete a survey response
    question: How do I delete a survey response?
  phrasing_ops: 4
  slug: mavenlink-surveys-responses-legacy-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Task Status Sets allow you to create custom statuses for tasks (stories) that can then be applied to projects.
  name: Mavenlink Task Status Sets API
  phrasing_intents:
  - id: GetTaskStatusSets
    intent: List task status sets
    question: What task status sets exist on my account?
  - id: CreateTaskStatusSet
    intent: Create a task status set
    question: How do I create a new task status set with the default statuses?
  - id: GetTaskStatusSet
    intent: Get a task status set
    question: What statuses are in a particular task status set?
  - id: UpdateTaskStatusSet
    intent: Rename a task status set
    question: Can I rename an existing task status set?
  - id: DeleteTaskStatusSet
    intent: Delete a task status set
    question: Can I delete a task status set that is still in use?
  - id: UpdateAccountDefault
    intent: Make a task status set the default
    question: How do I make a task status set the default for new projects?
  phrasing_ops: 6
  slug: mavenlink-task-status-sets-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Custom task statuses can be created to be used on tasks (stories). Custom task statuses are associated to task status sets, which can be applied to projects (workspaces).
  name: Mavenlink Task Statuses API
  phrasing_intents:
  - id: GetCustomTaskStatuses
    intent: List custom task statuses
    question: What custom task statuses are defined in my task status sets?
  - id: CreateCustomTaskStatus
    intent: Add a custom task status
    question: How do I add a new custom status to a task status set?
  - id: GetCustomTaskStatus
    intent: Get a custom task status
    question: What name and position does a specific custom task status have?
  - id: UpdateCustomTaskStatus
    intent: Rename or reorder a custom task status
    question: Can I rename a custom task status or change its position?
  - id: DeleteCustomTaskStatus
    intent: Delete a custom task status
    question: What happens to tasks when I delete a custom task status?
  phrasing_ops: 5
  slug: mavenlink-task-statuses-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This object allows you to manage Kantata OX time entries, depending on your permissions. Creating and updating time entries allows you to include time when invoicing clients.
  name: Mavenlink Time Entries API
  phrasing_intents:
  - id: GetTimeEntries
    intent: List time entries
    question: How do I pull all time entries a user has logged?
  - id: CreateTimeEntry
    intent: Create time entries
    question: How do I record time a user spent on a project?
  - id: DeleteTimeEntries
    intent: Delete time entries
    question: How do I delete several time entries at once?
  - id: GetTimeEntry
    intent: Get a time entry
    question: How do I look up one time entry by its ID?
  - id: UpdateTimeEntry
    intent: Update a time entry
    question: How do I correct the minutes on a time entry?
  - id: DeleteTimeEntry
    intent: Delete a time entry
    question: Why can't I delete a time entry that was invoiced?
  phrasing_ops: 6
  slug: mavenlink-time-entries-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Time Off Entries represent the time and dates that a user has requested off from work, such as PTO or vacation days.
  name: Mavenlink Time Off Entries API
  phrasing_intents:
  - id: GetTimeOffEntries
    intent: List time off entries
    question: How do I see the time off entries taken by a team member?
  - id: CreateTimeOffEntry
    intent: Record time off for a user
    question: How do I record a vacation day for a team member?
  - id: DeleteTimeOffEntries
    intent: Delete several time off entries
    question: How do I remove multiple time off entries at once?
  - id: UpdateTimeOffEntry
    intent: Edit a time off entry
    question: Can I change the hours on an existing time off entry?
  - id: DeleteTimeOffEntry
    intent: Delete one time off entry
    question: How do I delete a single time off entry?
  phrasing_ops: 5
  slug: mavenlink-time-off-entries-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This section contains an endpoint to approve multiple Timesheet Submissions at once.
  name: Mavenlink Timesheet Approvals API
  phrasing_intents:
  - id: ApproveTimesheetSubmissions
    intent: Approve several pending timesheets at once
    question: Can I approve several pending timesheet submissions in one request?
  phrasing_ops: 1
  slug: mavenlink-timesheet-approvals-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This section contains an endpoint to cancel multiple Timesheet Submissions at once.
  name: Mavenlink Timesheet Cancellations API
  phrasing_intents:
  - id: CancelTimesheetSubmissions
    intent: Cancel several timesheet submissions at once
    question: How do I cancel multiple timesheet submissions in one request?
  phrasing_ops: 1
  slug: mavenlink-timesheet-cancellations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: This section contains an endpoint to reject multiple Timesheet Submissions at once.
  name: Mavenlink Timesheet Rejections API
  phrasing_intents:
  - id: RejectTimesheetSubmissions
    intent: Reject several timesheet submissions at once
    question: Can I reject a batch of timesheet submissions in one call?
  phrasing_ops: 1
  slug: mavenlink-timesheet-rejections-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Timesheet Submissions hold a set of time entries for a specified week, and can be approved, rejected, or canceled. You can enable timesheet submissions and approval in your [project settings](https://
  name: Mavenlink Timesheet Submissions API
  phrasing_intents:
  - id: GetTimesheetSubmissions
    intent: List timesheet submissions
    question: Which timesheet submissions were submitted this week?
  - id: CreateTimesheetSubmission
    intent: Submit a timesheet
    question: How do I submit a timesheet for a project?
  - id: GetTimesheetSubmission
    intent: Get a timesheet submission
    question: How do I look up one timesheet submission by ID?
  - id: ApproveTimesheetSubmission
    intent: Approve a timesheet submission
    question: How do I approve a timesheet submission?
  - id: CancelTimesheetSubmission
    intent: Cancel a timesheet submission
    question: How do I cancel a timesheet submission?
  - id: RejectTimesheetSubmission
    intent: Reject a timesheet submission
    question: How do I reject a timesheet submission?
  phrasing_ops: 6
  slug: mavenlink-timesheet-submissions-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: User File Associations in Kantata OX act as a join object between Users, Workspaces, and Attachments / Google Documents.
  name: Mavenlink User File Associations API
  phrasing_intents:
  - id: GetUserFileAssociations
    intent: List user file associations
    question: Which users are associated with a given file?
  phrasing_ops: 1
  slug: mavenlink-user-file-associations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A User Group Membership represents the connection of a user to a [Workspace Group](/tag/Workspace-Groups). You must be an [Account Administrator](https://knowledge.kantata.com/hc/en-us/articles/203041
  name: Mavenlink User Group Memberships API
  phrasing_intents:
  - id: GetUserGroupMemberships
    intent: List user group memberships
    question: Which users belong to a given Workspace Group?
  - id: CreateUserGroupMemberships
    intent: Add a user to a Workspace Group
    question: How do I add a user to a Workspace Group?
  - id: DeleteUserGroupMembership
    intent: Remove a user from a Workspace Group
    question: How do I remove a user from a Workspace Group?
  phrasing_ops: 3
  slug: mavenlink-user-group-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Users represent the individuals that are participating in Kantata OX projects . User objects are often returned as nested JSON objects within other returned items such as posts or tasks.
  name: Mavenlink Users API
  phrasing_intents:
  - id: GetUsers
    intent: List users on the account
    question: How do I list every user on my account, including those not in any project?
  - id: GetMyUserData
    intent: Get my own user data
    question: How do I fetch the user record for the API token I'm using?
  - id: GetUser
    intent: Get a single user
    question: How do I look up one user by ID?
  - id: UpdateUser
    intent: Update a user's profile
    question: How do I change a user's email or role?
  - id: GetMyWorkCapacity
    intent: Get one user's work capacity
    question: How much capacity does a user have for a given date range?
  - id: ResetUserProfilePhoto
    intent: Remove a user's profile photo
    question: How do I remove a user's profile photo?
  - id: UpdateUserProfilePhoto
    intent: Upload a profile photo for a user
    question: How do I upload a new profile photo for a team member?
  phrasing_ops: 7
  slug: mavenlink-users-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Vendor is an entity to which an expense can be paid.
  name: Mavenlink Vendors API
  phrasing_intents:
  - id: GetVendors
    intent: List vendors
    question: Which vendors are set up in Kantata OX?
  - id: CreateVendor
    intent: Create a new vendor
    question: How do I add a new vendor with its details?
  - id: UpdateVendor
    intent: Update an existing vendor
    question: How do I change a vendor's name or contact details?
  - id: DeleteVendor
    intent: Delete a vendor
    question: How do I remove a vendor?
  phrasing_ops: 4
  slug: mavenlink-vendors-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A workspace allocation represents a resource’s allocation over a specific period of time. A workspace allocation is always associate with a workspace resource.
  name: Mavenlink Workspace Allocations API
  phrasing_intents:
  - id: GetWorkspaceAllocations
    intent: List workspace allocations
    question: Which allocations are assigned to a particular user?
  - id: CreateWorkspaceAllocation
    intent: Create a workspace allocation
    question: How do I add a new allocation for a resource?
  - id: SplitWorkspaceAllocationByDate
    intent: Split an allocation on a date
    question: How do I split an allocation into two parts on a specific day?
  - id: GetWorkspaceAllocation
    intent: Get a workspace allocation
    question: What are the details of one allocation?
  - id: UpdateWorkspaceAllocation
    intent: Update a workspace allocation
    question: How do I change an existing allocation?
  - id: DeleteWorkspaceAllocation
    intent: Delete a workspace allocation
    question: How do I remove an allocation?
  phrasing_ops: 6
  slug: mavenlink-workspace-allocations-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Gantt workspace baseline is a snapshot of a workspace at a particular point in time. The snapshot contains aggregate statistics and certain data about each story (task).
  name: Mavenlink Workspace Baselines API
  phrasing_intents:
  - id: GetWorkspaceBaselines
    intent: List workspace baselines
    question: Which Gantt workspace baselines exist for my projects?
  - id: CreateWorkspaceBaseline
    intent: Create a workspace baseline
    question: How do I create a baseline for a Gantt workspace?
  - id: GetWorkspaceBaseline
    intent: Get a workspace baseline
    question: What statistics does a particular workspace baseline hold?
  - id: UpdateWorkspaceBaseline
    intent: Update a workspace baseline
    question: Can I change an existing workspace baseline?
  - id: DeleteWorkspaceBaseline
    intent: Delete a workspace baseline
    question: How do I delete a workspace baseline?
  phrasing_ops: 5
  slug: mavenlink-workspace-baselines-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Workspace Groups (also known as groups) allow for the categorization of Kantata OX Workspaces. Workspace Groups are unique to each Kantata OX Account.
  name: Mavenlink Workspace Groups API
  phrasing_intents:
  - id: GetWorkspaceGroups
    intent: List workspace groups
    question: Which workspace groups exist in Kantata OX?
  - id: CreateWorkspaceGroup
    intent: Create a workspace group
    question: How do I create a new workspace group?
  - id: GetWorkspaceGroup
    intent: Get a workspace group
    question: What are the details of one workspace group?
  - id: UpdateWorkspaceGroup
    intent: Update a workspace group
    question: How do I rename an existing workspace group?
  - id: DeleteWorkspaceGroup
    intent: Delete a workspace group
    question: How do I delete a workspace group?
  phrasing_ops: 5
  slug: mavenlink-workspace-groups-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Workspace Invoice Preferences specify the default values that are applied to new invoices created for the specified project. It is only used for projects that have financials enabled. These preference
  name: Mavenlink Workspace Invoice Preferences API
  phrasing_intents:
  - id: CreateWorkspaceInvoicePreferences
    intent: Create a workspace invoice preference
    question: How do I set up a new invoice preference for a workspace?
  - id: GetWorkspaceInvoicePreferences
    intent: Get a workspace invoice preference
    question: What invoice preference is set on a workspace?
  - id: UpdateWorkspaceInvoicePreferences
    intent: Update a workspace invoice preference
    question: How do I change the invoice preference on a workspace?
  phrasing_ops: 3
  slug: mavenlink-workspace-invoice-preferences-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Workspace Resource Skills represent skills that have been assigned to a workspace resource.
  name: Mavenlink Workspace Resource Skills API
  phrasing_intents:
  - id: GetWorkspaceResourceSkills
    intent: List skills assigned to workspace resources
    question: Which skills are assigned to the resources in my workspace?
  - id: CreateWorkspaceResourceSkill
    intent: Assign a skill to a workspace resource
    question: How do I record a skill for a resource in my workspace?
  - id: GetWorkspaceResourceSkill
    intent: Get a workspace resource skill
    question: What skill is assigned to a particular workspace resource?
  - id: UpdateWorkspaceResourceSkill
    intent: Update a workspace resource skill
    question: Can I change the skill assigned to a workspace resource?
  - id: DeleteWorkspaceResourceSkill
    intent: Remove a skill from a workspace resource
    question: Can I remove a skill from a workspace resource?
  phrasing_ops: 5
  slug: mavenlink-workspace-resource-skills-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: 'A workspace resource is the object that is tied to assignments and allocations within a Workspace. Workspace Resources can be: - Named Resources: Resources with a user_id. - Unnamed Resources: Resourc'
  name: Mavenlink Workspace Resources API
  phrasing_intents:
  - id: GetWorkspaceResources
    intent: List workspace resources
    question: Which resources are assigned to a particular user in a workspace?
  - id: CreateWorkspaceResource
    intent: Create a workspace resource
    question: How do I add a named resource to a workspace?
  - id: CreateWorkspaceResourceAllocationsFromScheduledHours
    intent: Create allocations from scheduled hours for all resources
    question: How do I generate allocations for every resource in a workspace from their scheduled hours?
  - id: GetWorkspaceResource
    intent: Get a workspace resource
    question: What role and user does a specific workspace resource have?
  - id: UpdateWorkspaceResource
    intent: Update a workspace resource
    question: How do I change the role or user on an existing workspace resource?
  - id: DeleteWorkspaceResource
    intent: Delete a workspace resource
    question: How do I remove a resource from a workspace?
  - id: CreateWorkspaceResourceAllocationsFromScheduledHoursById
    intent: Create allocations from scheduled hours for one resource
    question: How do I generate allocations for a single resource from its scheduled hours?
  phrasing_ops: 7
  slug: mavenlink-workspace-resources-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Workspace Status Changes represent changes made to the status of a project.
  name: Mavenlink Workspace Status Changes API
  phrasing_intents:
  - id: GetWorkspaceStatusChanges
    intent: List workspace status changes
    question: What status changes have happened on a project recently?
  - id: CreateWorkspaceStatusChange
    intent: Record a workspace status change
    question: Can I record a change in a workspace's status?
  - id: GetWorkspaceStatusChange
    intent: Get a workspace status change
    question: How do I look up one workspace status change by ID?
  phrasing_ops: 3
  slug: mavenlink-workspace-status-changes-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Workspace Task Status Sets represent the connection between workspaces (projects) and task (story) status sets, which enable the use of custom task statuses.
  name: Mavenlink Workspace Task Status Sets API
  phrasing_intents:
  - id: UpdateWorkspaceTaskStatusSet
    intent: Update the task status set across workspaces
    question: How do I change the task status set for several workspaces at once?
  phrasing_ops: 1
  slug: mavenlink-workspace-task-status-sets-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Workspaces (also called projects) represent the space in which Kantata OX users plan, communicate, and collaborate.
  name: Mavenlink Workspaces API
  phrasing_intents:
  - id: GetWorkspaces
    intent: List workspaces
    question: Which projects are on my account?
  - id: CreateWorkspace
    intent: Create a new project workspace
    question: How do I create a new project workspace in Kantata OX?
  - id: GetWorkspace
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: UpdateWorkspace
    intent: Update a workspace
    question: How do I rename a project?
  - id: DeleteWorkspace
    intent: Delete a workspace
    question: How do I delete a project?
  - id: ApplyProjectTemplateToWorkspace
    intent: Apply a template to a workspace
    question: How do I apply a template to an existing project?
  - id: CreateWorkspaceInvitation
    intent: Invite someone to a workspace
    question: How do I invite a teammate to a project?
  - id: GetMyPermissionsInWorkspace
    intent: Check my permissions in a workspace
    question: What permissions do I have in a project?
  phrasing_ops: 11
  slug: mavenlink-workspaces-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: A Workweek Membership represents the relationship of a user to a workweek.
  name: Mavenlink Workweek Memberships API
  phrasing_intents:
  - id: GetWorkweekMemberships
    intent: List workweek memberships
    question: Which workweek memberships exist for a user?
  - id: CreateWorkweekMembership
    intent: Create a workweek membership
    question: How do I add a new workweek membership for a user?
  - id: UpdateUserWorkweekToDefault
    intent: Switch a user to the default workweek
    question: How do I reset a user's workweek to the account default?
  - id: GetWorkweekMembership
    intent: Get a workweek membership
    question: What are the start and end dates of a workweek membership?
  - id: UpdateWorkweekMembership
    intent: Update a workweek membership
    question: How do I change the dates of an existing workweek membership?
  - id: DeleteWorkweekMembership
    intent: Delete a workweek membership
    question: How do I remove a workweek membership?
  phrasing_ops: 6
  slug: mavenlink-workweek-memberships-api
- baseURL: https://api.mavenlink.com/api/v1/
  baseurl_source: declared
  description: Workweeks in Kantata OX are owned by an Account. They can be used as the default for an Account or can be associated to a User through a Workweek Membership.
  name: Mavenlink Workweeks API
  phrasing_intents:
  - id: GetWorkweeks
    intent: List workweeks
    question: What workweeks are defined in my account?
  - id: CreateWorkweek
    intent: Create a workweek
    question: How do I define a new workweek?
  - id: GetWorkweek
    intent: Get a workweek
    question: What start and end dates does a workweek have?
  - id: UpdateWorkweek
    intent: Update a workweek
    question: How do I change an existing workweek?
  - id: DeleteWorkweek
    intent: Delete a workweek
    question: How do I delete a workweek?
  phrasing_ops: 5
  slug: mavenlink-workweeks-api
artifact_total: 120
asyncapis:
- description: ''
  name: Mavenlink Event Surface
  slug: mavenlink-event-surface
common:
- group: other
  href: https://artifacts.apis.io/mavenlink/capabilities/mavenlink-capability-edges.yml
  title: Mavenlink Business Capability Map
  type: CapabilityMap
  url: capabilities/mavenlink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mavenlink/agentic-access/mavenlink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mavenlink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mavenlink/security/mavenlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mavenlink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kantata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kantata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kantata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kantata.com/kantata/specification
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledge.kantata.com/hc/en-us/articles/202811760-Kantata-API-Overview
- group: operate
  title: ''
  type: Support
  url: https://www.kantata.com/customer-resources
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.kantata.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.kantata.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mavenlink
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kantata.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.mavenlink.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kantata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kantata.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/mavenlink/security/mavenlink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mavenlink-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mavenlink.com/
- group: operate
  href: https://artifacts.apis.io/mavenlink/changelog/mavenlink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mavenlink-changelog.yml
- group: docs
  href: https://artifacts.apis.io/mavenlink/openapi/_original/mavenlink-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/mavenlink-openapi.yml
- group: other
  href: https://artifacts.apis.io/mavenlink/grpc/mavenlink-connector.proto
  title: ''
  type: Protobuf
  url: grpc/mavenlink-connector.proto
- group: agent
  href: https://artifacts.apis.io/mavenlink/llms/mavenlink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mavenlink-llms.txt
- group: agent
  href: https://artifacts.apis.io/mavenlink/well-known/mavenlink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mavenlink-well-known.yml
- group: other
  href: https://artifacts.apis.io/mavenlink/a2a/mavenlink-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mavenlink-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mavenlink/mcp/mavenlink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mavenlink-mcp.yml
- group: build
  href: https://artifacts.apis.io/mavenlink/mcp/mavenlink-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mavenlink-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/mavenlink/authentication/mavenlink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mavenlink-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mavenlink/scopes/mavenlink-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mavenlink-scopes.yml
- group: design
  href: https://artifacts.apis.io/mavenlink/conventions/mavenlink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mavenlink-conventions.yml
- group: design
  href: https://artifacts.apis.io/mavenlink/lifecycle/mavenlink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mavenlink-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mavenlink/conformance/mavenlink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mavenlink-conformance.yml
- group: design
  href: https://artifacts.apis.io/mavenlink/errors/mavenlink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mavenlink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mavenlink/data-model/mavenlink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mavenlink-data-model.yml
- group: other
  href: https://artifacts.apis.io/mavenlink/overlays/mavenlink-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mavenlink-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/mavenlink/packages/mavenlink-packages.yml
  title: ''
  type: Packages
  url: packages/mavenlink-packages.yml
- group: build
  href: https://artifacts.apis.io/mavenlink/packages/mavenlink-packages.yml
  title: ''
  type: SDKs
  url: packages/mavenlink-packages.yml
- group: agent
  href: https://artifacts.apis.io/mavenlink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mavenlink/plans/mavenlink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mavenlink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mavenlink/rate-limits/mavenlink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mavenlink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mavenlink/terms/mavenlink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mavenlink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mavenlink/privacy/mavenlink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mavenlink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mavenlink/eligibility/mavenlink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mavenlink-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mavenlink/ai-preferences/mavenlink-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mavenlink-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mavenlink/data-license/mavenlink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mavenlink-data-license.yml
created: '2026-08-25'
description: 'Mavenlink is the professional services automation (PSA) platform now shipped as Kantata OX, following the 2022 merger of Mavenlink and Kimble Applications that formed Kantata. It combines project management, resource management and forecasting, time and expense tracking, project accounting, invoicing, rate cards, and business intelligence for services organizations. The public REST API is still served from the original Mavenlink domain at https://api.mavenlink.com/api/v1/ and is documented as the "Kantata OX API" at developer.kantata.com: a Swagger 2.0 contract covering 419 operations across 218 paths and roughly 100 resource groups, authenticated with OAuth 2.0 authorization-code bearer tokens issued from app.mavenlink.com. Alongside REST the company operates an OAuth-gated remote MCP server at https://api.mavenlink.com/mcp, publishes an A2A agent card and an anonymous documentation MCP server on its developer portal, and ships a gRPC connector service definition that third
  parties implement to extend the Kantata Workflow Platform with custom triggers and actions.'
finops:
- has_sources: true
  method: derived
  name: Mavenlink Finops
  primary_unit: ''
  service_category: ''
  slug: mavenlink-finops
  template: true
image: https://www.kantata.com/images/logos/Kantata.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.mavenlink.com requiring OAuth.
  name: Mavenlink MCP Server
  slug: mavenlink-mcp-yml
- description: ''
  name: Mavenlink MCP Server
  slug: mcp
modified: '2026-09-16'
name: Mavenlink
nav: Providers
network: true
overview: 'Mavenlink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 103 APIs, including Access Group Memberships API, Account Colors API, Account Invitations API, and 100 more. Tagged areas include Professional Services Automation, Project Management, Resource Management, Time Tracking, and Expense Management.


  The Mavenlink catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mavenlink''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 37 more developer resources.'
plans:
- name: Mavenlink Plans Pricing
  plan_count: 0
  slug: mavenlink-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Mavenlink Rate Limits
  slug: mavenlink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Mavenlink API Rules
  rule_count: 76
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 15
  slug: mavenlink-rules
scopes:
- name: Mavenlink Scopes
  scope_count: 6
  slug: mavenlink-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 52.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.76
  coverage:
    artifact_dirs: 41
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 55.8
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 101
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/mavenlink/mavenlink-2026-09-02T150445.png
security:
- kind: authentication
  name: Mavenlink Authentication
  slug: mavenlink-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Mavenlink Domain Security
  slug: mavenlink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mavenlink Vulnerability Disclosure
  slug: mavenlink-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Mavenlink Trust Center
  slug: mavenlink-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: mavenlink-change-feed-sync
  slug: mavenlink-change-feed-sync
  url: https://artifacts.apis.io/mavenlink/skills/mavenlink-change-feed-sync.md
- name: mavenlink-expense-and-invoice
  slug: mavenlink-expense-and-invoice
  url: https://artifacts.apis.io/mavenlink/skills/mavenlink-expense-and-invoice.md
- name: mavenlink-project-setup
  slug: mavenlink-project-setup
  url: https://artifacts.apis.io/mavenlink/skills/mavenlink-project-setup.md
- name: mavenlink-time-and-approval
  slug: mavenlink-time-and-approval
  url: https://artifacts.apis.io/mavenlink/skills/mavenlink-time-and-approval.md
slug: mavenlink
tags:
- Professional Services Automation
- Project Management
- Resource Management
- Time Tracking
- Expense Management
- Invoicing
- Project Accounting
- Business Intelligence
- Workflow Automation
- MCP
- Agent-Native
- Company
- A2A
website: https://www.kantata.com/
---
