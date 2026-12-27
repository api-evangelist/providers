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
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 0
  name: Smokeball Agentic Access
  operation_count: 233
  slug: smokeball-agentic-access
  summary_line: 233 operations · 118 acting
api_count: 1
apis:
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Activity Codes API from Smokeball — 2 operation(s) for activity codes.
  name: Smokeball Activity Codes API
  phrasing_intents:
  - id: GetActivityCodeById
    intent: Get an activity code
    question: What is the rate and billable status of a specific activity code?
  - id: UpdateActivityCode
    intent: Update an activity code
    question: How do I change the rate on an existing activity code?
  - id: DeleteActivityCode
    intent: Delete an activity code
    question: How do I remove an activity code I no longer use?
  - id: GetActivityCodes
    intent: List activity codes
    question: What activity codes are set up in my practice?
  - id: CreateActivityCode
    intent: Create an activity code
    question: How do I add a new activity code for time or expenses?
  phrasing_ops: 5
  slug: smokeball-activity-codes-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Authorization API from Smokeball — 4 operation(s) for authorization.
  name: Smokeball Authorization API
  phrasing_intents:
  - id: GetGroups
    intent: List authorization groups
    question: Which authorization groups exist in my firm?
  - id: CreateGroup
    intent: Create an authorization group
    question: How do I create a group of users who share the same permissions?
  - id: GetGroup
    intent: Get an authorization group
    question: What members belong to a specific authorization group?
  - id: UpdateGroup
    intent: Update an authorization group
    question: How do I change who is in an existing authorization group?
  - id: DeleteGroup
    intent: Delete an authorization group
    question: How do I remove an authorization group?
  - id: GetPolicy
    intent: Get an authorization policy
    question: What rules does a particular authorization policy enforce?
  - id: UpdatePolicy
    intent: Update an authorization policy
    question: How do I change the rules of an existing authorization policy?
  - id: CreatePolicy
    intent: Create an authorization policy
    question: How do I create a policy that restricts who can edit a document?
  phrasing_ops: 8
  slug: smokeball-authorization-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Bank Accounts API from Smokeball — 9 operation(s) for bank accounts.
  name: Smokeball Bank Accounts API
  phrasing_intents:
  - id: GetBankAccountById
    intent: Get a bank account
    question: How do I look up one bank account by its ID?
  - id: GetBankAccounts
    intent: List bank accounts
    question: Which bank accounts are set up in my practice?
  - id: GetBankAccountMatterBalances
    intent: Get a bank account's matter balances
    question: What is the balance of each matter in a trust account?
  - id: GetProtectedAccountBalanceById
    intent: Get a protected balance record
    question: How do I read one protected balance record from a bank account?
  - id: ProtectFundsAsync
    intent: Protect funds in a trust account
    question: How do I protect money in a trust account for a matter?
  - id: UnprotectFundsAsync
    intent: Unprotect funds in a trust account
    question: How do I release protected funds from a trust account?
  - id: CreateRequisitionAsync
    intent: Create a requisition against a trust account
    question: How do I pay a vendor out of a trust account?
  - id: GetTransactions
    intent: List a bank account's transactions
    question: What transactions have cleared in a bank account?
  phrasing_ops: 10
  slug: smokeball-bank-accounts-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Contacts API from Smokeball — 6 operation(s) for contacts.
  name: Smokeball Contacts API
  phrasing_intents:
  - id: GetRelations
    intent: List the relations of a contact
    question: Who is a given contact related to in the practice?
  - id: CreateRelation
    intent: Add a relation to a contact
    question: How do I link another contact to a client?
  - id: GetRelationById
    intent: Get the relation between two contacts
    question: How do I see what relationship exists between a contact and another person?
  - id: UpdateRelation
    intent: Update a contact's relation
    question: Can I change the business role on an existing relation?
  - id: DeleteRelation
    intent: Remove a relation from a contact
    question: How do I unlink two contacts?
  - id: GetContacts
    intent: List contacts
    question: Who are all the people and companies in the practice?
  - id: CreateContact
    intent: Create a contact
    question: How do I add a new client or staff member?
  - id: GetContactById
    intent: Get a contact
    question: What details are stored for one contact?
  phrasing_ops: 13
  slug: smokeball-contacts-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Events API from Smokeball — 4 operation(s) for events.
  name: Smokeball Events API
  phrasing_intents:
  - id: GetEvents
    intent: List calendar events
    question: What calendar events have been created or updated recently?
  - id: CreateEvent
    intent: Create a calendar event
    question: How do I schedule a meeting in a matter's calendar?
  - id: GetEventById
    intent: Get a calendar event
    question: What are the details of a specific calendar event?
  - id: UpdateEvent
    intent: Update a calendar event
    question: How do I change the time or attendees of an existing event?
  - id: DeleteEvent
    intent: Delete a calendar event
    question: How do I remove a calendar event?
  - id: GetReminders
    intent: List reminders for an event
    question: What reminders exist for a calendar event?
  - id: CreateReminder
    intent: Add a reminder to an event
    question: How do I set a reminder for a calendar event?
  - id: UpdateReminder
    intent: Update an event reminder
    question: How do I change an existing reminder on an event?
  phrasing_ops: 9
  slug: smokeball-events-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Expenses API from Smokeball — 2 operation(s) for expenses.
  name: Smokeball Expenses API
  phrasing_intents:
  - id: GetExpenses
    intent: List expenses on a matter
    question: What expenses have been recorded on a matter?
  - id: CreateExpense
    intent: Record an expense on a matter
    question: How do I record a client travel expense on a matter?
  - id: GetExpenseById
    intent: Get one expense on a matter
    question: What are the details of a specific expense on a matter?
  - id: UpdateExpense
    intent: Replace an expense on a matter
    question: How do I overwrite an entire expense record on a matter?
  - id: PatchExpense
    intent: Change fields of an expense on a matter
    question: Can I mark an existing expense as finalized without resending it?
  - id: DeleteExpense
    intent: Delete an expense from a matter
    question: How do I remove an expense from a matter?
  phrasing_ops: 6
  slug: smokeball-expenses-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Fees API from Smokeball — 2 operation(s) for fees.
  name: Smokeball Fees API
  phrasing_intents:
  - id: GetFees
    intent: List fees on a matter
    question: What fees have been recorded on a matter?
  - id: CreateFee
    intent: Record a fee on a matter
    question: How do I record time or a fixed fee against a matter?
  - id: GetFeeById
    intent: Get a fee on a matter
    question: What are the details of one fee on a matter?
  - id: UpdateFee
    intent: Replace a fee on a matter
    question: How do I overwrite a fee's rate or subject?
  - id: PatchFee
    intent: Change part of a fee on a matter
    question: Can I change just the rate or tax on a fee without resending the rest?
  - id: DeleteFee
    intent: Delete a fee from a matter
    question: How do I remove a fee from a matter?
  phrasing_ops: 6
  slug: smokeball-fees-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Files API from Smokeball — 8 operation(s) for files.
  name: Smokeball Files API
  phrasing_intents:
  - id: GetFiles
    intent: List the files on a matter
    question: Which files are attached to a matter?
  - id: AddFile
    intent: Upload a file to a matter
    question: How do I upload a scanned document into a matter?
  - id: GetFileById
    intent: Get a file on a matter
    question: What are the details of one file on a matter?
  - id: UpdateFile
    intent: Replace a file version or metadata
    question: How do I replace an existing file version on a matter?
  - id: PatchFile
    intent: Patch a file's metadata or favorite status
    question: Can I mark a file as a favorite without replacing it?
  - id: DeleteFile
    intent: Delete a file from a matter
    question: How do I remove a file from a matter?
  - id: DownloadFile
    intent: Get a download link for a file
    question: How do I download a file from a matter?
  - id: UploadFile
    intent: Get an upload link for a file
    question: How do I upload a file to a matter before adding it?
  phrasing_ops: 13
  slug: smokeball-files-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Firm API from Smokeball — 3 operation(s) for firm.
  name: Smokeball Firm API
  phrasing_intents:
  - id: GetFirm
    intent: Get the firm details
    question: What name and address is on file for my firm?
  - id: UpdateFirm
    intent: Update the firm details
    question: How do I change my firm's address or phone number?
  - id: CreateFirm
    intent: Create a firm and staff owner
    question: How do I set up a new firm and make the current user its owner?
  - id: getFirmusers
    intent: List user mappings in the firm
    question: Which users are mapped to staff in my firm?
  - id: GetFirmUserByIdAsync
    intent: Get a user mapping by id
    question: How do I look up one user mapping by its id?
  - id: putFirmusersById
    intent: Update a user mapping
    question: How do I change which staff member a user mapping points to?
  - id: deleteFirmusersById
    intent: Remove a user mapping
    question: How do I remove a user from the firm?
  phrasing_ops: 7
  slug: smokeball-firm-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Folders API from Smokeball — 4 operation(s) for folders.
  name: Smokeball Folders API
  phrasing_intents:
  - id: GetFolders
    intent: List folders and files under a matter's root folder
    question: What folders and files sit under the root folder of a matter?
  - id: CreateRootFolder
    intent: Create a folder at a matter's root
    question: How do I create a new folder at the top level of a matter?
  - id: GetFolderById
    intent: List folders and files under a folder
    question: What files and subfolders are inside a particular folder?
  - id: UpdateFolder
    intent: Replace a folder's name and parent
    question: How do I rename a folder or move it under a different parent?
  - id: PatchFolder
    intent: Partially update a matter's document folder
    question: How do I change the name of a document folder on a matter using a patch update?
  - id: DeleteFolder
    intent: Delete a folder
    question: How do I delete a folder from a matter?
  - id: GetFolderPath
    intent: Get the full path to a folder
    question: Which folders sit above a given folder in the hierarchy?
  - id: GetFolderHistory
    intent: List a folder's history
    question: Who changed a folder and when?
  phrasing_ops: 8
  slug: smokeball-folders-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Intake API from Smokeball — 3 operation(s) for intake.
  name: Smokeball Intake API
  phrasing_intents:
  - id: GetFormsAsync
    intent: List intake forms for a matter type
    question: Which intake forms are available for a given matter type?
  - id: GetSubmissionsAsync
    intent: List intake submissions for a matter
    question: What intake forms have been submitted for a matter?
  - id: CreateSubmissionAsync
    intent: Create an intake submission for a matter
    question: How do I send an intake form to a client for a matter?
  - id: GetSubmissionAsync
    intent: Get an intake submission
    question: Can I view one intake submission on a matter?
  phrasing_ops: 4
  slug: smokeball-intake-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Integrated Search API from Smokeball — 1 operation(s) for integrated search.
  name: Smokeball Integrated Search API
  phrasing_intents:
  - id: GetMappingAsync
    intent: Get integrated search mapping for a matter
    question: Which integrated search provider is my firm using for a matter?
  phrasing_ops: 1
  slug: smokeball-integrated-search-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Invoices API from Smokeball — 3 operation(s) for invoices.
  name: Smokeball Invoices API
  phrasing_intents:
  - id: GetInvoices
    intent: List invoices for a matter
    question: What invoices have been raised on a matter?
  - id: GetInvoiceById
    intent: Get an invoice
    question: How do I look up one invoice on a matter?
  - id: DownloadInvoiceFile
    intent: Get a download link for an invoice
    question: How do I get a link to download an invoice?
  phrasing_ops: 3
  slug: smokeball-invoices-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Layout Designs API from Smokeball — 2 operation(s) for layout designs.
  name: Smokeball Layout Designs API
  phrasing_intents:
  - id: GetLayoutDesigns
    intent: List layout designs
    question: What layout designs are available for my practice?
  - id: GetLayoutDesignById
    intent: Get a layout design
    question: How do I view one layout design?
  phrasing_ops: 2
  slug: smokeball-layout-designs-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Layout Matter Items API from Smokeball — 3 operation(s) for layout matter items.
  name: Smokeball Layout Matter Items API
  phrasing_intents:
  - id: GetLayoutMatterItems
    intent: List layout items on a matter
    question: What layout items are on a matter?
  - id: AddLayout
    intent: Add a layout item to a matter
    question: How do I add a new layout item to a matter?
  - id: GetLayoutMatterItemById
    intent: Get a layout item on a matter
    question: What design and values does a layout item on a matter have?
  - id: MergeLayout
    intent: Update a layout item on a matter
    question: How do I change the values or events on a layout item?
  - id: RemoveLayout
    intent: Remove a layout item from a matter
    question: How do I remove a layout item from a matter?
  - id: GetLayoutMatterItemContacts
    intent: List contacts on a layout item
    question: Which contacts are on a layout item?
  - id: AddLayoutMatterItemContact
    intent: Add a contact to a layout item
    question: How do I add a contact to a layout item?
  - id: RemoveLayoutMatterItemContact
    intent: Remove a contact from a layout item
    question: How do I remove a contact from a layout item?
  phrasing_ops: 8
  slug: smokeball-layout-matter-items-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Matter Items API from Smokeball — 2 operation(s) for matter items.
  name: Smokeball Matter Items API
  phrasing_intents:
  - id: GetMatterItems
    intent: List items on a matter
    question: What documents, contacts and time entries are on a matter?
  - id: GetMatterItem
    intent: Get one item on a matter
    question: Can I fetch a single document or time entry on a matter by its id?
  phrasing_ops: 2
  slug: smokeball-matter-items-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Matter Types API from Smokeball — 3 operation(s) for matter types.
  name: Smokeball Matter Types API
  phrasing_intents:
  - id: GetMatterTypes
    intent: List matter types
    question: What matter types are available for a practice area?
  - id: GetMatterTypeById
    intent: Get a matter type
    question: How do I look up one matter type by ID?
  - id: GetCategories
    intent: List matter type categories
    question: What categories can matter types be grouped into?
  phrasing_ops: 3
  slug: smokeball-matter-types-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Matters API from Smokeball — 6 operation(s) for matters.
  name: Smokeball Matters API
  phrasing_intents:
  - id: GetArchiveForMatter
    intent: Get a matter's archive details
    question: When was a matter archived and where are its files stored?
  - id: UpdateArchive
    intent: Set a matter's archive details
    question: How do I record the archive box and destroy date for a matter?
  - id: PatchArchive
    intent: Patch a matter's archive details
    question: Can I change just the archive box number of a matter?
  - id: GetBillingConfiguration
    intent: Get a matter's billing configuration
    question: What billing type and amount is set on a matter?
  - id: UpdateBillingConfigurationAsync
    intent: Set a matter's billing configuration
    question: How do I change a matter's billing type to contingency?
  - id: GetMatters
    intent: List matters
    question: Which matters are still open?
  - id: CreateMatter
    intent: Create a matter or lead
    question: How do I create a new matter from a lead?
  - id: GetMatterById
    intent: Get a matter
    question: What are the details of a specific matter?
  phrasing_ops: 14
  slug: smokeball-matters-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Memos API from Smokeball — 2 operation(s) for memos.
  name: Smokeball Memos API
  phrasing_intents:
  - id: GetMemos
    intent: List memos on a matter
    question: What notes have been added to a matter?
  - id: CreateMemo
    intent: Add a memo to a matter
    question: How do I add a note to a matter?
  - id: GetMemoById
    intent: Get a memo on a matter
    question: What does a specific matter memo say?
  - id: UpdateMemo
    intent: Edit a memo on a matter
    question: Can I change the text of a memo on a matter?
  - id: DeleteMemo
    intent: Delete a memo from a matter
    question: How do I remove a note from a matter?
  phrasing_ops: 5
  slug: smokeball-memos-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Notifications API from Smokeball — 2 operation(s) for notifications.
  name: Smokeball Notifications API
  phrasing_intents:
  - id: GetNotificationById
    intent: Get a staff notification
    question: How do I read a notification sent to a staff member?
  - id: CreateNotification
    intent: Send a notification to staff
    question: How do I send a toast notification to a staff member?
  phrasing_ops: 2
  slug: smokeball-notifications-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Plugins API from Smokeball — 5 operation(s) for plugins.
  name: Smokeball Plugins API
  phrasing_intents:
  - id: GetPlugin
    intent: Get a plugin
    question: What are the details of a plugin I registered?
  - id: UpdatePluginAsync
    intent: Update a plugin
    question: Can I change the version or type of an existing plugin?
  - id: DeletePluginAsync
    intent: Delete a plugin
    question: How do I remove a plugin I no longer use?
  - id: GetPlugins
    intent: List plugins
    question: Which plugins have I registered?
  - id: CreatePluginAsync
    intent: Register a new plugin
    question: How do I register a new plugin with Smokeball?
  - id: RequestPluginUrlAsync
    intent: Get a secure URL for a plugin
    question: How do I get a secure link to invoke a plugin?
  - id: GetPluginSubscription
    intent: Get a plugin subscription
    question: Is my account subscribed to a particular plugin?
  - id: DeletePluginSubscriptionAsync
    intent: Unsubscribe from a plugin
    question: How do I stop receiving a plugin's notifications?
  phrasing_ops: 10
  slug: smokeball-plugins-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Portal API from Smokeball — 3 operation(s) for portal.
  name: Smokeball Portal API
  phrasing_intents:
  - id: CreatePortalTaskAsync
    intent: Add a task to a client portal
    question: How do I ask a client to upload a document through the client portal?
  - id: SendPortalMessageAsync
    intent: Send a message to a client portal contact
    question: How do I message a client through the client portal?
  - id: PatchPortalTaskAsync
    intent: Update a client portal task
    question: How do I mark a client portal task as completed?
  phrasing_ops: 3
  slug: smokeball-portal-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Referral Types API from Smokeball — 2 operation(s) for referral types.
  name: Smokeball Referral Types API
  phrasing_intents:
  - id: GetReferralTypes
    intent: List referral types
    question: What referral types are available for referring clients?
  - id: GetReferralTypeByIdOrName
    intent: Get a referral type
    question: How do I look up one referral type by id?
  phrasing_ops: 2
  slug: smokeball-referral-types-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Relationships API from Smokeball — 2 operation(s) for relationships.
  name: Smokeball Relationships API
  phrasing_intents:
  - id: GetRelationshipsOnRole
    intent: List a role's relationships on a matter
    question: Who are the people attached to a role on a matter?
  - id: AddAnotherRelationshipToRole
    intent: Add a relationship to a role on a matter
    question: How do I add a contact as a relationship on a matter role?
  - id: GetRelationshipOnRole
    intent: Get one relationship on a role
    question: What contact is a specific relationship on a role?
  - id: UpdateRelationship
    intent: Update a relationship on a role
    question: Can I change the contact on an existing relationship?
  - id: RemoveRelationshipFromRole
    intent: Remove a relationship from a role
    question: How do I take a contact off a role on a matter?
  phrasing_ops: 5
  slug: smokeball-relationships-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Roles API from Smokeball — 2 operation(s) for roles.
  name: Smokeball Roles API
  phrasing_intents:
  - id: GetRolesOnMatter
    intent: List roles on a matter
    question: Who are the roles assigned to a matter?
  - id: AddAnotherRoleToMatter
    intent: Add a role to a matter
    question: How do I add a new role to a matter?
  - id: GetRoleOnMatter
    intent: Get a role on a matter
    question: What contact and representative IDs are on a specific role?
  - id: UpdateRole
    intent: Update a role on a matter
    question: Can I change the contact or representatives on a role?
  - id: RemoveRoleFromMatter
    intent: Remove a role from a matter
    question: How do I remove a role from a matter?
  phrasing_ops: 5
  slug: smokeball-roles-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Search API from Smokeball — 1 operation(s) for search.
  name: Smokeball Search API
  phrasing_intents:
  - id: SearchFilesAsync
    intent: Search files across the firm
    question: How do I find documents by text across the whole firm?
  phrasing_ops: 1
  slug: smokeball-search-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Staff API from Smokeball — 2 operation(s) for staff.
  name: Smokeball Staff API
  phrasing_intents:
  - id: GetStaff
    intent: Search firm staff members
    question: How do I find a staff member by name or email?
  - id: CreateStaff
    intent: Add a staff member
    question: How do I add a new lawyer or paralegal to the firm?
  - id: GetStaffById
    intent: Get a staff member
    question: What role and phone number does a particular staff member hold?
  - id: UpdateStaff
    intent: Update a staff member
    question: How do I change a staff member's role or email?
  - id: DeleteStaff
    intent: Remove a staff member
    question: How do I remove a staff member from the firm?
  phrasing_ops: 5
  slug: smokeball-staff-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Stages API from Smokeball — 5 operation(s) for stages.
  name: Smokeball Stages API
  phrasing_intents:
  - id: GetMatterStages
    intent: List matter stage mappings
    question: Which matter stages are mapped in my firm?
  - id: GetStagesOnMatter
    intent: Get the stages of a matter
    question: What stage is a specific matter in?
  - id: GetStageSets
    intent: List stage sets
    question: What stage sets exist in the firm?
  - id: GetStageSetById
    intent: Get a stage set
    question: What stages does a particular stage set contain?
  - id: GetStageOnStageSet
    intent: Get a stage on a stage set
    question: What does one stage on a stage set look like?
  phrasing_ops: 5
  slug: smokeball-stages-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Subscription Payments API from Smokeball — 4 operation(s) for subscription payments.
  name: Smokeball Subscription Payments API
  phrasing_intents:
  - id: GetCustomerPaymentMethodsAsync
    intent: List all payment methods on the account
    question: Which credit cards and bank accounts are on file for my whole account?
  - id: AddPaymentMethodAsync
    intent: Add a payment method to the account
    question: How do I add a new card to the account so overdue invoices can be charged?
  - id: GetPaymentMethodsAsync
    intent: List payment methods on a subscription
    question: Which payment methods are set on a particular subscription?
  - id: UpdateSubscriptionPaymentMethodAsync
    intent: Set the payment method on a subscription
    question: How do I change the card a subscription pays from?
  - id: AddSubscriptionPaymentMethodAsync
    intent: Add a payment method to a subscription
    question: How do I add a card to one subscription and charge overdue invoices right away?
  - id: GetPaymentMethodAsync
    intent: Get one payment method on a subscription
    question: What card is a subscription currently paying from?
  - id: RemovePaymentMethodAsync
    intent: Remove a payment method from a subscription
    question: How do I take a card off a subscription?
  - id: GetSupportedPaymentSystemsAsync
    intent: List supported payment systems and card types
    question: Which payment systems and card types does the account support?
  phrasing_ops: 8
  slug: smokeball-subscription-payments-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Subscription Promotions API from Smokeball — 3 operation(s) for subscription promotions.
  name: Smokeball Subscription Promotions API
  phrasing_intents:
  - id: GetPromotions
    intent: List subscription promotions
    question: What subscription promotions are available?
  - id: GetPromotion
    intent: Get a subscription promotion
    question: What are the eligibility criteria and benefits of a promotion?
  - id: ApplyPromotionAsync
    intent: Apply a promotion to a subscription
    question: How do I apply a promotion to a subscription?
  - id: RemovePromotionAsync
    intent: Remove a promotion from a subscription
    question: How do I remove a promotion from a subscription?
  phrasing_ops: 4
  slug: smokeball-subscription-promotions-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Subscriptions API from Smokeball — 26 operation(s) for subscriptions.
  name: Smokeball Subscriptions API
  phrasing_intents:
  - id: getSubscriptionsAddons
    intent: List available add-ons
    question: What add-ons can I buy for my subscription?
  - id: GetAddOnAsync
    intent: Get an add-on's details
    question: What features and price does a specific add-on have?
  - id: postById
    intent: Add an add-on to a subscription
    question: How do I add an add-on to my subscription?
  - id: deleteById
    intent: Remove an add-on from a subscription
    question: How do I remove an add-on from my subscription?
  - id: GetSubscriptionUsageCharges
    intent: List a subscription's usage charges
    question: What usage charges have been billed against my subscription?
  - id: GetUsageCharges
    intent: List charges for a usage record
    question: What charges were billed for a specific usage record?
  - id: CreateUsageChargeAsync
    intent: Bill a usage charge
    question: How do I bill a usage charge for a matter?
  - id: GetUsageCharge
    intent: Get a usage charge
    question: What is the status of a usage charge?
  phrasing_ops: 31
  slug: smokeball-subscriptions-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Tasks API from Smokeball — 6 operation(s) for tasks.
  name: Smokeball Tasks API
  phrasing_intents:
  - id: GetSubTaskById
    intent: Get one subtask of a task
    question: How do I fetch a single subtask on a task?
  - id: UpdateSubTask
    intent: Update a subtask
    question: How do I mark a subtask as completed?
  - id: DeleteSubTask
    intent: Delete a subtask
    question: How do I remove a subtask from a task?
  - id: GetSubTasks
    intent: List a task's subtasks
    question: What subtasks are on a given task?
  - id: CreateSubTask
    intent: Create a subtask on a task
    question: How do I add a subtask to a task?
  - id: GetTaskDocuments
    intent: List documents linked to a task
    question: Which documents are attached to a task?
  - id: CreateTaskDocument
    intent: Link a document to a task
    question: How do I attach a file to a task?
  - id: GetTaskDocumentById
    intent: Get one task document
    question: How do I fetch a single document attached to a task?
  phrasing_ops: 14
  slug: smokeball-tasks-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Users API from Smokeball — 3 operation(s) for users.
  name: Smokeball Users API
  phrasing_intents:
  - id: GetUserByIdAsync
    intent: Get a user
    question: How do I look up a user's details by ID?
  - id: DeleteUserAsync
    intent: Remove a user
    question: How do I delete a user from the account?
  - id: CreateUserAsync
    intent: Create a user
    question: How do I add a new user to the account?
  - id: InviteUserAsync
    intent: Resend a user invitation
    question: How do I resend an invitation email to a user?
  phrasing_ops: 4
  slug: smokeball-users-api
