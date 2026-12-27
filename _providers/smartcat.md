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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 1
  name: Smartcat Agentic Access
  operation_count: 176
  slug: smartcat-agentic-access
  summary_line: 176 operations · 96 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Account API from Smartcat — 2 operation(s) for account.
  name: Smartcat Account API
  phrasing_intents:
  - id: getApiIntegrationV1Account
    intent: Get my account details
    question: What are the details of my Smartcat account?
  - id: getApiIntegrationV1AccountMtengines
    intent: List MT engines available to my account
    question: Which machine translation engines can my account use?
  phrasing_ops: 2
  slug: smartcat-account-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The AssignmentTemplates API from Smartcat — 2 operation(s) for assignmenttemplates.
  name: Smartcat AssignmentTemplates API
  phrasing_intents:
  - id: getApiIntegrationV1AssignmentTemplatesProjectByProjectId
    intent: List assignment templates for a project
    question: Which assignment templates are available for a project?
  - id: postApiIntegrationV1AssignmentTemplatesByAssignmentTemplateIdProjectByProjectId
    intent: Apply an assignment template to a project
    question: How do I apply a template to a project?
  phrasing_ops: 2
  slug: smartcat-assignmenttemplates-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Audit API from Smartcat — 1 operation(s) for audit.
  name: Smartcat Audit API
  phrasing_intents:
  - id: getApiIntegrationV1AuditLogs
    intent: List audit log entries
    question: Who changed what in the integration over a date range?
  phrasing_ops: 1
  slug: smartcat-audit-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Callback API from Smartcat — 2 operation(s) for callback.
  name: Smartcat Callback API
  phrasing_intents:
  - id: getApiIntegrationV1Callback
    intent: Get the notifications callback URL
    question: Where is my account's webhook URL for notifications?
  - id: postApiIntegrationV1Callback
    intent: Set or update the notifications callback URL
    question: How do I change the URL that receives my notifications?
  - id: deleteApiIntegrationV1Callback
    intent: Remove the notifications callback URL
    question: How do I stop notifications from being sent to a URL?
  - id: getApiIntegrationV1CallbackLastErrors
    intent: List recent notification delivery errors
    question: Why haven't my notifications been delivered?
  phrasing_ops: 4
  slug: smartcat-callback-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Client API from Smartcat — 5 operation(s) for client.
  name: Smartcat Client API
  phrasing_intents:
  - id: postApiIntegrationV1ClientCreate
    intent: Create a new client
    question: How do I add a new client to Smartcat and get its ID?
  - id: putApiIntegrationV1ClientByClientIdSet
    intent: Set a net rate for a client
    question: How do I apply a net rate to an existing client?
  - id: putApiIntegrationV1ClientByClientIdContact
    intent: Set a client's contact details
    question: How do I set the email and phone for a client?
  - id: putApiIntegrationV2ClientByClientId
    intent: Update a client's details
    question: How do I change a client's name or VAT number?
  - id: getApiIntegrationV2ClientByClientId
    intent: Get a client's account details
    question: What account information is stored for a client?
  - id: getApiIntegrationV1ClientByClientId
    intent: Get a client's account details (v1)
    question: What does the v1 API return for a client's account?
  phrasing_ops: 6
  slug: smartcat-client-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The ClientIndustry API from Smartcat — 3 operation(s) for clientindustry.
  name: Smartcat ClientIndustry API
  phrasing_intents:
  - id: getApiIntegrationV1ClientIndustryById
    intent: Get a client industry directory entry
    question: How do I look up one client industry by ID?
  - id: putApiIntegrationV1ClientIndustryById
    intent: Rename a client industry directory entry
    question: Can I change the name of an industry directory entry?
  - id: deleteApiIntegrationV1ClientIndustryById
    intent: Delete a client industry directory entry
    question: How do I remove an industry from the directory?
  - id: getApiIntegrationV1ClientIndustry
    intent: List client industry directory entries
    question: What industries are available in the directory?
  - id: postApiIntegrationV1ClientIndustryByName
    intent: Add a client industry directory entry
    question: How do I add a new industry to the directory?
  phrasing_ops: 5
  slug: smartcat-clientindustry-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Directories API from Smartcat — 2 operation(s) for directories.
  name: Smartcat Directories API
  phrasing_intents:
  - id: getApiIntegrationV2Directory
    intent: Look up a directory by type
    question: How do I fetch a directory of a given type?
  - id: getApiIntegrationV1DirectoryFormats
    intent: List parsing formats supported by the account
    question: Which parsing formats does my account support?
  phrasing_ops: 2
  slug: smartcat-directories-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Document API from Smartcat — 16 operation(s) for document.
  name: Smartcat Document API
  phrasing_intents:
  - id: getApiIntegrationV1Document
    intent: Get a document's details
    question: How do I look up the details of a document in a project?
  - id: deleteApiIntegrationV1Document
    intent: Delete documents
    question: How do I delete one or several documents from a project?
  - id: getApiIntegrationV1DocumentTranslateStatus
    intent: Check a document's translation status
    question: Has the translation of a document been added yet?
  - id: getApiIntegrationV1DocumentTranslateResult
    intent: Get a document translation import report
    question: What went wrong when I imported a document translation?
  - id: getApiIntegrationV1DocumentStatistics
    intent: Get document translation statistics
    question: How many words in a document were matched exactly?
  - id: postApiIntegrationV1DocumentAssignFreelancers
    intent: Split a document and assign freelancers
    question: How do I divide a document into equal word blocks and assign each to a freelancer?
  - id: postApiIntegrationV1DocumentAssignVendors
    intent: Assign a vendor to a document stage
    question: How do I assign a specific vendor to a document workflow stage?
  - id: postApiIntegrationV1DocumentSetStageUnitCount
    intent: Set the unit count for a workflow stage
    question: How do I set the unit count for a workflow stage of a document in Smartcat?
  phrasing_ops: 17
  slug: smartcat-document-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The DocumentExport API from Smartcat — 2 operation(s) for documentexport.
  name: Smartcat DocumentExport API
  phrasing_intents:
  - id: getApiIntegrationV1DocumentExportByTaskId
    intent: Download an export task's results
    question: How do I download the translated files from an export task?
  - id: postApiIntegrationV1DocumentExport
    intent: Request an export of translated documents
    question: How do I export the translated segments of specific documents?
  phrasing_ops: 2
  slug: smartcat-documentexport-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The FileDisassemblingAlgorithmPresets API from Smartcat — 2 operation(s) for filedisassemblingalgorithmpresets.
  name: Smartcat FileDisassemblingAlgorithmPresets API
  phrasing_intents:
  - id: getApiIntegrationV1FileDisassemblingAlgorithmPresetsById
    intent: Get a file disassembling algorithm preset
    question: What algorithm settings does a particular disassembling preset use?
  - id: putApiIntegrationV1FileDisassemblingAlgorithmPresetsById
    intent: Update a file disassembling algorithm preset
    question: How do I change the algorithm or settings of an existing disassembling preset?
  - id: deleteApiIntegrationV1FileDisassemblingAlgorithmPresetsById
    intent: Delete a file disassembling algorithm preset
    question: How do I remove a disassembling preset I no longer use?
  - id: getApiIntegrationV1FileDisassemblingAlgorithmPresets
    intent: List file disassembling algorithm presets
    question: Which file disassembling presets are available on my account?
  - id: postApiIntegrationV1FileDisassemblingAlgorithmPresets
    intent: Create a file disassembling algorithm preset
    question: How do I save a custom algorithm for disassembling files?
  phrasing_ops: 5
  slug: smartcat-filedisassemblingalgorithmpresets-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Glossary API from Smartcat — 7 operation(s) for glossary.
  name: Smartcat Glossary API
  phrasing_intents:
  - id: getApiIntegrationV1Glossaries
    intent: List glossaries in the account
    question: Which glossaries exist in my Smartcat account?
  - id: getApiIntegrationV1GlossariesDefault
    intent: Get the default glossary
    question: What is the default glossary in my account?
  - id: postApiIntegrationV1GlossaryImport
    intent: Import glossary concepts from a file
    question: How do I load a glossary file into a glossary?
  - id: getApiIntegrationV1GlossaryImportTaskStateByTaskId
    intent: Check a glossary import task
    question: Has my glossary import finished?
  - id: postApiIntegrationV1GlossaryExport
    intent: Export a glossary
    question: How do I export all concepts from a glossary?
  - id: getApiIntegrationV1GlossaryExportPendingTasks
    intent: List pending glossary exports
    question: Which glossary exports are still waiting?
  - id: getApiIntegrationV1GlossaryExportByTaskId
    intent: Download a glossary export
    question: How do I download the file from a finished glossary export?
  phrasing_ops: 7
  slug: smartcat-glossary-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Invoice API from Smartcat — 9 operation(s) for invoice.
  name: Smartcat Invoice API
  phrasing_intents:
  - id: postApiIntegrationV1InvoiceJob
    intent: Create a payment to a freelancer
    question: How do I pay a linguist for a job?
  - id: postApiIntegrationV2InvoiceJob
    intent: Create a payment to a vendor
    question: How do I pay a vendor for a service?
  - id: postApiIntegrationV1InvoiceJobs
    intent: Create several freelancer payments at once
    question: Can I create payments for many freelancers in one request?
  - id: postApiIntegrationV2InvoiceJobs
    intent: Create several vendor payments at once
    question: Can I bulk-create payments to vendors?
  - id: getApiIntegrationV1InvoiceJobList
    intent: Get freelancer payments by external ID
    question: How do I look up freelancer payments by external number?
  - id: getApiIntegrationV2InvoiceJobListByExternalId
    intent: Get vendor payments by external ID
    question: How do I fetch vendor payments by external number?
  - id: getApiIntegrationV2InvoiceJobListByCreatedDate
    intent: List vendor payments by creation date
    question: Which vendor payments were created between two dates?
  - id: getApiIntegrationV2InvoiceList
    intent: List invoices created in a period
    question: Which invoices were created between two dates?
  phrasing_ops: 9
  slug: smartcat-invoice-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Job API from Smartcat — 2 operation(s) for job.
  name: Smartcat Job API
  phrasing_intents:
  - id: getApiIntegrationV3JobVerifiedForProject
    intent: List verified jobs in a project
    question: Which jobs in a project have been verified?
  - id: getApiIntegrationV3Job
    intent: List all jobs in a project
    question: What jobs are in a project, verified or not?
  phrasing_ops: 2
  slug: smartcat-job-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The LspPrices API from Smartcat — 4 operation(s) for lspprices.
  name: Smartcat LspPrices API
  phrasing_intents:
  - id: deleteApiIntegrationV1LspPricesByPriceId
    intent: Delete an LSP service price
    question: How do I remove a language service price from my LSP pricing?
  - id: getApiIntegrationV2LspPrices
    intent: Get LSP service prices by ID
    question: What is the price of a language service for a given price ID?
  - id: postApiIntegrationV2LspPrices
    intent: Create an LSP service price
    question: How do I add a new price for a language service?
  - id: getApiIntegrationV2LspPricesBatch
    intent: List LSP service prices
    question: Can I page through all language service prices?
  - id: postApiIntegrationV2LspPricesBatch
    intent: Create several LSP service prices at once
    question: How do I bulk add language service prices?
  - id: putApiIntegrationV2LspPricesByPriceId
    intent: Update an LSP service price
    question: How do I change the price of an existing language service?
  phrasing_ops: 6
  slug: smartcat-lspprices-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The LspService API from Smartcat — 4 operation(s) for lspservice.
  name: Smartcat LspService API
  phrasing_intents:
  - id: deleteApiIntegrationV1LspServicesByServiceId
    intent: Delete an LSP service
    question: How do I remove an LSP service from the LSP service directory?
  - id: getApiIntegrationV2LspServices
    intent: Fetch LSP services by ID
    question: Can I look up several LSP services by their IDs?
  - id: postApiIntegrationV2LspServices
    intent: Create an LSP service
    question: How do I add a new language service to the LSP service directory?
  - id: getApiIntegrationV2LspServicesBatch
    intent: List LSP services
    question: Can I page through the LSP service directory in batches?
  - id: postApiIntegrationV2LspServicesBatch
    intent: Create several LSP services at once
    question: Is there a bulk way to add many LSP services to the directory?
  - id: putApiIntegrationV2LspServicesByServiceId
    intent: Update an LSP service
    question: How do I rename an existing LSP service?
  phrasing_ops: 6
  slug: smartcat-lspservice-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The MyTeam API from Smartcat — 6 operation(s) for myteam.
  name: Smartcat MyTeam API
  phrasing_intents:
  - id: getApiIntegrationV1AccountMyTeamByUserId
    intent: Get a MyTeam member by ID
    question: How do I look up a MyTeam member's profile by user ID?
  - id: deleteApiIntegrationV1AccountMyTeamByUserId
    intent: Remove a MyTeam member
    question: How do I remove an in-house translator from MyTeam?
  - id: getApiIntegrationV1AccountMyTeam
    intent: Find a MyTeam member by external ID
    question: How do I find a MyTeam member using an external system ID?
  - id: postApiIntegrationV1AccountMyTeam
    intent: Add an in-house translator to MyTeam
    question: How do I add an in-house translator to MyTeam?
  - id: postApiIntegrationV1AccountSearchMyTeam
    intent: Search MyTeam linguists
    question: Which MyTeam linguists can translate from English to French?
  - id: postApiIntegrationV1AccountMyTeamByUserIdServicesReplace
    intent: Replace a MyTeam member's services
    question: How do I replace the services a MyTeam member offers?
  - id: putApiIntegrationV1AccountMyTeamByUserIdPhone
    intent: Add a MyTeam member's phone number
    question: How do I add a phone number to a MyTeam member's profile?
  - id: putApiIntegrationV1AccountMyTeamByUserIdComment
    intent: Add a comment to a MyTeam member
    question: How do I leave a comment on a MyTeam member's profile?
  phrasing_ops: 8
  slug: smartcat-myteam-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The PlaceholderFormatApi API from Smartcat — 2 operation(s) for placeholderformatapi.
  name: Smartcat PlaceholderFormatApi API
  phrasing_intents:
  - id: getApiIntegrationV1Placeholders
    intent: List placeholder formats in the account
    question: Which placeholder formats are available in my account?
  - id: putApiIntegrationV1Placeholders
    intent: Save placeholder formats for the account
    question: How do I set the placeholder format for my account?
  - id: getApiIntegrationV1PlaceholdersValidate
    intent: Validate a placeholder format
    question: Is my placeholder format valid?
  phrasing_ops: 3
  slug: smartcat-placeholderformatapi-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Project API from Smartcat — 32 operation(s) for project.
  name: Smartcat Project API
  phrasing_intents:
  - id: postApiIntegrationV1Document
    intent: Add a document to a project
    question: How do I upload a file to a Smartcat project?
  - id: getApiIntegrationV1ProjectByProjectId
    intent: Get a project's details
    question: What is the name, deadline and vendor of a project?
  - id: putApiIntegrationV1ProjectByProjectId
    intent: Update a project
    question: How do I change a project's deadline or vendor?
  - id: deleteApiIntegrationV1ProjectByProjectId
    intent: Delete a project
    question: How do I delete a project?
  - id: getApiIntegrationV2ProjectList
    intent: List account projects (v2)
    question: Which projects do I have in my account using the v2 project list?
  - id: getApiIntegrationV1ProjectList
    intent: List account projects (v1)
    question: Which projects exist in my account according to the v1 project list?
  - id: getApiIntegrationV1ProjectByProjectIdStatistics
    intent: Get project statistics (legacy)
    question: What did the legacy v1 project statistics endpoint return?
  - id: getApiIntegrationV2ProjectByProjectIdStatistics
    intent: Get project statistics
    question: What are the word counts and match rates in a project?
  phrasing_ops: 41
  slug: smartcat-project-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The ProjectTask API from Smartcat — 11 operation(s) for projecttask.
  name: Smartcat ProjectTask API
  phrasing_intents:
  - id: getApiIntegrationV1ProjectTaskByProjectIdList
    intent: List tasks in a project
    question: What tasks are in a project?
  - id: getApiIntegrationV1ProjectTaskByProjectIdByProjectTaskId
    intent: Get a task's details
    question: What are the details of one task?
  - id: getApiIntegrationV1ProjectTaskByProjectIdByProjectTaskIdScope
    intent: Get a task's scope of work
    question: What is the scope of work for a task?
  - id: putApiIntegrationV1ProjectTaskByProjectIdByProjectTaskIdSetInvitationStrategyType
    intent: Set how invited suppliers access a task
    question: How do I change who can accept an invitation to a task?
  - id: putApiIntegrationV1ProjectTaskByProjectIdByProjectTaskIdIndividualAssignment
    intent: Assign individual suppliers to a task
    question: How do I assign specific freelancers to a task?
  - id: deleteApiIntegrationV1ProjectTaskByProjectIdByProjectTaskIdIndividualAssignment
    intent: Remove an individual supplier assignment
    question: How do I unassign a freelancer from a task?
  - id: putApiIntegrationV1ProjectTaskByProjectIdByProjectTaskIdVendorAssignment
    intent: Assign a supplier account to a task
    question: How do I assign a vendor account to a task?
  - id: deleteApiIntegrationV1ProjectTaskByProjectIdByProjectTaskIdVendorAssignment
    intent: Remove a supplier account assignment
    question: How do I unassign a vendor account from a task?
  phrasing_ops: 13
  slug: smartcat-projecttask-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Quote API from Smartcat — 9 operation(s) for quote.
  name: Smartcat Quote API
  phrasing_intents:
  - id: getApiIntegrationV1QuoteByProjectId
    intent: Get a project's quote
    question: What is the cost and deadline on a project's quote?
  - id: getApiIntegrationV1QuoteByVendorByProjectId
    intent: Get a vendor's quote for a project
    question: What quote did a vendor submit for my project?
  - id: getApiIntegrationV1QuoteListByProjectIds
    intent: Get quotes for several projects
    question: Can I fetch quotes for a list of projects at once?
  - id: getApiIntegrationV1QuoteList
    intent: List my quotes
    question: Which quotes have I created?
  - id: putApiIntegrationV1QuoteUpdate
    intent: Update a project quote
    question: Can I change the cost or deadline on a quote?
  - id: postApiIntegrationV1QuoteByIdUpload
    intent: Upload a quote details file
    question: Can I upload a file with the quote details?
  - id: postApiIntegrationV1QuoteByIdApprove
    intent: Approve a quote
    question: How do I approve a quote so work can start?
  - id: postApiIntegrationV1QuoteByIdMarkAsPaid
    intent: Mark a quote as paid
    question: Can I mark a quote as paid?
  phrasing_ops: 9
  slug: smartcat-quote-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The SegmentConfirmationStatistics API from Smartcat — 2 operation(s) for segmentconfirmationstatistics.
  name: Smartcat SegmentConfirmationStatistics API
  phrasing_intents:
  - id: getApiIntegrationV1SegmentConfirmationStatisticsByProjectId
    intent: Get segment confirmation stats (v1)
    question: How many segments have been confirmed in a project using the v1 API?
  - id: getApiIntegrationV2SegmentConfirmationStatisticsByProjectId
    intent: Get segment confirmation stats (v2)
    question: How do I get segment confirmation statistics for a project with the v2 API?
  phrasing_ops: 2
  slug: smartcat-segmentconfirmationstatistics-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The SmartTranslation API from Smartcat — 1 operation(s) for smarttranslation.
  name: Smartcat SmartTranslation API
  phrasing_intents:
  - id: postApiIntegrationV1SmartTranslationTranslate
    intent: Translate text with Smart Translation
    question: How do I send text to Smart Translation for translation?
  phrasing_ops: 1
  slug: smartcat-smarttranslation-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Smartwords API from Smartcat — 1 operation(s) for smartwords.
  name: Smartcat Smartwords API
  phrasing_intents:
  - id: getApiIntegrationV1SmartwordsBalance
    intent: Check the workspace's Smartwords balance
    question: How many Smartwords does my workspace have left?
  phrasing_ops: 1
  slug: smartcat-smartwords-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Template API from Smartcat — 1 operation(s) for template.
  name: Smartcat Template API
  phrasing_intents:
  - id: getApiIntegrationV1Template
    intent: List templates in the workspace
    question: What templates are available in my workspace?
  phrasing_ops: 1
  slug: smartcat-template-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The TranslationMemories API from Smartcat — 7 operation(s) for translationmemories.
  name: Smartcat TranslationMemories API
  phrasing_intents:
  - id: getApiIntegrationV1TranslationmemoryByTmId
    intent: Get a translation memory
    question: How do I look up the details of one translation memory?
  - id: postApiIntegrationV1TranslationmemoryByTmId
    intent: Import TMX files into a translation memory
    question: How do I load a TMX file into an existing translation memory?
  - id: deleteApiIntegrationV1TranslationmemoryByTmId
    intent: Delete a translation memory
    question: How do I delete a translation memory?
  - id: getApiIntegrationV1Translationmemory
    intent: List translation memories
    question: Which translation memories exist for my account?
  - id: postApiIntegrationV1Translationmemory
    intent: Create an empty translation memory
    question: How do I create a blank translation memory?
  - id: getApiIntegrationV1TranslationmemoryTask
    intent: List TMX import tasks
    question: What translation memory import tasks are in progress?
  - id: getApiIntegrationV1TranslationmemoryByTmIdFile
    intent: Export a translation memory as TMX
    question: How do I export a translation memory to TMX?
  - id: postApiIntegrationV1TranslationmemoryMatches
    intent: Find matches in a translation memory
    question: How do I find matches in a translation memory for a segment?
  phrasing_ops: 10
  slug: smartcat-translationmemories-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The UserDeletionRequests API from Smartcat — 2 operation(s) for userdeletionrequests.
  name: Smartcat UserDeletionRequests API
  phrasing_intents:
  - id: postApiIntegrationV1UserDeletionRequests
    intent: Request deletion of a user account
    question: How do I request that a user's account be deleted?
  - id: postApiIntegrationV1UserDeletionRequestsConfirm
    intent: Confirm a user deletion request
    question: How do I confirm a user deletion request with the token?
  phrasing_ops: 2
  slug: smartcat-userdeletionrequests-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Vendor API from Smartcat — 2 operation(s) for vendor.
  name: Smartcat Vendor API
  phrasing_intents:
  - id: getApiIntegrationV1VendorList
    intent: List vendors
    question: Which vendors are set up in Smartcat?
  - id: getApiIntegrationV1VendorByVendorAccountId
    intent: Look up a vendor account
    question: As a vendor, how do I look up my own account details?
  phrasing_ops: 2
  slug: smartcat-vendor-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The Custom Fields API from Smartcat — 1 operation(s) for custom fields.
  name: Smartcat Custom Fields API
  phrasing_intents:
  - id: getApiIntegrationV1CustomFields
    intent: List custom fields for the account
    question: What custom fields have been defined for my account?
  phrasing_ops: 1
  slug: smartcat-custom-fields-api
