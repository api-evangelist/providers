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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The Admin API from Tradeshift — 11 operation(s) for admin.
  name: Tradeshift Admin API
  phrasing_intents:
  - id: auth_config_api_admin_auth_config_get
    intent: Get the frontend OIDC config
    question: What OIDC values does the admin SPA need to start login?
  - id: admin_me_api_admin_me_get
    intent: Get the current admin user
    question: Who am I logged in as as an admin?
  - id: list_keys_api_admin_keys_get
    intent: List API keys
    question: Which API keys are registered?
  - id: create_key_api_admin_keys_post
    intent: Create an API key
    question: How do I issue a new API key for an agent?
  - id: update_key_api_admin_keys__key_id__patch
    intent: Update an API key's allowed domains
    question: Can I change which domains a key is allowed on?
  - id: deactivate_key_api_admin_keys__key_id__delete
    intent: Deactivate an API key
    question: How do I revoke an agent's API key?
  - id: list_logs_api_admin_logs_get
    intent: List API key usage logs
    question: Which API keys have been used recently?
  - id: list_admin_action_logs_api_admin_action_logs_get
    intent: List admin action audit logs
    question: Who changed API keys or OAuth clients recently?
  phrasing_ops: 16
  slug: tradeshift-admin-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: Manages document validators
  name: Tradeshift Document Validation API
  phrasing_intents:
  - id: put-rest-external-document-validation-validation-validate-document
    intent: Validate a document against its validators
    question: How do I check whether a document matches the validators set up for its type?
  - id: get-rest-external-document-validation-validation-groups-groupid
    intent: Get a validator group
    question: What validators are in a particular validator group?
  - id: put-rest-external-document-validation-validation-groups-groupid
    intent: Create or update a validator group
    question: How do I create a new group of validators for a document type?
  - id: delete-rest-external-document-validation-validation-groups-groupid
    intent: Delete a validator group
    question: How do I permanently remove a validator group?
  - id: get-rest-external-document-validation-validation-groups-groupid-history
    intent: Get a validator group's change history
    question: What changes have been made to a validator group over time?
  - id: get-rest-external-document-validation-validation-groups
    intent: List validator groups
    question: Which validator groups exist for my tenant?
  phrasing_ops: 6
  slug: tradeshift-document-validation-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--accounts-branches API from Tradeshift — 4 operation(s) for dx-category--accounts-branches.
  name: Tradeshift Dx Category Accounts Branches API
  phrasing_intents:
  - id: get-rest-external-account-branches
    intent: List branches of my company
    question: Which branches belong to my company account?
  - id: put-rest-external-account-branches-new
    intent: Create a new company branch
    question: How do I add a new company account as a child of my account?
  - id: get-rest-external-account-branches-companyid
    intent: Get a branch by company ID
    question: What details are stored for one specific branch?
  - id: get-rest-external-account-parent
    intent: Find my parent account
    question: Which account is my current account a branch of?
  phrasing_ops: 4
  slug: tradeshift-dx-category-accounts-branches-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--accounts-company API from Tradeshift — 5 operation(s) for dx-category--accounts-company.
  name: Tradeshift Dx Category Accounts Company API
  phrasing_intents:
  - id: get-rest-external-accesslist-operation-operationid-type-typeid-object-objectid
    intent: Check if a user can access an object
    question: Can I check whether a user has access to a document or conversation?
  - id: get-rest-external-account
    intent: Get the current company account
    question: What company account is the current user accessing?
  - id: put-rest-external-account
    intent: Update the current company account
    question: Can I update the company information for the account I'm currently using?
  - id: get-rest-external-account-info
    intent: Get the company account's information
    question: Which external account is this call for?
  - id: put-rest-external-account-info
    intent: Update the company account's information
    question: How do I update the company account's details?
  - id: get-rest-external-account-companyid
    intent: Get a company account by ID
    question: Can I look up a company account by its company ID?
  - id: put-rest-external-account-companyid
    intent: Update a company account by ID
    question: Can I update the company information for a specific company account?
  - id: get-rest-external-companies-companyaccountid-identifiers
    intent: Get a company's identifiers
    question: What identifiers are associated with a company account?
  phrasing_ops: 9
  slug: tradeshift-dx-category-accounts-company-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--accounts-gli_prefixes API from Tradeshift — 2 operation(s) for dx-category--accounts-gli_prefixes.
  name: Tradeshift Dx Category Accounts Gli Prefixes API
  phrasing_intents:
  - id: get-rest-external-gliprefixes-companyid
    intent: List a company's TSGLI prefixes
    question: Which TSGLI prefixes are set up for a company?
  - id: post-rest-external-gliprefixes-companyid
    intent: Create a TSGLI prefix for a company
    question: How do I add a new TSGLI prefix to a company?
  - id: delete-rest-external-gliprefixes-companyid-prefix
    intent: Delete a TSGLI prefix
    question: How do I remove a TSGLI prefix from a company?
  phrasing_ops: 3
  slug: tradeshift-dx-category-accounts-gli-prefixes-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--accounts-legal_entities API from Tradeshift — 4 operation(s) for dx-category--accounts-legal_entities.
  name: Tradeshift Dx Category Accounts Legal Entities API
  phrasing_intents:
  - id: put-rest-external-legalentities-id
    intent: Create or update a legal entity
    question: How do I create a legal entity for a company?
  - id: put-rest-external-legalentities-id-identifiers-identifier
    intent: Add or update a legal entity identifier
    question: How do I add a VAT number to a legal entity?
  - id: get-rest-external-legalentities-id-locations-search
    intent: Search a legal entity's locations
    question: Which addresses are set up for a legal entity?
  - id: put-rest-external-legalentities-id-locations-locationid
    intent: Create or update a legal entity location
    question: How do I add a billing address to a legal entity?
  phrasing_ops: 4
  slug: tradeshift-dx-category-accounts-legal-entities-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--accounts-taxes API from Tradeshift — 1 operation(s) for dx-category--accounts-taxes.
  name: Tradeshift Dx Category Accounts Taxes API
  phrasing_intents:
  - id: get-rest-external-account-taxes
    intent: List tax categories for a connection
    question: What tax categories are set up for a connection?
  - id: put-rest-external-account-taxes
    intent: Update tax categories
    question: How do I change the tax categories on a connection?
  phrasing_ops: 2
  slug: tradeshift-dx-category-accounts-taxes-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--accounts-validations API from Tradeshift — 8 operation(s) for dx-category--accounts-validations.
  name: Tradeshift Dx Category Accounts Validations API
  phrasing_intents:
  - id: get-rest-external-account-validations
    intent: Get a dynamic validation by external ID
    question: How do I fetch the dynamic validation for an external account?
  - id: put-rest-external-account-validations
    intent: Save a dynamic validation by external ID
    question: How do I create or update a dynamic validation for an external account?
  - id: delete-rest-external-account-validations
    intent: Delete a dynamic validation by external ID
    question: How do I remove a dynamic validation from an external account?
  - id: get-rest-external-account-validations-historydata-historicid
    intent: Get a dynamic validation history file
    question: How do I download the changes file for a dynamic validation history?
  - id: get-rest-external-account-validations-list
    intent: List dynamic validations for an account
    question: Which dynamic validations have been created for my account?
  - id: get-rest-external-account-validations-log
    intent: Get the dynamic validation event log
    question: What events have happened on my dynamic validations recently?
  - id: get-rest-external-account-validations-usedvalues
    intent: Get events for a validation and valueset
    question: Which events used a particular validation and valueset?
  - id: get-rest-external-account-validations-values
    intent: List values registered for a dynamic validation
    question: What values are currently registered for a dynamic validation?
  phrasing_ops: 10
  slug: tradeshift-dx-category-accounts-validations-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--assignments-create API from Tradeshift — 1 operation(s) for dx-category--assignments-create.
  name: Tradeshift Dx Category Assignments Create API
  phrasing_intents:
  - id: post-rest-external-assignments
    intent: Assign a document to users or teams
    question: How do I assign an external document to a user or team?
  phrasing_ops: 1
  slug: tradeshift-dx-category-assignments-create-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--assignments-find API from Tradeshift — 2 operation(s) for dx-category--assignments-find.
  name: Tradeshift Dx Category Assignments Find API
  phrasing_intents:
  - id: get-rest-external-assignments
    intent: List external assignments
    question: Which external assignments are open on a supplier's invoice?
  - id: get-rest-external-assignments-id
    intent: Get an external assignment
    question: Can I fetch one external assignment by id?
  phrasing_ops: 2
  slug: tradeshift-dx-category-assignments-find-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--assignments-logs API from Tradeshift — 2 operation(s) for dx-category--assignments-logs.
  name: Tradeshift Dx Category Assignments Logs API
  phrasing_intents:
  - id: get-rest-external-assignments-id-logs
    intent: Get the logs of one external assignment
    question: What has been logged against a single external assignment?
  - id: get-rest-external-assignments-subjects-subjectid-logs
    intent: List external assignments and their logs for a subject
    question: Can I see all external assignments made on a given document?
  phrasing_ops: 2
  slug: tradeshift-dx-category-assignments-logs-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--assignments-reassign API from Tradeshift — 2 operation(s) for dx-category--assignments-reassign.
  name: Tradeshift Dx Category Assignments Reassign API
  phrasing_intents:
  - id: post-rest-external-assignments-id-reassign-assigneeid
    intent: Reassign one assignment to another user
    question: How do I hand a single assignment over to a different user?
  - id: put-rest-external-assignments-assignees-from_assigneeid-reassignees-to_assigneeid
    intent: Reassign all assignments from one user to another
    question: How do I move every assignment a user has to someone else?
  phrasing_ops: 2
  slug: tradeshift-dx-category-assignments-reassign-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--assignments-update API from Tradeshift — 3 operation(s) for dx-category--assignments-update.
  name: Tradeshift Dx Category Assignments Update API
  phrasing_intents:
  - id: patch-rest-external-assignments-id
    intent: Assign people and tags to an external assignment
    question: How do I assign new people to an external assignment?
  - id: put-rest-external-assignments-id-close
    intent: Close an external assignment
    question: Can I close an external assignment that is still open?
  - id: put-rest-external-assignments-id-comment
    intent: Update an external category assignment comment
    question: Can I change the comment on an external category assignment?
  phrasing_ops: 3
  slug: tradeshift-dx-category-assignments-update-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--bsd-documents API from Tradeshift — 6 operation(s) for dx-category--bsd-documents.
  name: Tradeshift Dx Category Bsd Documents API
  phrasing_intents:
  - id: get-rest-external-suppliermanagement-documents
    intent: List documents staged for suppliers
    question: Which documents has the buyer staged for my supplier?
  - id: post-rest-external-suppliermanagement-documents
    intent: Load a supplier historical document
    question: How do I stage an invoice so a supplier gets it when onboarding?
  - id: get-rest-external-suppliermanagement-documents-externaldocumentid
    intent: Get metadata for one staged document
    question: What metadata is stored for a document I staged?
  - id: put-rest-external-suppliermanagement-documents-externaldocumentid
    intent: Load or override a staged document
    question: How do I replace a document that's already staged?
  - id: delete-rest-external-suppliermanagement-documents-externaldocumentid
    intent: Archive a staged document
    question: How do I permanently remove a document from a supplier's history?
  - id: post-rest-external-suppliermanagement-documents-externaldocumentid-redispatch
    intent: Retry dispatch of a failed document
    question: How do I retry sending a document that failed to dispatch?
  - id: get-rest-external-suppliermanagement-documents-externaldocumentid-content
    intent: Download a staged document's content
    question: Can I download the actual file of a document I staged?
  - id: get-rest-external-suppliermanagement-documents-externaldocumentid-states
    intent: List a document's state changes
    question: What state changes has a document gone through?
  phrasing_ops: 9
  slug: tradeshift-dx-category-bsd-documents-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--document-validation-validate_document API from Tradeshift — 1 operation(s) for dx-category--document-validation-validate_document.
  name: Tradeshift Dx Category Document Validation Validate Document API
  phrasing_intents:
  - id: put-rest-external-document-validation-validation-validate-document
    intent: Validate an external document
    question: How do I check an external document against the validators of the sender and receiver?
  phrasing_ops: 1
  slug: tradeshift-dx-category-document-validation-validate-document-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--document-validation-validators_delete API from Tradeshift — 1 operation(s) for dx-category--document-validation-validators_delete.
  name: Tradeshift Dx Category Document Validation Validators Delete API
  phrasing_intents:
  - id: delete-rest-external-document-validation-validation-groups-groupid
    intent: Delete a document validation group
    question: How do I remove a validator group definition from external document validation?
  phrasing_ops: 1
  slug: tradeshift-dx-category-document-validation-validators-delete-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--document-validation-validators_find_all API from Tradeshift — 1 operation(s) for dx-category--document-validation-validators_find_all.
  name: Tradeshift Dx Category Document Validation Validators Find All API
  phrasing_intents:
  - id: get-rest-external-document-validation-validation-groups
    intent: List document validation groups
    question: Which validators are configured for a given receiver tenant?
  phrasing_ops: 1
  slug: tradeshift-dx-category-document-validation-validators-find-all-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--document-validation-validators_find API from Tradeshift — 1 operation(s) for dx-category--document-validation-validators_find.
  name: Tradeshift Dx Category Document Validation Validators Find API
  phrasing_intents:
  - id: get-rest-external-document-validation-validation-groups-groupid
    intent: Get a document validation group
    question: What does a particular document validation group contain?
  phrasing_ops: 1
  slug: tradeshift-dx-category-document-validation-validators-find-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--document-validation-validators_history API from Tradeshift — 1 operation(s) for dx-category--document-validation-validators_history.
  name: Tradeshift Dx Category Document Validation Validators History API
  phrasing_intents:
  - id: get-rest-external-document-validation-validation-groups-groupid-history
    intent: Get a validator group's change history
    question: What changed in a validator group over time?
  phrasing_ops: 1
  slug: tradeshift-dx-category-document-validation-validators-history-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--document-validation-validators_save API from Tradeshift — 1 operation(s) for dx-category--document-validation-validators_save.
  name: Tradeshift Dx Category Document Validation Validators Save API
  phrasing_intents:
  - id: put-rest-external-document-validation-validation-groups-groupid
    intent: Create or update a validator group
    question: How do I define a new group of document validators?
  phrasing_ops: 1
  slug: tradeshift-dx-category-document-validation-validators-save-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--documents-assignments API from Tradeshift — 9 operation(s) for dx-category--documents-assignments.
  name: Tradeshift Dx Category Documents Assignments API
  phrasing_intents:
  - id: get-rest-external-documents-assignments-companies-companyid-autoassignments
    intent: List a company's auto assignments
    question: Which documents are auto-assigned to a company?
  - id: get-rest-external-documents-assignments-companies-companyid-sparse
    intent: List a company's assignments as sparse data
    question: Can I get a company's assignments with only the fields I need?
  - id: get-rest-external-documents-assignments-groups-groupid-users-userid-autoassign
    intent: Get a user's auto-assignee in a group
    question: Who is set as the auto-assignee for a user in a specific group?
  - id: get-rest-external-documents-assignments-users-userid-autoassign
    intent: Get a user's auto assignment
    question: Which documents does a user auto-assign to someone?
  - id: get-rest-external-documents-assignments-users-userid-autoassign-detail
    intent: Get a user's auto assignment details
    question: What are the details of a user's auto assignment?
  - id: delete-rest-external-documents-assignments-users-userid-autoassign-autoassigneeid
    intent: Delete a user's auto assignment
    question: How do I stop a user from auto-assigning to someone?
  - id: put-rest-external-documents-assignments-users-userid-autoassign-autoassigneeid-delegationtype-delegationtype
    intent: Create a user's auto assignment
    question: How do I auto-assign a user to someone?
  - id: get-rest-external-documents-assignments-users-userid-autoassigners-detail
    intent: Find who auto-assigns to a user
    question: Who has auto-assigned or delegated to a user?
  phrasing_ops: 9
  slug: tradeshift-dx-category-documents-assignments-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--documents-attachments API from Tradeshift — 2 operation(s) for dx-category--documents-attachments.
  name: Tradeshift Dx Category Documents Attachments API
  phrasing_intents:
  - id: get-rest-external-documents-documentid-attachments
    intent: List a document's attachments
    question: Which files are attached to a document?
  - id: put-rest-external-documents-documentid-attachments-name-content
    intent: Attach a file to a document
    question: How do I attach a file to an external document?
  - id: delete-rest-external-documents-documentid-attachments-name-content
    intent: Remove an attachment from a document
    question: How do I remove an outdated attachment from a document?
  phrasing_ops: 3
  slug: tradeshift-dx-category-documents-attachments-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--documents-document API from Tradeshift — 28 operation(s) for dx-category--documents-document.
  name: Tradeshift Dx Category Documents Document API
  phrasing_intents:
  - id: get-rest-external-documents
    intent: List documents for the current user
    question: Which invoices and credit notes has my company sent or received?
  - id: get-rest-external-documents-companies-owningcompanyid-documentid
    intent: Get a document by owning company and id
    question: How do I fetch a document when I only know the owning company's id and the document id?
  - id: get-rest-external-documents-csv
    intent: Export documents as CSV
    question: Can I export my invoices to a CSV file?
  - id: post-rest-external-documents-dispatcher
    intent: Store and dispatch a document
    question: How do I send an invoice to a buyer through the external API?
  - id: get-rest-external-documents-dispatches
    intent: List the latest dispatches
    question: What is the latest dispatch for each of my documents?
  - id: get-rest-external-documents-netamount
    intent: Get net amounts for documents
    question: What is the net amount of each of my invoices?
  - id: put-rest-external-documents-received-documentid
    intent: Import a received document
    question: How do I import an invoice I received outside the platform?
  - id: post-rest-external-documents-validate
    intent: Validate a UBL document against a profile
    question: How do I check a UBL document for profile errors before dispatching it?
  phrasing_ops: 34
  slug: tradeshift-dx-category-documents-document-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--documents-document_files API from Tradeshift — 8 operation(s) for dx-category--documents-document_files.
  name: Tradeshift Dx Category Documents Document Files API
  phrasing_intents:
  - id: get-rest-external-documentfiles
    intent: List files in an external directory
    question: What documents are sitting in an external directory?
  - id: put-rest-external-documentfiles-directory
    intent: Create a directory
    question: How do I create a new empty directory?
  - id: delete-rest-external-documentfiles-directory
    intent: Delete a directory
    question: How do I delete an empty directory?
  - id: post-rest-external-documentfiles-filename-dispatcher
    intent: Send a file to the inferred receiver
    question: How do I send a file to the receiver it was inferred from?
  - id: post-rest-external-documentfiles-filename-dispatcher-van-vanid
    intent: Send a file via a value-added network
    question: How do I send a file through a VAN?
  - id: get-rest-external-documentfiles-filename-errors
    intent: Get dispatch errors for a file
    question: Why did a dispatched file fail validation?
  - id: get-rest-external-documentfiles-filename-file
    intent: Download a file
    question: How do I download a file from a directory?
  - id: delete-rest-external-documentfiles-filename-file
    intent: Delete a file
    question: How do I delete a file?
  phrasing_ops: 10
  slug: tradeshift-dx-category-documents-document-files-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--documents-quotes API from Tradeshift — 1 operation(s) for dx-category--documents-quotes.
  name: Tradeshift Dx Category Documents Quotes API
  phrasing_intents:
  - id: get-rest-external-documents-quotes-template
    intent: Get a quote template
    question: Can I get a blank quote template for a supplier?
  phrasing_ops: 1
  slug: tradeshift-dx-category-documents-quotes-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--documents-receipt_advices API from Tradeshift — 2 operation(s) for dx-category--documents-receipt_advices.
  name: Tradeshift Dx Category Documents Receipt Advices API
  phrasing_intents:
  - id: head-rest-external-documents-receiptadvices-bynumber-number
    intent: Check whether a receipt advice exists
    question: Does a receipt advice with a given business ID already exist?
  - id: get-rest-external-documents-receiptadvices-nextnumber
    intent: Get the next available receipt advice number
    question: What is the next available business ID for a receipt advice?
  phrasing_ops: 2
  slug: tradeshift-dx-category-documents-receipt-advices-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--documents-requisitions API from Tradeshift — 9 operation(s) for dx-category--documents-requisitions.
  name: Tradeshift Dx Category Documents Requisitions API
  phrasing_intents:
  - id: post-rest-external-documents-requisitions-requisitionline
    intent: Create a requisition from a template
    question: How do I create a new requisition from a template with one line?
  - id: get-rest-external-documents-requisitions-requisitionline-template
    intent: Get a requisition line template
    question: What does a blank requisition line template look like?
  - id: put-rest-external-documents-requisitions-create-fromquote
    intent: Create a requisition from a quote
    question: Can I turn a quote into a draft requisition?
  - id: post-rest-external-documents-requisitions-spawn
    intent: Spawn purchase orders from requisitions
    question: How do I turn a requisition into purchase orders?
  - id: get-rest-external-documents-requisitions-template
    intent: Get a requisition template
    question: What does a new purchase requisition look like?
  - id: post-rest-external-documents-requisitions-documentid-requisitionline
    intent: Add one line to a requisition
    question: How do I add a single line to an existing requisition?
  - id: post-rest-external-documents-requisitions-documentid-requisitionlines
    intent: Add lines to a requisition
    question: How do I add several lines to a requisition at once?
  - id: get-rest-external-documents-requisitions-documentid-requisitionlines-lineid
    intent: Get a requisition line
    question: What does one line of a requisition contain?
  phrasing_ops: 11
  slug: tradeshift-dx-category-documents-requisitions-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--network-connection_properties API from Tradeshift — 3 operation(s) for dx-category--network-connection_properties.
  name: Tradeshift Dx Category Network Connection Properties API
  phrasing_intents:
  - id: put-rest-external-network-connections-companies-companyid-properties-propertykey
    intent: Store a property for connections to a company
    question: Can I attach a property value to all connections that point to a company?
  - id: get-rest-external-network-connections-connectionid-properties
    intent: List all properties of a connection
    question: What properties are stored on a given connection?
  - id: put-rest-external-network-connections-connectionid-properties
    intent: Replace all properties of a connection
    question: How do I overwrite every property on a connection?
  - id: post-rest-external-network-connections-connectionid-properties
    intent: Update some properties of a connection
    question: How do I change just a few properties on a connection?
  - id: get-rest-external-network-connections-connectionid-properties-key
    intent: Get one property value of a connection
    question: What value does a connection have for a given property key?
  - id: put-rest-external-network-connections-connectionid-properties-key
    intent: Set a property on a connection
    question: Can I replace a property value on one connection?
  - id: delete-rest-external-network-connections-connectionid-properties-key
    intent: Remove a property from a connection
    question: How do I delete a property from a connection?
  phrasing_ops: 7
  slug: tradeshift-dx-category-network-connection-properties-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--network-connections API from Tradeshift — 4 operation(s) for dx-category--network-connections.
  name: Tradeshift Dx Category Network Connections API
  phrasing_intents:
  - id: get-rest-external-network-connections-connectionid
    intent: Look up an external network connection
    question: What kind of connection is a given external network connection?
  - id: put-rest-external-network-connections-connectionid
    intent: Create or update an external network connection
    question: How do I create a new external connection?
  - id: delete-rest-external-network-connections-connectionid
    intent: Reject and delete an external connection
    question: How do I reject an external connection?
  - id: get-rest-external-network-connections-connectionid-detail
    intent: Get full details of an external connection
    question: What names and identifiers belong to an external connection?
  - id: post-rest-external-network-connections-connectionid-verify
    intent: Approve an unverified external connection
    question: How do I approve an external connection created by another party?
  - id: get-rest-external-network-favorites
    intent: List recently used external connections
    question: Which external connections have I used most recently?
  phrasing_ops: 6
  slug: tradeshift-dx-category-network-connections-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--network-document_profiles API from Tradeshift — 2 operation(s) for dx-category--network-document_profiles.
  name: Tradeshift Dx Category Network Document Profiles API
  phrasing_intents:
  - id: get-rest-external-network-connections-connectionid-documentprofiles-documenttype-inbound
    intent: Get the inbound document profile for a connection
    question: Which document profile applies to incoming documents from a network connection?
  - id: get-rest-external-network-connections-connectionid-documentprofiles-documenttype-outbound
    intent: Get the outbound document profile for a connection
    question: Which document profile applies to outgoing documents to a network connection?
  phrasing_ops: 2
  slug: tradeshift-dx-category-network-document-profiles-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--network-requests API from Tradeshift — 4 operation(s) for dx-category--network-requests.
  name: Tradeshift Dx Category Network Requests API
  phrasing_intents:
  - id: post-rest-external-network-connect-companyid
    intent: Request a network connection with a company
    question: How do I invite a company to my network?
  - id: get-rest-external-network-pending
    intent: List pending network connections
    question: Which network connections are still pending mutual acceptance?
  - id: get-rest-external-network-requests
    intent: List pending network requests
    question: What network requests are waiting on me?
  - id: post-rest-external-network-requests-connectionid-accept
    intent: Accept a pending network request
    question: How do I accept a network request from another company?
  phrasing_ops: 4
  slug: tradeshift-dx-category-network-requests-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--network-search API from Tradeshift — 7 operation(s) for dx-category--network-search.
  name: Tradeshift Dx Category Network Search API
  phrasing_intents:
  - id: get-rest-external-network
    intent: Search the external network
    question: How do I find companies in the Tradeshift network by keyword?
  - id: get-rest-external-network-companies
    intent: List companies in the network
    question: Which companies in the network match a keyword?
  - id: get-rest-external-network-connections
    intent: List my network connections
    question: Who am I connected to in the Tradeshift network?
  - id: get-rest-external-network-connections-accountingsystemid-accountingsystemid
    intent: Find connections to a network by accounting system ID
    question: Which connections exist between TradeShift and a given accounting system ID?
  - id: get-rest-external-network-connections-companies-companyid
    intent: Get my connection to a company
    question: Is there an existing connection to a specific company?
  - id: get-rest-external-network-master-connections
    intent: List my master direct connections
    question: Which of my connections are master direct connections?
  - id: get-rest-external-network-suggest
    intent: Suggest network connections
    question: How do I suggest a new connection to a company by email?
  phrasing_ops: 7
  slug: tradeshift-dx-category-network-search-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--users-accounts API from Tradeshift — 6 operation(s) for dx-category--users-accounts.
  name: Tradeshift Dx Category Users Accounts API
  phrasing_intents:
  - id: get-rest-external-account-info-user
    intent: Get the current user's account info
    question: Which user account is currently accessing the system?
  - id: get-rest-external-account-public-users
    intent: Search visible users across all companies
    question: Can I find a user by name across every company in the network?
  - id: get-rest-external-account-users
    intent: List users in the current account
    question: Who are the users in my own company account?
  - id: get-rest-external-account-users-byemail-email
    intent: Find a user by email
    question: Can I find a user by email address in my company?
  - id: get-rest-external-account-users-userid
    intent: Get a user by ID
    question: Can I fetch a user's account details by their user ID?
  - id: put-rest-external-account-users-userid
    intent: Create or update a user
    question: How do I add a new user to my company account?
  - id: get-rest-external-account-companyid-users
    intent: List users in another company account
    question: Can I list the users in a different company account?
  phrasing_ops: 7
  slug: tradeshift-dx-category-users-accounts-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--users-memberships API from Tradeshift — 9 operation(s) for dx-category--users-memberships.
  name: Tradeshift Dx Category Users Memberships API
  phrasing_intents:
  - id: delete-rest-external-account-members-userid
    intent: Remove a user from the company account
    question: How do I remove a user from my company account?
  - id: put-rest-external-account-users-userid-role
    intent: Replace a user's role in the account
    question: How do I change a user's role in the company account?
  - id: put-rest-external-account-users-userid-state
    intent: Set a user's state
    question: How do I set the state of a user in the account?
  - id: get-rest-external-usergroups
    intent: List user groups
    question: Which user groups does a user have access to?
  - id: get-rest-external-users-userid-branches
    intent: List branches a user belongs to
    question: Which branches is a user a member of?
  - id: get-rest-external-users-userid-current-branches
    intent: List branches from the user's current branch down
    question: Which branches sit under the user's current branch?
  - id: delete-rest-external-users-userid-memberships-groupid
    intent: Remove a user from a group
    question: How do I remove a user from a security group?
  - id: put-rest-external-users-userid-overridingcompanyaccountid
    intent: Set a user's home company environment
    question: How do I make a user see a different company when they log in?
  phrasing_ops: 9
  slug: tradeshift-dx-category-users-memberships-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The dx-category--users-profile_images API from Tradeshift — 1 operation(s) for dx-category--users-profile_images.
  name: Tradeshift Dx Category Users Profile Images API
  phrasing_intents:
  - id: get-rest-external-account-users-userid-images-name
    intent: Get a user's profile image
    question: How do I download a user's profile photo?
  - id: put-rest-external-account-users-userid-images-name
    intent: Upload a user's profile image
    question: How do I upload a new profile photo for a user?
  - id: delete-rest-external-account-users-userid-images-name
    intent: Remove a user's profile image
    question: How do I remove a user's profile photo?
  phrasing_ops: 3
  slug: tradeshift-dx-category-users-profile-images-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The Health API from Tradeshift — 2 operation(s) for health.
  name: Tradeshift Health API
  phrasing_intents:
  - id: liveness_health_live_get
    intent: Check that the application is running
    question: Is the application up and running right now?
  - id: readiness_health_ready_get
    intent: Check that the application can serve traffic
    question: Is the application ready to accept traffic, including its database?
  phrasing_ops: 2
  slug: tradeshift-health-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The MCP HTTP Bridge & Management API from Tradeshift — 1 operation(s) for mcp http bridge & management.
  name: Tradeshift MCP HTTP Bridge & Management API
  phrasing_intents:
  - id: serve_spa__full_path__get
    intent: Serve the MCP management SPA
    question: How do I open the MCP management interface?
  phrasing_ops: 1
  slug: tradeshift-mcp-http-bridge-management-api