- baseURL: https://api.smokeball.com
  baseurl_source: declared
  description: The Webhooks API from Smokeball — 4 operation(s) for webhooks.
  name: Smokeball Webhooks API
  phrasing_intents:
  - id: GetEventTypes
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  - id: GetSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions do I have set up?
  - id: CreateSubscription
    intent: Subscribe a URL to events
    question: How do I send a webhook to my own URL when a matter changes?
  - id: GetSubscription
    intent: Get a webhook subscription
    question: What URL and event types does a given webhook subscription use?
  - id: UpdateSubscription
    intent: Change a webhook subscription
    question: How do I point an existing webhook at a different URL?
  - id: DeleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending notifications?
  - id: Notify
    intent: Send a test event to a webhook
    question: How do I test that my webhook URL is receiving events?
  phrasing_ops: 7
  slug: smokeball-webhooks-api
artifact_total: 111
collections:
- collection_type: open
  name: Smokeball Activity Codes API
  slug: open-smokeball-activity-codes-api
- collection_type: open
  name: Smokeball Activity Codes Authorization API
  slug: open-smokeball-authorization-api
- collection_type: open
  name: Smokeball Activity Codes Bank Accounts API
  slug: open-smokeball-bank-accounts-api
- collection_type: open
  name: Smokeball Activity Codes Contacts API
  slug: open-smokeball-contacts-api