- baseURL: https://smartcat.com/api/integration/v1
  baseurl_source: declared
  description: The File Management API from Smartcat — 4 operation(s) for file management.
  name: Smartcat File Management API
  phrasing_intents:
  - id: getApiIntegrationV1FileManagementFileByPath
    intent: Download a file by path
    question: How do I download a file from storage by its path?
  - id: putApiIntegrationV1FileManagementFileByPath
    intent: Upload a file to a path
    question: How do I upload a single file to a storage path?
  - id: deleteApiIntegrationV1FileManagementFileByPath
    intent: Delete a file by path
    question: How do I delete a file from storage by its path?
  - id: putApiIntegrationV1FileManagementFilesByPath
    intent: Upload multiple files to a storage path
    question: How do I upload a batch of several files at once into one storage folder?
  - id: getApiIntegrationV1FileManagementFileInfoByPath
    intent: Get a file's info by path
    question: How do I get the size and metadata of a file by path?
  - id: getApiIntegrationV1FileManagementFileInfoListByPrefix
    intent: List files by path prefix
    question: Which files are stored under a given path prefix?
  phrasing_ops: 6
  slug: smartcat-file-management-api
artifact_total: 69
asyncapis:
- description: ''
  name: Smartcat Callbacks Webhooks
  slug: smartcat-callbacks-webhooks