- baseURL: https://api.tradeshift.com/tradeshift
  baseurl_source: declared
  description: The Tools API from Tradeshift — 3 operation(s) for tools.
  name: Tradeshift Tools API
  phrasing_intents:
  - id: list_all_tools_tools_list_get
    intent: List all tools across domains
    question: Which tools are available across all allowed domains?
  - id: list_category_tools__category__tools_list_get
    intent: List tools in a category
    question: What tools exist in a particular category?
  - id: execute_category_tool__category__tools_execute_post
    intent: Run a tool in a category
    question: How do I run a tool within a category?
  phrasing_ops: 3
  slug: tradeshift-tools-api
artifact_total: 103
asyncapis:
- description: ''
  name: Tradeshift Webhooks
  slug: tradeshift-webhooks
collections:
- collection_type: open
  name: MCP HTTP Bridge & Management Admin API
  slug: open-tradeshift-admin-api
- collection_type: open
  name: Tradeshift External Document Validation API
  slug: open-tradeshift-document-validation-api
- collection_type: open
  name: Tradeshift External Dx Category Accounts Branches API
  slug: open-tradeshift-dx-category-accounts-branches-api
- collection_type: open
  name: Tradeshift External Dx Category Accounts Company API
  slug: open-tradeshift-dx-category-accounts-company-api