- collection_type: open
  name: Smokeball Activity Codes Events API
  slug: open-smokeball-events-api
- collection_type: open
  name: Smokeball Activity Codes Expenses API
  slug: open-smokeball-expenses-api
- collection_type: open
  name: Smokeball Activity Codes Fees API
  slug: open-smokeball-fees-api
- collection_type: open
  name: Smokeball Activity Codes Files API
  slug: open-smokeball-files-api
- collection_type: open
  name: Smokeball Activity Codes Firm API
  slug: open-smokeball-firm-api
- collection_type: open
  name: Smokeball Activity Codes Folders API
  slug: open-smokeball-folders-api
- collection_type: open
  name: Smokeball Activity Codes Intake API
  slug: open-smokeball-intake-api
- collection_type: open
  name: Smokeball Activity Codes Integrated Search API
  slug: open-smokeball-integrated-search-api
- collection_type: open
  name: Smokeball Activity Codes Invoices API
  slug: open-smokeball-invoices-api
- collection_type: open
  name: Smokeball Activity Codes Layout Designs API
  slug: open-smokeball-layout-designs-api
- collection_type: open
  name: Smokeball Activity Codes Layout Matter Items API
  slug: open-smokeball-layout-matter-items-api
- collection_type: open
  name: Smokeball Activity Codes Matter Items API
  slug: open-smokeball-matter-items-api