collections:
- collection_type: open
  name: Smartcat Account API
  slug: open-smartcat-account-api
- collection_type: open
  name: Smartcat Account AssignmentTemplates API
  slug: open-smartcat-assignmenttemplates-api
- collection_type: open
  name: Smartcat Account Audit API
  slug: open-smartcat-audit-api
- collection_type: open
  name: Smartcat Account Callback API
  slug: open-smartcat-callback-api
- collection_type: open
  name: Smartcat Account Client API
  slug: open-smartcat-client-api
- collection_type: open
  name: Smartcat Account ClientIndustry API
  slug: open-smartcat-clientindustry-api
- collection_type: open
  name: Smartcat Account CustomFields API
  slug: open-smartcat-customfields-api
- collection_type: open
  name: Smartcat Account Directories API
  slug: open-smartcat-directories-api
- collection_type: open
  name: Smartcat Account Document API
  slug: open-smartcat-document-api
- collection_type: open
  name: Smartcat Account DocumentExport API
  slug: open-smartcat-documentexport-api
- collection_type: open
  name: Smartcat Account FileDisassemblingAlgorithmPresets API
  slug: open-smartcat-filedisassemblingalgorithmpresets-api
- collection_type: open
  name: Smartcat Account FileManagement API
  slug: open-smartcat-filemanagement-api
