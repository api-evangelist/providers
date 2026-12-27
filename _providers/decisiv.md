---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: false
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
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 107
  human_in_the_loop: 0
  name: Decisiv Agentic Access
  operation_count: 269
  slug: decisiv-agentic-access
  summary_line: 269 operations · 107 acting
api_count: 7
apis:
- description: The original XML Platform API for service providers and dealer systems, covering the lifecycle of a service case — assets, cases, estimates and line items, parts, VMRS, notes, attachments and estimate
  name: Decisiv Platform API
  slug: decisiv-platform-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Account Roles API from Decisiv — 2 operation(s) for account roles.
  name: Decisiv Account Roles API
  phrasing_intents:
  - id: listAccountRoles
    intent: List roles available for an account
    question: Which roles are available for a given account?
  - id: getAccountRole
    intent: Get one role available for an account
    question: What are the details of a single role on an account?
  phrasing_ops: 2
  slug: decisiv-account-roles-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Account User Roles API from Decisiv — 2 operation(s) for account user roles.
  name: Decisiv Account User Roles API
  phrasing_intents:
  - id: addAccountUserRoles
    intent: Add roles to an account user
    question: How do I give someone extra roles in an account?
  - id: deleteAccountUserRole
    intent: Remove a role from an account user
    question: How do I take a role away from an account user?
  phrasing_ops: 2
  slug: decisiv-account-user-roles-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Account Users API from Decisiv — 2 operation(s) for account users.
  name: Decisiv Account Users API
  phrasing_intents:
  - id: listAccountUsers
    intent: List users assigned to an account
    question: Who are the users assigned to an account?
  - id: createAccountUser
    intent: Add an existing user to an account
    question: How do I assign an existing user to an account with roles?
  - id: getAccountUser
    intent: Get a user within an account
    question: What roles and job role does a specific user have on an account?
  - id: updateAccountUser
    intent: Update a user's communication preferences
    question: How do I change whether a user sees certain messages in an account?
  - id: deleteAccountUser
    intent: Remove a user from an account
    question: How do I deactivate a user's access to an account?
  phrasing_ops: 5
  slug: decisiv-account-users-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Accounts API from Decisiv — 2 operation(s) for accounts.
  name: Decisiv Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts I have access to
    question: Which accounts can I see in the account management module?
  - id: getAccountsById
    intent: Get details of one account
    question: What are the details of a specific account?
  phrasing_ops: 2
  slug: decisiv-accounts-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The assets API from Decisiv — 7 operation(s) for assets.
  name: Decisiv Assets API
  phrasing_intents:
  - id: getAssets
    intent: Find vehicles by VIN
    question: How do I look up a vehicle's records using its VIN?
  - id: addAsset
    intent: Add a vehicle to the system
    question: How do I add a new vehicle to the asset database?
  - id: findAssetById
    intent: Get a vehicle by ID
    question: How do I fetch one vehicle's record by its ID?
  - id: updateAsset
    intent: Update a vehicle record
    question: How do I change the details of an existing vehicle?
  - id: RemoveCustomerAssetById
    intent: Remove a vehicle from inventory
    question: How do I take a vehicle out of a customer's inventory?
  - id: assetCampaigns
    intent: Get recall campaigns for a vehicle
    question: Which recall campaigns apply to a particular vehicle?
  - id: assetRecalls
    intent: Get recall information for a vehicle
    question: What recalls are on a specific vehicle?
  - id: assetWarranties
    intent: Get warranty information for a vehicle
    question: What warranty coverage does a vehicle have?
  phrasing_ops: 10
  slug: decisiv-assets-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Actions API from Decisiv — 2 operation(s) for case actions.
  name: Decisiv Case Actions API
  phrasing_intents:
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseIdActionsClose
    intent: Close a service case
    question: How do I close a case that's been resolved?
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseIdActionsOpen
    intent: Re-open a closed case
    question: Can I reopen a case that was closed?
  phrasing_ops: 2
  slug: decisiv-case-actions-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Attachments API from Decisiv — 4 operation(s) for case attachments.
  name: Decisiv Case Attachments API
  phrasing_intents:
  - id: listCaseAttachments
    intent: List attachments on an asset management case
    question: What files are attached to an asset management case?
  - id: createCaseAttachment
    intent: Attach a file to an asset management case
    question: How do I attach a file to an asset management case?
  - id: getCaseAttachment
    intent: Get one attachment on an asset management case
    question: What are the details of a single attachment on an asset management case?
  - id: deleteCaseAttachment
    intent: Delete an attachment from an asset management case
    question: How do I remove a file from an asset management case?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdAttachments
    intent: List attachments on a service management case
    question: What files are attached to a service management case?
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseIdAttachments
    intent: Attach a file to a service case
    question: How do I attach a document to a customer service case?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdAttachmentsById
    intent: Get one attachment on a service management case
    question: What are the details of a single attachment on a service management case?
  - id: deleteServiceManagementBySrmAccountIdV1CasesByCaseIdAttachmentsById
    intent: Delete an attachment from a service case
    question: Can I remove a file from a customer service case?
  phrasing_ops: 8
  slug: decisiv-case-attachments-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Item Internal Labels API from Decisiv — 1 operation(s) for case line item internal labels.
  name: Decisiv Case Line Item Internal Labels API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1LineItemInternalLabels
    intent: List line item internal labels
    question: What internal labels are set on line items for an account?
  phrasing_ops: 1
  slug: decisiv-case-line-item-internal-labels-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Item Parts API from Decisiv — 2 operation(s) for case line item parts.
  name: Decisiv Case Line Item Parts API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdParts
    intent: List parts on a line item
    question: What parts are on a line item in a service case?
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdParts
    intent: Add a part to a line item
    question: How do I add a part to a line item on a service case?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdPartsById
    intent: Get one part on a line item
    question: What details are on a single part of a line item?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdPartsById
    intent: Update a part on a line item
    question: How do I change a part on a line item?
  - id: deleteServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdPartsById
    intent: Remove a part from a line item
    question: How do I remove a part from a line item?
  phrasing_ops: 5
  slug: decisiv-case-line-item-parts-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Item Parts Relationships SalesPerson API from Decisiv — 1 operation(s) for case line item parts relationships salesperson.
  name: Decisiv Case Line Item Parts Relationships SalesPerson API
  phrasing_intents:
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdPartsByPartIdRelationshipsSalesperson
    intent: Assign a salesperson to a part
    question: How do I assign a salesperson to a part on a case?
  phrasing_ops: 1
  slug: decisiv-case-line-item-parts-relationships-salesperson-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Items - Additional Charges API from Decisiv — 2 operation(s) for case line items - additional charges.
  name: Decisiv Case Line Items - Additional Charges API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseUuidLineItemsByLineItemUuidAdditionalCharges
    intent: List additional charges on a case line item
    question: What extra charges have been added to a line item on a service case?
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseUuidLineItemsByLineItemUuidAdditionalCharges
    intent: Add an additional charge to a line item
    question: How do I bill a customer an extra charge on a service case line item?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseUuidLineItemsByLineItemUuidAdditionalChargesById
    intent: Get one additional charge on a line item
    question: What are the details of a single additional charge on a line item?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseUuidLineItemsByLineItemUuidAdditionalChargesById
    intent: Update an additional charge
    question: Can I change the amount or description of an existing additional charge?
  - id: deleteServiceManagementBySrmAccountIdV1CasesByCaseUuidLineItemsByLineItemUuidAdditionalChargesById
    intent: Delete an additional charge
    question: How do I remove an extra charge from a line item?
  phrasing_ops: 5
  slug: decisiv-case-line-items-additional-charges-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Items - Additional Charges Categories API from Decisiv — 2 operation(s) for case line items - additional charges categories.
  name: Decisiv Case Line Items - Additional Charges Categories API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1AdditionalChargeCategories
    intent: List additional charge categories
    question: What additional charge categories are set up for an account?
  - id: getServiceManagementBySrmAccountIdV1AdditionalChargeCategoriesById
    intent: Get an additional charge category
    question: How do I look up one additional charge category by ID?
  phrasing_ops: 2
  slug: decisiv-case-line-items-additional-charges-categories-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Items - Additional Charges - Relationships API from Decisiv — 1 operation(s) for case line items - additional charges - relationships.
  name: Decisiv Case Line Items - Additional Charges - Relationships API
  phrasing_intents:
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseUuidLineItemsByLineItemUuidAdditionalChargesByIdRelationshipsCategory
    intent: Set the category of an additional charge
    question: How do I reclassify an extra charge on a service case line item?
  phrasing_ops: 1
  slug: decisiv-case-line-items-additional-charges-relationships-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Items API from Decisiv — 2 operation(s) for case line items.
  name: Decisiv Case Line Items API
  phrasing_intents:
  - id: listCaseLineItems
    intent: List a case's line items
    question: What operations were performed on a service case?
  - id: createCaseLineItem
    intent: Add a line item to a case
    question: How do I record a labor or parts operation on a case?
  - id: getCaseLineItem
    intent: Get a case line item
    question: What labor and parts were charged on one line item?
  - id: updateCaseLineItem
    intent: Update a case line item
    question: Can I change the labor or parts on an existing line item?
  - id: deleteCaseLineItem
    intent: Delete a case line item
    question: What happens to parts and technician stories when a line item is deleted?
  phrasing_ops: 5
  slug: decisiv-case-line-items-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Items Relationships Assignee API from Decisiv — 1 operation(s) for case line items relationships assignee.
  name: Decisiv Case Line Items Relationships Assignee API
  phrasing_intents:
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdRelationshipsAssignee
    intent: Assign a line item to a user
    question: How do I assign a technician to a line item on a case?
  phrasing_ops: 1
  slug: decisiv-case-line-items-relationships-assignee-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Line Items Technician Stories API from Decisiv — 2 operation(s) for case line items technician stories.
  name: Decisiv Case Line Items Technician Stories API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdTechnicianStories
    intent: List technician stories on a line item
    question: What has a technician written on a specific line item in a case?
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdTechnicianStories
    intent: Add a technician story to a line item
    question: How do I log a technician note on a line item?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdLineItemsByLineItemIdTechnicianStoriesById
    intent: Get one technician story on a line item
    question: What does a specific technician story on a line item say?
  phrasing_ops: 3
  slug: decisiv-case-line-items-technician-stories-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Metadata API from Decisiv — 2 operation(s) for case metadata.
  name: Decisiv Case Metadata API
  phrasing_intents:
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseIdMetadata
    intent: Add metadata to a case
    question: How do I attach a custom field to a service case?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdMetadataByMetadataKey
    intent: Update a case's metadata key
    question: How do I change one custom field on a case?
  phrasing_ops: 2
  slug: decisiv-case-metadata-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Notes API from Decisiv — 5 operation(s) for case notes.
  name: Decisiv Case Notes API
  phrasing_intents:
  - id: listCaseNotes
    intent: List notes on an asset management case
    question: What notes have been added to an asset management case?
  - id: createCaseNote
    intent: Add a note to an asset management case
    question: How do I add a note to an asset management case?
  - id: getCaseNote
    intent: Get an asset management case note
    question: What does a particular note on an asset management case say?
  - id: sendNoteToProvider
    intent: Send a note to the provider (deprecated)
    question: Is there still a deprecated way to send a note to the provider?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdNotes
    intent: List notes on a service management case
    question: What notes exist on a service management case?
  - id: postServiceManagementBySrmAccountIdV1CasesByCaseIdNotes
    intent: Add a note to a service management case
    question: How do I add a note to a service management case?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdNotesById
    intent: Get a service management case note
    question: What does a particular note on a service management case say?
  phrasing_ops: 7
  slug: decisiv-case-notes-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Participant Recipients API from Decisiv — 4 operation(s) for case participant recipients.
  name: Decisiv Case Participant Recipients API
  phrasing_intents:
  - id: listCaseParticipantRecipients
    intent: List recipients for a case participant
    question: Who are the recipients assigned to a participant in a case?
  - id: getCaseParticipantRecipient
    intent: Get one recipient for a case participant
    question: What are the details of a single recipient on a case participant?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdParticipantsByParticipantIdRecipients
    intent: List recipients for a service management case participant
    question: Which recipients are on a participant in a service management case?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdParticipantsByParticipantIdRecipientsById
    intent: Get a service management recipient
    question: What are the details of one recipient on a service management case participant?
  phrasing_ops: 4
  slug: decisiv-case-participant-recipients-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Participants API from Decisiv — 4 operation(s) for case participants.
  name: Decisiv Case Participants API
  phrasing_intents:
  - id: listCaseParticipants
    intent: List participants on an asset management case
    question: Who are the participants on an asset management case?
  - id: getCaseParticipant
    intent: Get a participant on an asset management case
    question: What are the details of one participant on an asset management case?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdParticipants
    intent: List a case's participants
    question: Who are the participants on an SRM case?
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdParticipantsById
    intent: Get a participant on a service management case
    question: What are the details of one participant on a service management case?
  phrasing_ops: 4
  slug: decisiv-case-participants-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Recipients API from Decisiv — 2 operation(s) for case recipients.
  name: Decisiv Case Recipients API
  phrasing_intents:
  - id: listCaseRecipients
    intent: List recipients on an asset management case
    question: Who are the recipients on an asset management case?
  - id: getCaseRecipient
    intent: Get one recipient on an asset management case
    question: How do I look up a single recipient on an asset management case?
  phrasing_ops: 2
  slug: decisiv-case-recipients-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Relationships API from Decisiv — 8 operation(s) for case relationships.
  name: Decisiv Case Relationships API
  phrasing_intents:
  - id: updateCasePrimaryContact
    intent: Set the primary contact on an asset management case
    question: How do I change who is the primary contact on an asset management case?
  - id: updateCaseBillingContact
    intent: Set the billing contact on an asset management case
    question: How do I change the billing contact on an asset management case?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdRelationshipsShippingCustomer
    intent: Set the shipping customer on a service management case
    question: How do I set who the shipping customer is on a service management case?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdRelationshipsBillingCustomer
    intent: Set the billing customer on a service management case
    question: How do I set who the billing customer is on a service management case?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdRelationshipsProgramType
    intent: Set the program type on a service management case
    question: How do I change the program type of a service management case?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdRelationshipsPrimaryContact
    intent: Set the primary contact on a service management case
    question: How do I change who is the primary contact on a service management case?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdRelationshipsDriver
    intent: Set the driver on a service management case
    question: How do I set who the driver is on a service management case?
  - id: patchServiceManagementBySrmAccountIdV1CasesByCaseIdRelationshipsBillingContact
    intent: Set the billing contact on a service management case
    question: How do I change the billing contact on a service management case?
  phrasing_ops: 8
  slug: decisiv-case-relationships-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Case Summaries API from Decisiv — 1 operation(s) for case summaries.
  name: Decisiv Case Summaries API
  phrasing_intents:
  - id: listCaseSummaries
    intent: List case summaries for an account
    question: What case activity summaries exist for my account?
  phrasing_ops: 1
  slug: decisiv-case-summaries-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Cases API from Decisiv — 5 operation(s) for cases.
  name: Decisiv Cases API
  phrasing_intents:
  - id: listCases
    intent: List cases in asset management
    question: Which repair cases exist for an asset management account?
  - id: getCase
    intent: Get an asset management case
    question: What are the details of one repair case in asset management?
  - id: updateCase
    intent: Update an asset management case
    question: How do I change the details of a repair case in asset management?
  - id: getServiceManagementBySrmAccountIdV1Cases
    intent: List cases in service management
    question: Which repair cases exist for a service management account?
  - id: getServiceManagementBySrmAccountIdV1CasesById
    intent: Get a service management case
    question: How do I pull full details for a case from service management?
  - id: patchServiceManagementBySrmAccountIdV1CasesById
    intent: Update a service management case
    question: How do I change the details of a repair case in service management?
  - id: updateCaseMeterData
    intent: Record meter readings on a case
    question: How do I record an odometer reading on a repair case?
  phrasing_ops: 7
  slug: decisiv-cases-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Contacts API from Decisiv — 4 operation(s) for contacts.
  name: Decisiv Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts for an SRM account
    question: Who are the contacts on my SRM account?
  - id: createContact
    intent: Create a contact in asset management
    question: How do I add a contact to an asset management account?
  - id: getContact
    intent: Get a contact on an SRM account
    question: What are the details of one contact on my SRM account?
  - id: updateContact
    intent: Update a contact on an SRM account
    question: How do I change an existing contact on my SRM account?
  - id: deleteContact
    intent: Delete a contact from an SRM account
    question: How do I remove a contact from my SRM account?
  - id: getServiceManagementBySrmAccountIdV1CustomersByCustomerIdContacts
    intent: List a customer's contacts in service management
    question: Who are the contacts for a customer in service management?
  - id: postServiceManagementBySrmAccountIdV1CustomersByCustomerIdContacts
    intent: Add a contact to a service management customer
    question: How do I add a contact to a customer in service management?
  - id: getServiceManagementBySrmAccountIdV1CustomersByCustomerIdContactsById
    intent: Get a customer contact in service management
    question: What are the details of one customer contact in service management?
  phrasing_ops: 10
  slug: decisiv-contacts-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Customer Assets API from Decisiv — 4 operation(s) for customer assets.
  name: Decisiv Customer Assets API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CustomerAssets
    intent: List a service provider's customer assets
    question: Which vehicles are in service for a customer account?
  - id: postServiceManagementBySrmAccountIdV1CustomerAssets
    intent: Create a customer asset
    question: How do I add a new vehicle to a customer's account?
  - id: getServiceManagementBySrmAccountIdV1CustomerAssetsById
    intent: Get a customer asset
    question: What are the details of one customer asset?
  - id: postServiceManagementBySrmAccountIdV1CustomerAssetsByIdCreateCase
    intent: Create a case for a customer asset
    question: How do I open a service case for a vehicle?
  - id: getServiceManagementBySrmAccountIdV1CustomerAssetsByIdServiceHistory
    intent: List service history for a customer asset
    question: What service history has been logged for a vehicle?
  phrasing_ops: 5
  slug: decisiv-customer-assets-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Customer Requests API from Decisiv — 4 operation(s) for customer requests.
  name: Decisiv Customer Requests API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CustomerRequests
    intent: List customer requests for an account
    question: What customer requests have been raised for my service management account?
  - id: getServiceManagementBySrmAccountIdV1CustomerRequestById
    intent: Get a customer request
    question: What details are on a specific customer request?
  - id: postServiceManagementBySrmAccountIdV1CustomerRequestByIdAccept
    intent: Accept a customer request
    question: How do I accept a customer's request?
  - id: postServiceManagementBySrmAccountIdV1CustomerRequestByIdDecline
    intent: Decline a customer request
    question: How do I decline a customer request?
  phrasing_ops: 4
  slug: decisiv-customer-requests-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Customers API from Decisiv — 4 operation(s) for customers.
  name: Decisiv Customers API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1Customers
    intent: List customers in an SRM account
    question: Which customers are in my Service Resource Management account?
  - id: postServiceManagementBySrmAccountIdV1Customers
    intent: Create a customer in an SRM account
    question: How do I add a new customer to my Service Resource Management account?
  - id: getServiceManagementBySrmAccountIdV1CustomersById
    intent: Get a customer in an SRM account
    question: What are the details of one customer in my SRM account?
  - id: patchServiceManagementBySrmAccountIdV1CustomersById
    intent: Update a customer in an SRM account
    question: How do I change a customer's details in my Service Resource Management account?
  - id: getCustomers
    intent: List all customers
    question: Which customers exist across all my service locations?
  - id: addCustomer
    intent: Create a customer
    question: How do I add a new customer to the ecosystem?
  - id: findCustomerById
    intent: Get a customer by ID
    question: What details are stored for a customer with a given ID?
  - id: updateCustomer
    intent: Update a customer's company details
    question: How do I update a customer's company name and address in Decisiv?
  phrasing_ops: 8
  slug: decisiv-customers-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Deactivated Assets API from Decisiv — 3 operation(s) for deactivated assets.
  name: Decisiv Deactivated Assets API
  phrasing_intents:
  - id: listDeactivatedAssets
    intent: List deactivated assets
    question: Which vehicles have been deactivated in my fleet?
  - id: getDeactivatedAsset
    intent: Get a deactivated asset
    question: What are the details of one deactivated vehicle?
  - id: activateDeactivatedAsset
    intent: Reactivate a deactivated asset
    question: How do I put a deactivated vehicle back into service?
  phrasing_ops: 3
  slug: decisiv-deactivated-assets-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Deactivated Depots API from Decisiv — 3 operation(s) for deactivated depots.
  name: Decisiv Deactivated Depots API
  phrasing_intents:
  - id: listDeactivatedDepots
    intent: List deactivated depots
    question: Which depots have been deactivated for my account?
  - id: getDeactivatedDepot
    intent: Get a deactivated depot
    question: What details are stored for one deactivated depot?
  - id: activateDeactivatedDepot
    intent: Reactivate a deactivated depot
    question: How do I reactivate a depot I deactivated?
  phrasing_ops: 3
  slug: decisiv-deactivated-depots-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Departments API from Decisiv — 1 operation(s) for departments.
  name: Decisiv Departments API
  phrasing_intents:
  - id: listDepartments
    intent: List service management departments
    question: What departments are defined for my service management account?
  phrasing_ops: 1
  slug: decisiv-departments-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Depots API from Decisiv — 3 operation(s) for depots.
  name: Decisiv Depots API
  phrasing_intents:
  - id: listDepots
    intent: List asset management depots
    question: Which vehicle depots are set up for my fleet account?
  - id: createDepot
    intent: Create or update a depot
    question: How do I add a new vehicle depot to my account?
  - id: getDepot
    intent: Get a depot's details
    question: What are the details of one depot location?
  - id: updateDepot
    intent: Update an existing depot
    question: How do I change an existing depot's details?
  - id: deactivateDepot
    intent: Deactivate a depot
    question: How do I remove a depot from my account?
  phrasing_ops: 5
  slug: decisiv-depots-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Diagnostic Readings API from Decisiv — 3 operation(s) for diagnostic readings.
  name: Decisiv Diagnostic Readings API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdDiagnosticReadings
    intent: List diagnostic readings for a case
    question: What diagnostic readings were recorded for a specific case?
  - id: listDiagnosticReadings
    intent: List diagnostic readings for an account
    question: Which diagnostic readings exist across my account?
  - id: createDiagnosticReading
    intent: Record a diagnostic reading
    question: How do I add a new diagnostic reading to an account?
  - id: getDiagnosticReading
    intent: Get a diagnostic reading
    question: What details are stored for one diagnostic reading?
  phrasing_ops: 4
  slug: decisiv-diagnostic-readings-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Ecosystem Users API from Decisiv — 2 operation(s) for ecosystem users.
  name: Decisiv Ecosystem Users API
  phrasing_intents:
  - id: listEcosystemUsers
    intent: Search users across the ecosystem
    question: Which users exist across my supplier network?
  - id: createEcosystemUser
    intent: Provision a new ecosystem user
    question: How do I add a new user to the supplier network?
  - id: getEcosystemUser
    intent: Get one ecosystem user
    question: What are the details of a single ecosystem user?
  phrasing_ops: 3
  slug: decisiv-ecosystem-users-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Estimates API from Decisiv — 3 operation(s) for estimates.
  name: Decisiv Estimates API
  phrasing_intents:
  - id: listEstimates
    intent: List estimates for an account
    question: What estimates exist for my asset management account?
  - id: getEstimate
    intent: Get an estimate
    question: How do I look up one estimate by its ID?
  - id: respondToEstimate
    intent: Approve, decline or defer an estimate
    question: How do I approve or decline an estimate?
  phrasing_ops: 3
  slug: decisiv-estimates-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Extended Asset Attributes API from Decisiv — 4 operation(s) for extended asset attributes.
  name: Decisiv Extended Asset Attributes API
  phrasing_intents:
  - id: listExtendedAssetAttributes
    intent: List extended asset attributes (asset management)
    question: What custom attributes are defined on assets in my asset management account?
  - id: createExtendedAssetAttribute
    intent: Create an extended asset attribute (asset management)
    question: How do I add a custom attribute to an asset in asset management?
  - id: getExtendedAssetAttribute
    intent: Get an extended asset attribute (asset management)
    question: How do I read one extended asset attribute in asset management?
  - id: updateExtendedAssetAttribute
    intent: Update an extended asset attribute (asset management)
    question: How do I change an existing extended asset attribute in asset management?
  - id: deleteExtendedAssetAttribute
    intent: Delete an extended asset attribute (asset management)
    question: How do I remove a custom attribute from an asset in asset management?
  - id: getServiceManagementBySrmAccountIdV1ExtendedAssetAttributes
    intent: List extended asset attributes (service management)
    question: What extended attributes exist for assets in my service management account?
  - id: postServiceManagementBySrmAccountIdV1ExtendedAssetAttributes
    intent: Create an extended asset attribute (service management)
    question: How do I add a custom attribute to an asset in service management?
  - id: getServiceManagementBySrmAccountIdV1ExtendedAssetAttributesById
    intent: Get an extended asset attribute (service management)
    question: How do I read one extended asset attribute in service management?
  phrasing_ops: 10
  slug: decisiv-extended-asset-attributes-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Extended Attributes API from Decisiv — 4 operation(s) for extended attributes.
  name: Decisiv Extended Attributes API
  phrasing_intents:
  - id: listExtendedAttributes
    intent: List extended attributes in asset management
    question: What extended attributes are defined in my asset management account?
  - id: getExtendedAttribute
    intent: Get an extended attribute in asset management
    question: How do I look up one extended attribute by ID in asset management?
  - id: getServiceManagementBySrmAccountIdV1ExtendedAttributes
    intent: List extended attributes in service management
    question: What extended attributes exist in my service management account?
  - id: getServiceManagementBySrmAccountIdV1ExtendedAttributesById
    intent: Get an extended attribute in service management
    question: How do I look up one extended attribute by ID in service management?
  phrasing_ops: 4
  slug: decisiv-extended-attributes-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Faults API from Decisiv — 3 operation(s) for faults.
  name: Decisiv Faults API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdFaults
    intent: List faults on a case
    question: What faults have been logged on a specific case in my account?
  - id: listFaults
    intent: List all faults for an account
    question: Which faults have been recorded across all my vehicles?
  - id: createFault
    intent: Record a new fault
    question: How do I log a new fault for a vehicle?
  - id: getFault
    intent: Get a fault by UUID
    question: What details are stored for one fault?
  phrasing_ops: 4
  slug: decisiv-faults-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The group_assets API from Decisiv — 2 operation(s) for group_assets.
  name: Decisiv Group Assets API
  phrasing_intents:
  - id: groupAssets
    intent: List group assets for a dealer's customers
    question: Which vehicles are in the group inventory for my customers?
  - id: RemoveGroupCustomerAssetById
    intent: Remove a group asset from a customer's inventory
    question: How do I take a vehicle out of a customer's group inventory?
  phrasing_ops: 2
  slug: decisiv-group-assets-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The group_customers API from Decisiv — 1 operation(s) for group_customers.
  name: Decisiv Group Customers API
  phrasing_intents:
  - id: getGroupCustomers
    intent: List group customers
    question: Which group customers belong to my dealer management system?
  phrasing_ops: 1
  slug: decisiv-group-customers-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Internal Users API from Decisiv — 4 operation(s) for internal users.
  name: Decisiv Internal Users API
  phrasing_intents:
  - id: listInternalUsers
    intent: List internal users in asset management
    question: Which fleet users can be assigned to cases in asset management?
  - id: getInternalUser
    intent: Get an asset management internal user
    question: What details are stored for one asset management internal user?
  - id: getServiceManagementBySrmAccountIdV1InternalUsers
    intent: List internal users in service management
    question: Which service management users have a given permission?
  - id: getServiceManagementBySrmAccountIdV1InternalUsersById
    intent: Get a service management internal user
    question: What are the details of one service management internal user?
  phrasing_ops: 4
  slug: decisiv-internal-users-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Line Items API from Decisiv — 2 operation(s) for line items.
  name: Decisiv Line Items API
  phrasing_intents:
  - id: listLineItems
    intent: List service management line items
    question: Which line items are in my service management account?
  - id: getLineItem
    intent: Get a service management line item
    question: How do I look up one line item by its ID?
  phrasing_ops: 2
  slug: decisiv-line-items-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The OEM info API from Decisiv — 1 operation(s) for oem info.
  name: Decisiv OEM info API
  phrasing_intents:
  - id: getVinInformation
    intent: Get OEM information for a VIN
    question: What does the VIN number on a vehicle's dashboard mean?
  phrasing_ops: 1
  slug: decisiv-oem-info-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Operations API from Decisiv — 1 operation(s) for operations.
  name: Decisiv Operations API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1CasesByCaseIdApplicableOperations
    intent: List operations available for a case
    question: Which actions can I take on a service case in my account?
  phrasing_ops: 1
  slug: decisiv-operations-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Program Types API from Decisiv — 2 operation(s) for program types.
  name: Decisiv Program Types API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1ProgramTypes
    intent: List program types for an account
    question: Which program types are available to a service provider account?
  - id: getServiceManagementBySrmAccountIdV1ProgramTypesById
    intent: Get a program type
    question: What are the details of one program type?
  phrasing_ops: 2
  slug: decisiv-program-types-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Registered Asset Attachments API from Decisiv — 2 operation(s) for registered asset attachments.
  name: Decisiv Registered Asset Attachments API
  phrasing_intents:
  - id: listRegisteredAssetAttachments
    intent: List attachments on a registered asset
    question: What inspection reports and photos are attached to a registered asset?
  - id: createRegisteredAssetAttachment
    intent: Attach a file to a registered asset
    question: How do I upload an inspection report to a registered asset?
  - id: getRegisteredAssetAttachment
    intent: Get an attachment on a registered asset
    question: Where can I download a specific attachment on an asset?
  - id: deleteRegisteredAssetAttachment
    intent: Delete an attachment from a registered asset
    question: Can I delete an attachment from a registered asset?
  phrasing_ops: 4
  slug: decisiv-registered-asset-attachments-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Registered Assets API from Decisiv — 10 operation(s) for registered assets.
  name: Decisiv Registered Assets API
  phrasing_intents:
  - id: listRegisteredAssets
    intent: List registered assets in an account
    question: Which registered assets are in my SRM account?
  - id: createRegisteredAsset
    intent: Register a new asset
    question: How do I register a new vehicle as a registered asset?
  - id: getRegisteredAsset
    intent: Get a registered asset
    question: What details are stored for one registered asset?
  - id: updateRegisteredAsset
    intent: Update a registered asset
    question: How do I change the details of an existing registered asset?
  - id: deactivateRegisteredAsset
    intent: Deactivate and remove a registered asset
    question: How do I remove a registered asset from my account?
  - id: deleteRegisteredAssetMetadata
    intent: Clear all metadata from a registered asset
    question: How do I wipe every metadata key off a registered asset?
  - id: deleteRegisteredAssetMetadataKey
    intent: Remove one metadata key from a registered asset
    question: How do I delete a single custom field from a registered asset?
  - id: asset_management_ra_update_meter_data
    intent: Update a registered asset's meter data
    question: How do I record a new odometer reading on a registered asset?
  phrasing_ops: 12
  slug: decisiv-registered-assets-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Registered Components API from Decisiv — 2 operation(s) for registered components.
  name: Decisiv Registered Components API
  phrasing_intents:
  - id: listRegisteredComponents
    intent: List registered components
    question: Which components are registered to an asset?
  - id: createRegisteredComponent
    intent: Register a component
    question: How do I register a new component on an asset?
  - id: getRegisteredComponent
    intent: Get a registered component
    question: What details are stored on a registered component?
  - id: updateRegisteredComponent
    intent: Update a registered component
    question: Can I change the details of a registered component?
  - id: deleteRegisteredComponent
    intent: Delete a registered component
    question: How do I remove a component from an asset?
  phrasing_ops: 5
  slug: decisiv-registered-components-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Registered Components Relationships API from Decisiv — 1 operation(s) for registered components relationships.
  name: Decisiv Registered Components Relationships API
  phrasing_intents:
  - id: updateRegisteredComponentRelationship
    intent: Link or unlink a registered asset from a component
    question: How do I attach a registered asset to a component?
  phrasing_ops: 1
  slug: decisiv-registered-components-relationships-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Repair Statuses API from Decisiv — 1 operation(s) for repair statuses.
  name: Decisiv Repair Statuses API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1RepairStatuses
    intent: List repair statuses for an account
    question: What repair statuses exist for an account?
  phrasing_ops: 1
  slug: decisiv-repair-statuses-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Service Group - Customer Assets API from Decisiv — 4 operation(s) for service group - customer assets.
  name: Decisiv Service Group - Customer Assets API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1ServiceGroupCustomerAssets
    intent: List a service group's customer assets
    question: Which vehicles in my service group are still in service?
  - id: getServiceManagementBySrmAccountIdV1ServiceGroupCustomerAssetsById
    intent: Get a customer asset
    question: What are the details of one vehicle in my service group?
  - id: postServiceManagementBySrmAccountIdV1ServiceGroupCustomerAssetsByIdCreateCase
    intent: Create a case on a customer asset
    question: How do I open a service case on a vehicle in my service group?
  - id: getServiceManagementBySrmAccountIdV1ServiceGroupCustomerAssetsByIdServiceHistory
    intent: List a customer asset's service history
    question: What service history has been recorded for a vehicle?
  phrasing_ops: 4
  slug: decisiv-service-group-customer-assets-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Service Group - Customer Contacts API from Decisiv — 2 operation(s) for service group - customer contacts.
  name: Decisiv Service Group - Customer Contacts API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1ServiceGroupCustomersByCustomerIdContacts
    intent: List a customer's contacts
    question: Who are the contacts on a service group customer?
  - id: postServiceManagementBySrmAccountIdV1ServiceGroupCustomersByCustomerIdContacts
    intent: Add a contact to a customer
    question: How do I add a new contact to a service group customer?
  - id: getServiceManagementBySrmAccountIdV1ServiceGroupCustomersByCustomerIdContactsById
    intent: Get a customer contact
    question: What are the details of one contact on a customer?
  - id: patchServiceManagementBySrmAccountIdV1ServiceGroupCustomersByCustomerIdContactsById
    intent: Update a customer contact
    question: How do I change a contact's email on a customer?
  - id: deleteServiceManagementBySrmAccountIdV1ServiceGroupCustomersByCustomerIdContactsById
    intent: Delete a customer contact
    question: How do I remove a contact from a customer?
  phrasing_ops: 5
  slug: decisiv-service-group-customer-contacts-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Service Group - Customers API from Decisiv — 2 operation(s) for service group - customers.
  name: Decisiv Service Group - Customers API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1ServiceGroupCustomers
    intent: List customers in a service group
    question: Which customers are in my service group?
  - id: getServiceManagementBySrmAccountIdV1ServiceGroupCustomersById
    intent: Get a service group customer
    question: What details are stored for one customer in my service group?
  - id: patchServiceManagementBySrmAccountIdV1ServiceGroupCustomersById
    intent: Update a service group customer
    question: How do I update a customer's details in my service group?
  phrasing_ops: 3
  slug: decisiv-service-group-customers-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Service Networks API from Decisiv — 2 operation(s) for service networks.
  name: Decisiv Service Networks API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1ServiceNetworks
    intent: List service networks for an account
    question: Which service networks exist for my account?
  - id: getServiceManagementBySrmAccountIdV1ServiceNetworksById
    intent: Get a service network
    question: What are the details of one service network?
  phrasing_ops: 2
  slug: decisiv-service-networks-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Service Providers API from Decisiv — 4 operation(s) for service providers.
  name: Decisiv Service Providers API
  phrasing_intents:
  - id: listServiceProviders
    intent: List service providers for asset management
    question: Which service providers are available for my asset management account?
  - id: getServiceProvider
    intent: Get an asset management service provider
    question: What details are available for one asset management service provider?
  - id: getServiceManagementBySrmAccountIdV1ServiceProviders
    intent: List service providers for service management
    question: Which service providers are available for my service management account?
  - id: getServiceManagementBySrmAccountIdV1ServiceProvidersById
    intent: Get a service management service provider
    question: What details are available for one service management service provider?
  phrasing_ops: 4
  slug: decisiv-service-providers-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Service Requests API from Decisiv — 3 operation(s) for service requests.
  name: Decisiv Service Requests API
  phrasing_intents:
  - id: listServiceRequests
    intent: List service requests for an account
    question: Which service requests have been raised for my account?
  - id: createServiceRequest
    intent: Create a service request
    question: How do I raise a new service request for an asset?
  - id: getServiceRequest
    intent: Get a service request
    question: What are the details of one service request?
  - id: updateServiceRequest
    intent: Update a service request
    question: How do I change an existing service request?
  - id: cancelServiceRequest
    intent: Cancel a service request
    question: How do I cancel a service request?
  phrasing_ops: 5
  slug: decisiv-service-requests-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Skill Levels API from Decisiv — 2 operation(s) for skill levels.
  name: Decisiv Skill Levels API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SkillLevels
    intent: List skill levels for an account
    question: What skill levels are defined for my service management account?
  - id: getServiceManagementBySrmAccountIdV1SkillLevelsById
    intent: Get one skill level
    question: How do I look up a single skill level by ID?
  phrasing_ops: 2
  slug: decisiv-skill-levels-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Associations API from Decisiv — 2 operation(s) for sublet associations.
  name: Decisiv Sublet Associations API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletAssociations
    intent: List sublet associations between cases
    question: Which cases are sublet to each other in my account?
  - id: postServiceManagementBySrmAccountIdV1SubletAssociations
    intent: Create a sublet association between two cases
    question: How do I link two cases as sublets?
  - id: getServiceManagementBySrmAccountIdV1SubletAssociationsById
    intent: Get a sublet association
    question: What are the details of one sublet association?
  phrasing_ops: 3
  slug: decisiv-sublet-associations-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Case Participants API from Decisiv — 2 operation(s) for sublet case participants.
  name: Decisiv Sublet Case Participants API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseIdParticipants
    intent: List participants on a sublet case
    question: Who are the participants on a sublet case?
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseIdParticipantsById
    intent: Get one participant on a sublet case
    question: What are the details of a single participant on a sublet case?
  phrasing_ops: 2
  slug: decisiv-sublet-case-participants-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Case Recipients API from Decisiv — 2 operation(s) for sublet case recipients.
  name: Decisiv Sublet Case Recipients API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseIdParticipantsByParticipantIdRecipients
    intent: List recipients on a sublet case participant
    question: Who are the recipients on a sublet case participant?
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseIdParticipantsByParticipantIdRecipientsById
    intent: Get one recipient on a sublet participant
    question: What are the details of a specific recipient on a sublet participant?
  phrasing_ops: 2
  slug: decisiv-sublet-case-recipients-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Cases API from Decisiv — 2 operation(s) for sublet cases.
  name: Decisiv Sublet Cases API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletCases
    intent: List sublet cases
    question: Which sublet cases have been opened for a given RO number?
  - id: getServiceManagementBySrmAccountIdV1SubletCasesById
    intent: Get a sublet case
    question: How do I see the details of one sublet case?
  phrasing_ops: 2
  slug: decisiv-sublet-cases-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Cases Attachments API from Decisiv — 2 operation(s) for sublet cases attachments.
  name: Decisiv Sublet Cases Attachments API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseUuidAttachments
    intent: List attachments on a sublet case
    question: What documents are attached to a sublet case?
  - id: postServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseUuidAttachments
    intent: Attach a file to a sublet case
    question: How do I upload a document to a sublet case?
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseUuidAttachmentsById
    intent: Get one attachment on a sublet case
    question: Can I fetch a single attachment on a sublet case?
  phrasing_ops: 3
  slug: decisiv-sublet-cases-attachments-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Cases Line Items API from Decisiv — 1 operation(s) for sublet cases line items.
  name: Decisiv Sublet Cases Line Items API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseUuidLineItems
    intent: List sublet case line items
    question: Which line items make up a sublet case?
  phrasing_ops: 1
  slug: decisiv-sublet-cases-line-items-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Cases Notes API from Decisiv — 2 operation(s) for sublet cases notes.
  name: Decisiv Sublet Cases Notes API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseUuidNotes
    intent: List notes on a sublet case
    question: What notes have been recorded on a sublet case?
  - id: postServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseUuidNotes
    intent: Add a note to a sublet case
    question: How do I record a note on a sublet case?
  - id: getServiceManagementBySrmAccountIdV1SubletCasesBySubletCaseUuidNotesById
    intent: Get one note on a sublet case
    question: What does a specific note on a sublet case say?
  phrasing_ops: 3
  slug: decisiv-sublet-cases-notes-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Sublet Requests API from Decisiv — 3 operation(s) for sublet requests.
  name: Decisiv Sublet Requests API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1SubletRequests
    intent: List sublet requests
    question: Which sublet requests have been submitted for a case?
  - id: postServiceManagementBySrmAccountIdV1SubletRequests
    intent: Submit a sublet request
    question: How do I request that a sublet be granted for an asset?
  - id: getServiceManagementBySrmAccountIdV1SubletRequestsById
    intent: Get a sublet request
    question: What are the details of one sublet request?
  - id: putServiceManagementBySrmAccountIdV1SubletRequestsById
    intent: Update a sublet request
    question: Can I change the details of a sublet request after it's submitted?
  - id: postServiceManagementBySrmAccountIdV1SubletRequestsByIdCancel
    intent: Cancel a sublet request
    question: How do I cancel a sublet request that hasn't been processed yet?
  phrasing_ops: 5
  slug: decisiv-sublet-requests-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Time Tasks API from Decisiv — 2 operation(s) for time tasks.
  name: Decisiv Time Tasks API
  phrasing_intents:
  - id: getServiceManagementBySrmAccountIdV1TimeTasks
    intent: List time tasks on an account
    question: Which time tasks have been logged on my account?
  - id: postServiceManagementBySrmAccountIdV1TimeTasks
    intent: Create a time task
    question: How do I log a time task for a repair job?
  - id: getServiceManagementBySrmAccountIdV1TimeTasksById
    intent: Get a time task
    question: What are the details of one time task?
  - id: patchServiceManagementBySrmAccountIdV1TimeTasksById
    intent: Update a time task
    question: Can I edit an existing time task?
  - id: deleteServiceManagementBySrmAccountIdV1TimeTasksById
    intent: Delete a time task
    question: How do I delete a time task I logged by mistake?
  phrasing_ops: 5
  slug: decisiv-time-tasks-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The VMRS API from Decisiv — 18 operation(s) for vmrs.
  name: Decisiv VMRS API
  phrasing_intents:
  - id: listVmrsAssetTypes
    intent: List VMRS equipment category codes
    question: What VMRS equipment category codes can I use for an asset?
  - id: listVmrsReasonsForRepair
    intent: List VMRS reasons for repair
    question: What VMRS reasons for repair can I record on a repair case?
  - id: listVmrsRepairPriorities
    intent: List VMRS repair priority codes
    question: What VMRS repair priority codes can I set on a repair case?
  - id: listVmrsRepairSites
    intent: List VMRS repair site codes
    question: What VMRS repair site codes can I use for a repair location?
  - id: listVmrsComponents
    intent: List VMRS component codes
    question: What VMRS component codes can I use when describing a failed part?
  - id: listVmrsOperatorReports
    intent: List VMRS operator condition report codes
    question: What VMRS operator condition report codes can I use on an estimate?
  - id: listVmrsPositions
    intent: List VMRS position codes
    question: What VMRS position codes can I use when describing where a part failed?
  - id: listVmrsWorkAccomplished
    intent: List VMRS work accomplished codes
    question: What VMRS work accomplished codes can I record on a repair?
  phrasing_ops: 18
  slug: decisiv-vmrs-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Webhooks API from Decisiv — 3 operation(s) for webhooks.
  name: Decisiv Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List an account's webhook endpoints
    question: Which webhook endpoints are set up for my account?
  - id: createWebhookByAccountId
    intent: Create a webhook endpoint for an account
    question: How do I register a new webhook endpoint for an account?
  - id: getWebhooksById
    intent: Get one webhook endpoint
    question: What URL and events does a specific webhook endpoint cover?
  - id: updateWebhookbyId
    intent: Update a webhook endpoint
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhooksbyId
    intent: Delete a webhook endpoint
    question: How do I remove a webhook endpoint from an account?
  - id: refreshSigningKeyWebhooksbyId
    intent: Rotate a webhook's signing key
    question: How do I rotate the signing key of a webhook?
  phrasing_ops: 6
  slug: decisiv-webhooks-api