- collection_type: open
  name: Smokeball Activity Codes Matter Types API
  slug: open-smokeball-matter-types-api
- collection_type: open
  name: Smokeball Activity Codes Matters API
  slug: open-smokeball-matters-api
- collection_type: open
  name: Smokeball Activity Codes Memos API
  slug: open-smokeball-memos-api
- collection_type: open
  name: Smokeball Activity Codes Notifications API
  slug: open-smokeball-notifications-api
- collection_type: open
  name: Smokeball Activity Codes Plugins API
  slug: open-smokeball-plugins-api
- collection_type: open
  name: Smokeball Activity Codes Portal API
  slug: open-smokeball-portal-api
- collection_type: open
  name: Smokeball Activity Codes Referral Types API
  slug: open-smokeball-referral-types-api
- collection_type: open
  name: Smokeball Activity Codes Relationships API
  slug: open-smokeball-relationships-api
- collection_type: open
  name: Smokeball Activity Codes Roles API
  slug: open-smokeball-roles-api
- collection_type: open
  name: Smokeball Activity Codes Search API
  slug: open-smokeball-search-api
- collection_type: open
  name: Smokeball Activity Codes Staff API
  slug: open-smokeball-staff-api
- collection_type: open
  name: Smokeball Activity Codes Stages API
  slug: open-smokeball-stages-api