- collection_type: open
  name: Smartcat Account Glossary API
  slug: open-smartcat-glossary-api
- collection_type: open
  name: Smartcat Account Invoice API
  slug: open-smartcat-invoice-api
- collection_type: open
  name: Smartcat Account Job API
  slug: open-smartcat-job-api
- collection_type: open
  name: Smartcat Account LspPrices API
  slug: open-smartcat-lspprices-api
- collection_type: open
  name: Smartcat Account LspService API
  slug: open-smartcat-lspservice-api
- collection_type: open
  name: Smartcat Account MyTeam API
  slug: open-smartcat-myteam-api
- collection_type: open
  name: Smartcat Account PlaceholderFormatApi API
  slug: open-smartcat-placeholderformatapi-api
- collection_type: open
  name: Smartcat Account Project API
  slug: open-smartcat-project-api
- collection_type: open
  name: Smartcat Account ProjectTask API
  slug: open-smartcat-projecttask-api
- collection_type: open
  name: Smartcat Account Quote API
  slug: open-smartcat-quote-api
- collection_type: open
  name: Smartcat Account SegmentConfirmationStatistics API
  slug: open-smartcat-segmentconfirmationstatistics-api
- collection_type: open
  name: Smartcat Account SmartTranslation API
  slug: open-smartcat-smarttranslation-api