- baseURL: https://srm-api.decisivapps.com
  baseurl_source: declared
  description: The Webhooks Events API from Decisiv — 1 operation(s) for webhooks events.
  name: Decisiv Webhooks Events API
  phrasing_intents:
  - id: getWebhooksEventsbyAccountId
    intent: List webhook events for an account
    question: Which webhook events are available for an account I can subscribe to?
  phrasing_ops: 1
  slug: decisiv-webhooks-events-api
artifact_total: 90
asyncapis:
- description: ''
  name: Decisiv Srm Gateway Webhooks
  slug: decisiv-srm-gateway-webhooks
collections:
- collection_type: open
  name: Account Management
  slug: open-decisiv-account-management
- collection_type: open
  name: Asset Management
  slug: open-decisiv-asset-management
- collection_type: open
  name: Global Assets API
  slug: open-decisiv-global-assets
- collection_type: open
  name: Service Management
  slug: open-decisiv-service-management
- collection_type: open
  name: Service Provider API
  slug: open-decisiv-service-provider
- collection_type: open
  name: Telematics
  slug: open-decisiv-telematics
common:
- group: other
  href: https://artifacts.apis.io/decisiv/capabilities/decisiv-capability-edges.yml
  title: Decisiv Business Capability Map
  type: CapabilityMap
  url: capabilities/decisiv-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/decisiv/overlays/decisiv-account-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decisiv-account-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/decisiv/overlays/decisiv-asset-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decisiv-asset-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/decisiv/overlays/decisiv-service-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decisiv-service-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/decisiv/overlays/decisiv-telematics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decisiv-telematics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/decisiv/overlays/decisiv-global-assets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decisiv-global-assets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/decisiv/overlays/decisiv-service-provider-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decisiv-service-provider-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/decisiv/agentic-access/decisiv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decisiv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/decisiv/security/decisiv-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/decisiv-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.decisiv.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.decisiv.net/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.decisiv.net/