- collection_type: open
  name: Smokeball Activity Codes Subscription Payments API
  slug: open-smokeball-subscription-payments-api
- collection_type: open
  name: Smokeball Activity Codes Subscription Promotions API
  slug: open-smokeball-subscription-promotions-api
- collection_type: open
  name: Smokeball Activity Codes Subscriptions API
  slug: open-smokeball-subscriptions-api
- collection_type: open
  name: Smokeball Activity Codes Tasks API
  slug: open-smokeball-tasks-api
- collection_type: open
  name: Smokeball Activity Codes Users API
  slug: open-smokeball-users-api
- collection_type: open
  name: Smokeball Activity Codes Webhooks API
  slug: open-smokeball-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/smokeball/capabilities/smokeball-capability-edges.yml
  title: Smokeball Business Capability Map
  type: CapabilityMap
  url: capabilities/smokeball-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/smokeballdev/api-docs/issues
- group: agent
  href: https://artifacts.apis.io/smokeball/agentic-access/smokeball-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smokeball-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smokeball/security/smokeball-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smokeball-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smokeball/authentication/smokeball-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smokeball-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.smokeball.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.smokeball.com/docs/api-docs/1e13a13124aee-introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/smokeballdev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smokeball-legal-software
- group: company
  title: ''
  type: Blog
  url: https://www.smokeball.com/blog