- collection_type: open
  name: Smartcat Account Smartwords API
  slug: open-smartcat-smartwords-api
- collection_type: open
  name: Smartcat Account Template API
  slug: open-smartcat-template-api
- collection_type: open
  name: Smartcat Account TranslationMemories API
  slug: open-smartcat-translationmemories-api
- collection_type: open
  name: Smartcat Account UserDeletionRequests API
  slug: open-smartcat-userdeletionrequests-api
- collection_type: open
  name: Smartcat Account Vendor API
  slug: open-smartcat-vendor-api
common:
- group: commercial
  href: https://artifacts.apis.io/smartcat/plans/smartcat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartcat-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/smartcat/capabilities/smartcat-capability-edges.yml
  title: Smartcat Business Capability Map
  type: CapabilityMap
  url: capabilities/smartcat-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/smartcat/overlays/smartcat-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smartcat-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/smartcat/agentic-access/smartcat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartcat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartcat/security/smartcat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartcat-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/smartcat/mcp/smartcat-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/smartcat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smartcat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smartcat/conformance/smartcat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartcat-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.smartcat.com/security/
- group: auth
  href: https://artifacts.apis.io/smartcat/security/smartcat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartcat-trust-center.yml
- group: design
  href: https://artifacts.apis.io/smartcat/lifecycle/smartcat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smartcat-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smartcat.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.smartcat.com/changelog/