- group: docs
  title: ''
  type: APIReference
  url: https://srm-api.decisivapps.com/api-docs/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://www.decisivmarketplace.com/solutions-center/
- group: operate
  title: ''
  type: Support
  url: https://www.decisiv.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.decisiv.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Decisiv
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.decisiv.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.decisiv.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://www.decisivmarketplace.com/product/srm-gateway-for-partners/
- group: start
  title: ''
  type: Login
  url: https://login.decisiv.net/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.decisiv.com/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.decisiv.com/trust-center/
- group: other
  title: ''
  type: Marketplace
  url: https://www.decisivmarketplace.com/solutions-center/
- group: auth
  href: https://artifacts.apis.io/decisiv/authentication/decisiv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decisiv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/decisiv/scopes/decisiv-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/decisiv-scopes.yml
- group: design
  href: https://artifacts.apis.io/decisiv/conventions/decisiv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decisiv-conventions.yml
- group: design
  href: https://artifacts.apis.io/decisiv/conventions/decisiv-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/decisiv-conventions.yml
- group: design
  href: https://artifacts.apis.io/decisiv/errors/decisiv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/decisiv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/decisiv/errors/decisiv-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/decisiv-error-codes.yml
- group: design
  href: https://artifacts.apis.io/decisiv/lifecycle/decisiv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/decisiv-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/decisiv/changelog/decisiv-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/decisiv-changelog.yml