- collection_type: open
  name: Tradeshift External Dx Category Accounts Gli Prefixes API
  slug: open-tradeshift-dx-category-accounts-gli-prefixes-api
- collection_type: open
  name: Tradeshift External Dx Category Accounts Legal Entities API
  slug: open-tradeshift-dx-category-accounts-legal-entities-api
- collection_type: open
  name: Tradeshift External Dx Category Accounts Taxes API
  slug: open-tradeshift-dx-category-accounts-taxes-api
- collection_type: open
  name: Tradeshift External Dx Category Accounts Validations API
  slug: open-tradeshift-dx-category-accounts-validations-api
- collection_type: open
  name: Tradeshift External Dx Category Assignments Create API
  slug: open-tradeshift-dx-category-assignments-create-api
- collection_type: open
  name: Tradeshift External Dx Category Assignments Find API
  slug: open-tradeshift-dx-category-assignments-find-api
- collection_type: open
  name: Tradeshift External Dx Category Assignments Logs API
  slug: open-tradeshift-dx-category-assignments-logs-api
- collection_type: open
  name: Tradeshift External Dx Category Assignments Reassign API
  slug: open-tradeshift-dx-category-assignments-reassign-api
- collection_type: open
  name: Tradeshift External Dx Category Assignments Update API
  slug: open-tradeshift-dx-category-assignments-update-api