- group: company
  href: https://artifacts.apis.io/smokeball/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smokeball.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smokeball.com
- group: other
  title: ''
  type: X
  url: https://x.com/smokeballnews
- group: commercial
  href: https://artifacts.apis.io/smokeball/plans/smokeball-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smokeball-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smokeball/rate-limits/smokeball-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smokeball-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smokeball/finops/smokeball-finops.yml
  title: ''
  type: FinOps
  url: finops/smokeball-finops.yml
created: '2026-06-13'
description: Legal practice management software with a REST API for managing matters, contacts, documents, time entries, billing, trust accounting, and law firm workflows. The API follows REST principles, accepts JSON, returns JSON, and supports OAuth 2.0 authentication. Available in US, AU, and UK regions.
examples:
- key_count: 8
  name: Smokeball Bankaccount Example
  slug: smokeball-bankaccount-example
- key_count: 5
  name: Smokeball Contact Example
  slug: smokeball-contact-example
- key_count: 11
  name: Smokeball Fee Example
  slug: smokeball-fee-example
- key_count: 8
  name: Smokeball Invoice Example
  slug: smokeball-invoice-example
- key_count: 11
  name: Smokeball Matter Example
  slug: smokeball-matter-example
- key_count: 10
  name: Smokeball Task Example
  slug: smokeball-task-example