- group: design
  href: https://artifacts.apis.io/decisiv/conformance/decisiv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decisiv-conformance.yml
- group: design
  href: https://artifacts.apis.io/decisiv/data-model/decisiv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decisiv-data-model.yml
- group: design
  href: https://artifacts.apis.io/decisiv/asyncapi/decisiv-srm-gateway-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/decisiv-srm-gateway-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/decisiv/well-known/decisiv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decisiv-well-known.yml
- group: agent
  href: https://artifacts.apis.io/decisiv/llms/decisiv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decisiv-llms.txt
- group: build
  href: https://artifacts.apis.io/decisiv/packages/decisiv-packages.yml
  title: ''
  type: Packages
  url: packages/decisiv-packages.yml
- group: design
  href: https://artifacts.apis.io/decisiv/components/decisiv-components.yml
  title: ''
  type: Components
  url: components/decisiv-components.yml
- group: commercial
  href: https://artifacts.apis.io/decisiv/plans/decisiv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decisiv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/decisiv/rate-limits/decisiv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decisiv-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/decisiv/security/decisiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decisiv-domain-security.yml
- group: start
  href: https://artifacts.apis.io/decisiv/sandbox/decisiv-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/decisiv-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/decisiv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/decisiv/terms/decisiv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/decisiv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/decisiv/privacy/decisiv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/decisiv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/decisiv/compliance/decisiv-compliance.yml
  title: ''
  type: Attestations
  url: compliance/decisiv-compliance.yml