- collection_type: open
  name: Tradeshift External Dx Category Bsd Documents API
  slug: open-tradeshift-dx-category-bsd-documents-api
- collection_type: open
  name: Tradeshift External Dx Category Document Validation Validate Document API
  slug: open-tradeshift-dx-category-document-validation-validate-document-api
- collection_type: open
  name: Tradeshift External Dx Category Document Validation Validators Delete API
  slug: open-tradeshift-dx-category-document-validation-validators-delete-api
- collection_type: open
  name: Tradeshift External Dx Category Document Validation Validators Find All API
  slug: open-tradeshift-dx-category-document-validation-validators-find-all-api
- collection_type: open
  name: Tradeshift External Dx Category Document Validation Validators Find API
  slug: open-tradeshift-dx-category-document-validation-validators-find-api
- collection_type: open
  name: Tradeshift External Dx Category Document Validation Validators History API
  slug: open-tradeshift-dx-category-document-validation-validators-history-api
- collection_type: open
  name: Tradeshift External Dx Category Document Validation Validators Save API
  slug: open-tradeshift-dx-category-document-validation-validators-save-api
- collection_type: open
  name: Tradeshift External Dx Category Documents Assignments API
  slug: open-tradeshift-dx-category-documents-assignments-api
- collection_type: open
  name: Tradeshift External Dx Category Documents Attachments API
  slug: open-tradeshift-dx-category-documents-attachments-api