- group: operate
  href: https://artifacts.apis.io/smartcat/changelog/smartcat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smartcat-changelog.yml
- group: build
  href: https://artifacts.apis.io/smartcat/packages/smartcat-packages.yml
  title: ''
  type: Packages
  url: packages/smartcat-packages.yml
- group: build
  href: https://artifacts.apis.io/smartcat/packages/smartcat-packages.yml
  title: ''
  type: SDKs
  url: packages/smartcat-packages.yml
- group: build
  href: https://artifacts.apis.io/smartcat/cli/smartcat-cli.yml
  title: ''
  type: CLI
  url: cli/smartcat-cli.yml
- group: agent
  href: https://artifacts.apis.io/smartcat/llms/smartcat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartcat-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartcat/well-known/smartcat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartcat-well-known.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.smartcat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.smartcat.com/api-guides/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.smartcat.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.smartcat.com/api-guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartcatai
- group: operate
  title: ''
  type: Support
  url: https://help.smartcat.com/
- group: company
  title: ''
  type: Blog
  url: https://www.smartcat.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://smartcat.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://smartcat.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://smartcat.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartcat.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartcat.com/legal/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://smartcat.com
- group: commercial
  href: https://artifacts.apis.io/smartcat/terms/smartcat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartcat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smartcat/privacy/smartcat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartcat-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/smartcat/deprecation/smartcat-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/smartcat-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/smartcat/compliance/smartcat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smartcat-compliance.yml