- group: other
  href: https://artifacts.apis.io/decisiv/eligibility/decisiv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/decisiv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/decisiv/ai-preferences/decisiv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/decisiv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/decisiv/data-license/decisiv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/decisiv-data-license.yml
created: '2026-08-12'
description: 'Decisiv is the Reston, Virginia company behind the commercial vehicle industry''s Service Relationship Management (SRM) platform — a cloud service that connects fleets, asset owners, OEMs, dealers, independent service providers and component suppliers around a single service event. The platform orchestrates the whole repair lifecycle: asset registration and VIN-based identification, service requests, case creation, estimates and line items with VMRS coding, parts, labor and additional charges, technician time tasks, notes, attachments, approvals, sublet work between shops, and telematics-driven fault codes and diagnostic readings. Decisiv exposes this through the SRM Gateway APIs — four JSON:API-shaped OpenAPI 3.1 modules (Account Management, Asset Management, Service Management, Telematics) — plus the older Global Assets and Service Provider Swagger 2.0 APIs and the XML Platform API. Access is OAuth 2.0 and provisioned per account; documentation is public but credentials come
  through sales.'
finops:
- has_sources: true
  method: derived
  name: Decisiv Finops
  primary_unit: ''
  service_category: ''
  slug: decisiv-finops
  template: true