- key_count: 6
  name: Smokeball Webhook Example
  slug: smokeball-webhook-example
finops:
- has_sources: false
  method: generated
  name: Smokeball Finops
  primary_unit: ''
  service_category: ''
  slug: smokeball-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smokeball.png
json_schemas:
- name: Smokeball BankAccount
  property_count: 17
  slug: smokeball-bankaccount
- name: Smokeball Contact
  property_count: 14
  slug: smokeball-contact
- name: Smokeball ContactDto
  property_count: 6
  slug: smokeball-contactdto
- name: Smokeball Event
  property_count: 21
  slug: smokeball-event
- name: Smokeball EventDto
  property_count: 14
  slug: smokeball-eventdto
- name: Smokeball Expense
  property_count: 36
  slug: smokeball-expense
- name: Smokeball ExpenseDto
  property_count: 21
  slug: smokeball-expensedto
- name: Smokeball Fee
  property_count: 39
  slug: smokeball-fee
- name: Smokeball FeeDto
  property_count: 21
  slug: smokeball-feedto
- name: Smokeball File
  property_count: 23
  slug: smokeball-file
- name: Smokeball FirmUser
  property_count: 8
  slug: smokeball-firmuser
- name: Smokeball Folder
  property_count: 7
  slug: smokeball-folder