- group: other
  href: https://artifacts.apis.io/smartcat/eligibility/smartcat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartcat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/smartcat/ai-preferences/smartcat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/smartcat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/smartcat/data-license/smartcat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartcat-data-license.yml
created: '2026-07-17'
description: Smartcat is an AI-powered translation and localization platform that lets teams translate content instantly and at scale across 280+ languages, combining machine translation, AI agents, human linguist workflows, translation memories, and glossaries. Its integration API (/api/integration/v1) provides programmatic access to projects, documents, translation memories, glossaries, quotes, invoices, vendors, teams, and status callbacks, and is designed as a full-fledged equivalent and extension of the Smartcat web UI. The API spans 176 operations across 27 resource groups, uses HTTP Basic authentication (Account ID + API key), is rate limited to four requests per second, and is served from regional hosts for Europe (smartcat.com), the Americas (us.smartcat.com) and Asia (ea.smartcat.com). The company was surfaced as a portfolio company of Matrix Partners and has been enriched from its public developer surface.
finops:
- has_sources: true
  method: derived
  name: Smartcat Finops
  primary_unit: subscription
  service_category: ''
  slug: smartcat-finops
  template: false
image: https://smartcat.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Smartcat
nav: Providers
network: true
overview: 'Smartcat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Account API, AssignmentTemplates API, Audit API, and 26 more. Tagged areas include Company, Artificial Intelligence, Translation, Localization, and Language.


  The Smartcat catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Smartcat''s developer surface includes changelog, CLI, documentation, API reference, getting-started guide, support, engineering blog, and 32 more developer resources.'