- collection_type: open
  name: Tradeshift External Dx Category Documents Document API
  slug: open-tradeshift-dx-category-documents-document-api
- collection_type: open
  name: Tradeshift External Dx Category Documents Document Files API
  slug: open-tradeshift-dx-category-documents-document-files-api
- collection_type: open
  name: Tradeshift External Dx Category Documents Quotes API
  slug: open-tradeshift-dx-category-documents-quotes-api
- collection_type: open
  name: Tradeshift External Dx Category Documents Receipt Advices API
  slug: open-tradeshift-dx-category-documents-receipt-advices-api
- collection_type: open
  name: Tradeshift External Dx Category Documents Requisitions API
  slug: open-tradeshift-dx-category-documents-requisitions-api
- collection_type: open
  name: Tradeshift External Dx Category Network Connection Properties API
  slug: open-tradeshift-dx-category-network-connection-properties-api
- collection_type: open
  name: Tradeshift External Dx Category Network Connections API
  slug: open-tradeshift-dx-category-network-connections-api
- collection_type: open
  name: Tradeshift External Dx Category Network Document Profiles API
  slug: open-tradeshift-dx-category-network-document-profiles-api
- collection_type: open
  name: Tradeshift External Dx Category Network Requests API
  slug: open-tradeshift-dx-category-network-requests-api