image: https://www.decisiv.com/wp-content/uploads/2019/08/cropped-decisiv-favicon-1.png
layout: provider
modified: '2026-08-12'
name: Decisiv
nav: Providers
network: true
overview: 'Decisiv publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 70 APIs, including Account Roles API, Account User Roles API, Account Users API, and 67 more. Tagged areas include Company, Commercial Vehicle, Fleet Management, Service Relationship Management, and Telematics.


  The Decisiv catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Decisiv''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 43 more developer resources.'
plans:
- name: Decisiv Plans Pricing
  plan_count: 0
  slug: decisiv-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Decisiv Rate Limits
  slug: decisiv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Decisiv API Rules
  rule_count: 76
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 21
  slug: decisiv-rules
scopes:
- name: Decisiv Scopes
  scope_count: 5
  slug: decisiv-scopes
  summary_line: 5 scopes · authorizationCode/password
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.31
  coverage:
    artifact_dirs: 43
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 55.2
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 94.2
      derived: 0
      marker_coverage: 71.0
      total: 69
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
    score: 22.2
screenshot: https://apis.io/screenshots/decisiv/decisiv-2026-08-17T080849.png
security:
- kind: authentication
  name: Decisiv Authentication
  slug: decisiv-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Decisiv Domain Security
  slug: decisiv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Decisiv Trust Center
  slug: decisiv-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 4
skills:
- name: Request service on a fleet asset and respond to the estimate
  slug: decisiv-fleet-request-service
  url: https://artifacts.apis.io/decisiv/skills/decisiv-fleet-request-service.md
- name: Open a service case for a customer asset and build the repair order
  slug: decisiv-service-provider-open-and-bill-a-case
  url: https://artifacts.apis.io/decisiv/skills/decisiv-service-provider-open-and-bill-a-case.md
- name: Subscribe to Decisiv SRM webhook events
  slug: decisiv-subscribe-to-service-events
  url: https://artifacts.apis.io/decisiv/skills/decisiv-subscribe-to-service-events.md
- name: Push a telematics fault into SRM and turn it into service
  slug: decisiv-telematics-fault-to-service
  url: https://artifacts.apis.io/decisiv/skills/decisiv-telematics-fault-to-service.md
slug: decisiv
tags:
- Company
- Commercial Vehicle
- Fleet Management
- Service Relationship Management
- Telematics
- Asset Management
- Maintenance and Repair
- Heavy Duty Trucking
- Transportation
- Dealer Management
- JSON:API
- Webhook
website: https://www.decisiv.com/
---