plans:
- name: Smartcat Plans Pricing
  plan_count: 4
  slug: smartcat-plans-pricing
- name: Smartcat Price Estimates
  plan_count: 0
  slug: smartcat-price-estimates
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Smartcat API Rules
  rule_count: 42
  severity_counts:
    error: 28
    hint: 0
    info: 2
    warn: 12
  slug: smartcat-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 62.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.06
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 45.7
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/smartcat/smartcat-2026-08-17T081929.png
security:
- kind: authentication
  name: Smartcat Authentication
  slug: smartcat-authentication
  summary_line: http-basic · 1 scheme
- kind: domain-security
  name: Smartcat Domain Security
  slug: smartcat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Smartcat Trust Center
  slug: smartcat-trust-center
  summary_line: SOC 1, SOC 2, SOC 3
skill_count: 2
skills:
- name: Receive Smartcat status callbacks
  slug: smartcat-receive-status-callbacks
  url: https://artifacts.apis.io/smartcat/skills/smartcat-receive-status-callbacks.md
- name: Translate a document with Smartcat
  slug: smartcat-translate-a-document
  url: https://artifacts.apis.io/smartcat/skills/smartcat-translate-a-document.md
slug: smartcat
tags:
- Company
- Artificial Intelligence
- Translation
- Localization
- Language
- Machine Translation
- Content
- Translation Management
website: https://smartcat.com
---