- collection_type: open
  name: Tradeshift External Dx Category Network Search API
  slug: open-tradeshift-dx-category-network-search-api
- collection_type: open
  name: Tradeshift External Dx Category Users Accounts API
  slug: open-tradeshift-dx-category-users-accounts-api
- collection_type: open
  name: Tradeshift External Dx Category Users Memberships API
  slug: open-tradeshift-dx-category-users-memberships-api
- collection_type: open
  name: Tradeshift External Dx Category Users Profile Images API
  slug: open-tradeshift-dx-category-users-profile-images-api
- collection_type: open
  name: Tradeshift External API
  slug: open-tradeshift-external-api
- collection_type: open
  name: MCP HTTP Bridge & Management Health API
  slug: open-tradeshift-health-api
- collection_type: open
  name: MCP HTTP Bridge & Management
  slug: open-tradeshift-mcp-bridge
- collection_type: open
  name: MCP HTTP Bridge & Management API
  slug: open-tradeshift-mcp-http-bridge-management-api
- collection_type: open
  name: MCP HTTP Bridge & Management Tools API
  slug: open-tradeshift-tools-api
common:
- group: commercial
  href: https://artifacts.apis.io/tradeshift/plans/tradeshift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradeshift-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tradeshift/capabilities/tradeshift-capability-edges.yml
  title: Tradeshift Business Capability Map
  type: CapabilityMap
  url: capabilities/tradeshift-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/tradeshift/security/tradeshift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tradeshift-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tradeshift/security/tradeshift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tradeshift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tradeshift/security/tradeshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradeshift.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tradeshift.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tradeshift.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tradeshift.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tradeshift.com/docs/guides/get-started