- name: Smokeball Invoice
  property_count: 23
  slug: smokeball-invoice
- name: Smokeball Matter
  property_count: 37
  slug: smokeball-matter
- name: Smokeball MatterDto
  property_count: 30
  slug: smokeball-matterdto
- name: Smokeball MatterType
  property_count: 13
  slug: smokeball-mattertype
- name: Smokeball Memo
  property_count: 14
  slug: smokeball-memo
- name: Smokeball MemoDto
  property_count: 4
  slug: smokeball-memodto
- name: Smokeball Role
  property_count: 13
  slug: smokeball-role
- name: Smokeball RoleDto
  property_count: 7
  slug: smokeball-roledto
- name: Smokeball API Schemas
  property_count: 0
  slug: smokeball-schemas
- name: Smokeball Staff
  property_count: 24
  slug: smokeball-staff
- name: Smokeball StaffDto
  property_count: 14
  slug: smokeball-staffdto
- name: Smokeball Tag
  property_count: 3
  slug: smokeball-tag
- name: Smokeball Task
  property_count: 25
  slug: smokeball-task
- name: Smokeball TaskDto
  property_count: 13
  slug: smokeball-taskdto
- name: Smokeball WebhookSubscription
  property_count: 12
  slug: smokeball-webhooksubscription
- name: Smokeball WebhookSubscriptionDto
  property_count: 4
  slug: smokeball-webhooksubscriptiondto
jsonld:
- class_count: 2
  name: Smokeball Context
  property_count: 21
  slug: smokeball-context
layout: provider
modified: '2026-06-13'
name: Smokeball
nav: Providers
network: true
overview: 'Smokeball publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Activity Codes API, Authorization API, Bank Accounts API, and 31 more. Tagged areas include Legal, Law Firms, Practice Management, Matter, and Contacts.


  The Smokeball catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Smokeball''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Smokeball Plans Pricing
  plan_count: 4
  slug: smokeball-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Smokeball Rate Limits
  slug: smokeball-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Smokeball — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: smokeball-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 78.2
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 34
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smokeball/smokeball-2026-06-20T194100.png
security:
- kind: authentication
  name: Smokeball Authentication
  slug: smokeball-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Smokeball Domain Security
  slug: smokeball-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smokeball
tags:
- Legal
- Law Firms
- Practice Management
- Matter
- Contacts
- Documents
- Billing
- Trust Accounting
- Time Tracking
website: https://www.smokeball.com
---