- group: operate
  title: ''
  type: Support
  url: https://support.tradeshift.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.tradeshift.com/knowledgebase
- group: company
  title: ''
  type: Blog
  url: https://tradeshift.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://tradeshift.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tradeshift
- group: commercial
  title: ''
  type: Pricing
  url: https://tradeshift.com/seller-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://go.tradeshift.com/register
- group: start
  title: ''
  type: Login
  url: https://go.tradeshift.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradeshift.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradeshift.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tradeshift.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.tradeshift.com/docs/deprecation-process
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.tradeshift.com/announcements/
- group: auth
  title: ''
  type: Security
  url: https://tradeshift.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://tradeshift.com/security/
- group: design
  href: https://artifacts.apis.io/tradeshift/conventions/tradeshift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tradeshift-conventions.yml
- group: build
  href: https://artifacts.apis.io/tradeshift/packages/tradeshift-packages.yml
  title: ''
  type: SDKs
  url: packages/tradeshift-packages.yml
- group: build
  href: https://artifacts.apis.io/tradeshift/packages/tradeshift-packages.yml
  title: ''
  type: Packages
  url: packages/tradeshift-packages.yml
- group: design
  href: https://artifacts.apis.io/tradeshift/components/tradeshift-components.yml
  title: ''
  type: Components
  url: components/tradeshift-components.yml
- group: agent
  href: https://artifacts.apis.io/tradeshift/mcp/tradeshift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradeshift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tradeshift/llms/tradeshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradeshift-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradeshift/well-known/tradeshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradeshift-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tradeshift/authentication/tradeshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradeshift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradeshift/scopes/tradeshift-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tradeshift-scopes.yml
- group: design
  href: https://artifacts.apis.io/tradeshift/conventions/tradeshift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tradeshift-conventions.yml
- group: design
  href: https://artifacts.apis.io/tradeshift/lifecycle/tradeshift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradeshift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tradeshift/conformance/tradeshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradeshift-conformance.yml
- group: design
  href: https://artifacts.apis.io/tradeshift/errors/tradeshift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradeshift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradeshift/data-model/tradeshift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradeshift-data-model.yml
- group: design
  href: https://artifacts.apis.io/tradeshift/asyncapi/tradeshift-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tradeshift-webhooks.yml
- group: start
  href: https://artifacts.apis.io/tradeshift/sandbox/tradeshift-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tradeshift-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/tradeshift/changelog/tradeshift-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tradeshift-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tradeshift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/tradeshift/mcp/tradeshift-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tradeshift-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/tradeshift/json-schema/_index.yml
  title: ''
  type: JSONSchema
  url: json-schema/_index.yml
- group: other
  href: https://artifacts.apis.io/tradeshift/overlays/tradeshift-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tradeshift-external-api-overlay.yaml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Tradeshift
- group: commercial
  href: https://artifacts.apis.io/tradeshift/terms/tradeshift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradeshift-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/tradeshift/deprecation/tradeshift-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/tradeshift-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/tradeshift/compliance/tradeshift-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tradeshift-compliance.yml
- group: other
  href: https://artifacts.apis.io/tradeshift/eligibility/tradeshift-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradeshift-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tradeshift/data-license/tradeshift-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradeshift-data-license.yml
created: '2026-08-02'
description: Tradeshift is a cloud-based business commerce network for accounts payable automation, e-invoicing compliance, procure-to-pay, supplier management, and B2B marketplace commerce, connecting buyers and sellers across more than 190 countries. The Tradeshift External API is a REST/JSON+XML interface over the same platform its own apps use, covering company accounts and branches, legal entities and tax identifiers, network connections and connection properties, business documents (invoices, orders, credit notes, quotes, requisitions, receipt advices) in the OASIS UBL / TSUBL format, document files and attachments, users and memberships, assignments and workflow, and document validation and clearance for country e-invoicing mandates. Authentication is OAuth (OAuth 1.0a two-legged for account-scoped integrations, OAuth 2.0 three-legged for apps acting on behalf of users), every call carries an X-Tradeshift-TenantId header, and apps can subscribe to platform webhooks for document, network,
  and user events. Tradeshift also runs a production MCP server exposing platform capability to AI agents under the same authentication, RBAC, and audit model as human sessions.
finops:
- has_sources: true
  method: derived
  name: Tradeshift Finops
  primary_unit: transaction
  service_category: ''
  slug: tradeshift-finops
  template: false
image: https://tradeshift.com/wp-content/uploads/2021/01/Logo-symbol-white-on-blue-bg-@10x.png
json_schemas:
- name: json-schema/maindoc/UBL-ApplicationResponse-2.1.json
  property_count: 5
  slug: tradeshift-ubl-applicationresponse-2.1
- name: json-schema/maindoc/UBL-CreditNote-2.1.json
  property_count: 5
  slug: tradeshift-ubl-creditnote-2.1
- name: json-schema/maindoc/UBL-DespatchAdvice-2.1.json
  property_count: 5
  slug: tradeshift-ubl-despatchadvice-2.1
- name: json-schema/maindoc/UBL-Invoice-2.1.json
  property_count: 5
  slug: tradeshift-ubl-invoice-2.1
- name: json-schema/maindoc/UBL-Order-2.1.json
  property_count: 5
  slug: tradeshift-ubl-order-2.1
- name: json-schema/maindoc/UBL-OrderResponse-2.1.json
  property_count: 5
  slug: tradeshift-ubl-orderresponse-2.1
- name: json-schema/maindoc/UBL-Quotation-2.1.json
  property_count: 5
  slug: tradeshift-ubl-quotation-2.1
- name: json-schema/maindoc/UBL-ReceiptAdvice-2.1.json
  property_count: 5
  slug: tradeshift-ubl-receiptadvice-2.1
- name: json-schema/maindoc/UBL-RequestForQuotation-2.1.json
  property_count: 5
  slug: tradeshift-ubl-requestforquotation-2.1
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tradeshift.com.
  name: Tradeshift MCP Server
  slug: tradeshift
modified: '2026-08-02'
name: Tradeshift
nav: Providers
network: true
overview: 'Tradeshift publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Admin API, Document Validation API, Dx Category Accounts Branches API, and 35 more. Tagged areas include E-Invoicing, Accounts Payable, AP Automation, Procure-to-Pay, and Supply Chain.


  The Tradeshift catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tradeshift''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 45 more developer resources.'
plans:
- name: Tradeshift Plans Pricing
  plan_count: 6
  slug: tradeshift-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Tradeshift API Rules
  rule_count: 48
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 11
  slug: tradeshift-rules
scopes:
- name: Tradeshift Scopes
  scope_count: 7
  slug: tradeshift-scopes
  summary_line: 7 scopes · clientCredentials/implicit
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.27
  coverage:
    artifact_dirs: 41
    catalog_earned: 62.5
    catalog_earned_first_party: 18.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 88.3
    contract_governance: 31.8
    contract_quality: 60.5
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.3
  provenance:
    conformance: first-party
    contracts:
      callable: 89.5
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/tradeshift/tradeshift-2026-08-17T082420.png
security:
- kind: authentication
  name: Tradeshift Authentication
  slug: tradeshift-authentication
  summary_line: oauth1/oauth2/apiKey · 4 schemes
- kind: domain-security
  name: Tradeshift Domain Security
  slug: tradeshift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tradeshift Vulnerability Disclosure
  slug: tradeshift-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Tradeshift Trust Center
  slug: tradeshift-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, ISAE 3402 Type II, PCI DSS Level 1, ISO 27001
skill_count: 6
skills:
- name: Connect with a trading partner on Tradeshift
  slug: tradeshift-connect-with-a-trading-partner
  url: https://artifacts.apis.io/tradeshift/skills/tradeshift-connect-with-a-trading-partner.md
- name: Onboard a branch account and its users on Tradeshift
  slug: tradeshift-onboard-a-branch-and-users
  url: https://artifacts.apis.io/tradeshift/skills/tradeshift-onboard-a-branch-and-users.md
- name: Route a document for approval on Tradeshift
  slug: tradeshift-route-a-document-for-approval
  url: https://artifacts.apis.io/tradeshift/skills/tradeshift-route-a-document-for-approval.md
- name: Send an invoice on Tradeshift
  slug: tradeshift-send-an-invoice
  url: https://artifacts.apis.io/tradeshift/skills/tradeshift-send-an-invoice.md
- name: Sync Tradeshift documents into an ERP
  slug: tradeshift-sync-documents-to-an-erp
  url: https://artifacts.apis.io/tradeshift/skills/tradeshift-sync-documents-to-an-erp.md
- name: Validate a document before sending on Tradeshift
  slug: tradeshift-validate-a-document
  url: https://artifacts.apis.io/tradeshift/skills/tradeshift-validate-a-document.md
slug: tradeshift
tags:
- E-Invoicing
- Accounts Payable
- AP Automation
- Procure-to-Pay
- Supply Chain
- B2B Commerce
- Invoicing
- UBL
- Peppol
- E-invoicing-compliance
- Supplier Network
- Business Documents
- Fintech
- MCP
- Agent-Native
- Procurement
website: https://tradeshift.com/
---
