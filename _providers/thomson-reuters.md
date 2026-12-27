---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: most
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
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 633
  human_in_the_loop: 10
  name: Thomson Reuters Agentic Access
  operation_count: 1576
  slug: thomson-reuters-agentic-access
  summary_line: 1576 operations · 633 acting · 10 human-in-the-loop
api_count: 134
apis:
- description: 'Access Westlaw legal research content including case law, statutes, regulations, and secondary sources. Includes SEC Filings API, Dockets API, and Litigation Analytics providing structured legal data '
  name: Thomson Reuters Westlaw API
  slug: westlaw-api
- description: Checkpoint Search API provides access to Thomson Reuters Checkpoint tax and accounting research content including tax regulations, guidance, and analytical tools for tax professionals and accountants.
  name: Thomson Reuters Checkpoint API
  slug: checkpoint-api
- description: Risk and Fraud APIs automate customer onboarding, identity verification, risk assessments, adverse media screening, investigations, and compliance monitoring. Includes tools for KYC, AML, and third-pa
  name: Thomson Reuters Risk and Fraud API
  slug: risk-fraud-api
- baseURL: https://api-apac.onesourcetax.com/trusts/v1/datasets
  baseurl_source: declared
  description: API for managing and accessing trusts datasets, including operations for creation, retrieval, update, and deletion.
  name: Datasets API
  phrasing_intents:
  - id: DataSets_GetDatasetsForApi
    intent: List all datasets
    question: Which datasets are available to me?
  - id: DataSets_PerformDatasetOperationForApi
    intent: Create a dataset
    question: How do I create a new dataset for a year and period?
  - id: DataSets_GetDatasetDetailsById
    intent: Get a dataset's details
    question: What period and entities does a dataset contain?
  - id: DataSets_PerformEditDatasetOperationForApi
    intent: Edit a dataset
    question: How do I rename an existing dataset?
  - id: DataSets_DeleteDataSet
    intent: Delete a dataset
    question: How do I delete a dataset?
  - id: DataSets_GetStatusForDataset
    intent: Check the status of dataset operations
    question: Are all the operations on a dataset finished?
  - id: DataSets_getCalculationandefiledData
    intent: Get e-filing details for calculations
    question: Which calculations were e-filed in a given period?
  - id: DataSets_GetCalculationSheetData
    intent: Export calculation sheet data as JSON
    question: Can I export a calculation's sheet data to JSON?
  phrasing_ops: 27
  slug: datasets-api
- baseURL: https://api-emea.onesourcetax.com/corporate-tax/v1/exports
  baseurl_source: declared
  description: This API provides endpoints for fetch all exports notes and queries.
  name: Exports API
  phrasing_intents:
  - id: Exports_GetUserNotesDetails
    intent: List a user's notes
    question: Which notes have I added to my exports?
  - id: Exports_GetUserQueriesDetails
    intent: List a user's queries
    question: What queries have I saved for my exports?
  - id: Exports_GetCalcCellsSourcFieldDetails
    intent: Get source data for calculation cells
    question: Where do the values in my calculation cells come from?
  phrasing_ops: 3
  slug: exports-api
- baseURL: https://api.onesourcetax.com/income-tax/binders
  baseurl_source: declared
  description: 'This endpoint assigns groups, preparers, reviewers, managers, partners, and time tracking information to tax returns. When using the /locator/v2/assignment endpoint to assign an existing locator to a '
  name: Tax Return Import/Export API
  phrasing_intents:
  - id: taxReturnEventsV1
    intent: Import or export tax returns from a binder
    question: How do I import a tax return file into a binder?
  - id: taxReturnEventsV2
    intent: Import or export tax returns from binders (v2)
    question: Can I import a tax return into a binder using the v2 endpoint?
  - id: getV1YearsByYearTaxReturnStatuses
    intent: Check import/export status of tax returns
    question: Did the tax return import or export for a year complete?
  - id: getV1BindersByBinderIdProcessesByProcessIdTaxReturn
    intent: Download a tax return file
    question: How do I download a tax return as CSV after an export?
  phrasing_ops: 4
  slug: tax-return-import-export-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/companylist-api/v1
  baseurl_source: contract
  description: The Companies API provides access to offices, organizational units and practice groups in the Tracker Company database.
  name: Companies API
  phrasing_intents:
  - id: Companies_Get
    intent: List companies accessible to me
    question: Which companies can I see in TrackerMaster?
  phrasing_ops: 1
  slug: companies-api
- baseURL: https://api-emea.onesourcetax.com/corporate-tax/v1/prints
  baseurl_source: declared
  description: The Prints API provides endpoints for managing print jobs, including generating, downloading, and retrieving the status of prints. It also allows users to fetch print configuration metadata.
  name: Prints API
  phrasing_intents:
  - id: Prints_PrintConfigurationData
    intent: Get print configuration metadata
    question: What sheets, print types and styles can I print?
  - id: Prints_GetUserPrintsDetails
    intent: List my print jobs
    question: Which print jobs have I created?
  - id: Prints_GeneratePrint
    intent: Generate a print job
    question: How do I create a print job with specific calculations?
  - id: Prints_DownloadPdf
    intent: Download generated prints
    question: How do I download a print I already generated?
  - id: Prints_PrintStatus
    intent: Check the status of prints
    question: Is my print job finished?
  phrasing_ops: 5
  slug: prints-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2/reports
  baseurl_source: declared
  description: The Reports API provides endpoints for retrieving a list of available reports, executing reports with specified parameters, and checking the status of report operations. It allows users to interact wi
  name: Reports API
  phrasing_intents:
  - id: Reports_GetReports
    intent: List available reports
    question: Which standard and custom reports can I run?
  - id: Reports_GetReportMetdata
    intent: Get a report's parameters and fields
    question: What parameters does a report need and which fields does it return?
  - id: Reports_GetData
    intent: Queue a report to run
    question: How do I queue a report for execution?
  - id: Reports_GetOperationStatusFromCache
    intent: Check a queued report's status
    question: Has my queued report finished yet?
  - id: Reports_GetDataFromCache
    intent: Get a queued report's data
    question: Where do I fetch the data from a report I queued?
  - id: Report_Post
    intent: Run a saved report with filters
    question: Can I run a saved report and change its filters on the fly?
  - id: Report_ExportTo
    intent: Export a report asynchronously
    question: Can I export a report to a file in the background?
  - id: Report_GetExport
    intent: Check a report export job
    question: Has my report export finished?
  phrasing_ops: 8
  slug: reports-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: contract
  description: The Firms API provides access to Firms metadata in the Tracker Company and TrackerMaster databases.
  name: Firms API
  phrasing_intents:
  - id: getFirms
    intent: List firms in the data warehouse
    question: Which law firms are in the data warehouse?
  - id: getFirms('{FirmId}')
    intent: Get a firm by key
    question: What is the profile of a firm with a given key?
  - id: getFirms('{FirmId}')Invoices
    intent: List a firm's invoices
    question: What invoices have been issued to a firm?
  - id: getFirms('{FirmId}')Budgets
    intent: List a firm's budgets
    question: What budget data exists for a firm?
  - id: getFirms('{FirmId}')Accruals
    intent: List a firm's accruals
    question: What accruals have been posted for a firm?
  - id: getFirms('{FirmId}')InvoiceLines
    intent: List a firm's invoice lines
    question: What line items make up a firm's invoices?
  - id: getFirms('{FirmId}')Timekeepers
    intent: List a firm's timekeepers
    question: Who are the timekeepers at a firm?
  - id: getFirms('{FirmId}')MatterFirms
    intent: List firms involved in a matter
    question: Which firms are co-parties on a matter?
  phrasing_ops: 17
  slug: firms-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: contract
  description: The Matters API exposes endpoints to create, update and retrieve a matter. Batching of matter requests is also supported through the $batch endpoint.
  name: Matters API
  phrasing_intents:
  - id: getMatters
    intent: List matters
    question: Which matters are open in the matters database?
  - id: getMatters('{MatterId}')
    intent: Get a matter
    question: How do I look up one matter by its ID?
  - id: getMatters('{MatterId}')BilledToEntity
    intent: Get a matter's billed-to entity
    question: Who is the entity a matter is billed to?
  - id: getMatters('{MatterId}')APRoute
    intent: Get a matter's accounts payable route
    question: Which accounts payable route is a matter routed to?
  - id: getMatters('{MatterId}')Country
    intent: Get a matter's country
    question: In which country is a matter located?
  - id: getMatters('{MatterId}')MatterType
    intent: Get a matter's type
    question: What type is a matter?
  - id: getMatters('{MatterId}')PracticeGroup
    intent: Get a matter's practice group
    question: Which practice group handles a matter?
  - id: getMatters('{MatterId}')OrgUnit
    intent: Get a matter's organization unit
    question: Which organization unit owns a matter?
  phrasing_ops: 47
  slug: matters-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/users-api/v1
  baseurl_source: declared
  description: The Users API provides access to Users metadata and roles in the Tracker Company and TrackerMaster databases
  name: Users API
  phrasing_intents:
  - id: getUsersV2Groups
    intent: List company user groups
    question: Which company user groups exist in my company?
  - id: Users_GetOne
    intent: Look up a company user
    question: How do I look up a company user by ID?
  - id: Users_Update
    intent: Update a company user
    question: How do I change a company user's email or roles?
  - id: Users_GetAll
    intent: List all company users
    question: How do I list every company user?
  - id: Users_Create
    intent: Create a company user
    question: How do I add a new company user?
  phrasing_ops: 5
  slug: users-api
- baseURL: https://api.onesourcetax.com/trust-tax
  baseurl_source: contract
  description: The Account API from Thomson Reuters — 5 operation(s) for account.
  name: Thomson Reuters Account API
  phrasing_intents:
  - id: RetrieveAPANList
    intent: List PANs I am allowed to access
    question: Which Product Access Numbers can I see in the trust tax service?
  - id: RetrieveAnAccountListForAPAN
    intent: List accounts for a PAN
    question: What accounts are on a specific trust tax PAN?
  - id: UpdatesExistingAccountEntityData
    intent: Update an existing trust tax account
    question: Can I change the share percentage on an existing trust tax account?
  - id: RetrieveAnAccountForAPANAndAccountId
    intent: Get one account on a PAN
    question: How do I look up a single trust tax account by its ID?
  - id: getV2PansByPanAccounts
    intent: List accounts for a PAN (v2)
    question: Can I list a PAN's accounts for a past tax year using the v2 endpoint?
  - id: RetrievesTheAccountEntityStatus
    intent: Check the status of a trust tax account operation
    question: Has my request to create or update a trust tax account gone through?
  phrasing_ops: 6
  slug: thomson-reuters-account-api
- baseURL: https://api.onesourcetax.com/trust-tax
  baseurl_source: contract
  description: The Account Tracking API from Thomson Reuters — 1 operation(s) for account tracking.
  name: Thomson Reuters Account Tracking API
  phrasing_intents:
  - id: AllowsAuthenticatedUsersToAccessTheAccountStatusData
    intent: Update a PAN account's status
    question: How do I change the status of a taxpayer account?
  phrasing_ops: 1
  slug: thomson-reuters-account-tracking-api
- baseURL: https://api.onesourcetax.com/administration/accounts/v1/charts-of-accounts
  baseurl_source: contract
  description: The Accounts API from Thomson Reuters — 10 operation(s) for accounts.
  name: Thomson Reuters Accounts API
  phrasing_intents:
  - id: getAccountsByChartOfAccountsID
    intent: List accounts in a chart of accounts
    question: What accounts are in a chart of accounts?
  - id: postAccounts
    intent: Create an account in a chart of accounts
    question: How do I add a new account to a chart of accounts?
  - id: getAllAccounts
    intent: List all accounts across charts
    question: Which accounts exist across all my charts of accounts?
  - id: getAccountsByChartOfAccountsIDAndAccountCode
    intent: Get one account in a chart
    question: What are the details of a specific account in a chart of accounts?
  - id: patchAccountsByChartOfAccountsIDAndAccountCode
    intent: Update an account in a chart
    question: How do I change an account's name or code in a chart of accounts?
  - id: commitBulkImport
    intent: Commit a bulk import of accounts
    question: How do I finalize a batch of accounts imported into a chart?
  - id: approveAIAssignmentHierarchy
    intent: Approve an AI financial hierarchy assignment
    question: How do I approve the AI-suggested financial hierarchy for an account?
  - id: applyFHPredictionsToAccountsAndReturnSummary
    intent: Apply AI financial hierarchy predictions to accounts
    question: Can I get AI financial hierarchy predictions for specific account codes and apply them?
  phrasing_ops: 15
  slug: thomson-reuters-accounts-api
- baseURL: https://api.onesourcetax.com/administration/accounts/v1/charts-of-accounts
  baseurl_source: contract
  description: The Accounts Rollup API from Thomson Reuters — 11 operation(s) for accounts rollup.
  name: Thomson Reuters Accounts Rollup API
  phrasing_intents:
  - id: getAllAccountRollup
    intent: List all account rollups
    question: Which account rollups exist in my client?
  - id: postAccountsRollup
    intent: Create an account rollup
    question: How do I create a new account rollup?
  - id: bulkNodeOperations
    intent: Add or remove many nodes in one request
    question: Can I add and remove several rollup nodes in a single request?
  - id: getAllNodesByRollupId
    intent: List nodes of a rollup
    question: What source accounts are mapped to a rollup?
  - id: createAccountRollupNode
    intent: Map a source account to a master account
    question: How do I map a financial hierarchy level to a master account code?
  - id: getAccountRollupByID
    intent: Get an account rollup
    question: What name and status does a specific rollup have?
  - id: patchAccountsRollup
    intent: Update an account rollup
    question: Can I rename an existing account rollup?
  - id: getNodeByNodeIdAndAccountRollupByID
    intent: Get one rollup node
    question: What source account code is mapped to a particular node?
  phrasing_ops: 16
  slug: thomson-reuters-accounts-rollup-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The Accruals API from Thomson Reuters — 4 operation(s) for accruals.
  name: Thomson Reuters Accruals API
  phrasing_intents:
  - id: getAccruals
    intent: List accruals across matters
    question: Which accruals have been recorded across all matters?
  - id: getAccruals(AccrualDate={AccrualDate},FirmId='{FirmId}',MatterId='{MatterId}')
    intent: Get an accrual for a matter
    question: What was accrued on a specific date for a matter?
  - id: getAccruals(AccrualDate={AccrualDate},FirmId='{FirmId}',MatterId='{MatterId}')Matter
    intent: Get the matter behind an accrual
    question: Which matter does an accrual belong to?
  - id: getAccruals(AccrualDate={AccrualDate},FirmId='{FirmId}',MatterId='{MatterId}')Firm
    intent: Get the firm tied to an accrual
    question: Which firm does a particular accrual belong to?
  phrasing_ops: 4
  slug: thomson-reuters-accruals-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Activity API from Thomson Reuters — 9 operation(s) for activity.
  name: Thomson Reuters Activity API
  phrasing_intents:
  - id: getCommentList
    intent: List comments on content
    question: How do I see the comments left on a blog or file?
  - id: addMicroBlog
    intent: Post a microblog
    question: How do I post a short update as a microblog?
  - id: deleteMicroblog
    intent: Delete a microblog
    question: How do I delete a microblog I posted?
  - id: getRecentActivity
    intent: Get a single activity item
    question: How do I read one specific activity item?
  - id: getSharewithOptions
    intent: Find people or groups to share a microblog with
    question: Who can I share a microblog with?
  - id: getRecentActivityFilterList
    intent: List available activity filters
    question: What filters can I use to narrow the activity stream?
  - id: getImageForLinkPreview
    intent: Get an image for a link preview
    question: Can I get a resized image to use in a microblog link preview?
  - id: getCommentByCommentID
    intent: Get a single comment
    question: How do I read one specific comment on content?
  phrasing_ops: 9
  slug: thomson-reuters-activity-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Adhoc Benefit API from Thomson Reuters — 1 operation(s) for adhoc benefit.
  name: Thomson Reuters Adhoc Benefit API
  phrasing_intents:
  - id: AdHocBenefit_GetBenefits
    intent: List ad hoc benefits for a reporting entity
    question: What ad hoc benefits were paid to a reporting entity in a period?
  phrasing_ops: 1
  slug: thomson-reuters-adhoc-benefit-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/firms-api/v2
  baseurl_source: declared
  description: Manage the firm alerts to control the firm invoice processing flow. The alerts are displayed on invoices submitted by firms or when the firm attempts to submit an invoice.
  name: Thomson Reuters Alerts API
  phrasing_intents:
  - id: getAlerts
    intent: List firm alerts
    question: Which firms have alerts on their invoices?
  - id: postAlerts
    intent: Create a firm alert to halt invoices
    question: How do I stop invoice processing for a firm?
  - id: getAlertsById
    intent: Get a firm alert
    question: What is on a specific firm alert?
  - id: deleteAlertsById
    intent: Delete a firm alert
    question: How do I remove a firm alert?
  phrasing_ops: 4
  slug: thomson-reuters-alerts-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The Allocations API from Thomson Reuters — 2 operation(s) for allocations.
  name: Thomson Reuters Allocations API
  phrasing_intents:
  - id: Allocations_GetAllocationSpecifications
    intent: List allocation specifications
    question: Which allocation specifications are configured for tax allocation?
  - id: Allocations_CreateAllocationSpecification
    intent: Create an allocation specification
    question: How do I create a new allocation specification for tax allocation?
  - id: Allocations_GetAllocationSpecificationById
    intent: Get an allocation specification
    question: What are the settings of one allocation specification?
  - id: Allocations_UpdateAllocationSpecification
    intent: Update an allocation specification
    question: How do I change an existing allocation specification?
  - id: Allocations_DeleteAllocationSpecification
    intent: Delete an allocation specification
    question: How do I delete an allocation specification?
  phrasing_ops: 5
  slug: thomson-reuters-allocations-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/ap-exchange-api/v1
  baseurl_source: declared
  description: Use the AP Batch Files AP Exchange API to view summaries and supporting files for batch runs.
  name: Thomson Reuters AP Batch Files API
  phrasing_intents:
  - id: APBatch_Files
    intent: Download a batch run's files
    question: How do I download the files from an AP batch run?
  - id: APBatch_Spreadsheet
    intent: Get a batch run as a spreadsheet
    question: Can I get an AP batch run as a spreadsheet?
  phrasing_ops: 2
  slug: thomson-reuters-ap-batch-files-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/ap-exchange-api/v1
  baseurl_source: declared
  description: Use the AP Batches AP Exchange API to view AP route batches and view and update batch runs.
  name: Thomson Reuters AP Batches API
  phrasing_intents:
  - id: APBatch_Index
    intent: List batches on an AP route
    question: Which batches have been sent on an AP route?
  - id: APBatch_GetBatchRuns
    intent: List runs of an AP batch
    question: What happened when a particular AP batch was sent?
  - id: APBatch_Patch
    intent: Update an AP batch run
    question: Can I change the payment status of an AP batch?
  phrasing_ops: 3
  slug: thomson-reuters-ap-batches-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/ap-exchange-api/v1
  baseurl_source: declared
  description: Use the AP Route Email Recipients Exchange API to view the email addresses of recipients for AP route.
  name: Thomson Reuters AP Route Email Recipients API
  phrasing_intents:
  - id: APRoute_GetEmailRecipients
    intent: List email recipients of an AP route
    question: Who receives the AP stories sent to a given AP Route?
  phrasing_ops: 1
  slug: thomson-reuters-ap-route-email-recipients-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/ap-exchange-api/v1
  baseurl_source: declared
  description: Use the AP Routes AP Exchange API to view existing AP routes in Tracker.
  name: Thomson Reuters AP Routes API
  phrasing_intents:
  - id: APRoute_GetAPRoutes
    intent: List AP routes
    question: Which AP routes are available to me?
  phrasing_ops: 1
  slug: thomson-reuters-ap-routes-api
- baseURL: https://api.onesourcetax.com/administration/accounts/v1/charts-of-accounts
  baseurl_source: contract
  description: The Application Association API from Thomson Reuters — 1 operation(s) for application association.
  name: Thomson Reuters Application Association API
  phrasing_intents:
  - id: getAssociationsOfChartOfAccountByID
    intent: List application associations for a chart of accounts
    question: Which applications are associated with a chart of accounts?
  - id: createAssociationsOfChartOfAccountByID
    intent: Associate an application with a chart of accounts
    question: How do I link an application to a chart of accounts?
  - id: updateAssociationRollupId
    intent: Update an application association on a chart of accounts
    question: How do I change the application association on a chart of accounts?
  phrasing_ops: 3
  slug: thomson-reuters-application-association-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The APRoutes API from Thomson Reuters — 3 operation(s) for aproutes.
  name: Thomson Reuters AP Routes API
  phrasing_intents:
  - id: getAPRoutes
    intent: List AP routing routes
    question: Which routing routes are set up for my matters?
  - id: getAPRoutes('{APRoutingId}')
    intent: Get one AP routing route
    question: What are the details of a specific routing route?
  - id: getAPRoutes('{APRoutingId}')Matters
    intent: List matters routed to a route
    question: Which matters are routed to a given routing route?
  phrasing_ops: 3
  slug: thomson-reuters-aproutes-api
- baseURL: https://api.onesourcetax.com/trust-tax
  baseurl_source: contract
  description: The Asset API from Thomson Reuters — 3 operation(s) for asset.
  name: Thomson Reuters Asset API
  phrasing_intents:
  - id: UpdatesExistingAssetsEntityData
    intent: Update an existing asset
    question: Can I change the maturity date or security type of an asset I already hold?
  - id: RetrieveAnAssetForAPANAndAssetId
    intent: Get one asset for a PAN
    question: How do I look up a single asset by its PAN and asset ID?
  - id: RetrieveAnAssetListForAPAN
    intent: List a trust's assets
    question: Which assets are on a trust's product access number?
  - id: RetrieveAssetUpdateOperationStatus.
    intent: Check an asset update operation
    question: Has my batch asset update finished?
  phrasing_ops: 4
  slug: thomson-reuters-asset-api
- baseURL: https://api.onesourcetax.com/statutory-reporting/v1/reporting-entities
  baseurl_source: contract
  description: Assignments endpoints for statutory reporting. Retrieves master account assignments for a category structure in a financial period.
  name: Thomson Reuters Assignments API
  phrasing_intents:
  - id: GetListOfAccountAssigments
    intent: List account assignments for a category
    question: Which accounts are assigned to a category in a financial period?
  phrasing_ops: 1
  slug: thomson-reuters-assignments-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Attachment API API from Thomson Reuters — 2 operation(s) for attachment api.
  name: Thomson Reuters Attachment API
  phrasing_intents:
  - id: getAllAttachments
    intent: List attachments on a content item
    question: How do I see all the files attached to a blog or task in Collaborate?
  - id: addAttachment
    intent: Upload a file as an attachment
    question: How do I upload a file as an attachment in Collaborate?
  - id: removeAttachment
    intent: Un-link an attachment from content
    question: How do I unlink an attachment from a wiki post without deleting it?
  phrasing_ops: 3
  slug: thomson-reuters-attachment-api-api
- baseURL: https://api.onesourcetax.com/administration/v1
  baseurl_source: contract
  description: The Authorities API from Thomson Reuters — 1 operation(s) for authorities.
  name: Thomson Reuters Authorities API
  phrasing_intents:
  - id: RetrieveAListOfAuthorities
    intent: List authorities in ONESOURCE
    question: Which tax authorities exist in ONESOURCE for a given jurisdiction?
  phrasing_ops: 1
  slug: thomson-reuters-authorities-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Authorities -📦 Version 1 Endpoints API from Thomson Reuters — 1 operation(s) for authorities -📦 version 1 endpoints.
  name: Thomson Reuters Authorities -📦 Version 1 Endpoints API
  phrasing_intents:
  - id: RetrieveAListOfAuthorities
    intent: List tax authorities
    question: Which tax authorities exist in ONESOURCE?
  phrasing_ops: 1
  slug: thomson-reuters-authorities-version-1-endpoints-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Authorities -📦 Version 2 Endpoints API from Thomson Reuters — 1 operation(s) for authorities -📦 version 2 endpoints.
  name: Thomson Reuters Authorities -📦 Version 2 Endpoints API
  phrasing_intents:
  - id: getAuthorities
    intent: List authorities
    question: Which authorities are available in ONESOURCE?
  phrasing_ops: 1
  slug: thomson-reuters-authorities-version-2-endpoints-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: Operations related to authority API controller
  name: Thomson Reuters Authority API Controller API
  phrasing_intents:
  - id: getStandardAuthorityList
    intent: List standard authorities in a region
    question: Which standard authorities are available in a country's region?
  - id: getCustomAuthorityList
    intent: List custom authorities for a company
    question: What custom authorities does a company have?
  phrasing_ops: 2
  slug: thomson-reuters-authority-api-controller-api
- baseURL: https://api.thomsonreuters.com/gosystem
  baseurl_source: declared
  description: The Authorization API from Thomson Reuters — 6 operation(s) for authorization.
  name: Thomson Reuters Authorization API
  phrasing_intents:
  - id: postOauth2V1AuthCode
    intent: Generate a v1 authorization code
    question: How do I get a one-time authorization code for the v1 OAuth flow?
  - id: postOauth2V1Token
    intent: Exchange a v1 authorization code for a token
    question: How do I turn a v1 authorization code into an access token?
  - id: postOauth2V1Refresh
    intent: Refresh a v1 access token
    question: How do I refresh a v1 access token with a refresh token?
  - id: postOauth2V2AuthCode
    intent: Request an authorization code for OAuth 2
    question: How do I get a one-time authorization code for OAuth 2?
  - id: postOauth2V2Token
    intent: Exchange a v2 authorization code for a token
    question: How do I turn a v2 authorization code into an access token?
  - id: postOauth2V2Refresh
    intent: Refresh a v2 access token
    question: How do I refresh a v2 access token with a refresh token?
  phrasing_ops: 6
  slug: thomson-reuters-authorization-api
- baseURL: https://api.onesourcetax.com/oauth2/v1
  baseurl_source: contract
  description: The Authorize API from Thomson Reuters — 1 operation(s) for authorize.
  name: Thomson Reuters Authorize API
  phrasing_intents:
  - id: getAuthorize
    intent: Get an OAuth authorization code
    question: How do I start the OAuth flow to get a token for ONESOURCE?
  phrasing_ops: 1
  slug: thomson-reuters-authorize-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/matters-api/v1
  baseurl_source: declared
  description: Use the Batch API to create batch request and check batch status.
  name: Thomson Reuters Batches API
  phrasing_intents:
  - id: MattersBatch_GetBatchStatus
    intent: Check the status of a batch request
    question: Has my batch of matter requests finished processing?
  - id: MattersBatch_CancelBatch
    intent: Cancel a batch request
    question: Can I cancel a batch of matter requests that is still running?
  - id: MattersBatch_CreateBatch
    intent: Batch multiple matter requests
    question: How do I send several matter requests in one batch?
  phrasing_ops: 3
  slug: thomson-reuters-batches-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The BilledToEntities API from Thomson Reuters — 3 operation(s) for billedtoentities.
  name: Thomson Reuters Billed To Entities API
  phrasing_intents:
  - id: getBilledToEntities
    intent: List entities billed to
    question: Which entities are on the BilledToEntities list?
  - id: getBilledToEntities('{BilledToEntityId}')
    intent: Get one entity billed to
    question: How do I look up a single entity on the BilledToEntities list?
  - id: getBilledToEntities('{BilledToEntityId}')Matters
    intent: List matters billed to an entity
    question: Which matters are billed to a given entity?
  phrasing_ops: 3
  slug: thomson-reuters-billedtoentities-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Blog API API from Thomson Reuters — 3 operation(s) for blog api.
  name: Thomson Reuters Blog API
  phrasing_intents:
  - id: createBlog
    intent: Add or update a blog
    question: How do I add a new blog post to a site?
  - id: siteCategories
    intent: Find sites that carry a blog category
    question: Which sites publish a given blog category?
  - id: reSynchronisationFlag
    intent: Check whether blog sync is required
    question: Has any blog changed since a given sync date?
  phrasing_ops: 3
  slug: thomson-reuters-blog-api-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Blueprint CustomViews API from Thomson Reuters — 2 operation(s) for blueprint customviews.
  name: Thomson Reuters Blueprint CustomViews API
  phrasing_intents:
  - id: getBlueprintCustomViews
    intent: List a blueprint's custom views
    question: Which custom views are available on a blueprint?
  - id: createCustomView
    intent: Create a custom view on a blueprint
    question: How do I create a custom view on a blueprint?
  - id: getBlueprintCustomViewsById
    intent: Get one custom view on a blueprint
    question: How do I look up a single custom view on a blueprint?
  phrasing_ops: 3
  slug: thomson-reuters-blueprint-customviews-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Blueprint Types API from Thomson Reuters — 2 operation(s) for blueprint types.
  name: Thomson Reuters Blueprint Types API
  phrasing_intents:
  - id: getBlueprintTypes
    intent: List Blueprint types
    question: What Blueprint types are available for building financial blueprints?
  - id: getBlueprintTypeColumnById
    intent: List columns of a Blueprint type
    question: Which columns are defined for a given Blueprint type?
  phrasing_ops: 2
  slug: thomson-reuters-blueprint-types-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Blueprints API from Thomson Reuters — 3 operation(s) for blueprints.
  name: Thomson Reuters Blueprints API
  phrasing_intents:
  - id: getBlueprints
    intent: List available Blueprints
    question: Which Blueprints are available to build on?
  - id: createBlueprint
    intent: Create a Blueprint
    question: How do I create a new Blueprint with its columns?
  - id: getBlueprint
    intent: Get a Blueprint
    question: What columns and metadata does a Blueprint have?
  - id: patchBluueprintName
    intent: Rename a Blueprint
    question: Can I rename an existing Blueprint?
  - id: updateBlueprintDisplayname
    intent: Rename a Blueprint column
    question: Can I change how a Blueprint column is displayed?
  phrasing_ops: 5
  slug: thomson-reuters-blueprints-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Board Benefit API from Thomson Reuters — 1 operation(s) for board benefit.
  name: Thomson Reuters Board Benefit API
  phrasing_intents:
  - id: BoardBenefit_GetBenefits
    intent: List board benefits for a reporting entity
    question: What benefits have been paid to board members of a reporting entity?
  phrasing_ops: 1
  slug: thomson-reuters-board-benefit-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The Budgets API from Thomson Reuters — 5 operation(s) for budgets.
  name: Thomson Reuters Budgets API
  phrasing_intents:
  - id: getBudgets
    intent: List budget entities with OData filtering
    question: Which budgets are on file, and can I page through them a set number at a time?
  - id: getBudgets(BudgetDate={BudgetDate},FirmId='{FirmId}',MatterId='{MatterId}')
    intent: Get a budget record by key
    question: How do I read a single budget record for a matter?
  - id: getBudgets(BudgetDate={BudgetDate},FirmId='{FirmId}',MatterId='{MatterId}')Firm
    intent: Get the firm behind a budget
    question: Which firm does a budget record belong to?
  - id: getBudgets(BudgetDate={BudgetDate},FirmId='{FirmId}',MatterId='{MatterId}')Matter
    intent: Get the matter behind a budget entry
    question: Which matter does a given budget entry belong to?
  - id: Budgets_GetBudgets
    intent: Get a matter's budget for a year
    question: How do I get the budget for a matter in a specific fiscal year?
  - id: Budgets_PostBudgets
    intent: Create or update a matter's budgets
    question: How do I set or update budget records for a matter?
  phrasing_ops: 6
  slug: thomson-reuters-budgets-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance
  baseurl_source: declared
  description: The Calculations API from Thomson Reuters — 6 operation(s) for calculations.
  name: Thomson Reuters Calculations API
  phrasing_intents:
  - id: Calculations_GetFormCodeAsync
    intent: Get the form codes for a return
    question: Which forms are on a specific tax return?
  - id: Calculations_Print
    intent: Print a tax return
    question: How do I print a tax return with certain sheets selected?
  - id: Calculations_PrintStatus
    intent: Check the status of print jobs
    question: Are my tax return print jobs finished?
  - id: Calculations_DownloadPdf
    intent: Download a printed return as PDF
    question: How do I download the PDF of a printed return?
  - id: Calculations_Status
    intent: Update a return's status
    question: How do I mark a tax return as filed?
  - id: getV2DatasetsReturnsStatuses
    intent: List statuses of all returns
    question: What is the status of every tax return in my account?
  phrasing_ops: 6
  slug: thomson-reuters-calculations-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Car Parking Benefit API from Thomson Reuters — 1 operation(s) for car parking benefit.
  name: Thomson Reuters Car Parking Benefit API
  phrasing_intents:
  - id: CarParkingBenefit_GetBenefits
    intent: List car parking benefits for a reporting entity
    question: Which employees received car parking benefits in a reporting entity?
  phrasing_ops: 1
  slug: thomson-reuters-car-parking-benefit-api
- baseURL: https://api.onesourcetax.com/statutory-reporting/v1/reporting-entities
  baseurl_source: contract
  description: Categories endpoints for statutory reporting. Retrieve categories and their entries.
  name: Thomson Reuters Categories API
  phrasing_intents:
  - id: GetCategories
    intent: List root categories of a financial period
    question: What root categories exist in a statutory financial period?
  phrasing_ops: 1
  slug: thomson-reuters-categories-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Certificate Service API from Thomson Reuters — 1 operation(s) for certificate service.
  name: Thomson Reuters Certificate Service API
  phrasing_intents:
  - id: findCertificates_1
    intent: List certificates I have access to
    question: Which certificates do I have access to?
  phrasing_ops: 1
  slug: thomson-reuters-certificate-service-api
- baseURL: https://api.onesourcetax.com/income-tax/import/beta
  baseurl_source: contract
  description: The chart-imports API from Thomson Reuters — 4 operation(s) for chart-imports.
  name: Thomson Reuters Chart Imports API
  phrasing_intents:
  - id: postFederalAccountChartsByFcoaChartIdAdjustmentChartsByAdjustmentchartIdChartImportProcesses
    intent: Import adjustment chart rows into a chart of accounts
    question: How do I add new adjustments to a federal account chart?
  - id: getChartImportProcessesByProcessIdImportStatuses
    intent: Check a chart import process status (legacy)
    question: How do I check the status of a chart import process using the legacy endpoint?
  - id: postV1FederalAccountChartsByFcoaChartIdAdjustmentChartsByAdjustmentchartIdChartImportProcesses
    intent: Import adjustment chart rows into a chart of accounts (v1)
    question: Can I use the v1 API to load adjustment chart lines into a chart of accounts?
  - id: getV1ChartImportProcessesByProcessIdImportStatuses
    intent: Check a chart import process status
    question: How do I check the status of a chart import process through the v1 endpoint?
  phrasing_ops: 4
  slug: thomson-reuters-chart-imports-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The Charts API from Thomson Reuters — 1 operation(s) for charts.
  name: Thomson Reuters Charts API
  phrasing_intents:
  - id: DeletesAChart
    intent: Delete a chart
    question: How do I delete a chart by its chart ID?
  phrasing_ops: 1
  slug: thomson-reuters-charts-api
- baseURL: https://api.onesourcetax.com/administration/accounts/v1/charts-of-accounts
  baseurl_source: contract
  description: The Charts of Accounts API from Thomson Reuters — 3 operation(s) for charts of accounts.
  name: Thomson Reuters Charts of Accounts API
  phrasing_intents:
  - id: getChartsOfAccounts
    intent: List charts of accounts
    question: Which chart of accounts exist in my client?
  - id: postChartsOfAccounts
    intent: Create a chart of accounts
    question: How do I create a new chart of accounts?
  - id: getChartOfAccountVersions
    intent: List versions of a chart of accounts
    question: What versions exist for a chart of accounts?
  - id: postChartOfAccountsVersion
    intent: Create a chart of accounts version
    question: How do I add a version to an existing chart of accounts?
  - id: getChartOfAccountByID
    intent: Get a chart of accounts
    question: How do I look up one chart of accounts by ID?
  - id: putChartsOfAccounts
    intent: Update a chart of accounts
    question: How do I change the name of an existing chart of accounts?
  phrasing_ops: 6
  slug: thomson-reuters-charts-of-accounts-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Classifications Controller
  name: Thomson Reuters Classifications Controller API
  phrasing_intents:
  - id: getRootClassificationsUsingGET
    intent: List the top-level classifications
    question: What are the main classification categories?
  - id: getClassificationUsingGET
    intent: List child classifications of a classification
    question: What child classifications sit under a given classification?
  - id: getDocumentsClassificationsUsingPOST
    intent: Get classifications for a batch of documents
    question: How do I get the classifications for several documents at once?
  - id: getDocumentClassificationsUsingGET
    intent: Get classifications for one document
    question: What classifications are attached to a specific document?
  phrasing_ops: 4
  slug: thomson-reuters-classifications-controller-api
- baseURL: https://api.sureprep.com
  baseurl_source: declared
  description: Using V5 of our API webhooks to receive updates on your client’s records, SurePrep sends your API an automated message with real-time information as soon as it’s available. Once you receive a message,
  name: Thomson Reuters Client activity notifications - V5 API
  phrasing_intents:
  - id: SurePrepMiddleware_ClientSubscribe
    intent: Subscribe a client to TaxCaddy webhooks
    question: How do I get webhook alerts when a document is uploaded to a client's account?
  - id: SurePrepMiddleware_ClientUnsubscribe
    intent: Unsubscribe a client from TaxCaddy webhooks
    question: How do I stop webhook alerts for a client?
  phrasing_ops: 2
  slug: thomson-reuters-client-activity-notifications-v5-api
- baseURL: https://api.sureprep.com
  baseurl_source: declared
  description: Using V7 of our API webhooks to receive updates on your client’s records, SurePrep sends your API an automated message with real-time information as soon as it’s available. Once you receive a message,
  name: Thomson Reuters Client activity notifications - V7 API
  phrasing_intents:
  - id: SurePrepMiddlewareV7_ClientSubscribe
    intent: Subscribe a client to webhooks
    question: How do I get webhook notifications when a document is uploaded to a client's account?
  - id: SurePrepMiddlewareV7_ClientUnsubscribe
    intent: Unsubscribe a client from webhooks
    question: How do I stop webhook notifications for a client?
  phrasing_ops: 2
  slug: thomson-reuters-client-activity-notifications-v7-api
- baseURL: https://api.thomsonreuters.com/us/engagementmanager
  baseurl_source: declared
  description: Update list of clients in engagement manager
  name: Thomson Reuters Clients API
  phrasing_intents:
  - id: EmMainEndPointsExternalClientLoadClientsEndpoint
    intent: Search and list clients
    question: How do I find clients with engagements in Engagement Manager?
  - id: EmMainEndPointsExternalBinderCreateClientExternalEndpoint
    intent: Create a client
    question: How do I add a new client to Engagement Manager and GoFileRoom?
  - id: EmMainEndPointsExternalClientGetClientByIdEndpoint
    intent: Get a client's details
    question: How do I get the full details of one client?
  - id: Clients_GetClients
    intent: List all clients from master data
    question: Can I get every client in the master data list?
  phrasing_ops: 4
  slug: thomson-reuters-clients-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Collections API from Thomson Reuters — 10 operation(s) for collections.
  name: Thomson Reuters Collections API
  phrasing_intents:
  - id: getCollections
    intent: List collections
    question: Which collections do I have in OneSource?
  - id: createCollection
    intent: Create a collection
    question: How do I create a new collection for a year and period?
  - id: getCollectionDownloadTaskNewVersion
    intent: Get a completed download task's URL
    question: Where do I get the file after a download task finishes?
  - id: getCollectionDownloadTask_NewVersion
    intent: Start a download of a collection version
    question: How do I kick off a download of a collection's version?
  - id: getCollection
    intent: Get a collection's metadata
    question: What is the status and blueprint of a collection?
  - id: updateCollection
    intent: Rename or hide a collection
    question: How do I rename an existing collection?
  - id: getCollectionColumns
    intent: List a collection's columns
    question: Which columns does a collection have?
  - id: getRecords
    intent: List records in a collection's latest version
    question: What records are in the latest version of my collection?
  phrasing_ops: 13
  slug: thomson-reuters-collections-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Comments API API from Thomson Reuters — 2 operation(s) for comments api.
  name: Thomson Reuters Comments API
  phrasing_intents:
  - id: addComment
    intent: Add a comment to content
    question: How do I post a comment on a blog or task?
  - id: updateComment
    intent: Edit a comment
    question: How do I change what is written in a comment?
  - id: deleteComment
    intent: Delete a comment
    question: How do I remove a comment?
  phrasing_ops: 3
  slug: thomson-reuters-comments-api-api
- baseURL: https://api-emea.onesourcetax.com/einvoicing/document/v1
  baseurl_source: declared
  description: Get Companies.
  name: Thomson Reuters Company API
  phrasing_intents:
  - id: getCompanies
    intent: List companies I have access to
    question: Which companies can I see in OneSource?
  - id: getDatalists
    intent: List datalists for a company
    question: What datalists exist for a company?
  - id: getDatalistsByIdEntries
    intent: List entries of a datalist
    question: What entries are in a datalist?
  - id: putDatalistsByIdEntries
    intent: Replace all entries of a datalist
    question: How do I replace every entry in a datalist?
  phrasing_ops: 4
  slug: thomson-reuters-company-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Compare Controller
  name: Thomson Reuters Compare Controller API
  phrasing_intents:
  - id: getDocumentVersionWithOriginalVersionDifferenceUsingGET
    intent: Compare a document with its previous version
    question: How do I see what changed between a document and its previous version?
  phrasing_ops: 1
  slug: thomson-reuters-compare-controller-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrives line-items details from the Tax Provision & Trial Balance reports for component-detail and State Tax Provision for component-detail-state.
  name: Thomson Reuters Componentdetail API
  phrasing_intents:
  - id: getOdataV1ComponentDetail
    intent: List component details
    question: What component details are available for tax provision data?
  - id: getOdataV1ComponentDetailState
    intent: List component detail state
    question: What is the current state of each component detail?
  phrasing_ops: 2
  slug: thomson-reuters-componentdetail-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Configuration API from Thomson Reuters — 3 operation(s) for configuration.
  name: Thomson Reuters Configuration API
  phrasing_intents:
  - id: getSocialsLinksList
    intent: List Collaborate social links
    question: Which social media links are configured in Collaborate?
  - id: getMessageLinksList
    intent: List Collaborate messaging links
    question: What messaging links are set up in Collaborate?
  - id: getManageToolList
    intent: Check manage tool status in Collaborate
    question: Are the manage tools enabled in Collaborate?
  phrasing_ops: 3
  slug: thomson-reuters-configuration-api
- baseURL: https://api.thomsonreuters.com/openbanking/v1
  baseurl_source: declared
  description: The consent the client gives to share their information.
  name: Thomson Reuters Consent API
  phrasing_intents:
  - id: getClientsByClientIdConsents
    intent: List consents for one client
    question: Which consents has a particular client generated?
  - id: getClientsConsents
    intent: List consents for all clients
    question: What consents have been generated across all clients?
  phrasing_ops: 2
  slug: thomson-reuters-consent-api
- baseURL: https://api-apac.onesourcetax.com/trusts/v1/imports
  baseurl_source: declared
  description: The CorporateTaxImports API from Thomson Reuters — 6 operation(s) for corporatetaximports.
  name: Thomson Reuters Corporate Tax Imports API
  phrasing_intents:
  - id: CorporateTaxImports_GetSupportedImports
    intent: List import types for a dataset
    question: Which import types can I use for a dataset?
  - id: CorporateTaxImports_GetImportMedata
    intent: Get metadata for an import type
    question: What input parameters does a given import type expect?
  - id: postRoot
    intent: Create an import task
    question: How do I import data into a calculation?
  - id: CorporateTaxImports_GetStatusForImport
    intent: Check an import task's status
    question: Has my import finished?
  - id: CorporateTaxImports_GetAllJournals
    intent: List journals in a dataset
    question: Which journals are in a dataset?
  - id: CorporateTaxImports_DeleteJournalsbasedondatasetID
    intent: Delete all journals in a dataset
    question: Can I clear every journal from a dataset?
  - id: CorporateTaxImports_DeleteJournalBasedondatasetIdandjournalId
    intent: Delete one journal from a dataset
    question: Can I remove a single journal entry from a dataset?
  phrasing_ops: 7
  slug: thomson-reuters-corporatetaximports-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/administration
  baseurl_source: declared
  description: The Cost Center API from Thomson Reuters — 1 operation(s) for cost center.
  name: Thomson Reuters Cost Center API
  phrasing_intents:
  - id: CostCenter_GetCostCenters
    intent: List cost centers in an organization
    question: Which cost centers exist in an organization for a period?
  phrasing_ops: 1
  slug: thomson-reuters-cost-center-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The Countries API from Thomson Reuters — 8 operation(s) for countries.
  name: Thomson Reuters Countries API
  phrasing_intents:
  - id: getCountries
    intent: List countries
    question: What countries are available in the data warehouse?
  - id: getCountries('{CountryId}')
    intent: Get a country
    question: What details are stored for a single country?
  - id: getCountries('{CountryId}')Matters
    intent: List a country's matters
    question: Which matters are filed in a given country?
  - id: getCountries('{CountryId}')TimekeeperRateSheets
    intent: List a country's timekeeper rate sheets
    question: What hourly rates are set for timekeepers in a country?
  - id: getCountries('{CountryId}')Invoices
    intent: List a country's invoices
    question: Which invoices have been issued for a country?
  - id: Locations_GetCountries
    intent: Query locations countries with OData options
    question: How can I page through the Locations API's countries with top and skip?
  - id: Locations_GetStates
    intent: List states of a country
    question: What states or provinces are in a given country?
  - id: getCountryList
    intent: Get the country list
    question: What is the full list of countries in the system?
  phrasing_ops: 8
  slug: thomson-reuters-countries-api
- baseURL: https://api.onesourcetax.com/administration/v1
  baseurl_source: contract
  description: The Currencies API from Thomson Reuters — 2 operation(s) for currencies.
  name: Thomson Reuters Currencies API
  phrasing_intents:
  - id: RetrieveTheCurrenciesFromCoreOntology
    intent: List currencies from the core ontology
    question: Which currencies are in the core ontology?
  - id: GetListOfCurrencies
    intent: List currencies for a financial period
    question: What currencies are used in a financial period?
  phrasing_ops: 2
  slug: thomson-reuters-currencies-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Currencies-📦 Version 1 Endpoints API from Thomson Reuters — 1 operation(s) for currencies-📦 version 1 endpoints.
  name: Thomson Reuters Currencies-📦 Version 1 Endpoints API
  phrasing_intents:
  - id: RetrieveTheCurrenciesFromCoreOntology
    intent: List currencies from the core ontology
    question: Which currencies are available in the core ontology?
  phrasing_ops: 1
  slug: thomson-reuters-currencies-version-1-endpoints-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Currencies-📦 Version 2 Endpoints API from Thomson Reuters — 1 operation(s) for currencies-📦 version 2 endpoints.
  name: Thomson Reuters Currencies-📦 Version 2 Endpoints API
  phrasing_intents:
  - id: getCurrencies
    intent: List currencies
    question: Which currencies does ONESOURCE support?
  phrasing_ops: 1
  slug: thomson-reuters-currencies-version-2-endpoints-api
- baseURL: https://api.onesourcetax.com/statutory-reporting/v1/reporting-entities
  baseurl_source: contract
  description: Retrieve all currency links within a specified financial period.
  name: Thomson Reuters Currency Links API
  phrasing_intents:
  - id: GetCurrencyLinks
    intent: List currency links for a financial period
    question: Which currencies are linked to a financial period?
  phrasing_ops: 1
  slug: thomson-reuters-currency-links-api
- baseURL: https://api.onesourcetax.com/trust-tax/administration
  baseurl_source: contract
  description: The Custom fields API from Thomson Reuters — 1 operation(s) for custom fields.
  name: Thomson Reuters Custom fields API
  phrasing_intents:
  - id: AllowsAuthenticatedUsersToAccessTheCustomFieldsDataBySpecificPANForAClient
    intent: Get a client's custom fields for a PAN
    question: Can I read the custom fields stored for a client's PAN?
  phrasing_ops: 1
  slug: thomson-reuters-custom-fields-api
- baseURL: https://api.onesourcetax.com/general-ledger-manager/v1
  baseurl_source: contract
  description: Data Fields can be used to create Master Trial Balance that reconcile Trial Balance. ONESOURCE General Ledger Manager Data Fields APIs provides access to the pre-defined Data Fields for Standard Trial
  name: Thomson Reuters Data Fields API
  phrasing_intents:
  - id: getBlueprints
    intent: List data fields
    question: What data fields are available for reporting?
  - id: getBlueprint
    intent: Get a data field
    question: What metadata does a data field have?
  - id: getBlueprintCustomViews
    intent: List consolidations for a data field
    question: Which consolidations exist for a data field?
  - id: createCustomView
    intent: Create a consolidation for a data field
    question: How do I create a consolidation for a data field?
  - id: getBlueprintCustomViewsById
    intent: Get a consolidation
    question: What does one consolidation contain?
  phrasing_ops: 5
  slug: thomson-reuters-data-fields-api
- baseURL: https://api.onesourcetax.com/general-ledger-manager/v1
  baseurl_source: contract
  description: Manage ingests, upload files, extensions, extract data from integrations. ONESOURCE General Ledger Manager Data Queue APIs enables the users to upload the trial balance data from multiple disparate so
  name: Thomson Reuters Data Queue API
  phrasing_intents:
  - id: getIngestions
    intent: List ingested files for a client
    question: Which files have been ingested into OneSource for my client?
  - id: getIngestionById
    intent: Get an ingestion by ID
    question: What metadata is stored for a specific ingestion?
  - id: removeIngestDetails
    intent: Delete an ingestion
    question: How do I remove an ingestion I no longer need?
  - id: updateMetadata_1
    intent: Rename or relabel an ingestion
    question: Can I rename an ingestion without re-uploading it?
  - id: getIngestRecords
    intent: Preview records from an ingestion
    question: What data does a file contain before I ingest it?
  - id: getAllFiles
    intent: List all ingested files
    question: What files are available to ingest across my client?
  - id: createFile
    intent: Add a file to ingest metadata
    question: How do I add a new file to ingest metadata?
  - id: getFile
    intent: Get an ingested file by ID
    question: What metadata is stored for a specific ingested file?
  phrasing_ops: 16
  slug: thomson-reuters-data-queue-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Debt Waiver Benefit API from Thomson Reuters — 1 operation(s) for debt waiver benefit.
  name: Thomson Reuters Debt Waiver Benefit API
  phrasing_intents:
  - id: DebtWaiverBenefit_GetBenefits
    intent: List debt waiver benefits for a reporting entity
    question: Which debt waiver benefits has a reporting entity received?
  phrasing_ops: 1
  slug: thomson-reuters-debt-waiver-benefit-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Provides APIs to retrieve various types of deferred balances data including Pretax, Federal, State, FBOS, and Tax-Effected balances.
  name: Thomson Reuters Deferredbalances API
  phrasing_intents:
  - id: getOdataV1DeferredBalancesPretax
    intent: List pretax deferred balances
    question: What deferred tax balances are in the pretax category?
  - id: getOdataV1DeferredBalancesFederal
    intent: List federal deferred balances
    question: What federal deferred tax balances exist?
  - id: getOdataV1DeferredBalancesState
    intent: List state deferred balances
    question: What state deferred tax balances are on file?
  - id: getOdataV1DeferredBalancesFbos
    intent: List deferred balances for FBOS
    question: What deferred balances apply to the FBOS category?
  - id: getOdataV1DeferredBalances
    intent: List tax-effected deferred balances
    question: What deferred balances are tax-effected?
  phrasing_ops: 5
  slug: thomson-reuters-deferredbalances-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrieves temporary difference beginning and ending balances.
  name: Thomson Reuters Deferredworkpaper API
  phrasing_intents:
  - id: getOdataV1DeferredWorkpaper
    intent: List deferred workpapers
    question: What deferred workpapers are on file for a client?
  phrasing_ops: 1
  slug: thomson-reuters-deferredworkpaper-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The Deliverable API from Thomson Reuters — 4 operation(s) for deliverable.
  name: Thomson Reuters Deliverable API
  phrasing_intents:
  - id: postFirmflowApiV1DeliverableGetDeliverableList
    intent: List deliverables in a drawer
    question: Which deliverables are due in a particular drawer?
  - id: postFirmflowApiV1DeliverableSaveDeliverableList
    intent: Save a list of deliverables
    question: How do I save a new list of deliverables for a drawer?
  - id: postFirmflowApiV1DeliverableUpdateDeliverableList
    intent: Update a list of deliverables
    question: Can I change the due date of deliverables already saved in a drawer?
  - id: postFirmflowApiV1DeliverableDeleteDeliverableList
    intent: Delete a list of deliverables
    question: How do I remove deliverables from a drawer?
  phrasing_ops: 4
  slug: thomson-reuters-deliverable-api
- baseURL: https://api-emea.onesourcetax.com/einvoicing/document/v1
  baseurl_source: declared
  description: Perform an action on a document.
  name: Thomson Reuters Document API
  phrasing_intents:
  - id: postDocumentsByIdAction
    intent: Restart or cancel a document
    question: How do I restart a document that failed to send?
  - id: postDocumentsExternalStatus
    intent: Set external status on documents
    question: How do I mark sent documents as received in the external system?
  - id: getDocumentsById
    intent: Get a document
    question: What are the details of one sent or received document?
  - id: getDocuments
    intent: List sent and received documents
    question: Which invoices or documents have I sent or received?
  - id: postDocuments
    intent: Send a document
    question: How do I send an invoice or document to a trading partner?
  - id: getDocumentsByIdPresentation
    intent: Get a document's presentation
    question: Where can I view the formatted presentation of a sent document?
  - id: getDocumentsByIdSourceDocument
    intent: Get a document's source
    question: How do I retrieve the original file of a sent document?
  - id: getDocumentsByIdTargetDocument
    intent: Get a document's target
    question: Where do I find the converted target document after a successful send?
  phrasing_ops: 8
  slug: thomson-reuters-document-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Document Controller
  name: Thomson Reuters Document Controller API
  phrasing_intents:
  - id: getDocumentsUsingGET
    intent: List documents of a type
    question: How do I get the latest research documents of a given type?
  phrasing_ops: 1
  slug: thomson-reuters-document-controller-api
- baseURL: https://api-emea.onesourcetax.com/einvoicing/document/v1
  baseurl_source: declared
  description: Operations on document payloads
  name: Thomson Reuters Document payloads API
  phrasing_intents:
  - id: getDocumentsByIdTargetDocument'
    intent: Get the target document of an e-invoice
    question: Where do I get the target document of an e-invoicing document?
  - id: getDocumentsByIdPresentation
    intent: Get the document presentation
    question: Can I get a presentation of an e-invoice document?
  - id: getDocumentsByIdSourceDocument
    intent: Get the source document of an e-invoice
    question: Where do I get the original source document of an e-invoice?
  phrasing_ops: 3
  slug: thomson-reuters-document-payloads-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Document Resource APIs API from Thomson Reuters — 30 operation(s) for document resource apis.
  name: Thomson Reuters Document Resource APIs API
  phrasing_intents:
  - id: copyFile
    intent: Copy a file to another folder
    question: Can I copy a file into a folder on a different site?
  - id: moveFile
    intent: Move a file within a site
    question: How do I move a file to another folder on the same site?
  - id: getDocumentInfo
    intent: Get a file's details
    question: What are the details of a file, like its name and size?
  - id: updateDocument
    intent: Update a file's name, folder or version
    question: How do I rename a file or change its folder?
  - id: deleteDocument
    intent: Delete a file to the recycle bin
    question: How do I delete a file so it goes into the recycle bin?
  - id: getBatchID
    intent: Get a site's batch ID
    question: What batch ID is assigned to a Collaborate site?
  - id: addActivity
    intent: Record a view activity on a file
    question: How do I log that someone viewed a file?
  - id: shareViaLink
    intent: Share a file or folder by link
    question: How do I share a folder with anyone in my organization?
  phrasing_ops: 43
  slug: thomson-reuters-document-resource-apis-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/documents-api/v1
  baseurl_source: declared
  description: Use the Documents endpoint to get and manage document details.
  name: Thomson Reuters Documents API
  phrasing_intents:
  - id: Documents_GetAll
    intent: List company documents
    question: How do I list all documents in a company's GoFileRoom?
  - id: Documents_Create
    intent: Create a document record
    question: How do I create a new document record in GoFileRoom?
  - id: Documents_GetOne
    intent: Get a document
    question: How do I look up one document by its ID?
  - id: Documents_Update
    intent: Update a document
    question: How do I change a document's name or folder?
  - id: Documents_Delete
    intent: Delete a document
    question: How do I delete a document by its ID?
  - id: Documents_multipleDocumentExport
    intent: Export several documents
    question: How do I export multiple documents at once?
  - id: Documents_ConvertToPdf
    intent: Convert a document to PDF
    question: How do I convert a GoFileRoom document to PDF?
  - id: Documents_DocumentSearch
    intent: Search documents in a drawer
    question: How do I search documents in a GoFileRoom drawer?
  phrasing_ops: 36
  slug: thomson-reuters-documents-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Domains API from Thomson Reuters — 3 operation(s) for domains.
  name: Thomson Reuters Domains API
  phrasing_intents:
  - id: getOrgDomainList
    intent: List an organisation's email domains
    question: Which email domains does an organisation have configured in Collaborate?
  - id: addOrgDomain
    intent: Add an email domain to an organisation
    question: How do I add a company's email domain to an organisation?
  - id: getOrgDomain
    intent: Get an organisation domain
    question: What URL and status is a particular domain set to?
  - id: moveOrgDomain
    intent: Move an organisation domain to another organisation
    question: How do I move a domain with its users to a different organisation?
  - id: updateOrgDomain
    intent: Update an organisation domain
    question: Can I change the URL of a domain an organisation already has?
  - id: archiveOrgDomain
    intent: Archive an organisation domain
    question: Can I remove a domain from an organisation's email list?
  - id: RetrieveAListOfDomains
    intent: List ONESOURCE domains
    question: What domains are available in ONESOURCE?
  phrasing_ops: 7
  slug: thomson-reuters-domains-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Domains-📦 Version 1 Endpoints API from Thomson Reuters — 1 operation(s) for domains-📦 version 1 endpoints.
  name: Thomson Reuters Domains-📦 Version 1 Endpoints API
  phrasing_intents:
  - id: RetrieveAListOfDomains
    intent: List domains in ONESOURCE (deprecated)
    question: Which domains are available in ONESOURCE through the deprecated v1 endpoint?
  phrasing_ops: 1
  slug: thomson-reuters-domains-version-1-endpoints-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Domains-📦 Version 2 Endpoints API from Thomson Reuters — 2 operation(s) for domains-📦 version 2 endpoints.
  name: Thomson Reuters Domains-📦 Version 2 Endpoints API
  phrasing_intents:
  - id: domainUpdateRequest
    intent: Update a domain record
    question: How do I change the alternate name of a domain record?
  - id: fetchAllDomainsV3
    intent: List domains in ONESOURCE
    question: Which domains are in ONESOURCE?
  phrasing_ops: 2
  slug: thomson-reuters-domains-version-2-endpoints-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/documents-api/v1
  baseurl_source: declared
  description: Use the DownloadLinks endpoint to get a link to download an existing document.
  name: Thomson Reuters Download Links API
  phrasing_intents:
  - id: postDownloadLinks
    intent: Get a download link for a document
    question: How do I get a download link for a document I uploaded?
  phrasing_ops: 1
  slug: thomson-reuters-downloadlinks-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: Drawer
  name: Thomson Reuters Drawer API
  phrasing_intents:
  - id: Drawer_GetDrawersForTheUserV1
    intent: List drawers a user can access
    question: Which drawers can I access?
  phrasing_ops: 1
  slug: thomson-reuters-drawer-api
- baseURL: https://api.onesourcetax.com
  baseurl_source: contract
  description: The Due Dates API from Thomson Reuters — 4 operation(s) for due dates.
  name: Thomson Reuters Due Dates API
  phrasing_intents:
  - id: getCalendarDueDatesV1
    intent: Search tax due dates
    question: When are the sales tax filings due for a client?
  - id: postCalendarDueDatesV1
    intent: Schedule a due date from an obligation
    question: How do I schedule a due date from an existing obligation?
  - id: getCalendarDueDatesV1Filters
    intent: Get filter values for due dates
    question: What values can I filter my due dates by?
  - id: patchCalendarDueDatesV1ById
    intent: Update a due date
    question: Can I change the due date or reminder on an existing due date?
  - id: postCalendarDueDatesV1Custom
    intent: Create a custom due date
    question: How do I add a due date for a form that isn't an obligation?
  phrasing_ops: 5
  slug: thomson-reuters-due-dates-api
- baseURL: https://api.onesourcetax.com/income-tax/e-file
  baseurl_source: contract
  description: The E-file Document Lifecycle API from Thomson Reuters — 5 operation(s) for e-file document lifecycle.
  name: Thomson Reuters E-file Document Lifecycle API
  phrasing_intents:
  - id: CreatesAnE-fileDocumentForAGivenBinderId
    intent: Create an e-file document for a binder
    question: How do I e-file a return for a given binder?
  - id: TriggersMultipleE-filesForAGivenBinderId
    intent: Create several e-files for a binder
    question: Can I e-file multiple returns for a binder in one call?
  - id: TriggersMultipleE-filesForAGivenBinderIdBasedOnEfileTypeIdAndJurisdictionId
    intent: Create e-files by type and jurisdiction
    question: Can I e-file only certain types for specific jurisdictions?
  - id: RetrieveAZipFileWithE-fileValidations
    intent: Download e-file validation results
    question: Where do I get the validation results for my e-file?
  - id: CreatesAnE-fileValidationForAGivenBinderId
    intent: Validate an e-file document
    question: How do I validate an e-file I already created?
  - id: CheckStatusOfAnE-fileCreationProcessByBinderIdAndProcessId
    intent: Check an e-file creation process
    question: Has my e-file been created yet?
  phrasing_ops: 6
  slug: thomson-reuters-e-file-document-lifecycle-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file Document Lifecycle V1 API from Thomson Reuters — 3 operation(s) for e-file document lifecycle v1.
  name: Thomson Reuters E-file Document Lifecycle V1 API
  phrasing_intents:
  - id: ValidatesE-file
    intent: Validate an e-file across jurisdictions
    question: How do I check whether an e-file passes validation in every state?
  - id: TriggersE-fileCreation
    intent: Start e-file creation for a return
    question: How do I trigger a new e-file for a tax return across jurisdictions?
  - id: ListOfE-fileCreation/validation
    intent: Check an e-file create or validate job
    question: Has my e-file create job finished?
  phrasing_ops: 3
  slug: thomson-reuters-e-file-document-lifecycle-v1-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file Document Lifecycle V2 API from Thomson Reuters — 2 operation(s) for e-file document lifecycle v2.
  name: Thomson Reuters E-file Document Lifecycle V2 API
  phrasing_intents:
  - id: ValidatesE-fileV2
    intent: Validate an e-file across jurisdictions
    question: How do I check whether an e-file passes validation in every state?
  - id: TriggersE-fileCreationV2
    intent: Create an e-file for a tax return
    question: How do I start e-file creation for a tax return across jurisdictions?
  phrasing_ops: 2
  slug: thomson-reuters-e-file-document-lifecycle-v2-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file Document V1 API from Thomson Reuters — 5 operation(s) for e-file document v1.
  name: Thomson Reuters E-file Document V1 API
  phrasing_intents:
  - id: RetrieveTheXmlFile
    intent: Download an e-file or validation file by job ID
    question: How do I download the e-file or validation file for an e-file job?
  - id: RetrieveTheXmlE-files
    intent: Download an e-file for a tax return
    question: How do I download the e-file for a completed tax return?
  - id: ReturnsGeneratedE-fileInPDF
    intent: Download a generated e-file PDF
    question: How do I download an e-file that was already generated for a state return?
  - id: getV1YearsByYearTaxReturnsByTaxReturnIdEFiles
    intent: List e-files for a tax return
    question: Which e-files have been generated for a single tax return?
  - id: getV1YearsByYearTaxReturnsByTaxReturnIdEFilesByEfileDocumentId
    intent: Download one e-file document
    question: How do I download a specific e-file document from a return?
  phrasing_ops: 5
  slug: thomson-reuters-e-file-document-v1-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file Document V2 API from Thomson Reuters — 1 operation(s) for e-file document v2.
  name: Thomson Reuters E-file Document V2 API
  phrasing_intents:
  - id: ReturnsGeneratedE-fileInPDFV2
    intent: Download a generated e-file as PDF
    question: How do I download the e-file PDF for a tax return?
  phrasing_ops: 1
  slug: thomson-reuters-e-file-document-v2-api
- baseURL: https://api.onesourcetax.com/income-tax/e-file
  baseurl_source: contract
  description: The E-file Documents API from Thomson Reuters — 2 operation(s) for e-file documents.
  name: Thomson Reuters E-file Documents API
  phrasing_intents:
  - id: RetrieveAListOfE-file
    intent: List e-files in a binder
    question: Which e-files are attached to a particular tax binder?
  - id: RetrieveAnE-fileDocument
    intent: Get one e-file document
    question: How do I download a specific e-file document from a binder?
  phrasing_ops: 2
  slug: thomson-reuters-e-file-documents-api
- baseURL: https://api.onesourcetax.com/income-tax/e-file
  baseurl_source: contract
  description: The E-file IRS Lifecycle API from Thomson Reuters — 6 operation(s) for e-file irs lifecycle.
  name: Thomson Reuters E-file IRS Lifecycle API
  phrasing_intents:
  - id: RetrievesAYearlyE-fileStatusEventList
    intent: List e-file status events for a year
    question: Which e-file status events happened in a given year?
  - id: RetrievesAnE-fileStatusEventList
    intent: List E-file status events for a binder
    question: What status events have happened on an E-file binder?
  - id: RetrievesE-fileAcknowledgementEvents
    intent: List e-file acknowledgement details for a binder
    question: Did the e-file for a binder get acknowledged, and when?
  - id: TriggersMultipleE-filesE-filesSubmissions
    intent: E-file several binders at once
    question: How do I file many tax forms in one batch with OneSource?
  - id: TriggersMultipleE-filesSubmissions
    intent: Trigger e-file submissions for multiple binders
    question: How do I kick off IRS e-filing for a whole collection of binders at once?
  - id: RetrievesAnE-fileStatusDetails
    intent: Get e-file status details for a binder
    question: What is the e-file status of a specific binder?
  phrasing_ops: 6
  slug: thomson-reuters-e-file-irs-lifecycle-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file IRS Lifecycle V1 API from Thomson Reuters — 5 operation(s) for e-file irs lifecycle v1.
  name: Thomson Reuters E-file IRS Lifecycle V1 API
  phrasing_intents:
  - id: SubmitsE-file
    intent: Submit an e-file for a tax return
    question: How do I e-file a tax return across jurisdictions?
  - id: ListsTheE-fileStatuses
    intent: Check the status of an e-file
    question: Has the e-file I submitted been accepted by the IRS?
  - id: ListTheE-fileStatusDetails
    intent: Get e-file status details for a tax return
    question: What are the detailed status messages for an e-file?
  - id: ListTheE-fileStatusBySubmittedTaxReturn
    intent: Check the e-file status of a submitted job
    question: Has my e-file job been accepted yet?
  - id: RetrievesTheRejectedMessage
    intent: Get rejection messages for a tax return
    question: Why was a tax return rejected, and by which jurisdiction?
  phrasing_ops: 5
  slug: thomson-reuters-e-file-irs-lifecycle-v1-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file IRS Lifecycle V2 API from Thomson Reuters — 3 operation(s) for e-file irs lifecycle v2.
  name: Thomson Reuters E-file IRS Lifecycle V2 API
  phrasing_intents:
  - id: SubmitsE-fileV2
    intent: Submit a tax return for e-filing
    question: How do I e-file a tax return across jurisdictions in GoSystem?
  - id: ListsTheE-fileStatusesV2
    intent: Get e-file status for a year
    question: Has the IRS accepted the e-file I submitted?
  - id: RetrievesTheRejectedMessageV2
    intent: Get the rejection reason for an e-file
    question: Why was my e-file rejected?
  phrasing_ops: 3
  slug: thomson-reuters-e-file-irs-lifecycle-v2-api
- baseURL: https://api.onesourcetax.com/income-tax/e-file
  baseurl_source: contract
  description: The E-file Reference API from Thomson Reuters — 2 operation(s) for e-file reference.
  name: Thomson Reuters E-file Reference API
  phrasing_intents:
  - id: RetrievesE-fileJurisdictions
    intent: List e-file jurisdictions
    question: Which states and localities accept e-filed tax returns?
  - id: RetrievesE-fileTypes
    intent: List e-file types for a year and return type
    question: Which e-file types are available for a given tax return type in a year?
  phrasing_ops: 2
  slug: thomson-reuters-e-file-reference-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file Reference V1 API from Thomson Reuters — 1 operation(s) for e-file reference v1.
  name: Thomson Reuters E-file Reference V1 API
  phrasing_intents:
  - id: ListOfE-fileJurisdictions
    intent: List e-file jurisdictions
    question: Which states and localities can I e-file to?
  phrasing_ops: 1
  slug: thomson-reuters-e-file-reference-v1-api
- baseURL: https://api.thomsonreuters.com/gosystem/e-files
  baseurl_source: declared
  description: The E-file Reference V2 API from Thomson Reuters — 1 operation(s) for e-file reference v2.
  name: Thomson Reuters E-file Reference V2 API
  phrasing_intents:
  - id: ListOfE-fileJurisdictionsV2
    intent: List e-file jurisdictions
    question: Which states and localities can I e-file in?
  phrasing_ops: 1
  slug: thomson-reuters-e-file-reference-v2-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/state-apportionment/odata/v1
  baseurl_source: contract
  description: Effective Rate – for every entity, group, and jurisdiction selected, this report provides an effective tax rate derived by multiplying the apportionment percentage and tax rate. You can select which t
  name: Thomson Reuters Effective Rate Data API
  phrasing_intents:
  - id: getEffectiveRateData
    intent: Query effective rate data
    question: How do I get the effective rate for a currency pair?
  phrasing_ops: 1
  slug: thomson-reuters-effective-rate-data-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: The EffectiveTaxRate API from Thomson Reuters — 1 operation(s) for effectivetaxrate.
  name: Thomson Reuters Effective Tax Rate API
  phrasing_intents:
  - id: getOdataV1EffectiveTaxRate
    intent: Get effective tax rates for the period
    question: What was the effective tax rate for a company's profit this period?
  phrasing_ops: 1
  slug: thomson-reuters-effectivetaxrate-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Efile Attachments API from Thomson Reuters — 5 operation(s) for efile attachments.
  name: Thomson Reuters Efile Attachments API
  phrasing_intents:
  - id: postBetaEfileAttachments
    intent: Attach a file to an e-filed tax return
    question: How do I attach a new document to a tax return I'm e-filing?
  - id: getBetaEfileAttachmentsByJurisdictionAttachmentCodeByAttachmentName
    intent: Download an e-file attachment
    question: How do I download a document already attached to a tax return?
  - id: putBetaEfileAttachmentsByJurisdictionAttachmentCodeByAttachmentName
    intent: Update an existing e-file attachment
    question: How do I change the description of a document already attached to a return?
  - id: deleteBetaEfileAttachmentsByJurisdictionAttachmentCodeByAttachmentName
    intent: Delete an e-file attachment
    question: How do I remove a document from a tax return I'm e-filing?
  - id: getBetaEfileAttachmentsMetadata
    intent: List attachments on the open e-file return
    question: What attachments are on the e-file return I have open?
  - id: getBetaEfileJurisdictionsAttachmentCodes
    intent: List attachment codes for enabled jurisdictions
    question: Which attachment codes are accepted for the jurisdictions enabled on my return?
  - id: getBetaEfileJurisdictionAttachmentDetailsByJurisdictionAttachmentCode
    intent: Get attachment details for a jurisdiction code
    question: What file types and form details does a given jurisdiction attachment code support?
  phrasing_ops: 7
  slug: thomson-reuters-efile-attachments-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance
  baseurl_source: declared
  description: The Efiling API from Thomson Reuters — 3 operation(s) for efiling.
  name: Thomson Reuters Efiling API
  phrasing_intents:
  - id: Efiling_ProcessEfilingOperations
    intent: Start an e-filing operation on a return
    question: How do I submit an e-file for a tax return?
  - id: Efiling_GetFilingActionStatus
    intent: Check the status of an e-filing operation
    question: Has my e-filing operation finished yet?
  - id: Efiling_GetEFilerExportDataForDownload
    intent: Download e-filing artifacts
    question: Where do I download the e-filing results after submission?
  phrasing_ops: 3
  slug: thomson-reuters-efiling-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/employee
  baseurl_source: declared
  description: The Employee API from Thomson Reuters — 4 operation(s) for employee.
  name: Thomson Reuters Employee API
  phrasing_intents:
  - id: Employee_GetEmployees
    intent: List employees in an organization
    question: How do I get every employee record for a client organization?
  - id: Employee_SaveEmployees
    intent: Create an employee in an organization
    question: How do I add a new employee to a client organization?
  - id: Employee_GetEmployeeById
    intent: Get one employee in an organization
    question: How do I look up a single employee by id in an organization?
  - id: Employee_UpdateEmployee
    intent: Update an existing employee
    question: How do I change an employee's email or address?
  - id: Employee_DeleteEmployee
    intent: Delete an employee
    question: How do I remove an employee from an organization?
  - id: Employee_GetEmployeePositionsById
    intent: List an employee's positions
    question: How do I see all positions held by one employee?
  - id: Employee_SaveEmployeePosition
    intent: Add a position to an employee
    question: How do I add a new position to an existing employee?
  - id: Employee_UpdateEmployeePosition
    intent: Update an employee's position
    question: How do I change the end date of an employee's position?
  phrasing_ops: 9
  slug: thomson-reuters-employee-api
- baseURL: https://api.thomsonreuters.com/us/engagementmanager
  baseurl_source: declared
  description: Get list of engagements
  name: Thomson Reuters Engagements API
  phrasing_intents:
  - id: EmMainEndPointsExternalBinderGetEngagementListByClientIdEndpoint
    intent: List a client's engagements
    question: Which engagements are open or finalized for a client?
  - id: EmMainEndPointsEngagementManagementBinderGetBinderExternalEndpoint
    intent: Get an engagement's details
    question: What are the details of a specific engagement?
  phrasing_ops: 2
  slug: thomson-reuters-engagements-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Entertainment Benefit API from Thomson Reuters — 1 operation(s) for entertainment benefit.
  name: Thomson Reuters Entertainment Benefit API
  phrasing_intents:
  - id: EntertainmentBenefit_GetBenefits
    intent: List entertainment benefits
    question: What entertainment benefits has a reporting entity reported?
  phrasing_ops: 1
  slug: thomson-reuters-entertainment-benefit-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Entities API from Thomson Reuters — 11 operation(s) for entities.
  name: Thomson Reuters Entities API
  phrasing_intents:
  - id: RetrievesAListOfExistingEntities
    intent: List entities
    question: Which entities exist in my OneSource administration?
  - id: CreateANewEntity
    intent: Create an entity
    question: How do I add a new company entity to OneSource?
  - id: UpdatesAListOfExistingEntities
    intent: Associate entities with applications
    question: How do I associate several existing entities with an application?
  - id: RetrieveSpecificVersionOfAnExistingEntityWithAllItsAttributes
    intent: Get an entity version
    question: How do I fetch an older version of an entity by its version ID?
  - id: UpdateAnExistingVersionForAParticularEntity
    intent: Update an entity version
    question: How do I change the name or address on an existing entity version?
  - id: RetrieveLatestVersionOfAnExistingEntityWithAllItsAttributes
    intent: Get the latest entity version
    question: What are the current attributes of an entity?
  - id: UpdatesStatusOfExistingEntity
    intent: Disable an entity
    question: How do I deactivate an entity without deleting it?
  - id: UpdateLatestVersionOfAnExistingEntity
    intent: Update an existing entity's latest version
    question: How do I change the address or phone number on an entity I already have?
  phrasing_ops: 24
  slug: thomson-reuters-entities-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Entity Rollup API from Thomson Reuters — 5 operation(s) for entity rollup.
  name: Thomson Reuters Entity Rollup API
  phrasing_intents:
  - id: getRollups
    intent: List entity rollups
    question: Which entity rollups have been created in my account?
  - id: createRollup
    intent: Create an entity rollup
    question: How do I create a new entity rollup?
  - id: getRollupById
    intent: Get an entity rollup
    question: What are the details of one entity rollup?
  - id: updateRollup
    intent: Update an entity rollup
    question: How do I rename or change the status of an existing rollup?
  - id: createNode
    intent: Add an entity to a rollup
    question: How do I add a subsidiary to an entity rollup?
  - id: getRollupNodes
    intent: List nodes in an entity rollup
    question: Which entities are included in a rollup?
  - id: deleteRollupNode
    intent: Remove a node from an entity rollup
    question: How do I remove a subsidiary from a rollup?
  - id: patchEntitiesEntitiesRollupV1RollupsByRollupIdNodesById
    intent: Update a rollup node
    question: How do I change the share percentage of an entity in a rollup?
  phrasing_ops: 9
  slug: thomson-reuters-entity-rollup-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The EntityHierarchy API from Thomson Reuters — 1 operation(s) for entityhierarchy.
  name: Thomson Reuters Entity Hierarchy API
  phrasing_intents:
  - id: EntityHierarchy_CreateEntityHierarchy
    intent: Create an entity group structure
    question: How do I set up a hierarchy of entities for tax reporting?
  - id: EntityHierarchy_DeleteEntityHierarchy
    intent: Delete entity group members
    question: How do I remove members from an entity group?
  - id: EntityHierarchy_UpdateEntityHierarchy
    intent: Update an entity group structure
    question: How do I change the members of an existing entity group?
  phrasing_ops: 3
  slug: thomson-reuters-entityhierarchy-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The EntityMappings API from Thomson Reuters — 2 operation(s) for entitymappings.
  name: Thomson Reuters Entity Mappings API
  phrasing_intents:
  - id: EntityMappings_GetEntityMapInfoById
    intent: Get entity mapping info for an allocation
    question: What source and target entities are mapped in an allocation?
  - id: EntityMappings_CreateEntityMaps
    intent: Create entity mappings for an allocation
    question: How do I map several source entities to target entities in an allocation?
  - id: EntityMappings_UpdateEntityMap
    intent: Update an entity mapping in an allocation
    question: Can I change the target entity of an existing allocation map?
  - id: EntityMappings_DeleteEntityMap
    intent: Delete an entity mapping from an allocation
    question: How do I remove a source-to-target mapping from an allocation?
  phrasing_ops: 4
  slug: thomson-reuters-entitymappings-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/matters-api/v1
  baseurl_source: declared
  description: Use the Events API to retrive events of a matter.
  name: Thomson Reuters Events API
  phrasing_intents:
  - id: MatterEvents_GetEventsForMatter
    intent: List events for a matter
    question: What events have been logged against a matter?
  - id: MatterEvents_PostEvent
    intent: Record an event on a matter
    question: How do I log a new event against a matter?
  - id: MatterEvents_GetEvent
    intent: Get an event by ID
    question: What details are stored for a single event?
  - id: MatterEvents_PatchEvent
    intent: Update an event on a matter
    question: Can I change the person responsible for an event?
  phrasing_ops: 4
  slug: thomson-reuters-events-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Events APIs API from Thomson Reuters — 5 operation(s) for events apis.
  name: Thomson Reuters Events APIs API
  phrasing_intents:
  - id: addEvent
    intent: Add an event to Monument (v5+)
    question: How do I add a new event to Monument through the v5 API version?
  - id: createEvent
    intent: Create an event on a site
    question: How do I create an event on a Monument site through the v1 API?
  - id: siteCategories_1
    intent: Get site categories (v1+)
    question: How do I get the categories available on a Monument site?
  - id: eventCategoriesList
    intent: List event categories for a site
    question: Which event categories are available on a Monument site?
  - id: reSynchronisationFlag_1
    intent: Check the resync flag for events
    question: Has the event data been resynchronized since a given date?
  phrasing_ops: 5
  slug: thomson-reuters-events-apis-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/state-apportionment/odata/v1
  baseurl_source: contract
  description: Operations for querying everywhere data
  name: Thomson Reuters Everywhere Data API
  phrasing_intents:
  - id: getEverywhereData
    intent: Query everywhere data
    question: How do I get everywhere data for a currency pair?
  phrasing_ops: 1
  slug: thomson-reuters-everywhere-data-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Exceptiondomains API from Thomson Reuters — 2 operation(s) for exceptiondomains.
  name: Thomson Reuters Exceptiondomains API
  phrasing_intents:
  - id: getExceptionalDomainList
    intent: List exception domains
    question: Which domains are on the exception list?
  - id: addExceptionalDomain
    intent: Add an exception domain
    question: How do I add a domain to the exception list?
  - id: getExceptionalDomain
    intent: Get an exception domain
    question: What status is a specific exception domain in?
  - id: updateExceptionalDomain
    intent: Update an exception domain
    question: Can I change the URL of an existing exception domain?
  - id: archiveExceptionDomain
    intent: Archive an exception domain
    question: How do I remove a domain from the exception list?
  phrasing_ops: 5
  slug: thomson-reuters-exceptiondomains-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The Exchange Rate Charts (2024+) API from Thomson Reuters — 10 operation(s) for exchange rate charts (2024+).
  name: Thomson Reuters Exchange Rate Charts (2024+) API
  phrasing_intents:
  - id: RetrievesExchangeRateChartsList
    intent: List exchange rate charts for a year
    question: Which exchange rate charts exist for a given tax year?
  - id: CreatesNewExchangeRateChart
    intent: Create an exchange rate chart
    question: How do I create a new exchange rate chart for a tax year?
  - id: putV1ExchangeRateChartsByChartId
    intent: Rename an exchange rate chart
    question: Can I rename an existing exchange rate chart?
  - id: DeletesExchangeRateChart
    intent: Delete an exchange rate chart
    question: How do I delete an exchange rate chart?
  - id: CopiesExchangeRateChart
    intent: Copy an exchange rate chart
    question: Can I copy an existing exchange rate chart?
  - id: UpdatesExchangeRateChartInputConvention
    intent: Change an exchange rate chart's input convention
    question: How do I change how an exchange rate chart applies rates?
  - id: UpdatesExchangeRateChartRead-OnlyStatus
    intent: Make an exchange rate chart read-only
    question: Can I lock an exchange rate chart so it can't be edited?
  - id: RetrievesValidYearCurrencies
    intent: List currencies valid for a year
    question: Which currencies are valid for a given tax year?
  phrasing_ops: 14
  slug: thomson-reuters-exchange-rate-charts-2024-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The ExchangeRateMappings API from Thomson Reuters — 2 operation(s) for exchangeratemappings.
  name: Thomson Reuters Exchange Rate Mappings API
  phrasing_intents:
  - id: ExchangeRateMappings_GetExchangeRateMappings
    intent: List exchange rate maps for an allocation
    question: Which exchange rates are mapped for a given allocation?
  - id: ExchangeRateMappings_AddExchangeRateMapping
    intent: Create an exchange rate map
    question: How do I map a currency exchange rate for an allocation?
  - id: ExchangeRateMappings_GetExchangeRateMappingById
    intent: Get one exchange rate map
    question: What source and effective date type does a single exchange rate map use?
  - id: ExchangeRateMappings_UpdateExchangeRateMapping
    intent: Update an exchange rate map
    question: How do I change the source of an existing exchange rate map?
  - id: ExchangeRateMappings_DeleteTaxCodeMapping
    intent: Delete an exchange rate map
    question: How do I remove an exchange rate map from an allocation?
  phrasing_ops: 5
  slug: thomson-reuters-exchangeratemappings-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The ExchangeRateSources API from Thomson Reuters — 2 operation(s) for exchangeratesources.
  name: Thomson Reuters Exchange Rate Sources API
  phrasing_intents:
  - id: ExchangeRateSources_GetExchangeRateSources
    intent: List exchange rate sources
    question: Which exchange rate sources are configured for my master data?
  - id: ExchangeRateSources_ImportExchangeRates
    intent: Create exchange rate sources
    question: How do I add a new exchange rate source?
  - id: ExchangeRateSources_GetTransactionDateTypes
    intent: List effective date types
    question: What effective date types can I use for exchange rates?
  phrasing_ops: 3
  slug: thomson-reuters-exchangeratesources-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Expense Benefit API from Thomson Reuters — 1 operation(s) for expense benefit.
  name: Thomson Reuters Expense Benefit API
  phrasing_intents:
  - id: ExpenseBenefit_GetBenefits
    intent: List expense benefits for a reporting entity
    question: What expense benefits are recorded for a reporting entity in a pay period?
  phrasing_ops: 1
  slug: thomson-reuters-expense-benefit-api
- baseURL: https://api.onesourcetax.com/api-administration/v1
  baseurl_source: contract
  description: The External API from Thomson Reuters — 2 operation(s) for external.
  name: Thomson Reuters External API
  phrasing_intents:
  - id: getApplications
    intent: List OAuth applications
    question: Which OAuth applications have been registered?
  - id: getApplicationsByApplicationName
    intent: Get an application's details
    question: What are the details of a specific application?
  - id: patchApplicationsByApplicationName
    intent: Rotate an application's consumer key and secret
    question: How do I rotate the consumer key and secret of an application?
  phrasing_ops: 3
  slug: thomson-reuters-external-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The external-licensing-api API from Thomson Reuters — 3 operation(s) for external-licensing-api.
  name: Thomson Reuters External Licensing API
  phrasing_intents:
  - id: linkNamedUsers
    intent: Link named users to a license
    question: How do I assign named users to a module license?
  - id: getLicensing
    intent: Get a company's license licensing
    question: What licenses does my company hold?
  - id: unlinkNamedUsers
    intent: Unlink named users from a license
    question: How do I remove named users from a license?
  phrasing_ops: 3
  slug: thomson-reuters-external-licensing-api-api
- baseURL: https://api.onesourcetax.com/data-hub/v1/ingest
  baseurl_source: contract
  description: The Extractions API from Thomson Reuters — 2 operation(s) for extractions.
  name: Thomson Reuters Extractions API
  phrasing_intents:
  - id: getExtractions
    intent: List extractions
    question: Which extractions have been run on my data?
  - id: createMetadata
    intent: Create an extraction
    question: How do I run a new extraction on my data?
  - id: getScriptExecutionStatus
    intent: Check an extraction's status
    question: Has my extraction finished running?
  phrasing_ops: 3
  slug: thomson-reuters-extractions-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Favourites API API from Thomson Reuters — 1 operation(s) for favourites api.
  name: Thomson Reuters Favourites API
  phrasing_intents:
  - id: getAllFavourites
    intent: List my favourite items by content type
    question: What favourite files, wikis or folders do I have saved in Monument?
  - id: updateFavourite
    intent: Add or remove an item from favourites
    question: How do I bookmark a file or wiki as a favourite?
  phrasing_ops: 2
  slug: thomson-reuters-favourites-api-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The FCOA Cross Reference API from Thomson Reuters — 3 operation(s) for fcoa cross reference.
  name: Thomson Reuters FCOA Cross Reference API
  phrasing_intents:
  - id: getV1YearsByYearFcoa
    intent: List FCOA charts for two years
    question: What FCOA charts exist for a given year and the next?
  - id: getV1FcoaPriorYearChartsByPriorYearChartIdFcoaCurrentYearChartsByCurrentYearChartIdMappedAccounts
    intent: List mapped accounts between years
    question: Which accounts are mapped from the prior year chart to the current year chart?
  - id: patchV1FcoaPriorYearChartsByPriorYearChartIdFcoaCurrentYearChartsByCurrentYearChartIdMappedAccounts
    intent: Map or unmap accounts between years
    question: How do I map an account from the prior year chart to the current year chart?
  - id: getV1FcoaPriorYearChartsByPriorYearChartIdFcoaCurrentYearChartsByCurrentYearChartIdUnmappedAccounts
    intent: List accounts not mapped between years
    question: Which accounts are missing from the current year chart compared with the prior year chart?
  phrasing_ops: 4
  slug: thomson-reuters-fcoa-cross-reference-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The Federal Chart of Accounts (FCOA) API from Thomson Reuters — 6 operation(s) for federal chart of accounts (fcoa).
  name: Thomson Reuters Federal Chart of Accounts (FCOA) API
  phrasing_intents:
  - id: RetrievesAFederalChartOfAccountsList
    intent: List Federal Charts of Accounts
    question: Which Federal Charts of Accounts exist for a given tax year?
  - id: CreatesNewFederalChartOfAccounts
    intent: Create a Federal Chart of Accounts
    question: How do I create a Federal Chart of Accounts for my tax return?
  - id: RetrievesFCOAInformation
    intent: Get a Federal Chart of Accounts
    question: What are the details of one Federal Chart of Accounts?
  - id: UpdatesFCOANameAndMasterchartOption
    intent: Rename a Federal Chart of Accounts
    question: How do I rename a Federal Chart of Accounts?
  - id: DeleteASpecificFederalChartOfAccounts
    intent: Delete a Federal Chart of Accounts
    question: How do I delete a Federal Chart of Accounts?
  - id: RetrievesAccountsAssociatedWithTheFederalChartOfAccounts
    intent: List accounts on a federal chart of accounts
    question: Which accounts are assigned to a federal chart of accounts?
  - id: CreatesANewAccountForAFederalChartOfAccounts
    intent: Add an account to a Federal Chart of Accounts
    question: How do I add a new account to a Federal Chart of Accounts?
  - id: RetrievesAnAccountInFederalChartOfAccounts
    intent: Get an account in a Federal Chart of Accounts
    question: What is the description of one account in a Federal Chart of Accounts?
  phrasing_ops: 12
  slug: thomson-reuters-federal-chart-of-accounts-fcoa-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The Federal Chart of Adjustments API from Thomson Reuters — 5 operation(s) for federal chart of adjustments.
  name: Thomson Reuters Federal Chart of Adjustments API
  phrasing_intents:
  - id: RetrievesAdjustmentCharts
    intent: List adjustment charts for a Federal Chart of Accounts
    question: Which adjustment charts exist for a Federal Chart of Accounts?
  - id: CreatesNewAdjustmentChart
    intent: Create an adjustment chart for a Federal Chart of Accounts
    question: How do I add a new adjustment chart to a Federal Chart of Accounts?
  - id: RetrievesAnAdjustmentChart
    intent: Get an adjustment chart on a Federal Chart of Accounts
    question: What type and name does a specific adjustment chart on a Federal Chart of Accounts have?
  - id: UpdatesAnAdjustmentChartName
    intent: Rename an adjustment chart
    question: How do I rename an adjustment chart on a Federal Chart of Accounts?
  - id: RetrieveAdjustmentsOfAnAdjustmentChart
    intent: List the adjustments in an adjustment chart
    question: Which adjustments are included in a Federal Chart of Accounts adjustment chart?
  - id: AddsNewAdjustment
    intent: Add an adjustment to an adjustment chart
    question: How do I add a new adjustment to an adjustment chart?
  - id: AddsOrRemovesMultipleAccounts
    intent: Add, remove or replace accounts on an adjustment
    question: How do I change the accounts on an adjustment in an adjustment chart?
  - id: DeletesAnAdjustmentChart
    intent: Delete an adjustment chart
    question: How do I remove an adjustment chart from the Federal Chart of Adjustments?
  phrasing_ops: 8
  slug: thomson-reuters-federal-chart-of-adjustments-api
- baseURL: https://api.onesourcetax.com
  baseurl_source: contract
  description: The Fields API from Thomson Reuters — 1 operation(s) for fields.
  name: Thomson Reuters Fields API
  phrasing_intents:
  - id: getCalendarFieldsV1
    intent: List calendar fields available to me
    question: Which calendar fields can I use for due dates?
  phrasing_ops: 1
  slug: thomson-reuters-fields-api
- baseURL: https://api.onesourcetax.com/data-hub/v1/ingest
  baseurl_source: contract
  description: The Files API from Thomson Reuters — 4 operation(s) for files.
  name: Thomson Reuters Files API
  phrasing_intents:
  - id: getAllFiles
    intent: List files available for ingestion
    question: Which files are available to ingest?
  - id: createFile
    intent: Create a file for data ingestion
    question: How do I register a new file for ingestion?
  - id: getFile
    intent: Get a file's metadata
    question: What metadata is stored for a file?
  - id: updateMetadata
    intent: Update a file's metadata
    question: Can I change the delimiter or year of an existing file?
  - id: uploadFile
    intent: Upload a file's data
    question: How do I upload the actual data into a file?
  - id: uploadJsonFile
    intent: Save JSON data into a file
    question: Can I save JSON data directly into an ingest file?
  phrasing_ops: 6
  slug: thomson-reuters-files-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The Filing API from Thomson Reuters — 1 operation(s) for filing.
  name: Thomson Reuters Filing API
  phrasing_intents:
  - id: postFirmflowApiFilingResetChecklists
    intent: Reset checklists on a workflow
    question: How do I clear the checklists on a workflow so it can be reworked?
  phrasing_ops: 1
  slug: thomson-reuters-filing-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Financial Hierarchy Service API from Thomson Reuters — 4 operation(s) for financial hierarchy service.
  name: Thomson Reuters Financial Hierarchy Service API
  phrasing_intents:
  - id: createLevel4Node
    intent: Create a custom Level 4 node
    question: How do I add a custom Level 4 node under a Level 3 node?
  - id: updateLevel4Node
    intent: Rename a custom Level 4 node
    question: How do I rename an existing Level 4 node?
  - id: getAllNodes
    intent: List financial hierarchy nodes
    question: What nodes exist in the financial hierarchy?
  - id: getHierarchyBranches
    intent: List financial hierarchy branches
    question: Which branches make up the financial hierarchy?
  phrasing_ops: 4
  slug: thomson-reuters-financial-hierarchy-service-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The FirmFlow API from Thomson Reuters — 3 operation(s) for firmflow.
  name: Thomson Reuters Firm Flow API
  phrasing_intents:
  - id: Post_RollForward
    intent: Roll forward a workflow folder
    question: How do I create a new folder by rolling forward an existing workflow folder?
  - id: getFirmflowApiFirmflowGetServiceTypeList
    intent: List service types for a drawer
    question: Which service types are available in a particular drawer?
  - id: getFirmflowApiFirmflowGetFirmFlowPermissionsList
    intent: List permissions for a workflow
    question: Who has permission to work on a given workflow in a drawer?
  phrasing_ops: 3
  slug: thomson-reuters-firmflow-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: FirmFlowReports
  name: Thomson Reuters Firm Flow Reports API
  phrasing_intents:
  - id: FirmFlowReports_FirmFlowReportsData
    intent: Get the tracking report by deliverable (v1)
    question: How do I see which deliverables are in progress for a drawer?
  - id: FirmFlowReports_FirmFlowReportsDataV2
    intent: Track a deliverable through its workflow (v2)
    question: How do I see the tracking report for a document deliverable in the v2 API?
  - id: FirmFlowReports_FirmFlowReportsDataV3
    intent: Track a deliverable through its workflow (v3)
    question: What does the v3 API show for a deliverable's workflow status?
  - id: FirmFlowReports_FirmFlowReportsByWorkflow
    intent: Get the tracking report by workflow (v1)
    question: How do I see all workflows in progress for a drawer?
  - id: FirmFlowReports_FirmFlowReportsByWorkflowV2
    intent: Track workflow progress by workflow (v2)
    question: How do I see how work items are progressing under a given workflow in v2?
  - id: FirmFlowReports_FirmFlowReportsByWorkflowV3
    intent: Track workflow progress by workflow (v3)
    question: What does the v3 API return for workflow progress tracking?
  - id: FirmFlowReports_GetFirmFlowDrawersForTheUser
    intent: List drawers accessible in FirmFlow
    question: Which FirmFlow drawers can I access?
  phrasing_ops: 7
  slug: thomson-reuters-firmflowreports-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The FiscalCalendar API from Thomson Reuters — 2 operation(s) for fiscalcalendar.
  name: Thomson Reuters Fiscal Calendar API
  phrasing_intents:
  - id: getFiscalCalendar
    intent: List fiscal calendars
    question: Which fiscal calendars are available for a company?
  - id: getFiscalCalendar('{FiscalCalendarId}')
    intent: Get a fiscal calendar by key
    question: How do I look up one fiscal calendar by its key?
  phrasing_ops: 2
  slug: thomson-reuters-fiscalcalendar-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/documents-api/v1
  baseurl_source: declared
  description: Use the Folders endpoint to get information about folders that are used to organize documents.
  name: Thomson Reuters Folders API
  phrasing_intents:
  - id: Folders_GetAll
    intent: List all folders in the company
    question: Which folders exist in my company's document management system?
  - id: Folders_GetOne
    intent: Get a folder by id
    question: How do I look up one folder's details?
  phrasing_ops: 2
  slug: thomson-reuters-folders-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: Operations related to retrieving document status
  name: Thomson Reuters Get Document Status API
  phrasing_intents:
  - id: getByIdStatus
    intent: Get the processing status of an eDocument
    question: Has my e-invoice been processed yet?
  phrasing_ops: 1
  slug: thomson-reuters-get-document-status-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Get Locator and Binder ID API from Thomson Reuters — 1 operation(s) for get locator and binder id.
  name: Thomson Reuters Get Locator and Binder ID API
  phrasing_intents:
  - id: ListOfLocatorsAlongWithBinderID
    intent: List locators and binder IDs for an account
    question: Which binder IDs are available for an account's trial balance?
  phrasing_ops: 1
  slug: thomson-reuters-get-locator-and-binder-id-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Get Template API from Thomson Reuters — 1 operation(s) for get template.
  name: Thomson Reuters Get Template API
  phrasing_intents:
  - id: ListOfTemplateIDs
    intent: List templates for a trial balance import type
    question: Which templates can I import into a trial balance binder?
  phrasing_ops: 1
  slug: thomson-reuters-get-template-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The group-controller API from Thomson Reuters — 1 operation(s) for group-controller.
  name: Thomson Reuters Group Controller API
  phrasing_intents:
  - id: getGroups
    intent: List user groups
    question: Which user groups exist in my company?
  phrasing_ops: 1
  slug: thomson-reuters-group-controller-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Groups Management API from Thomson Reuters — 1 operation(s) for groups management.
  name: Thomson Reuters Groups Management API
  phrasing_intents:
  - id: TriggerCreateGroup
    intent: Assign or update a user's group memberships
    question: How do I assign a user to new groups?
  - id: TriggerDeleteGroup
    intent: Remove a user from groups
    question: How do I take a user out of certain groups?
  - id: GetGroupsByUser
    intent: List a user's group memberships
    question: Which groups is a particular user a member of?
  phrasing_ops: 3
  slug: thomson-reuters-groups-management-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Health Check Controller
  name: Thomson Reuters Health Check Controller API
  phrasing_intents:
  - id: checkHealthStatusUsingGET
    intent: Check the service health status
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: thomson-reuters-health-check-controller-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Housing Benefit API from Thomson Reuters — 1 operation(s) for housing benefit.
  name: Thomson Reuters Housing Benefit API
  phrasing_intents:
  - id: HousingBenefit_GetBenefits
    intent: List housing benefit claims
    question: How do I see all housing benefit claims for a reporting entity?
  phrasing_ops: 1
  slug: thomson-reuters-housing-benefit-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Housing Detail API from Thomson Reuters — 1 operation(s) for housing detail.
  name: Thomson Reuters Housing Detail API
  phrasing_intents:
  - id: HouseDetail_GetBenefits
    intent: Get housing benefits for a reporting entity
    question: What housing benefits does a reporting entity receive in a period?
  phrasing_ops: 1
  slug: thomson-reuters-housing-detail-api
- baseURL: https://api.onesourcetax.com/da/v1
  baseurl_source: contract
  description: The Img API from Thomson Reuters — 1 operation(s) for img.
  name: Thomson Reuters Img API
  phrasing_intents:
  - id: getImgAuth
    intent: Get authentication for the image service
    question: How do I get an authentication token for the image service?
  phrasing_ops: 1
  slug: thomson-reuters-img-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: Index
  name: Thomson Reuters Index API
  phrasing_intents:
  - id: Index_GetDocumentIndexesForDrawerV1
    intent: List indexes set up for a drawer
    question: Which document indexes are configured for a drawer?
  - id: Index_GetAllListTypeIndexData
    intent: List all values of a list-type index
    question: What values exist in a list-type index?
  - id: Index_GetDocumentChildIndexesForDrawer
    intent: List child values of an index
    question: What child values come under a parent index value?
  - id: Index_ValidateIndexesV1
    intent: Check whether indexes are valid
    question: How do I verify that a set of indexes is valid?
  - id: Index_GetDynamicRulesForIndex
    intent: Get an index's dynamic rules
    question: What dynamic rules are configured for an index?
  - id: Index_LookupListFind
    intent: Autocomplete values for a lookup index
    question: How do I autocomplete values in a lookup list index?
  phrasing_ops: 6
  slug: thomson-reuters-index-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2/imports
  baseurl_source: declared
  description: The IndirectTaxImports API from Thomson Reuters — 5 operation(s) for indirecttaximports.
  name: Thomson Reuters Indirect Tax Imports API
  phrasing_intents:
  - id: IndirectTaxImports_imports
    intent: List indirect tax import tasks
    question: Which indirect tax import tasks have I run?
  - id: IndirectTaxImports_ImportData
    intent: Import indirect tax data
    question: How do I import indirect tax data into the system?
  - id: IndirectTaxImports_FetchStatus
    intent: Get the status of an indirect tax import
    question: Has my indirect tax import finished?
  - id: IndirectTaxImports_FetchUploadStatus
    intent: Get the upload status of an indirect tax file
    question: Is the file upload for my indirect tax import complete?
  - id: IndirectTaxImports_ImportRerun
    intent: Re-run an indirect tax import
    question: Can I re-run an indirect tax import that failed?
  - id: IndirectTaxImports_DeleteImportData
    intent: Delete an indirect tax import task
    question: Can I delete an indirect tax import task?
  - id: IndirectTaxImports_ProcessImport
    intent: Process an indirect tax import
    question: How do I process an indirect tax import after uploading data?
  - id: IndirectTaxImports_uploadData
    intent: Upload indirect tax data to an import
    question: How do I upload data into an indirect tax import?
  phrasing_ops: 8
  slug: thomson-reuters-indirecttaximports-api
- baseURL: https://api.onesourcetax.com/data-hub/v1/ingest
  baseurl_source: contract
  description: The Ingest Extension Service API from Thomson Reuters — 6 operation(s) for ingest extension service.
  name: Thomson Reuters Ingest Extension Service API
  phrasing_intents:
  - id: createPreviewData_1
    intent: Preview an uploaded Excel file
    question: How do I preview a worksheet in an Excel file I uploaded?
  - id: getPreviewRecord_1
    intent: Get an Excel file preview
    question: What does the preview of an uploaded Excel file look like?
  - id: getPreviewOfRecords
    intent: List previewed records from an Excel file
    question: Can I page through the rows parsed from an Excel file preview?
  - id: getIngestRecordsPreview
    intent: Preview records from a delimited file
    question: Can I see the first few rows of a delimited file I ingested?
  - id: getNamedRanges
    intent: List named ranges in an Excel file
    question: Which named ranges exist in an uploaded Excel file?
  - id: getTabDetails
    intent: List worksheets in an Excel file
    question: Which worksheets are in an uploaded Excel file?
  phrasing_ops: 6
  slug: thomson-reuters-ingest-extension-service-api
- baseURL: https://api.onesourcetax.com/data-hub/v1/ingest
  baseurl_source: contract
  description: The Ingestions API from Thomson Reuters — 2 operation(s) for ingestions.
  name: Thomson Reuters Ingestions API
  phrasing_intents:
  - id: getIngestions
    intent: List ingestions for a client
    question: Which ingestions have I uploaded for a client?
  - id: getIngestionById
    intent: Get an ingestion's details
    question: What metadata is stored for one ingestion?
  - id: removeIngestDetails
    intent: Delete an ingestion
    question: Can I remove an ingestion I uploaded by mistake?
  - id: updateMetadata_1
    intent: Rename or reassign an ingestion
    question: Can I rename an ingestion or change its year and period?
  phrasing_ops: 4
  slug: thomson-reuters-ingestions-api
- baseURL: https://api.onesourcetax.com
  baseurl_source: contract
  description: The Instances API from Thomson Reuters — 1 operation(s) for instances.
  name: Thomson Reuters Instances API
  phrasing_intents:
  - id: Instances_POST
    intent: Search workflow instances
    question: Which workflow instances were created under a given template?
  phrasing_ops: 1
  slug: thomson-reuters-instances-api
- baseURL: https://api.onesourcetax.com/data-hub/v1/ingest
  baseurl_source: contract
  description: The Integrations API from Thomson Reuters — 2 operation(s) for integrations.
  name: Thomson Reuters Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List pre-configured application integrations
    question: Which pre-configured application integrations are available?
  - id: getIntegrationById
    intent: Get a pre-configured application integration
    question: How do I look up one pre-configured integration by id?
  phrasing_ops: 2
  slug: thomson-reuters-integrations-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The International 5471 Schedule C (2018+) API from Thomson Reuters — 2 operation(s) for international 5471 schedule c (2018+).
  name: Thomson Reuters International 5471 Schedule C (2018+) API
  phrasing_intents:
  - id: getV1FcoaByChartIdForm5471ScheduleCMappedAccounts
    intent: List accounts mapped to Schedule C OCI lines
    question: Which accounts are mapped to Form 5471 Schedule C OCI lines for a chart?
  - id: patchV1FcoaByChartIdForm5471ScheduleCMappedAccounts
    intent: Map Form 5471 Schedule C OCI lines to accounts
    question: How do I link the Schedule C OCI lines to specific accounts in a chart?
  - id: getV1FcoaByChartIdForm5471ScheduleCUnmappedAccounts
    intent: List accounts not mapped to Schedule C OCI lines
    question: What accounts are NOT mapped to Schedule C OCI lines on a chart?
  phrasing_ops: 3
  slug: thomson-reuters-international-5471-schedule-c-2018-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The International 5471 Schedule M (2018+) API from Thomson Reuters — 2 operation(s) for international 5471 schedule m (2018+).
  name: Thomson Reuters International 5471 Schedule M (2018+) API
  phrasing_intents:
  - id: getV1FcoaByChartIdForm5471ScheduleMMappedAccounts
    intent: List accounts mapped to Schedule M
    question: Which accounts are mapped to Form 5471 Schedule M lines on a chart?
  - id: patchV1FcoaByChartIdForm5471ScheduleMMappedAccounts
    intent: Map Schedule M accounts for Form 5471
    question: How do I map Schedule M accounts for Form 5471 in a chart?
  - id: getV1FcoaByChartIdForm5471ScheduleMUnmappedAccounts
    intent: List accounts not mapped to Schedule M
    question: Which accounts are NOT mapped to Schedule M lines on a chart?
  phrasing_ops: 3
  slug: thomson-reuters-international-5471-schedule-m-2018-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The International Chart of Accounts Cross Reference (2018+) API from Thomson Reuters — 2 operation(s) for international chart of accounts cross reference (2018+).
  name: Thomson Reuters International Chart of Accounts Cross Reference (2018+) API
  phrasing_intents:
  - id: getV1FcoaByFcoaChartIdInternationalSummaryChartByChartIdMappedAccounts
    intent: List accounts mapped to an international summary chart
    question: Which accounts are mapped to an international summary chart?
  - id: patchV1FcoaByFcoaChartIdInternationalSummaryChartByChartIdMappedAccounts
    intent: Add or remove accounts on an international summary chart
    question: How do I add accounts to an international summary chart?
  - id: getV1FcoaByFcoaChartIdInternationalSummaryChartByChartIdUnmappedAccounts
    intent: List accounts not mapped to an international summary chart
    question: Which accounts are missing from an international summary chart?
  phrasing_ops: 3
  slug: thomson-reuters-international-chart-of-accounts-cross-reference-2018-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The International Sourcing Charts (2018+) API from Thomson Reuters — 6 operation(s) for international sourcing charts (2018+).
  name: Thomson Reuters International Sourcing Charts (2018+) API
  phrasing_intents:
  - id: getV1InternationalSourcingCharts
    intent: List international sourcing charts
    question: Which international sourcing charts exist for a given year?
  - id: createsNewInternationalSourcingChart.
    intent: Create an international sourcing chart
    question: How do I create a new international sourcing chart for a tax year?
  - id: CreatesACopyOfAnExistingInternationalSourcingChart.
    intent: Copy an international sourcing chart
    question: Can I duplicate an existing international sourcing chart?
  - id: putV1InternationalSourcingChartsByChartId
    intent: Rename an international sourcing chart
    question: How do I rename an existing international sourcing chart?
  - id: putV1InternationalSourcingChartsByChartIdReadOnlyStatus
    intent: Set read-only status on a sourcing chart
    question: Can I make an international sourcing chart read-only?
  - id: getV1InternationalSourcingChartsByChartIdAssignedSourceCodes
    intent: List source codes assigned to a sourcing chart
    question: Which source codes are assigned to a given international sourcing chart?
  - id: patchV1InternationalSourcingChartsByChartIdAssignedSourceCodes
    intent: Add or remove source codes on a sourcing chart
    question: How do I add a source code to an international sourcing chart?
  - id: getV1InternationalSourcingChartsByChartIdUnassignedSourceCodes
    intent: List source codes not assigned to a sourcing chart
    question: Which source codes are still available to assign to a sourcing chart?
  phrasing_ops: 8
  slug: thomson-reuters-international-sourcing-charts-2018-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The International Summary Chart (2018+) API from Thomson Reuters — 6 operation(s) for international summary chart (2018+).
  name: Thomson Reuters International Summary Chart (2018+) API
  phrasing_intents:
  - id: getV1InternationalSummaryCharts
    intent: List international summary charts
    question: Which international summary charts are available for a given year?
  - id: createsNewInternationalSummaryChart.
    intent: Create an international summary chart
    question: How do I create a new international summary chart?
  - id: CreatesACopyOfAnExistingInternationalSummaryChart.
    intent: Copy an international summary chart
    question: Can I copy an existing international summary chart?
  - id: getV1AccountTypes
    intent: List account types for summary charts
    question: What account types can I use in an international summary chart?
  - id: patchV1InternationalSummaryChartsByChartIdAccounts
    intent: Add, delete or update summary chart accounts
    question: How do I add or remove accounts from an international summary chart?
  - id: getV1InternationalSummaryChartsByChartIdAccounts
    intent: List accounts on a summary chart
    question: Which accounts are on a particular international summary chart?
  - id: DeletesAInternationalSummaryChart.
    intent: Delete an international summary chart
    question: How do I delete an international summary chart?
  - id: putV1InternationalSummaryChartsByChartId
    intent: Rename an international summary chart
    question: Can I rename an existing international summary chart?
  phrasing_ops: 9
  slug: thomson-reuters-international-summary-chart-2018-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The InvoiceAllocations API from Thomson Reuters — 4 operation(s) for invoiceallocations.
  name: Thomson Reuters Invoice Allocations API
  phrasing_intents:
  - id: getInvoiceAllocations
    intent: List invoice allocations
    question: Which allocations have been made against a given invoice?
  - id: getInvoiceAllocations('{InvoiceId}')
    intent: Get an invoice allocation
    question: What allocations have been made against a specific invoice?
  - id: getInvoiceAllocations('{InvoiceId}')Matter
    intent: Get the matter behind an allocation
    question: Which matter does a given invoice allocation relate to?
  - id: getInvoiceAllocations('{InvoiceId}')Invoice
    intent: Get the invoice behind an allocation
    question: Which invoice is a given allocation against?
  phrasing_ops: 4
  slug: thomson-reuters-invoiceallocations-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The InvoiceLines API from Thomson Reuters — 5 operation(s) for invoicelines.
  name: Thomson Reuters Invoice Lines API
  phrasing_intents:
  - id: getInvoiceLines
    intent: List invoice lines
    question: How do I pull all the line items from an invoice?
  - id: getInvoiceLines(InvoiceId='{InvoiceId}',LineItemId='{LineItemId}')
    intent: Get an invoice line
    question: How do I read one line item from an invoice?
  - id: getInvoiceLines(InvoiceId='{InvoiceId}',LineItemId='{LineItemId}')Matter
    intent: Get the matter behind an invoice line
    question: Which matter is an invoice line charged to?
  - id: getInvoiceLines(InvoiceId='{InvoiceId}',LineItemId='{LineItemId}')Invoice
    intent: Get the invoice an invoice line belongs to
    question: Which invoice does a given line item belong to?
  - id: getInvoiceLines(InvoiceId='{InvoiceId}',LineItemId='{LineItemId}')Firm
    intent: Get the firm behind an invoice line
    question: Which firm is an invoice line item billed to?
  phrasing_ops: 5
  slug: thomson-reuters-invoicelines-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The InvoiceReductions API from Thomson Reuters — 5 operation(s) for invoicereductions.
  name: Thomson Reuters Invoice Reductions API
  phrasing_intents:
  - id: getInvoiceReductions
    intent: List invoice reductions
    question: What reductions have been applied to invoices?
  - id: getInvoiceReductions(InvoiceId='{InvoiceId}',ReductionTypeId='{ReductionTypeId}')
    intent: Get an invoice reduction
    question: What is a specific reduction on an invoice?
  - id: getInvoiceReductions(InvoiceId='{InvoiceId}',ReductionTypeId='{ReductionTypeId}')Matter
    intent: Get the matter behind an invoice reduction
    question: Which matter is an invoice reduction tied to?
  - id: getInvoiceReductions(InvoiceId='{InvoiceId}',ReductionTypeId='{ReductionTypeId}')Invoice
    intent: Get the invoice a reduction applies to
    question: Which invoice does a given reduction belong to?
  - id: getInvoiceReductions(InvoiceId='{InvoiceId}',ReductionTypeId='{ReductionTypeId}')Firm
    intent: Get the firm a reduction is linked to
    question: Which law firm is responsible for a given invoice reduction?
  phrasing_ops: 5
  slug: thomson-reuters-invoicereductions-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/ap-exchange-api/v1
  baseurl_source: declared
  description: Use the Invoices AP Exchange API to view available for payment invoices, its files and spreadsheets and update payment information.
  name: Thomson Reuters Invoices API
  phrasing_intents:
  - id: InvoicePayments_Get
    intent: List invoices available for payment
    question: Which invoices are waiting for payment?
  - id: InvoicePayments_Patch
    intent: Record a payment on an invoice
    question: How do I record the payment number and amount on an invoice?
  - id: InvoicePayments_GetInvoiceSpreadsheet
    intent: Download an invoice as a spreadsheet
    question: Can I export an invoice as a spreadsheet?
  - id: InvoicePayments_Files
    intent: Get summaries and supporting files for an invoice
    question: Can I get the supporting documents for an invoice?
  - id: getInvoices
    intent: List invoices
    question: What invoices do I have?
  - id: getInvoices('{InvoiceId}')
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: getInvoices('{InvoiceId}')Matter
    intent: Get the matter an invoice is for
    question: Which matter is an invoice charged to?
  - id: getInvoices('{InvoiceId}')Firm
    intent: Get the firm an invoice is for
    question: Which firm issued an invoice?
  phrasing_ops: 14
  slug: thomson-reuters-invoices-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The InvoiceTaxes API from Thomson Reuters — 5 operation(s) for invoicetaxes.
  name: Thomson Reuters Invoice Taxes API
  phrasing_intents:
  - id: getInvoiceTaxes
    intent: List invoice tax lines
    question: Which tax lines are on my invoices?
  - id: getInvoiceTaxes('{InvoiceTaxId}')
    intent: Get an invoice tax line
    question: What is the tax amount on a specific invoice tax line?
  - id: getInvoiceTaxes('{InvoiceTaxId}')Matter
    intent: Get the matter behind an invoice tax
    question: Which matter is an invoice tax line charged to?
  - id: getInvoiceTaxes('{InvoiceTaxId}')Invoice
    intent: Get the invoice behind an invoice tax
    question: Which invoice is an invoice tax line on?
  - id: getInvoiceTaxes('{InvoiceTaxId}')Firm
    intent: Get the firm behind an invoice tax
    question: Which firm issued the invoice tax line?
  phrasing_ops: 5
  slug: thomson-reuters-invoicetaxes-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The ISheet Admin API API from Thomson Reuters — 28 operation(s) for isheet admin api.
  name: Thomson Reuters ISheet Admin API
  phrasing_intents:
  - id: getISheets
    intent: List iSheets on a site
    question: Which iSheets are defined on my iSheet site?
  - id: createIsheet
    intent: Create an iSheet
    question: How do I create a new iSheet to store data in Monument iSheet?
  - id: getISheetSection
    intent: List sections of an iSheet
    question: What sections are in a given iSheet?
  - id: addIsheetSection
    intent: Add a section to an iSheet
    question: How do I add a new section to an existing iSheet?
  - id: getColumnTypes
    intent: List allowed iSheet column types
    question: Which column types can iSheet columns have?
  - id: updateIsheet
    intent: Edit an existing iSheet
    question: How do I rename or edit an existing iSheet?
  - id: deleteIsheet
    intent: Delete an iSheet
    question: How do I delete an iSheet entirely?
  - id: getISheetViews
    intent: List views of an iSheet
    question: What views exist for a given iSheet?
  phrasing_ops: 49
  slug: thomson-reuters-isheet-admin-api-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The ISheet API API from Thomson Reuters — 11 operation(s) for isheet api.
  name: Thomson Reuters ISheet API
  phrasing_intents:
  - id: getLinkTemplates
    intent: List iSheet templates
    question: Which iSheet templates are available for my site?
  - id: getISheets_1
    intent: List iSheets on a site
    question: Which iSheets exist on my Collaborate site?
  - id: getColumns
    intent: Get the columns of an iSheet
    question: What fields does an iSheet contain?
  - id: deleteIsheetItems_1
    intent: Delete records from an iSheet
    question: Can I delete records from an iSheet that were added through the API?
  - id: getTemplateISheetsByTemplate
    intent: List iSheets created from a template
    question: What iSheets were built from a template?
  - id: getColumnsByTemplateISheet
    intent: List columns of sheets from a template
    question: What fields do the sheets built with a template have?
  - id: getSheetExternalIDs
    intent: Get the external IDs of records in an iSheet
    question: Which iSheet records were added by an external system?
  - id: inserDataInFinalSheet
    intent: Add records to an iSheet
    question: How do I add rows to an iSheet from my system?
  phrasing_ops: 11
  slug: thomson-reuters-isheet-api-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The ISheet Module API from Thomson Reuters — 15 operation(s) for isheet module.
  name: Thomson Reuters ISheet Module API
  phrasing_intents:
  - id: generateSheetContractAutomationReport
    intent: Download single-record iSheet contract documents
    question: How do I download the single-record documents generated for an iSheet record?
  - id: getISheetItems
    intent: List items in an iSheet
    question: What items are in a particular iSheet?
  - id: insertISheetItems
    intent: Add items to an iSheet
    question: How do I add a new item to an iSheet?
  - id: deleteISheetItems
    intent: Delete items from an iSheet by their IDs
    question: How do I delete specific items from an iSheet?
  - id: getISheetItem
    intent: Get one item in an iSheet
    question: What details are stored on a specific iSheet item?
  - id: editIsheetItem
    intent: Update an item in an iSheet
    question: How do I change the status or title of an existing iSheet item?
  - id: downloadIsheetItemAttachment
    intent: Download an attachment on an iSheet item
    question: How do I download a file attached to an iSheet item?
  - id: businessWorkflowSheetItemSearch
    intent: Count matches for a business workflow search on an iSheet
    question: How many items match a rule on an iSheet?
  phrasing_ops: 20
  slug: thomson-reuters-isheet-module-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The ISheet System Admin API from Thomson Reuters — 1 operation(s) for isheet system admin.
  name: Thomson Reuters ISheet System Admin API
  phrasing_intents:
  - id: getISheetTemplates
    intent: List iSheet templates
    question: Which iSheet templates are available for my site?
  phrasing_ops: 1
  slug: thomson-reuters-isheet-system-admin-api
- baseURL: https://api.onesourcetax.com/general-ledger-manager/v1
  baseurl_source: contract
  description: Documentation for jobs. ONESOURCE General Ledger Manager Jobs APIs enables the users to stage and process the trial balance.
  name: Thomson Reuters Job Service API
  phrasing_intents:
  - id: getJobs
    intent: List data jobs
    question: Which data jobs are available to run?
  - id: createJob
    intent: Create a data job
    question: How do I create a new data job for a year and period?
  - id: getJob
    intent: Get a data job
    question: What status is a particular data job in?
  - id: updateJob
    intent: Update a data job
    question: Can I change the template or ingest ID on a data job?
  phrasing_ops: 4
  slug: thomson-reuters-job-service-api
- baseURL: https://api.thomsonreuters.com/us/engagementmanager
  baseurl_source: declared
  description: Get/Add/Edit/Delete Journal Entries
  name: Thomson Reuters Journal Entry API
  phrasing_intents:
  - id: EmMainEndPointsExternalJEGetJournalEntryExternalEndpoint
    intent: List journal entries for an engagement
    question: What adjusting, reclassification and elimination entries sit in an engagement's trial balance?
  - id: EmMainEndPointsExternalJESaveJournalEntryExternalEndpoint
    intent: Create a journal entry in a trial balance
    question: How do I record an accrual or deferral adjustment in a trial balance?
  - id: EmMainEndPointsExternalJEUpdateJournalEntryExternalEndpoint
    intent: Update an existing journal entry
    question: Can I correct the amount on a journal entry I already created?
  - id: EmMainEndPointsExternalJEMultipleDeleteJournalEntryExternalEndpoint
    intent: Delete journal entries
    question: How do I permanently remove a wrong journal entry from a trial balance?
  phrasing_ops: 4
  slug: thomson-reuters-journal-entry-api
- baseURL: https://api.onesourcetax.com/administration/v1
  baseurl_source: contract
  description: The Jurisdictions API from Thomson Reuters — 2 operation(s) for jurisdictions.
  name: Thomson Reuters Jurisdictions API
  phrasing_intents:
  - id: RetrieveAListOfJurisdictions
    intent: List jurisdictions
    question: Which jurisdictions does ONESOURCE support?
  - id: UpdateJurisdictionRecordsOfAnAccount
    intent: Update jurisdiction records
    question: How do I update the jurisdiction records on an account?
  - id: Jurisdictions_GetJurisdictions
    intent: Get all supported jurisdictions
    question: What jurisdiction codes does the system support?
  phrasing_ops: 3
  slug: thomson-reuters-jurisdictions-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Jurisdictions-📦 Version 1 Endpoints API from Thomson Reuters — 1 operation(s) for jurisdictions-📦 version 1 endpoints.
  name: Thomson Reuters Jurisdictions-📦 Version 1 Endpoints API
  phrasing_intents:
  - id: RetrieveAListOfJurisdictions
    intent: List jurisdictions
    question: Which countries and states are on the jurisdiction list?
  phrasing_ops: 1
  slug: thomson-reuters-jurisdictions-version-1-endpoints-api
- baseURL: https://api.onesourcetax.com/administration
  baseurl_source: contract
  description: The Jurisdictions-📦 Version 2 Endpoints API from Thomson Reuters — 2 operation(s) for jurisdictions-📦 version 2 endpoints.
  name: Thomson Reuters Jurisdictions-📦 Version 2 Endpoints API
  phrasing_intents:
  - id: jurisdictionUpdateRequest
    intent: Update a jurisdiction record
    question: How do I change the alternate name of a jurisdiction?
  - id: getJurisdictions
    intent: List jurisdictions
    question: Which jurisdictions are in effect between two dates?
  phrasing_ops: 2
  slug: thomson-reuters-jurisdictions-version-2-endpoints-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Lafha Benefit API from Thomson Reuters — 1 operation(s) for lafha benefit.
  name: Thomson Reuters Lafha Benefit API
  phrasing_intents:
  - id: LafhaBenefit_GetBenefits
    intent: List Lafha benefits for a reporting entity
    question: What benefits are paid under the Lafha scheme for a reporting entity?
  phrasing_ops: 1
  slug: thomson-reuters-lafha-benefit-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The LargeDocument API from Thomson Reuters — 10 operation(s) for largedocument.
  name: Thomson Reuters Large Document API
  phrasing_intents:
  - id: Get_DocumentInfo
    intent: Get details of a large document
    question: What are the details of a large document in FirmFlow?
  - id: Get_Hash
    intent: Get the hash of a large document
    question: How do I get the hash of a large document by name?
  - id: Upload_Part
    intent: Upload a part of a large document
    question: How do I upload a chunk of a large document?
  - id: Get_Part_Hash
    intent: Get the upload hash of a large document part
    question: What hash was assigned to an uploaded part of a large document?
  - id: postFirmflowApiLargeDocumentUploadComplete
    intent: Complete a large document upload
    question: How do I finalize a large document upload?
  - id: Delete_Upload_Abort
    intent: Abort a large document upload
    question: How do I cancel a large document upload in progress?
  - id: Post_Download_Start
    intent: Start downloading a large document
    question: How do I start downloading a large document?
  - id: Get_Download_Part
    intent: Download a part of a large document
    question: How do I download one part of a large document?
  phrasing_ops: 10
  slug: thomson-reuters-largedocument-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The LeadCompanyPersons API from Thomson Reuters — 3 operation(s) for leadcompanypersons.
  name: Thomson Reuters Lead Company Persons API
  phrasing_intents:
  - id: getLeadCompanyPersons
    intent: List lead company persons
    question: Who are the lead company persons in my data warehouse?
  - id: getLeadCompanyPersons('{LeadCompanyPersonId}')
    intent: Get a lead company person
    question: What details are stored for one lead company person?
  - id: getLeadCompanyPersons('{LeadCompanyPersonId}')Matters
    intent: List matters linked to a lead company person
    question: Which matters are associated with a lead company person?
  phrasing_ops: 3
  slug: thomson-reuters-leadcompanypersons-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The LeadOutsideCounsels API from Thomson Reuters — 3 operation(s) for leadoutsidecounsels.
  name: Thomson Reuters Lead Outside Counsels API
  phrasing_intents:
  - id: getLeadOutsideCounsels
    intent: List lead outside counsel firms
    question: Which outside counsel firms are listed as leads?
  - id: getLeadOutsideCounsels('{LeadOutsideCounselId}')
    intent: Get a lead outside counsel firm
    question: What details are available for one lead outside counsel firm?
  - id: getLeadOutsideCounsels('{LeadOutsideCounselId}')Matters
    intent: List matters handled by a lead outside counsel
    question: Which matters has a particular lead outside counsel firm worked on?
  phrasing_ops: 3
  slug: thomson-reuters-leadoutsidecounsels-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/reports
  baseurl_source: declared
  description: The Letter Generation API from Thomson Reuters — 3 operation(s) for letter generation.
  name: Thomson Reuters Letter Generation API
  phrasing_intents:
  - id: LetterGeneration_GenerateLetterByEmployeeId
    intent: Generate a letter for an employee
    question: How do I generate a letter for an employee?
  - id: LetterGeneration_GetLetterPolling
    intent: Check a letter generation operation
    question: Has my letter generation finished?
  - id: LetterGeneration_DownloadLetter
    intent: Download a generated letter
    question: How do I download a generated letter?
  phrasing_ops: 3
  slug: thomson-reuters-letter-generation-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Library Controller
  name: Thomson Reuters Library Controller API
  phrasing_intents:
  - id: getLibraryUsingGET
    intent: List the library content I can access
    question: Which library content is available to me?
  phrasing_ops: 1
  slug: thomson-reuters-library-controller-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The License API from Thomson Reuters — 1 operation(s) for license.
  name: Thomson Reuters License API
  phrasing_intents:
  - id: getLicenseV2Validate
    intent: Validate a GoSystem license
    question: Is my GoSystem license still valid?
  phrasing_ops: 1
  slug: thomson-reuters-license-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Likes API API from Thomson Reuters — 1 operation(s) for likes api.
  name: Thomson Reuters Likes API
  phrasing_intents:
  - id: getUserLikes
    intent: List who liked a piece of content
    question: Who has liked a particular blog post, wiki page or file?
  - id: updateContentLike
    intent: Like or unlike content
    question: How do I like a blog post or file?
  phrasing_ops: 2
  slug: thomson-reuters-likes-api-api
- baseURL: https://api.onesourcetax.com/trust-tax/administration
  baseurl_source: contract
  description: The Load Statuses API from Thomson Reuters — 1 operation(s) for load statuses.
  name: Thomson Reuters Load Statuses API
  phrasing_intents:
  - id: AllowsAuthenticatedUsersToAccessTheLoadStatusData
    intent: Get load statuses for a PAN
    question: What load statuses are recorded for a particular PAN?
  phrasing_ops: 1
  slug: thomson-reuters-load-statuses-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Loan Benefit API from Thomson Reuters — 1 operation(s) for loan benefit.
  name: Thomson Reuters Loan Benefit API
  phrasing_intents:
  - id: LoanBenefit_GetBenefits
    intent: List loan benefits for a reporting entity
    question: What loan benefits has a reporting entity received in a period?
  phrasing_ops: 1
  slug: thomson-reuters-loan-benefit-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Location Service API from Thomson Reuters — 1 operation(s) for location service.
  name: Thomson Reuters Location Service API
  phrasing_intents:
  - id: findLocations_1
    intent: Find merchant locations
    question: Which merchant locations exist in a given city or postal code?
  phrasing_ops: 1
  slug: thomson-reuters-location-service-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Locator API from Thomson Reuters — 5 operation(s) for locator.
  name: Thomson Reuters Locator API
  phrasing_intents:
  - id: TriggerCreateLocator
    intent: Create a locator for a tax return
    question: How do I get a locator to file a tax return?
  - id: postLocatorV2Deactivate
    intent: Deactivate a locator
    question: How do I deactivate a locator for a tax return?
  - id: postLocatorV2Saveas
    intent: Copy an existing locator
    question: How do I make a copy of a client's tax return locator?
  - id: postLocatorV2Assignment
    intent: Assign users and groups to tax returns
    question: How do I assign a preparer or reviewer to a tax return?
  - id: postLocatorV2Validate
    intent: Validate a locator's taxpayer SSN
    question: How do I confirm a taxpayer's SSN matches the locator?
  phrasing_ops: 5
  slug: thomson-reuters-locator-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: LookupLists
  name: Thomson Reuters Lookup Lists API
  phrasing_intents:
  - id: Get_Lookuplists
    intent: Get a lookup list
    question: What indexes are in a lookup list?
  - id: Put_Lookuplist
    intent: Update a lookup list
    question: How do I change the indexes in an existing lookup list?
  - id: Post_Lookuplist
    intent: Create a lookup list
    question: How do I add a new lookup list?
  - id: delete_Lookuplist
    intent: Delete a lookup list
    question: How do I remove a lookup list?
  phrasing_ops: 4
  slug: thomson-reuters-lookuplists-api
- baseURL: https://api-apac.onesourcetax.com/trusts/v1/tax-account-mappings
  baseurl_source: declared
  description: The Mappings API from Thomson Reuters — 2 operation(s) for mappings.
  name: Thomson Reuters Mappings API
  phrasing_intents:
  - id: Mappings_Get
    intent: List tax account mappings
    question: Which tax account mappings exist in the system?
  - id: Mappings_Create
    intent: Create a tax account mapping
    question: How do I create a new mapping from a chart of accounts to a dataset?
  - id: Mappings_Put
    intent: Update entries in a tax account mapping
    question: Can I add new entries to an existing mapping?
  phrasing_ops: 3
  slug: thomson-reuters-mappings-api
- baseURL: https://api.onesourcetax.com/general-ledger-manager/v1
  baseurl_source: contract
  description: An aggregated set of one or more Trial Balances which are based on the same Data Fields. ONESOURCE General Ledger Manager Master Trial Balance APIs enables the users to group the trial balance data th
  name: Thomson Reuters Master Trial Balance API
  phrasing_intents:
  - id: getCollections
    intent: List Master Trial Balance collections
    question: Which Master Trial Balance collections exist for my client?
  - id: createCollection
    intent: Create a Master Trial Balance collection
    question: How do I create a new Master Trial Balance collection?
  - id: getCollection
    intent: Get a Master Trial Balance collection
    question: What are the metadata of one Master Trial Balance collection?
  - id: updateCollection
    intent: Hide or rename a Master Trial Balance collection
    question: How do I hide a Master Trial Balance collection?
  - id: getCollectionColumns
    intent: List columns of a Master Trial Balance
    question: What columns does a Master Trial Balance contain?
  - id: getRecords
    intent: List records of a Master Trial Balance
    question: What data records are in a Master Trial Balance?
  - id: publish
    intent: Publish a Master Trial Balance
    question: How do I publish a Master Trial Balance so data consumers can see it?
  - id: unpublish
    intent: Unpublish a Master Trial Balance
    question: How do I unpublish a Master Trial Balance?
  phrasing_ops: 27
  slug: thomson-reuters-master-trial-balance-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterAllocations API from Thomson Reuters — 3 operation(s) for matterallocations.
  name: Thomson Reuters Matter Allocations API
  phrasing_intents:
  - id: getMatterAllocations
    intent: List allocation templates
    question: What allocation templates are set up for matter allocations?
  - id: getMatterAllocations('{AllocationTemplateId}')
    intent: Get one allocation template
    question: What are the settings of a specific allocation template?
  - id: getMatterAllocations('{AllocationTemplateId}')Matters
    intent: List matters under an allocation template
    question: Which matters are assigned to a given allocation template?
  phrasing_ops: 3
  slug: thomson-reuters-matterallocations-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCreators API from Thomson Reuters — 3 operation(s) for mattercreators.
  name: Thomson Reuters Matter Creators API
  phrasing_intents:
  - id: getMatterCreators
    intent: List matter creators
    question: Which users have created matters in the data warehouse?
  - id: getMatterCreators('{CreatedByUserObjectId}')
    intent: Get a matter creator
    question: Who created a particular matter?
  - id: getMatterCreators('{CreatedByUserObjectId}')Matters
    intent: List matters created by a user
    question: Which matters were created by a specific user?
  phrasing_ops: 3
  slug: thomson-reuters-mattercreators-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomCurrencyFields API from Thomson Reuters — 3 operation(s) for mattercustomcurrencyfields.
  name: Thomson Reuters Matter Custom Currency Fields API
  phrasing_intents:
  - id: getMatterCustomCurrencyFields
    intent: List matter custom currency fields
    question: Which currencies are set as custom fields on matters?
  - id: getMatterCustomCurrencyFields('{MatterId}')
    intent: Get a matter's custom currency fields
    question: What custom currency fields are set on a matter?
  - id: getMatterCustomCurrencyFields('{MatterId}')Matter
    intent: Get the matter behind currency fields
    question: Which matter does a set of custom currency fields belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomcurrencyfields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomDateFields API from Thomson Reuters — 3 operation(s) for mattercustomdatefields.
  name: Thomson Reuters Matter Custom Date Fields API
  phrasing_intents:
  - id: getMatterCustomDateFields
    intent: List matter custom date fields
    question: Which custom date fields are set on matters?
  - id: getMatterCustomDateFields('{MatterId}')
    intent: Get a matter custom date field
    question: What custom date value is set on a matter?
  - id: getMatterCustomDateFields('{MatterId}')Matter
    intent: Get the matter behind a custom date field
    question: Which matter does a custom date field belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomdatefields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomDropdownFields API from Thomson Reuters — 3 operation(s) for mattercustomdropdownfields.
  name: Thomson Reuters Matter Custom Dropdown Fields API
  phrasing_intents:
  - id: getMatterCustomDropdownFields
    intent: List custom dropdown fields on matters
    question: Which custom dropdown fields are set on matters?
  - id: getMatterCustomDropdownFields('{MatterId}')
    intent: Get a matter's custom dropdown fields
    question: What custom dropdown fields are set on a specific matter?
  - id: getMatterCustomDropdownFields('{MatterId}')Matter
    intent: Get the matter behind a custom dropdown field
    question: Which matter does a custom dropdown field belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomdropdownfields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomNumberFields API from Thomson Reuters — 3 operation(s) for mattercustomnumberfields.
  name: Thomson Reuters Matter Custom Number Fields API
  phrasing_intents:
  - id: getMatterCustomNumberFields
    intent: List matter custom number fields
    question: What custom number fields are defined for matters?
  - id: getMatterCustomNumberFields('{MatterId}')
    intent: Get a matter custom number field
    question: How do I read one custom number field on a matter?
  - id: getMatterCustomNumberFields('{MatterId}')Matter
    intent: Get the matter behind a custom number field
    question: Which matter does a custom number field belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomnumberfields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomRichTextAreaFields API from Thomson Reuters — 3 operation(s) for mattercustomrichtextareafields.
  name: Thomson Reuters Matter Custom Rich Text Area Fields API
  phrasing_intents:
  - id: getMatterCustomRichTextAreaFields
    intent: List custom rich text area fields
    question: Which custom rich text fields are defined for matters?
  - id: getMatterCustomRichTextAreaFields('{MatterId}')
    intent: Get a custom rich text area field on a matter
    question: What custom rich text area field is set on a specific matter?
  - id: getMatterCustomRichTextAreaFields('{MatterId}')Matter
    intent: Get the matter behind a custom rich text area field
    question: Which matter does a custom rich text area field belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomrichtextareafields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomTextAreaFields API from Thomson Reuters — 3 operation(s) for mattercustomtextareafields.
  name: Thomson Reuters Matter Custom Text Area Fields API
  phrasing_intents:
  - id: getMatterCustomTextAreaFields
    intent: List custom text area fields on matters
    question: Which custom text area fields are defined on matters?
  - id: getMatterCustomTextAreaFields('{MatterId}')
    intent: Get a custom text area field on a matter
    question: What text area field is set on a specific matter?
  - id: getMatterCustomTextAreaFields('{MatterId}')Matter
    intent: Get the matter behind a text area field
    question: Which matter does a custom text area field belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomtextareafields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomTextFields API from Thomson Reuters — 3 operation(s) for mattercustomtextfields.
  name: Thomson Reuters Matter Custom Text Fields API
  phrasing_intents:
  - id: getMatterCustomTextFields
    intent: List matter custom text fields
    question: What custom text fields have been added to matters?
  - id: getMatterCustomTextFields('{MatterId}')
    intent: Get a matter custom text field
    question: How do I read one custom text field on a matter?
  - id: getMatterCustomTextFields('{MatterId}')Matter
    intent: Get the matter behind a custom text field
    question: Which matter does a custom text field belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomtextfields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterCustomTreeNodeFields API from Thomson Reuters — 3 operation(s) for mattercustomtreenodefields.
  name: Thomson Reuters Matter Custom Tree Node Fields API
  phrasing_intents:
  - id: getMatterCustomTreeNodeFields
    intent: List custom tree node fields for matters
    question: What custom tree node fields are defined for matters?
  - id: getMatterCustomTreeNodeFields('{MatterId}')
    intent: Get a matter's custom tree node fields
    question: What custom tree node fields does a specific matter have?
  - id: getMatterCustomTreeNodeFields('{MatterId}')Matter
    intent: Get the matter behind a custom tree node field
    question: Which matter does a custom matter tree field belong to?
  phrasing_ops: 3
  slug: thomson-reuters-mattercustomtreenodefields-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/documents-api/v1
  baseurl_source: declared
  description: Use the MatterDocuments endpoint to get a list of documents associated with a matter.
  name: Thomson Reuters Matter Documents API
  phrasing_intents:
  - id: MatterDocuments_GetAll
    intent: List documents attached to a matter
    question: Which documents are attached to a given matter?
  phrasing_ops: 1
  slug: thomson-reuters-matterdocuments-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterFirms API from Thomson Reuters — 4 operation(s) for matterfirms.
  name: Thomson Reuters Matter Firms API
  phrasing_intents:
  - id: getMatterFirms
    intent: List matter-firm relationships
    question: Which law firms are assigned to a given matter?
  - id: getMatterFirms(FirmId='{FirmId}',MatterId='{MatterId}')
    intent: Get a matter-firm relationship
    question: What does one matter-firm link contain?
  - id: getMatterFirms(FirmId='{FirmId}',MatterId='{MatterId}')Matter
    intent: Get the matter behind a matter-firm link
    question: Which matter is a given matter-firm link assigned to?
  - id: getMatterFirms(FirmId='{FirmId}',MatterId='{MatterId}')Firm
    intent: Get the firm tied to a matter
    question: Which law firm is attached to a given matter?
  phrasing_ops: 4
  slug: thomson-reuters-matterfirms-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/matters-api/v1
  baseurl_source: declared
  description: Use the MatterIntakes API to upload matterIntakes into Tracker.
  name: Thomson Reuters Matter Intakes API
  phrasing_intents:
  - id: MatterIntake_GetMatterIntake
    intent: Get a matter intake request
    question: How do I look up a matter intake request by ID?
  - id: MatterIntake_PostMatterIntake
    intent: Create a matter intake request
    question: How do I create a matter intake from a record in another system?
  phrasing_ops: 2
  slug: thomson-reuters-matterintakes-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterParticipants API from Thomson Reuters — 4 operation(s) for matterparticipants.
  name: Thomson Reuters Matter Participants API
  phrasing_intents:
  - id: getMatterParticipants
    intent: List matter participants
    question: Who are the participants on a matter?
  - id: getMatterParticipants(MatterId='{MatterId}',UserId='{UserId}')
    intent: Get a matter participant
    question: What is a specific participant's role on a matter?
  - id: getMatterParticipants(MatterId='{MatterId}',UserId='{UserId}')Matter
    intent: Get the matter a participant belongs to
    question: Which matter does a participant belong to?
  - id: getMatterParticipants(MatterId='{MatterId}',UserId='{UserId}')Firm
    intent: Get the firm a participant belongs to
    question: Which law firm is a particular user assigned to on a matter?
  phrasing_ops: 4
  slug: thomson-reuters-matterparticipants-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The MatterTypes API from Thomson Reuters — 3 operation(s) for mattertypes.
  name: Thomson Reuters Matter Types API
  phrasing_intents:
  - id: getMatterTypes
    intent: List matter types
    question: What matter types are available for classifying matters?
  - id: getMatterTypes('{MatterTypeId}')
    intent: Get a matter type
    question: What are the details of one matter type?
  - id: getMatterTypes('{MatterTypeId}')Matters
    intent: List matters of a matter type
    question: Which matters are classified under a given matter type?
  phrasing_ops: 3
  slug: thomson-reuters-mattertypes-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Media Metadata Controller
  name: Thomson Reuters Media Metadata Controller API
  phrasing_intents:
  - id: getMediaMetadataUsingGET
    intent: Get metadata for a media item
    question: How do I get the metadata for a media file by its ID?
  phrasing_ops: 1
  slug: thomson-reuters-media-metadata-controller-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Metadata API from Thomson Reuters — 9 operation(s) for metadata.
  name: Thomson Reuters Metadata API
  phrasing_intents:
  - id: putV1BulkTaxReturnsMetadata
    intent: Update metadata on tax returns
    question: Can I update the metadata on tax returns I already created?
  - id: getBetaUserAccounts
    intent: List accounts for the logged-in user
    question: Which accounts can the logged-in user access?
  - id: getBetaTaxReturns
    intent: List a firm's tax returns for a year
    question: Which tax returns does a firm have for a given year?
  - id: getBetaFields
    intent: List fields for a tax return type
    question: What fields are on a particular tax return type?
  - id: getBetaForms
    intent: List forms for a tax return type
    question: Which forms make up a tax return type?
  - id: odata/v1/
    intent: Get OData metadata for the service
    question: Where can I get the OData metadata for the service?
  - id: AllowsAuthenticatedUsersToAccessTheEndpoint'sMetadata
    intent: Get the service metadata document
    question: How do I read the service metadata document?
  - id: getEapOdata$metadata
    intent: Get EAP OData metadata
    question: Can I fetch the EAP OData metadata with a JWT?
  phrasing_ops: 9
  slug: thomson-reuters-metadata-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Metadata Controller
  name: Thomson Reuters Metadata Controller API
  phrasing_intents:
  - id: getDocumentsMetadataUsingPOST
    intent: Look up metadata for several documents
    question: How do I fetch metadata for a batch of document IDs at once?
  - id: getDocumentTocTreeUsingGET
    intent: Get a document's table of contents tree
    question: What sections and subsections make up a document's table of contents?
  - id: getDocumentBreadcrumbUsingGET
    intent: Get a document's breadcrumb trail
    question: Which folders and collections lead to a given document?
  - id: getDocumentMetadataUsingGET
    intent: Get one document's metadata
    question: What metadata is stored for a single document?
  - id: getDocumentSeriesUsingGET
    intent: Get a document's related series
    question: Which documents are in the same series as a given document?
  - id: getDocumentsMandatesUsingPOST
    intent: Look up mandates for several documents
    question: How do I fetch the mandates for a batch of document IDs?
  phrasing_ops: 6
  slug: thomson-reuters-metadata-controller-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: MultiDocExport
  name: Thomson Reuters Multi Doc Export API
  phrasing_intents:
  - id: MultiDocExport_ListMultiDocExportJobs
    intent: List multiple-document export jobs
    question: Which multiple-document export jobs are in progress?
  - id: Update_MultiDocExport_Patch
    intent: Update a multi-doc export job
    question: Can I change the total number of files in a multi-doc export?
  - id: MultiDocExport_Patch
    intent: Update a multiple-document export job
    question: How do I change the status of a multi-document export job?
  - id: MultiDocExport_CancelMDEJob
    intent: Cancel a multi-doc export job
    question: Can I cancel a multiple-document export request?
  phrasing_ops: 4
  slug: thomson-reuters-multidocexport-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Navigation API from Thomson Reuters — 3 operation(s) for navigation.
  name: Thomson Reuters Navigation API
  phrasing_intents:
  - id: getSiteNavigationMenus
    intent: List a site's navigation menus
    question: What navigation menus are configured for a site?
  - id: insertNavigationMenu
    intent: Add one navigation menu item
    question: How do I add a single link to a site's navigation?
  - id: insertUpdateNavigationMenuConfigurations
    intent: Replace a site's navigation menus
    question: How do I replace the whole navigation menu configuration of a site?
  - id: getSiteNavigationSettings
    intent: Get a site's navigation settings
    question: What navigation settings are configured for a site?
  - id: updateSiteNavigationSettings
    intent: Set a site's navigation type
    question: How do I switch a site's navigation from automatic to custom?
  - id: getSiteNavigationMenu
    intent: Get one navigation menu item
    question: What does a specific navigation menu item contain?
  - id: deleteSiteNavigationMenu
    intent: Remove a navigation menu item
    question: How do I remove a link from a site's navigation?
  phrasing_ops: 7
  slug: thomson-reuters-navigation-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The No2CompanyPersons API from Thomson Reuters — 3 operation(s) for no2companypersons.
  name: Thomson Reuters No2 Company Persons API
  phrasing_intents:
  - id: getNo2CompanyPersons
    intent: List company persons on no2
    question: Which company persons are on the no2 list?
  - id: getNo2CompanyPersons('{ClientAttorney2ContactId}')
    intent: Get a no2 company person
    question: What is on file for one company person on no2?
  - id: getNo2CompanyPersons('{ClientAttorney2ContactId}')Matters
    intent: List matters for a no2 company person
    question: Which matters are linked to a no2 company person?
  phrasing_ops: 3
  slug: thomson-reuters-no2companypersons-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The Note API from Thomson Reuters — 1 operation(s) for note.
  name: Thomson Reuters Note API
  phrasing_intents:
  - id: getFirmflowApiV1WorkflowGetNotes
    intent: Get notes on a workflow
    question: What notes are attached to a workflow?
  phrasing_ops: 1
  slug: thomson-reuters-note-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/state-apportionment/odata/v1
  baseurl_source: contract
  description: Numerator Denominator – provides a high-level view of numerators, denominators, and apportionment percentages for every entity, group, and jurisdiction selected. Can be set to filter out entities with
  name: Thomson Reuters Numerator Denominator Data API
  phrasing_intents:
  - id: getNumeratorDenominatorData
    intent: Query numerator and denominator data
    question: How do I get the numerator and denominator values for a rate?
  phrasing_ops: 1
  slug: thomson-reuters-numerator-denominator-data-api
- baseURL: https://api.onesourcetax.com
  baseurl_source: contract
  description: The Obligations API from Thomson Reuters — 2 operation(s) for obligations.
  name: Thomson Reuters Obligations API
  phrasing_intents:
  - id: getCalendarObligationsV1
    intent: Search tax obligations
    question: Which tax obligations exist for a given jurisdiction and frequency?
  - id: postCalendarObligationsV1ByIdCalculatedDueDates
    intent: Calculate due dates for an obligation
    question: How do I calculate the due dates for an obligation?
  phrasing_ops: 2
  slug: thomson-reuters-obligations-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The OData Service (adheres to OData 4.0) API from Thomson Reuters — 18 operation(s) for odata service (adheres to odata 4.0).
  name: Thomson Reuters OData Service  (adheres to OData 4.0) API
  phrasing_intents:
  - id: getOdataCollections
    intent: List published OData collections with versions
    question: Which published collections and versions are available through the OData service?
  - id: getOdataCollectionsName
    intent: Get records of a specific OData collection version
    question: How do I pull all records for one version of a collection?
  - id: getOdataCollectionsWithMetadata
    intent: List OData collection metadata
    question: What is the latest version and record count for each OData collection?
  - id: getODataCollections
    intent: List the versions of the collections
    question: Which versions exist for each of the collections?
  - id: getODataCollectionsEntity
    intent: Get records of an OData collection version
    question: Can I fetch the records of a specific OData collection version by name?
  - id: getODataCollectionsMetadata
    intent: List collection metadata for the latest versions
    question: What is the latest version of each collection and how many records does it hold?
  - id: getODatacollections
    intent: List all collection versions (refactored endpoint)
    question: Can I get every version of each collection using the refactored collection endpoint?
  - id: getOdataCollectionsEntity
    intent: Get records of an OData collection version (refactored path)
    question: Can I fetch a collection's records by name through the refactored /odata/collections path?
  phrasing_ops: 18
  slug: thomson-reuters-odata-service-adheres-to-odata-4-0-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/companies-api/v1
  baseurl_source: declared
  description: Use the Offices endpoint to get company offices details.
  name: Thomson Reuters Offices API
  phrasing_intents:
  - id: Companies_GetCompanyOffice
    intent: Get one company office
    question: How do I look up a single company office by its ID?
  - id: Companies_GetCompanyOffices
    intent: Find company offices by filter
    question: Which company offices are located in a given city?
  phrasing_ops: 2
  slug: thomson-reuters-offices-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Provides data refresh capabilities for the ONESOURCE™ Tax Provision Data Query-Reporting tile and OData, allowing users to access the most current data without having to wait for scheduled updates.
  name: Thomson Reuters On-Demand Data Refersh API
  phrasing_intents:
  - id: getOdataV1GetLastSyncInfo
    intent: Get the last sync status
    question: When did my data last sync and was it automatic?
  - id: postOdataV1TriggerSync
    intent: Trigger a data sync
    question: How do I refresh the data for the reporting tile right now?
  - id: getOdataV1GetSyncHistory
    intent: List sync history
    question: What sync runs have happened on my instance?
  phrasing_ops: 3
  slug: thomson-reuters-on-demand-data-refersh-api
- baseURL: https://api.onesourcetax.com/trust-tax/administration
  baseurl_source: contract
  description: The Options and Overrides API from Thomson Reuters — 1 operation(s) for options and overrides.
  name: Thomson Reuters Options and Overrides API
  phrasing_intents:
  - id: AllowsAuthenticatedUsersToAccessTheOptionsAndOverridesDataBySpecificPANForAClient
    intent: Get a client's options and overrides
    question: What options and overrides are set on a client's PAN?
  phrasing_ops: 1
  slug: thomson-reuters-options-and-overrides-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Orgaddress API from Thomson Reuters — 2 operation(s) for orgaddress.
  name: Thomson Reuters Orgaddress API
  phrasing_intents:
  - id: getOrgAddress
    intent: Get an organisation address
    question: How do I see the details of one address for an organisation?
  - id: updateOrgAddress
    intent: Update an organisation address
    question: How do I change the street or postcode of an organisation address?
  - id: deleteAddress
    intent: Delete an organisation address
    question: How do I remove an address from an organisation?
  - id: getOrgAddressList
    intent: List an organisation's addresses
    question: What addresses are recorded for an organisation?
  - id: addOrgAddress
    intent: Add an address to an organisation
    question: How do I add a new address to an organisation?
  phrasing_ops: 5
  slug: thomson-reuters-orgaddress-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Organisation API from Thomson Reuters — 4 operation(s) for organisation.
  name: Thomson Reuters Organisation API
  phrasing_intents:
  - id: getOrganisations
    intent: List organisations
    question: Which organisations are in Collaborate?
  - id: addOrganisation
    intent: Add an organisation
    question: How do I add a new organisation?
  - id: getOrgDepartmentList
    intent: List an organisation's departments
    question: What departments exist in an organisation?
  - id: addOrgDepartment
    intent: Add a department to an organisation
    question: How do I add a department to an organisation?
  - id: getOrgDepartment
    intent: Get an organisation department
    question: What details are stored on one department of an organisation?
  - id: updateOrgDepartment
    intent: Update an organisation department
    question: Can I rename or de-activate a department?
  - id: deleteOrgDepartment
    intent: Delete an organisation department
    question: How do I remove a department from an organisation?
  - id: getOrganisation
    intent: Get an organisation
    question: Where do I find the details of one organisation?
  phrasing_ops: 10
  slug: thomson-reuters-organisation-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/administration
  baseurl_source: declared
  description: The Organization API from Thomson Reuters — 1 operation(s) for organization.
  name: Thomson Reuters Organization API
  phrasing_intents:
  - id: Client_GetClients
    intent: List organizations in a period
    question: Which organizations exist for a given period?
  phrasing_ops: 1
  slug: thomson-reuters-organization-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/companies-api/v1
  baseurl_source: declared
  description: Use the organizational-units endpoint to get and manage organizational units details.
  name: Thomson Reuters Organizational Units API
  phrasing_intents:
  - id: Companies_GetOrgUnits
    intent: List organizational units
    question: How do I list all offices and practice groups in a company?
  - id: Companies_CreateOrgUnit
    intent: Create an organizational unit
    question: How do I add a new office or practice group to a company?
  - id: Companies_GetOrgUnit
    intent: Get an organizational unit
    question: What is the parent and status of a specific office?
  - id: Companies_UpdateOrgUnit
    intent: Update an organizational unit
    question: How do I rename an office or change its parent?
  - id: Companies_DeleteOrgUnit
    intent: Delete an organizational unit
    question: How do I remove an office or practice group?
  phrasing_ops: 5
  slug: thomson-reuters-organizationalunits-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrieves taxes payable for units configured for datsets within an instance.
  name: Thomson Reuters Payable API
  phrasing_intents:
  - id: getOdataV1Payable
    intent: List payable details
    question: How do I pull all the payables from OneSource Tax Provision?
  phrasing_ops: 1
  slug: thomson-reuters-payable-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/reports
  baseurl_source: declared
  description: The Payroll Tax Figure API from Thomson Reuters — 2 operation(s) for payroll tax figure.
  name: Thomson Reuters Payroll Tax Figure API
  phrasing_intents:
  - id: PayrollTaxFigure_GetPayrollTaxDetails
    intent: Get a reporting entity's payroll tax details
    question: What is the full payroll tax figure for a reporting entity in a period?
  - id: PayrollTaxFigure_GetPayrollTaxSummary
    intent: Summarize a reporting entity's payroll tax
    question: What is the total payroll tax for a reporting entity in a period?
  phrasing_ops: 2
  slug: thomson-reuters-payroll-tax-figure-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/administration
  baseurl_source: declared
  description: The Period API from Thomson Reuters — 1 operation(s) for period.
  name: Thomson Reuters Period API
  phrasing_intents:
  - id: Period_GetLicensedPeriods
    intent: List licensed FBT periods
    question: Which financial benchmarking periods am I licensed to use?
  phrasing_ops: 1
  slug: thomson-reuters-period-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Platform API from Thomson Reuters — 2 operation(s) for platform.
  name: Thomson Reuters Platform API
  phrasing_intents:
  - id: getPlatformV2Status
    intent: Check the e-file job status
    question: Has my e-file job finished?
  - id: postPlatformV2Run
    intent: Start an e-file job
    question: How do I e-file a tax return through the platform?
  phrasing_ops: 2
  slug: thomson-reuters-platform-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/firms-api/v2
  baseurl_source: declared
  description: Manage firm matter portfolios to track combined financial spending on all the matters assigned to a portfolio.
  name: Thomson Reuters Portfolios API
  phrasing_intents:
  - id: getPortfolios
    intent: List firm portfolios
    question: Which investment portfolios does my firm manage?
  - id: postPortfolios
    intent: Create a firm portfolio
    question: How do I create a new portfolio for a firm matter?
  - id: getPortfoliosById
    intent: Get a firm portfolio
    question: What are the details of one firm portfolio?
  - id: putPortfoliosById
    intent: Update a firm portfolio
    question: How do I rename an existing firm portfolio?
  phrasing_ops: 4
  slug: thomson-reuters-portfolios-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/companies-api/v1
  baseurl_source: declared
  description: Use the practice-groups endpoint to get and manage practice groups details.
  name: Thomson Reuters Practice Groups API
  phrasing_intents:
  - id: Companies_GetPracticeGroup
    intent: Get a practice group
    question: How do I look up one practice group by its ID?
  - id: Companies_UpdatePracticeGroup
    intent: Update a practice group
    question: How do I rename a practice group or change its parent?
  - id: Companies_DeletePracticeGroup
    intent: Delete a practice group
    question: How do I delete a practice group?
  - id: Companies_GetPracticeGroups
    intent: Query practice groups
    question: Which practice groups match a filter?
  - id: Companies_CreatePracticeGroup
    intent: Create a practice group
    question: How do I create a new practice group under a parent?
  - id: getPracticeGroups
    intent: List practice groups (OData)
    question: Can I list practice groups using the OData PracticeGroups collection?
  - id: getPracticeGroups('{PracticeGroupId}')
    intent: Get a practice group by key (OData)
    question: How do I fetch one practice group by its key from the OData collection?
  - id: getPracticeGroups('{PracticeGroupId}')Matters
    intent: List matters in a practice group
    question: Which matters are assigned to a practice group?
  phrasing_ops: 8
  slug: thomson-reuters-practicegroups-api
- baseURL: https://api.onesourcetax.com/data-intelligence/financial-hierarchies
  baseurl_source: contract
  description: API for predicting financial hierarchy
  name: Thomson Reuters Predictive Financial Mapping API
  phrasing_intents:
  - id: createFinancialHierarchyPrediction
    intent: Request financial hierarchy predictions
    question: Can I ask for predictions of how financial data maps into a hierarchy?
  - id: storeFeedback
    intent: Give feedback on hierarchy predictions
    question: How do I tell the model whether a hierarchy prediction was right?
  phrasing_ops: 2
  slug: thomson-reuters-predictive-financial-mapping-api-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Private Message API from Thomson Reuters — 5 operation(s) for private message.
  name: Thomson Reuters Private Message API
  phrasing_intents:
  - id: getConversations
    intent: List private message conversations
    question: How do I list private conversations for a user?
  - id: newConversation
    intent: Start a private message conversation
    question: How do I start a new private message thread with a colleague?
  - id: getUsers
    intent: Find message recipients
    question: Who are the users I can message privately?
  - id: getConversationMessages
    intent: List messages in a conversation
    question: How do I read the messages in one private conversation?
  - id: replyConversation
    intent: Send a reply to a private conversation
    question: How do I reply to a message in a private conversation?
  - id: getConversationMessage
    intent: Get one message in a conversation
    question: How do I fetch a single message from a private conversation?
  - id: updateConversation
    intent: Archive or mark a private conversation
    question: How do I archive a private message thread?
  phrasing_ops: 7
  slug: thomson-reuters-private-message-api
- baseURL: https://api.onesourcetax.com/general-ledger-manager/v1
  baseurl_source: contract
  description: Documentation for Processing Instructions Service. ONESOURCE General Ledger Manager Processing Instructions APIs enables the definition of the expected data format and related information that is used
  name: Thomson Reuters Processing Instructions API
  phrasing_intents:
  - id: getTemplates
    intent: List processing instructions templates
    question: What processing instructions templates are available for my client?
  - id: createTemplate
    intent: Create a processing instructions template
    question: How do I create a new processing instructions template?
  - id: getTemplate
    intent: Get a processing instructions template
    question: What pipeline and source does a processing instructions template have?
  - id: updateTemplate
    intent: Update a processing instructions template
    question: Can I rename a processing instructions template?
  phrasing_ops: 4
  slug: thomson-reuters-processing-instructions-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Proforma API from Thomson Reuters — 2 operation(s) for proforma.
  name: Thomson Reuters Proforma API
  phrasing_intents:
  - id: postProformaV2Rolloverlocator
    intent: Rollover a locator to the next tax year
    question: How do I carry a client's locator forward to the next tax year?
  - id: getProformaV2Status
    intent: Check a locator rollover job
    question: Has my locator rollover job finished?
  phrasing_ops: 2
  slug: thomson-reuters-proforma-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Property Benefit API from Thomson Reuters — 1 operation(s) for property benefit.
  name: Thomson Reuters Property Benefit API
  phrasing_intents:
  - id: PropertyBenefit_GetBenefits
    intent: List property benefits for a reporting entity
    question: What property benefits are reported for a reporting entity in a period?
  phrasing_ops: 1
  slug: thomson-reuters-property-benefit-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Query Comparisons Service API from Thomson Reuters — 4 operation(s) for query comparisons service.
  name: Thomson Reuters Query Comparisons Service API
  phrasing_intents:
  - id: getQueryComparisonsService
    intent: List query comparisons
    question: Which data comparisons have been run for my client?
  - id: createQueryComparison
    intent: Create a query comparison
    question: How do I set up a comparison between two data sets?
  - id: getQueryComparison
    intent: Get a query comparison
    question: What are the details of one comparison?
  - id: updateMetadata
    intent: Update a query comparison's status
    question: How do I mark a comparison as started or finished?
  - id: getQueryComparisonResults
    intent: Get a query comparison's results
    question: What are the results of a comparison?
  - id: getQueryComparisonDownload
    intent: Get a download link for a query comparison
    question: How do I download the results of a comparison?
  phrasing_ops: 6
  slug: thomson-reuters-query-comparisons-service-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Query Odata Service API from Thomson Reuters — 3 operation(s) for query odata service.
  name: Thomson Reuters Query Odata Service API
  phrasing_intents:
  - id: getOdataCollections
    intent: Get the Datahub collection service document
    question: What collections are available to query in Datahub?
  - id: getQueryOdataCollectionserviceByCollectionName
    intent: Query a Datahub collection
    question: How do I read the records of a specific Datahub collection?
  - id: getQueryOdataCollectionserviceMetadata
    intent: Get the Datahub collection service metadata
    question: Where is the metadata document for the Datahub collection service?
  phrasing_ops: 3
  slug: thomson-reuters-query-odata-service-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Query Service API from Thomson Reuters — 15 operation(s) for query service.
  name: Thomson Reuters Query Service API
  phrasing_intents:
  - id: getCollections
    intent: List published data collections
    question: Which published data collections are available to query?
  - id: queryCollections
    intent: Query collections with a request body
    question: Can I send a request body to filter published collections?
  - id: getCollection
    intent: Get a published collection's metadata
    question: What metadata is stored for a published collection?
  - id: getCollectionVersionResults
    intent: Get aggregated results from a collection version
    question: How do I get the aggregated trial balance results for a specific version of a collection?
  - id: getCollectionLatestVersionResultsdownload
    intent: Get a download URL for a collection version's results
    question: Where do I get a presigned S3 URL to download a collection version's results?
  - id: getCollectionVersion
    intent: List records in a collection version
    question: What records are in a specific version of a collection?
  - id: getCollectionLatestVersionResults
    intent: Get results of a custom view in a collection version
    question: How do I get the aggregated results of a custom view on a collection version?
  - id: getCollectionLatestVersionResultsDownload
    intent: Get a download URL for a custom view in a collection version
    question: Where do I get a presigned S3 URL to download a custom view's results?
  phrasing_ops: 16
  slug: thomson-reuters-query-service-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrieves questions and answers associated with various questionnaires configured for datasets within a specific instance.
  name: Thomson Reuters Questionnaire API
  phrasing_intents:
  - id: getOdataV1Questionnaire
    intent: List questionnaire records
    question: How do I pull all questionnaire records from OneSource Tax Provision?
  phrasing_ops: 1
  slug: thomson-reuters-questionnaire-api
- baseURL: https://api.onesourcetax.com/trust-tax
  baseurl_source: contract
  description: The Recipients API from Thomson Reuters — 2 operation(s) for recipients.
  name: Thomson Reuters Recipients API
  phrasing_intents:
  - id: RetrievesTheRecipientsStatus
    intent: Check a recipient operation's status
    question: Has the recipient operation I requested finished?
  - id: UpdatesExistingRecipientsInformation
    intent: Update an existing recipient
    question: Can I change the details of a recipient already on a trust account?
  - id: CreatesANewRecipientForDesignatedPAN/TrustAccount
    intent: Add a new recipient to a trust account
    question: How do I add a new beneficiary to a trust account?
  phrasing_ops: 3
  slug: thomson-reuters-recipients-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/state-apportionment/odata/v1
  baseurl_source: contract
  description: Reconciliation - shows state-wide totals alongside Per Return amounts, helping users identify and reconcile variances.
  name: Thomson Reuters Reconciliation Data API
  phrasing_intents:
  - id: getReconciliationData
    intent: Query reconciliation data
    question: How do I pull the reconciliation data for a set of trades?
  phrasing_ops: 1
  slug: thomson-reuters-reconciliation-data-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Recordsets API from Thomson Reuters — 3 operation(s) for recordsets.
  name: Thomson Reuters Recordsets API
  phrasing_intents:
  - id: getRecordsetsInCollection
    intent: List recordsets in a collection
    question: Which recordsets belong to a collection?
  - id: addRecordsetToCollection
    intent: Add a recordset to a collection
    question: How do I add a recordset to a collection?
  - id: updateCollectionRecordset
    intent: Rename a recordset in a collection
    question: Can I rename a recordset inside a collection?
  - id: deleteRecordset
    intent: Remove a recordset from a collection
    question: How do I remove a recordset from a collection?
  phrasing_ops: 4
  slug: thomson-reuters-recordsets-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Related Documents Controller
  name: Thomson Reuters Related Documents Controller API
  phrasing_intents:
  - id: getRelatedDocumentsUsingPOST
    intent: Find documents related to a GUID
    question: Can I find documents related to a given GUID?
  phrasing_ops: 1
  slug: thomson-reuters-related-documents-controller-api
- baseURL: https://api.onesourcetax.com/indirect-tax-determination/transaction-extracts/v1
  baseurl_source: contract
  description: The report-controller API from Thomson Reuters — 2 operation(s) for report-controller.
  name: Thomson Reuters Report Controller API
  phrasing_intents:
  - id: extractTransactionsRequest
    intent: Extract document line details for companies
    question: Can I pull the document line details for a list of companies over a date range?
  - id: getParameters
    intent: Get metadata for transaction extracts
    question: What parameters are available for building a transaction extract request?
  phrasing_ops: 2
  slug: thomson-reuters-report-controller-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/reports-api/v2
  baseurl_source: declared
  description: The Report definitions API from Thomson Reuters — 2 operation(s) for report definitions.
  name: Thomson Reuters Report definitions API
  phrasing_intents:
  - id: Report_GetFilters
    intent: List filters on a saved report
    question: Which filters are applied to a saved report?
  - id: Report_UpdateFilter
    intent: Update a filter on a saved report
    question: How do I change a filter on a saved report?
  phrasing_ops: 2
  slug: thomson-reuters-report-definitions-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/reports-api/v2
  baseurl_source: declared
  description: The Report filter definitions API from Thomson Reuters — 1 operation(s) for report filter definitions.
  name: Thomson Reuters Report filter definitions API
  phrasing_intents:
  - id: Report_GetFilter
    intent: Get the parameters and values a report filter accepts
    question: What values can I pass to a specific report filter?
  phrasing_ops: 1
  slug: thomson-reuters-report-filter-definitions-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/administration
  baseurl_source: declared
  description: The Reporting Entity API from Thomson Reuters — 2 operation(s) for reporting entity.
  name: Thomson Reuters Reporting Entity API
  phrasing_intents:
  - id: ReportingEntity_GetReportingEntities
    intent: List reporting entities in a period
    question: Which reporting entities does an organization have for a period?
  - id: ReportingEntity_GetReportingEntityById
    intent: Get one reporting entity by id
    question: What are the details of a specific reporting entity?
  phrasing_ops: 2
  slug: thomson-reuters-reporting-entity-api
- baseURL: https://api.thomsonreuters.com/openbanking/v1
  baseurl_source: declared
  description: Seeks to validate/get information about the client.
  name: Thomson Reuters Requester API
  phrasing_intents:
  - id: getClients
    intent: List the requester's clients
    question: Which clients are registered with my requester account?
  - id: postCallbacks
    intent: Set the callback URL for the requester
    question: How do I tell the bank where to send my transaction notifications?
  - id: getTransactionsDownloadByConsentId
    intent: Download transaction data for a consent
    question: How do I download the transaction data a user consented to share?
  phrasing_ops: 3
  slug: thomson-reuters-requester-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Research Controller
  name: Thomson Reuters Research Controller API
  phrasing_intents:
  - id: getDocumentTextUsingGET
    intent: Get a research document by GUID
    question: How do I fetch the full text of a research document from Novus?
  phrasing_ops: 1
  slug: thomson-reuters-research-controller-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Residual Benefit API from Thomson Reuters — 1 operation(s) for residual benefit.
  name: Thomson Reuters Residual Benefit API
  phrasing_intents:
  - id: ResidualBenefit_GetBenefits
    intent: List residual benefits for a reporting entity
    question: What residual benefits were paid out to a reporting entity in a period?
  phrasing_ops: 1
  slug: thomson-reuters-residual-benefit-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/reports
  baseurl_source: declared
  description: The RFBA Figure API from Thomson Reuters — 2 operation(s) for rfba figure.
  name: Thomson Reuters RFBA Figure API
  phrasing_intents:
  - id: RFBAFigure_GetRFBAListingAllDetails
    intent: Get full RFBA reportable amounts for an employee
    question: What reportable amounts did an employee earn in a pay period?
  - id: RFBAFigure_GetRFBAListingAllSummary
    intent: Get RFBA amount summaries for an employee
    question: What are the summary totals for an employee's RFBA amounts?
  phrasing_ops: 2
  slug: thomson-reuters-rfba-figure-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrieves rollups defining how the data should be tiered.
  name: Thomson Reuters Rollups API
  phrasing_intents:
  - id: getOdataV1Rollup
    intent: List rollup details
    question: Can I page through all rollup details?
  phrasing_ops: 1
  slug: thomson-reuters-rollups-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The Route API from Thomson Reuters — 1 operation(s) for route.
  name: Thomson Reuters Route API
  phrasing_intents:
  - id: postFirmflowApiV2Route
    intent: Route a workflow to a step
    question: How do I route a filing to a specific step in FirmFlow?
  phrasing_ops: 1
  slug: thomson-reuters-route-api
- baseURL: https://api.onesourcetax.com/trust-tax
  baseurl_source: contract
  description: The Sales API from Thomson Reuters — 3 operation(s) for sales.
  name: Thomson Reuters Sales API
  phrasing_intents:
  - id: RetrieveTheSaleStatus
    intent: Get a sale's status
    question: Has my trust sale been processed yet?
  - id: UpdateExistingSaleInformation
    intent: Update a trust sale
    question: Can I change the tax lots on an existing trust sale?
  - id: RetrievesSaleTaxCodes
    intent: List tax codes for a sale
    question: Which tax codes apply to a sale in a given year?
  phrasing_ops: 3
  slug: thomson-reuters-sales-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The Schedule M3 Line Code API from Thomson Reuters — 1 operation(s) for schedule m3 line code.
  name: Thomson Reuters Schedule M3 Line Code API
  phrasing_intents:
  - id: RetrievesLineCodesForAScheduleM3Chart
    intent: List Schedule M3 line codes
    question: Which Schedule M3 line codes are available for a year and tax return type?
  - id: UpdatesScheduleM3Lines
    intent: Update Schedule M3 line codes
    question: How do I update Schedule M3 line codes for a year and tax return type?
  phrasing_ops: 2
  slug: thomson-reuters-schedule-m3-line-code-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The Schedule M3 Line Mapping API from Thomson Reuters — 2 operation(s) for schedule m3 line mapping.
  name: Thomson Reuters Schedule M3 Line Mapping API
  phrasing_intents:
  - id: RetrievesUnmappedAccountsList
    intent: List Schedule M3 accounts not yet mapped
    question: Which Schedule M3 accounts are still unmapped for a tax return type?
  - id: RetrievesMappedAccountsList
    intent: List Schedule M3 accounts already mapped
    question: What Schedule M3 accounts are already mapped to a chart?
  - id: MapsAndUnmapsAccounts
    intent: Map or unmap Schedule M3 accounts
    question: How do I map Schedule M3 accounts to a chart?
  phrasing_ops: 3
  slug: thomson-reuters-schedule-m3-line-mapping-api
- baseURL: https://api.onesourcetax.com/trust-tax
  baseurl_source: contract
  description: The ScheduleK1 API from Thomson Reuters — 4 operation(s) for schedulek1.
  name: Thomson Reuters Schedule K1 API
  phrasing_intents:
  - id: SubmitScorpSchedule-K1ForImport
    intent: Import S-corp Schedule K1 amounts
    question: How do I import S-corp Schedule K1 amounts for a trust?
  - id: RetrievesScorpSchedule-K1ImportStatus
    intent: Check an S-corp K1 import status
    question: Has my S-corp Schedule K1 import finished?
  - id: RetrievesPartnershipSchedule-K1ImportStatus
    intent: Check a partnership K1 import status
    question: Is my partnership Schedule K1 import done?
  - id: SubmitPartnershipSchedule-K1ForImport
    intent: Import partnership Schedule K1 amounts
    question: How do I import partnership Schedule K1 amounts for a trust?
  phrasing_ops: 4
  slug: thomson-reuters-schedulek1-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Schematics API from Thomson Reuters — 4 operation(s) for schematics.
  name: Thomson Reuters Schematics API
  phrasing_intents:
  - id: getTemplates
    intent: List available schematics templates
    question: Which schematics templates are available to use?
  - id: createTemplate
    intent: Create a schematics template
    question: How do I create a new schematics template?
  - id: getTemplate
    intent: Get a schematics template
    question: What metadata is stored on a schematics template?
  - id: updateTemplate
    intent: Update a schematics template
    question: Can I rename an existing schematics template?
  - id: getTemplateRevisions
    intent: List revisions of a schematics template
    question: What revisions exist for a schematics template?
  - id: getTemplateRevision
    intent: Get one revision of a schematics template
    question: What does a specific revision of a template contain?
  phrasing_ops: 6
  slug: thomson-reuters-schematics-api
- baseURL: https://api.thomsonreuters.com/checkpoint
  baseurl_source: declared
  description: Execute searches across the extensive collection of tax and accounting content offered by Checkpoint.
  name: Thomson Reuters Search API V1 API
  phrasing_intents:
  - id: searchUsingGET_1
    intent: Search legal content by keyword
    question: How do I find legal content by keyword?
  phrasing_ops: 1
  slug: thomson-reuters-search-api-v1-api
- baseURL: https://api.thomsonreuters.com/checkpoint
  baseurl_source: declared
  description: 'The Search API for Checkpoint Edge provides the most accurate and up-to-date guidance about the ever-changing tax law and accounting standards. The API is powered by AI and machine-learning tools, to '
  name: Thomson Reuters Search API V2 API
  phrasing_intents:
  - id: searchUsingPOST
    intent: Search a single practice area
    question: How do I search one practice area for a term across specific sources?
  - id: getCountriesByRegionUsingGET
    intent: List countries by region
    question: Which countries does Checkpoint support in a given region?
  - id: federatedSearchUsingPOST
    intent: Search across several practice areas
    question: Can I search multiple practice areas at once with one term?
  - id: getSourcesUsingGET
    intent: List sources for a practice area
    question: What sources can I search in a given practice area?
  - id: getStateParametersDocumentTypesUsingGET
    intent: List document types
    question: What document types are available in Checkpoint?
  - id: getStatesUsingGET
    intent: List user-subscribed states
    question: Which states am I subscribed to for searching?
  - id: getStateParametersTaxTypesUsingGET
    intent: List tax types for states
    question: What tax types are available for a state?
  - id: searchByIdUsingGET
    intent: Paginate through a single practice area search
    question: How do I page through the results of a single practice area search?
  phrasing_ops: 8
  slug: thomson-reuters-search-api-v2-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Search Controller
  name: Thomson Reuters Search Controller API
  phrasing_intents:
  - id: performSearchUsingPOST
    intent: Search research content
    question: How do I search news and research content by keyword?
  - id: retrieveSearchUsingGET
    intent: Get a research search result
    question: How do I fetch the results of a research search I started?
  phrasing_ops: 2
  slug: thomson-reuters-search-controller-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The Service Operations API from Thomson Reuters — 2 operation(s) for service operations.
  name: Thomson Reuters Service Operations API
  phrasing_intents:
  - id: getDateLastRefreshed()
    intent: Get the date the data warehouse was last refreshed
    question: When was the data warehouse last refreshed?
  - id: getDateTimeLastRefreshed()
    intent: Get the date and time the data warehouse was last refreshed
    question: What date and time was the data warehouse last refreshed?
  phrasing_ops: 2
  slug: thomson-reuters-service-operations-api
- baseURL: https://api.onesourcetax.com/trust-tax/shipment
  baseurl_source: contract
  description: The Shipments API from Thomson Reuters — 2 operation(s) for shipments.
  name: Thomson Reuters Shipments API
  phrasing_intents:
  - id: AllowsAuthenticatedUsersToAccessTheShipmentsHistoryData
    intent: Get a PAN's shipment history for a year
    question: How do I pull shipment history for a PAN in a given tax year?
  - id: AllowsAuthenticatedUsersToAccessTheShipmentsTrackingData
    intent: Get a PAN's shipment tracking
    question: Where is a shipment tracked for a PAN right now?
  phrasing_ops: 2
  slug: thomson-reuters-shipments-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: 'Retrieves Sign-Off Status for user across three distinct views: Sign-Off, Unit and Status.'
  name: Thomson Reuters Sign Off Status API
  phrasing_intents:
  - id: getOdataV1SignOffStatus
    intent: List sign-off status records
    question: What sign-off statuses have been recorded for tax provisions?
  phrasing_ops: 1
  slug: thomson-reuters-signoffstatus-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Site Resource APIs API from Thomson Reuters — 30 operation(s) for site resource apis.
  name: Thomson Reuters Site Resource APIs API
  slug: thomson-reuters-site-resource-apis-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Sitecategories API from Thomson Reuters — 1 operation(s) for sitecategories.
  name: Thomson Reuters Sitecategories API
  phrasing_intents:
  - id: getSitesCategory
    intent: List site categories
    question: What site categories are available for a given version of the API?
  phrasing_ops: 1
  slug: thomson-reuters-sitecategories-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Sitetemplates API from Thomson Reuters — 2 operation(s) for sitetemplates.
  name: Thomson Reuters Sitetemplates API
  phrasing_intents:
  - id: getSiteTemplates
    intent: List site templates
    question: Which site templates are available for my site?
  - id: getSiteTemplates_1
    intent: List site templates by name
    question: Can I search site templates by name?
  phrasing_ops: 2
  slug: thomson-reuters-sitetemplates-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/administration
  baseurl_source: declared
  description: The Standard Category API from Thomson Reuters — 1 operation(s) for standard category.
  name: Thomson Reuters Standard Category API
  phrasing_intents:
  - id: StandardCategories_GetStandardCategories
    intent: List an organization's standard categories
    question: What standard categories are available to an organization?
  phrasing_ops: 1
  slug: thomson-reuters-standard-category-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The State AA Categories API from Thomson Reuters — 1 operation(s) for state aa categories.
  name: Thomson Reuters State AA Categories API
  phrasing_intents:
  - id: getV1StateAaCategoriesByYear
    intent: List state AA categories for a year
    question: What state AA categories apply to a given tax year?
  - id: patchV1StateAaCategoriesByYear
    intent: Update state AA categories for a year
    question: How do I add or replace state AA categories for a year?
  phrasing_ops: 2
  slug: thomson-reuters-state-aa-categories-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The State AA Forms Cross Reference Charts API from Thomson Reuters — 4 operation(s) for state aa forms cross reference charts.
  name: Thomson Reuters State AA Forms Cross Reference Charts API
  phrasing_intents:
  - id: getV1YearsByYearStateAaFormCrossReferenceCharts
    intent: List State AA form cross-reference charts for a year
    question: Which State AA forms cross-reference charts exist for a given tax year?
  - id: CreatesACopyOfAnExistingStateAAFormsCrossReferenceChart.
    intent: Copy a State AA forms cross-reference chart
    question: How do I duplicate an existing State AA forms cross-reference chart?
  - id: putV1StateAaFormCrossReferenceChartsByChartId
    intent: Rename a State AA forms cross-reference chart
    question: Can I rename an existing State AA forms cross-reference chart?
  - id: putV1StateAaFormCrossReferenceChartsByChartIdReadOnlyStatus
    intent: Set read-only on an AA forms cross-reference chart
    question: How do I make an AA forms cross-reference chart read-only so no one edits it?
  phrasing_ops: 4
  slug: thomson-reuters-state-aa-forms-cross-reference-charts-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The State AA Jurisdictions API from Thomson Reuters — 2 operation(s) for state aa jurisdictions.
  name: Thomson Reuters State AA Jurisdictions API
  phrasing_intents:
  - id: V2YearsByYearStateAAWithoutPartnershipJurisdictionsGet
    intent: Get state AA jurisdictions without partnerships
    question: Which state AA jurisdictions don't include partnerships for a given year?
  - id: V1YearsByYearStateAAWithPartnershipJurisdictionsGet
    intent: Get state AA jurisdictions with partnerships
    question: Which state AA jurisdictions include partnerships?
  phrasing_ops: 2
  slug: thomson-reuters-state-aa-jurisdictions-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The State AA Logic Charts API from Thomson Reuters — 7 operation(s) for state aa logic charts.
  name: Thomson Reuters State AA Logic Charts API
  phrasing_intents:
  - id: getV2YearsByYearLogicChartsByLogicChartIdApportionmentTypes
    intent: List apportionment types on a state logic chart
    question: Which apportionment types apply to a state AA logic chart for a given year?
  - id: patchV2YearsByYearLogicChartsByLogicChartIdApportionmentTypes
    intent: Replace apportionment types on a state logic chart
    question: How do I change the apportionment types on a state AA logic chart?
  - id: getV1YearsByYearStateAaLogicCharts
    intent: List state AA logic charts for a year
    question: What state AA logic charts exist for a given tax year?
  - id: CreatesNewStateAALogicChart.
    intent: Create a state AA logic chart
    question: How do I create a new state AA logic chart for a year?
  - id: CreatesACopyOfAnExistingStateAALogicChart.
    intent: Copy a state AA logic chart
    question: How do I copy an existing state AA logic chart?
  - id: getV1YearsByYearStateAaLogicChartsThrowback
    intent: Get the throwback option for state logic charts
    question: Is the throwback option enabled for state AA logic charts in a year?
  - id: putV1YearsByYearStateAaLogicChartsThrowback
    intent: Enable or disable throwback for state logic charts
    question: How do I turn the throwback option on or off for state logic charts?
  - id: putV1StateAaLogicChartsByChartId
    intent: Rename a state AA logic chart
    question: How do I rename an existing state AA logic chart?
  phrasing_ops: 9
  slug: thomson-reuters-state-aa-logic-charts-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/state-apportionment/odata/v1
  baseurl_source: contract
  description: State Data - shows state data for the entities, jurisdictions, and groups selected.
  name: Thomson Reuters State Data API
  phrasing_intents:
  - id: getStateData
    intent: Query state data
    question: Can I filter state data for a particular state?
  phrasing_ops: 1
  slug: thomson-reuters-state-data-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The State Ti Category Groups API from Thomson Reuters — 1 operation(s) for state ti category groups.
  name: Thomson Reuters State Ti Category Groups API
  phrasing_intents:
  - id: RetrievesStateTiCategoryGroups
    intent: List state tax category groups for a year
    question: Which state tax category groups were in effect for a given year?
  - id: AddsOrRemovesMultipleSubCategories
    intent: Add or replace State TI categories for a year
    question: How do I add several State TI categories to a year at once?
  phrasing_ops: 2
  slug: thomson-reuters-state-ti-category-groups-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The State Ti Forms Mapping Charts API from Thomson Reuters — 5 operation(s) for state ti forms mapping charts.
  name: Thomson Reuters State Ti Forms Mapping Charts API
  phrasing_intents:
  - id: RetrievesStateTiFormsMappingCharts
    intent: List state tax forms mapping charts for a year
    question: Which state tax forms mapping charts exist for a given year?
  - id: mapOrUnmapMultipleStateTiFormMappingCharts
    intent: Map or unmap tax form lines to a state chart
    question: How do I map a tax form line to a state TI chart?
  - id: RetrievesStateTiFormsMappingChartsByJurisdictionCodeAndReturnType
    intent: Get state tax form mapping charts for a return type
    question: Which state tax forms map to a particular return type in a given year?
  - id: RetrievesMatchingTaxReturnLinesForTheRequestedFormsMappingCharts
    intent: Find tax return lines for mapping charts
    question: Which tax return lines match the mapping charts I request?
  - id: createsNewFormsMappingChart
    intent: Create a state tax forms mapping chart
    question: How do I create a new state tax forms mapping chart?
  - id: CreatesACopyOfAExistingChart.
    intent: Copy an existing state tax forms mapping chart
    question: Can I duplicate an existing state tax forms mapping chart?
  phrasing_ops: 6
  slug: thomson-reuters-state-ti-forms-mapping-charts-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The State Ti Jurisdictions API from Thomson Reuters — 1 operation(s) for state ti jurisdictions.
  name: Thomson Reuters State Ti Jurisdictions API
  phrasing_intents:
  - id: getV1StateTiJurisdictionsByYear
    intent: List state tax jurisdictions for a year
    question: Which state tax jurisdictions applied in a given year?
  phrasing_ops: 1
  slug: thomson-reuters-state-ti-jurisdictions-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrieves state tax provision broken out by states.
  name: Thomson Reuters State Provision API
  phrasing_intents:
  - id: getOdataV1StateProvision
    intent: List state provisions
    question: Which state provisions apply to a given tax provision?
  - id: getOdataV1StateProvisionDetail
    intent: List state provision details
    question: What are the detailed provisions for each state provision?
  phrasing_ops: 2
  slug: thomson-reuters-stateprovision-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The States API from Thomson Reuters — 4 operation(s) for states.
  name: Thomson Reuters States API
  phrasing_intents:
  - id: getStates
    intent: List states
    question: Which US states are available in the data warehouse?
  - id: getStates('{StateId}')
    intent: Get a state
    question: What are the details of a specific state?
  - id: getStates('{StateId}')Matters
    intent: List matters in a state
    question: Which matters are filed in a given state?
  - id: getStates('{StateId}')TimekeeperRateSheets
    intent: List timekeeper rate sheets for a state
    question: What timekeeper rate sheets apply to a state?
  phrasing_ops: 4
  slug: thomson-reuters-states-api
- baseURL: https://api.onesourcetax.com
  baseurl_source: contract
  description: The Statuses API from Thomson Reuters — 3 operation(s) for statuses.
  name: Thomson Reuters Statuses API
  phrasing_intents:
  - id: getCalendarDueDateStatusesV1
    intent: List calendar due date statuses
    question: Which statuses can I set on calendar due dates?
  - id: MatterStatuses_GetStatusesForMatter
    intent: List statuses for a matter
    question: What statuses have been recorded on a matter?
  - id: MatterStatuses_CreateMatterStatusOrNote
    intent: Record a status or note on a matter
    question: How do I record a status update on a matter?
  - id: MatterStatuses_GetStatus
    intent: Get a matter status
    question: What does a particular matter status say?
  - id: MatterStatuses_DeleteStatus
    intent: Delete a matter status
    question: How do I delete a status from a matter?
  - id: MatterStatuses_PatchStatus
    intent: Update a matter status
    question: Can I change the subject or access of a matter status?
  phrasing_ops: 6
  slug: thomson-reuters-statuses-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrieves subconsolidations assigned within a specific instance.
  name: Thomson Reuters Subconsolidation API
  phrasing_intents:
  - id: getOdataV1Subconsolidation
    intent: List subconsolidation records
    question: What subconsolidation records exist for a multinational group?
  phrasing_ops: 1
  slug: thomson-reuters-subconsolidation-api
- baseURL: https://api-emea.onesourcetax.com/corporate-tax/v1/e-filing-manager
  baseurl_source: declared
  description: The Submissions API from Thomson Reuters — 7 operation(s) for submissions.
  name: Thomson Reuters Submissions API
  phrasing_intents:
  - id: Submissions_SearchSubmissions
    intent: Search tax return submissions
    question: How do I find tax return submissions for an entity filed within a date range?
  - id: Submissions_GetEFilerExportPackageDataForDownload
    intent: Download a submission's e-filing package
    question: How do I download the e-filing package for a submission?
  - id: Submissions_EFileReturn
    intent: Submit a return for e-filing
    question: How do I submit a tax return for e-filing with my credentials?
  - id: Submissions_GetFilingActionStatus
    intent: Check a return's e-filing status
    question: Has my e-filed return been accepted yet?
  - id: Submissions_GetEFilerReceipt
    intent: Download an e-filing receipt
    question: Where do I get the receipt for an e-filed return?
  - id: Submissions_GetJurisdictionFilings
    intent: List e-filing statuses for a jurisdiction
    question: What e-filing statuses are recorded for a given jurisdiction?
  - id: Submissions_UpdateEfilingStatus
    intent: Update an e-filing status
    question: How do I mark an e-filing submission as accepted or rejected?
  phrasing_ops: 7
  slug: thomson-reuters-submissions-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: Operations related to submitting documents
  name: Thomson Reuters Submit Document API
  phrasing_intents:
  - id: processDocument
    intent: Submit an invoice or credit note to a tax authority
    question: How do I submit an invoice from my ERP to the tax authority?
  phrasing_ops: 1
  slug: thomson-reuters-submit-document-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The SubstantiveLaws API from Thomson Reuters — 3 operation(s) for substantivelaws.
  name: Thomson Reuters Substantive Laws API
  phrasing_intents:
  - id: getSubstantiveLaws
    intent: List substantive laws
    question: What substantive laws are on file in the data warehouse?
  - id: getSubstantiveLaws('{SubstantiveLawId}')
    intent: Get a substantive law
    question: What does a specific substantive law say?
  - id: getSubstantiveLaws('{SubstantiveLawId}')Matters
    intent: List matters under a substantive law
    question: Which matters are related to a given substantive law?
  phrasing_ops: 3
  slug: thomson-reuters-substantivelaws-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Super lock API from Thomson Reuters — 2 operation(s) for super lock.
  name: Thomson Reuters Super lock API
  phrasing_intents:
  - id: TriggerSuperLockLocatorPutApi
    intent: Apply or remove super lock on locators
    question: How do I lock or unlock multiple tax return locators with a super lock?
  - id: TriggerGetSuperlockStatus
    intent: Get a tax return's super lock status
    question: Is a specific tax return locked with super lock?
  phrasing_ops: 2
  slug: thomson-reuters-super-lock-api
- baseURL: https://api.onesourcetax.com
  baseurl_source: contract
  description: The Support API from Thomson Reuters — 1 operation(s) for support.
  name: Thomson Reuters Support API
  phrasing_intents:
  - id: postHelpSupportEapSearch
    intent: Search Help and Support articles
    question: How do I find help articles about a tax topic?
  phrasing_ops: 1
  slug: thomson-reuters-support-api
- baseURL: https://api.onesourcetax.com/indirect-tax-determination/transaction-extracts/v1
  baseurl_source: contract
  description: The system-controller API from Thomson Reuters — 2 operation(s) for system-controller.
  name: Thomson Reuters System Controller API
  phrasing_intents:
  - id: getHealthCheck
    intent: Check the system controller's health
    question: Is the system controller up and responding?
  - id: getApiInfo
    intent: Get information about the system controller API
    question: What version and details does the system controller API report?
  phrasing_ops: 2
  slug: thomson-reuters-system-controller-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The System Groups API from Thomson Reuters — 6 operation(s) for system groups.
  name: Thomson Reuters System Groups API
  phrasing_intents:
  - id: getGroup
    intent: Get a system group
    question: How do I look up a system group by its name?
  - id: getUser
    intent: Get one user from a system group
    question: Can I fetch a single user's record from a system group?
  - id: removeUserFromSystemGroup
    intent: Remove a user from a system group
    question: How do I take a user out of a system group?
  - id: getAllUser
    intent: List users of a system group
    question: Who are all the members of a system group?
  - id: addUserInSystemGroup
    intent: Add a user to a system group
    question: How do I add a new user to a system group?
  - id: getAllGroup
    intent: List system groups
    question: What system groups exist in the system?
  - id: createSystemGroup
    intent: Create a system group
    question: How do I create a new system group?
  - id: removeSystemGroup
    intent: Delete a system group
    question: How do I delete a system group?
  phrasing_ops: 9
  slug: thomson-reuters-system-groups-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The System Reports APIs API from Thomson Reuters — 1 operation(s) for system reports apis.
  name: Thomson Reuters System Reports APIs API
  phrasing_intents:
  - id: downloadSiteSummarySystemReportsXLSFile
    intent: Download the site summary report as XLSX
    question: How do I download the site summary report for a site summary?
  phrasing_ops: 1
  slug: thomson-reuters-system-reports-apis-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The System Resource API from Thomson Reuters — 6 operation(s) for system resource.
  name: Thomson Reuters System Resource API
  phrasing_intents:
  - id: getSupportedFileTypeInfoByFileType
    intent: Check whether a file type is supported
    question: Is a given file extension supported by the online viewer?
  - id: getInstanceDetails
    intent: Get basic details of a Collaborate instance
    question: What basic details are available for my Collaborate instance?
  - id: getSupportedfiletypesInfo
    intent: List supported file types
    question: Which file types are on the whitelist or blacklist for my instance?
  - id: insertApplianceAudit
    intent: Log appliance audit details
    question: Can I record the status and build details of an appliance in an audit?
  - id: authorizeMicroService
    intent: Authorize a micro service
    question: How do I authorize a micro service using its client ID and secret key?
  - id: getAPIAppInfoByAppIdentifier
    intent: Get information about an API application
    question: What type and resource type is an API application?
  phrasing_ops: 6
  slug: thomson-reuters-system-resource-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/matters-api/v1
  baseurl_source: declared
  description: The TaskCodeAlerts API from Thomson Reuters — 1 operation(s) for taskcodealerts.
  name: Thomson Reuters Task Code Alerts API
  phrasing_intents:
  - id: Matters_GetTaskCodeAlerts
    intent: List task code alerts for a matter
    question: Which task code alerts are set up for a matter?
  - id: Matters_PatchTaskCodeAlerts
    intent: Update task code alerts for a firm on a matter
    question: How do I change the task code alerts for a firm on a matter?
  phrasing_ops: 2
  slug: thomson-reuters-taskcodealerts-api
- baseURL: https://api.onesourcetax.com
  baseurl_source: contract
  description: The Tasks API from Thomson Reuters — 1 operation(s) for tasks.
  name: Thomson Reuters Tasks API
  phrasing_intents:
  - id: Tasks_POST
    intent: Search workflow tasks
    question: Which workflow tasks are assigned to me?
  phrasing_ops: 1
  slug: thomson-reuters-tasks-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The Tasks APIs API from Thomson Reuters — 9 operation(s) for tasks apis.
  name: Thomson Reuters Tasks APIs API
  phrasing_intents:
  - id: getTask
    intent: Get a task
    question: How do I fetch one task by its ID?
  - id: editTask
    intent: Update a task's fields
    question: How do I change a task's due date or assignees?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task I no longer need?
  - id: getAllTask
    intent: List a site's tasks
    question: How do I list all tasks for a site?
  - id: addTask
    intent: Add a task to a task list
    question: How do I add a new task to a task list?
  - id: getAllTaskList
    intent: List a site's task lists
    question: How do I list the task lists on a site?
  - id: addTaskList
    intent: Create a task list
    question: How do I create a new task list?
  - id: editTaskList
    intent: Rename or edit a task list
    question: How do I rename an existing task list?
  phrasing_ops: 16
  slug: thomson-reuters-tasks-apis-api
- baseURL: https://api.onesourcetax.com/income-tax/charts
  baseurl_source: contract
  description: The Tax Combination Code (TCC) Charts API from Thomson Reuters — 6 operation(s) for tax combination code (tcc) charts.
  name: Thomson Reuters Tax Combination Code (TCC) Charts API
  phrasing_intents:
  - id: RetrievesTCCChartsList
    intent: List tax combination code charts
    question: Which TCC charts are available for a tax year?
  - id: CreatesNewTCCChart
    intent: Create a tax combination code chart
    question: How do I create a new TCC chart for a tax year?
  - id: RetrievesTCCChart
    intent: Get a tax combination code chart
    question: What tax return type and prior-year chart does a TCC chart use?
  - id: UpdatesATCCChart
    intent: Update a tax combination code chart
    question: Can I change the tax return type on an existing TCC chart?
  - id: DeletesTCCChart
    intent: Delete a tax combination code chart
    question: Can I delete a TCC chart I no longer use?
  - id: RetrievesTaxReturnCodes
    intent: List tax return codes for a year
    question: What tax return codes exist for a given year?
  - id: RetrievesAllTaxCombinationCodes
    intent: List all tax combination codes in a chart
    question: Which tax combination codes are in a TCC chart?
  - id: AddsANewTaxCombinationCode
    intent: Add a tax combination code to a chart
    question: How do I add a new tax combination code to a TCC chart?
  phrasing_ops: 11
  slug: thomson-reuters-tax-combination-code-tcc-charts-api
- baseURL: https://api.onesourcetax.com/income-tax/print
  baseurl_source: contract
  description: The Tax Documents(Print) API from Thomson Reuters — 4 operation(s) for tax documents(print).
  name: Thomson Reuters Tax Documents(Print) API
  phrasing_intents:
  - id: CreatesATaxReturnDocumentForAGivenBinderIdAndTaxDocumentType
    intent: Print a tax return document
    question: How do I print a 1120 or 1065 tax return for a client binder?
  - id: getTaxDocument
    intent: Download a printed tax document
    question: How do I download a tax return document as a PDF or ZIP file?
  - id: CheckStatusOfADocumentCreationProcessByBinderIdAndProcessId
    intent: Check a tax return print status
    question: Has the tax return I requested been printed yet?
  - id: GetAvailablePrintOptions
    intent: List print options for a tax return
    question: Which print options are available for a 1120 tax return?
  phrasing_ops: 4
  slug: thomson-reuters-tax-documents-print-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: ⚠️ We recommend using V2 Print instead of V1 Print. V1 Print will be deprecated in a future release.
  name: Thomson Reuters Tax Documents V1 (Print) API
  phrasing_intents:
  - id: TriggerV1Print
    intent: Print a tax return
    question: How do I print a client's tax return?
  - id: GetV1PrintStatus
    intent: Check a tax return print job
    question: Has my tax return print job finished?
  - id: DownloadV1PrintedDocument
    intent: Download a printed tax document
    question: How do I download a printed tax return?
  phrasing_ops: 3
  slug: thomson-reuters-tax-documents-v1-print-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: ⚠️ We recommend using V2 Print instead of V1 Print. V1 Print will be deprecated in a future release.
  name: Thomson Reuters Tax Documents V2 (Print) API
  phrasing_intents:
  - id: TriggerV2Print
    intent: Print a tax return
    question: How do I print a client's tax return?
  - id: DownloadV2PrintedDocument
    intent: Download a printed tax return
    question: How do I download the PDF of a tax return I printed?
  - id: GetV2PrintStatus
    intent: Check a tax return print job
    question: Has my tax return print job finished?
  - id: GetV2PrintOptions
    intent: List what I can print on a tax return
    question: Which sections of a tax return can I print?
  phrasing_ops: 4
  slug: thomson-reuters-tax-documents-v2-print-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Tax Returns API from Thomson Reuters — 2 operation(s) for tax returns.
  name: Thomson Reuters Tax Returns API
  phrasing_intents:
  - id: UpdateTaxReturnsCompletedDate
    intent: Update the completed date of tax returns
    question: How do I mark a batch of tax returns as completed for a tax year?
  - id: GetTaxReturnStatus
    intent: Check a tax return's status
    question: Has a particular tax return been completed yet?
  phrasing_ops: 2
  slug: thomson-reuters-tax-returns-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Tax Returns (Import/Export) API from Thomson Reuters — 5 operation(s) for tax returns (import/export).
  name: Thomson Reuters Tax Returns (Import/Export) API
  phrasing_intents:
  - id: ImportExport
    intent: Import or export a tax return
    question: How do I trigger an export of a completed tax return?
  - id: ValidateImport
    intent: Validate an imported tax return file
    question: How do I check whether an uploaded tax return file is valid?
  - id: ListTheImport/exportStatus
    intent: Check an import or export job's status
    question: Has my tax return import finished processing?
  - id: RetrievesLocatorData
    intent: Download an exported tax return
    question: How do I download an exported tax return file?
  - id: RetrievesTheErrorFiles
    intent: Download error and warning files from validation
    question: Where do I download the error and warning files after import validation?
  phrasing_ops: 5
  slug: thomson-reuters-tax-returns-import-export-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: Thomson Reuters Tax REST API
  name: Thomson Reuters Tax Service API
  phrasing_intents:
  - id: postV1Calculate
    intent: Calculate indirect taxes for a transaction
    question: How do I calculate the VAT or GST due on a sale without saving the result?
  - id: postV1Commit
    intent: Calculate and commit tax results to audit
    question: How do I calculate tax and save the result for reporting?
  - id: postV1Reverse
    intent: Reverse a committed tax audit entry
    question: How do I void a tax determination I already committed?
  phrasing_ops: 3
  slug: thomson-reuters-tax-service-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The TaxCodeMappings API from Thomson Reuters — 3 operation(s) for taxcodemappings.
  name: Thomson Reuters Tax Code Mappings API
  phrasing_intents:
  - id: TaxCodeMappings_GetTargetTaxCodes
    intent: List target tax codes for a transaction type
    question: Which target tax codes are configured for a given transaction type in a jurisdiction?
  - id: TaxCodeMappings_GetTaxCodeMappings
    intent: List tax code mappings for a transaction type
    question: What tax code mappings exist for a transaction type in a jurisdiction?
  - id: TaxCodeMappings_AddTaxCodeMapping
    intent: Create tax code mappings for a transaction type
    question: How do I map a source tax code to a target tax code for a transaction type?
  - id: TaxCodeMappings_UpdateTaxCodeMapping
    intent: Update a tax code mapping
    question: Can I change the target tax code on an existing tax code mapping?
  - id: TaxCodeMappings_DeleteTaxCodeMapping
    intent: Delete a tax code mapping
    question: How do I remove a tax code mapping for a transaction type?
  phrasing_ops: 5
  slug: thomson-reuters-taxcodemappings-api
- baseURL: https://api.onesourcetax.com/data-query-reporting/tax-provision
  baseurl_source: contract
  description: Retrieves provision calculations and includes supporting calculations.
  name: Thomson Reuters Tax Provision API
  phrasing_intents:
  - id: getOdataV1TaxProvision
    intent: List tax provisions
    question: What tax provisions have been provisioned for our subsidiaries?
  - id: getOdataV1TaxProvisionDetail
    intent: List tax provision details
    question: What details are available for each tax provision?
  phrasing_ops: 2
  slug: thomson-reuters-taxprovision-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The TaxReturn (beta) API from Thomson Reuters — 9 operation(s) for taxreturn (beta).
  name: Thomson Reuters TaxReturn (beta) API
  phrasing_intents:
  - id: postBetaOpen
    intent: Open a tax return for editing
    question: How do I open a tax return so I can edit it?
  - id: postBetaSaveFields
    intent: Save field values in an open tax return
    question: How do I save changes to specific fields in a tax return I already opened?
  - id: postBetaSaveFieldAttributes
    intent: Save field attributes in an open tax return
    question: How do I save attributes like visibility or required flags on fields in an open return?
  - id: postBetaRetrieveFields
    intent: Read field values from an open tax return
    question: How do I read the current values of fields in a tax return I already opened?
  - id: getBetaDiagnostics
    intent: Get diagnostic checks for an opened tax return
    question: What diagnostics are available on a tax return I already opened?
  - id: getBetaOverrides
    intent: List overrides on an opened tax return
    question: What overrides have been applied to my open tax return?
  - id: postBetaFullcompute
    intent: Trigger a full recalculation on an opened return
    question: How do I recalculate everything on a tax return I already opened?
  - id: postBetaClose
    intent: Close an opened tax return
    question: How do I close an open tax return?
  phrasing_ops: 9
  slug: thomson-reuters-taxreturn-beta-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The TaxReturn (V1) API from Thomson Reuters — 3 operation(s) for taxreturn (v1).
  name: Thomson Reuters TaxReturn (V1) API
  phrasing_intents:
  - id: postV1SaveFields
    intent: Save field values in an open tax return
    question: How do I save changes to a field in a tax return I already opened?
  - id: postV1RetrieveFields
    intent: Read field values from an open tax return
    question: What are the current values of certain fields in my open tax return?
  - id: postV1JurisdictionDetails
    intent: List jurisdictions and e-file data for a return
    question: Which jurisdictions and e-file data are active for a tax year and return?
  phrasing_ops: 3
  slug: thomson-reuters-taxreturn-v1-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The TBB Import API from Thomson Reuters — 1 operation(s) for tbb import.
  name: Thomson Reuters TBB Import API
  phrasing_intents:
  - id: ImportTBBData
    intent: Import Excel data into TBB screens
    question: How do I load an Excel file into a Trial Balance Binder?
  phrasing_ops: 1
  slug: thomson-reuters-tbb-import-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The TemplateFamilies API from Thomson Reuters — 2 operation(s) for templatefamilies.
  name: Thomson Reuters Template Families API
  phrasing_intents:
  - id: TemplateFamilies_GetLicensedTemplates
    intent: List template families
    question: Which template families are supported in the system?
  - id: TemplateFamilies_getTemplatesFromTemplateId
    intent: List templates in a template family
    question: What templates are included in a given template family?
  phrasing_ops: 2
  slug: thomson-reuters-templatefamilies-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Templates API from Thomson Reuters — 4 operation(s) for templates.
  name: Thomson Reuters Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List data templates
    question: Which data templates are available to my client?
  - id: createTemplate
    intent: Create a data template
    question: How do I create a new data template for a blueprint and pipeline?
  - id: getTemplate
    intent: Get a data template
    question: What metadata does a specific template have?
  - id: updateTemplate
    intent: Update a data template
    question: Can I rename an existing template?
  - id: getTemplateRevisions
    intent: List a template's revisions
    question: What revisions exist for a template?
  - id: getTemplateRevision
    intent: Get a template revision
    question: How do I look up a single revision of a template?
  phrasing_ops: 6
  slug: thomson-reuters-templates-api
- baseURL: https://api.onesourcetax.com/trust-tax/administration
  baseurl_source: contract
  description: The Ten99 Controls API from Thomson Reuters — 1 operation(s) for ten99 controls.
  name: Thomson Reuters Ten99 Controls API
  phrasing_intents:
  - id: AllowsAuthenticatedUsersToAccessTen99ControlData
    intent: Get paid-to-for details for a PAN
    question: What did a payer report on a 1099 for a given tax ID?
  phrasing_ops: 1
  slug: thomson-reuters-ten99-controls-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The TimekeeperClassifications API from Thomson Reuters — 3 operation(s) for timekeeperclassifications.
  name: Thomson Reuters Timekeeper Classifications API
  phrasing_intents:
  - id: getTimekeeperClassifications
    intent: List timekeeper classifications
    question: What timekeeper classifications are set up in Timekeeper?
  - id: getTimekeeperClassifications('{TimekeeperClassificationId}')
    intent: Get a timekeeper classification
    question: What are the details of one timekeeper classification?
  - id: getTimekeeperClassifications('{TimekeeperClassificationId}')Timekeepers
    intent: List timekeepers in a classification
    question: Which timekeepers are assigned to a classification?
  phrasing_ops: 3
  slug: thomson-reuters-timekeeperclassifications-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The TimekeeperRateSheets API from Thomson Reuters — 7 operation(s) for timekeeperratesheets.
  name: Thomson Reuters Timekeeper Rate Sheets API
  phrasing_intents:
  - id: getTimekeeperRateSheets
    intent: List timekeeper rate sheets
    question: What hourly rates are set for timekeepers on a matter?
  - id: getTimekeeperRateSheets(MatterId='{MatterId}',RateSheetId='{RateSheetId}',TimekeeperId='{TimekeeperId}')
    intent: Get a timekeeper rate sheet
    question: What rate does a specific timekeeper charge on a matter?
  - id: getTimekeeperRateSheets(MatterId='{MatterId}',RateSheetId='{RateSheetId}',TimekeeperId='{TimekeeperId}')Matter
    intent: Get the matter behind a rate sheet
    question: Which matter is a given timekeeper rate sheet for?
  - id: getTimekeeperRateSheets(MatterId='{MatterId}',RateSheetId='{RateSheetId}',TimekeeperId='{TimekeeperId}')Firm
    intent: Look up the firm for a timekeeper rate sheet
    question: Which firm is a given timekeeper rate sheet linked to?
  - id: getTimekeeperRateSheets(MatterId='{MatterId}',RateSheetId='{RateSheetId}',TimekeeperId='{TimekeeperId}')Timekeeper
    intent: Get the timekeeper behind a rate sheet
    question: Which attorney is a rate sheet entry tied to?
  - id: getTimekeeperRateSheets(MatterId='{MatterId}',RateSheetId='{RateSheetId}',TimekeeperId='{TimekeeperId}')Country
    intent: Get the country tied to a rate sheet
    question: Which country is a timekeeper rate sheet set up for?
  - id: getTimekeeperRateSheets(MatterId='{MatterId}',RateSheetId='{RateSheetId}',TimekeeperId='{TimekeeperId}')State
    intent: Get the state tied to a rate sheet
    question: Which state is a timekeeper rate sheet set up for?
  phrasing_ops: 7
  slug: thomson-reuters-timekeeperratesheets-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The Timekeepers API from Thomson Reuters — 7 operation(s) for timekeepers.
  name: Thomson Reuters Timekeepers API
  phrasing_intents:
  - id: getTimekeepers
    intent: List timekeepers
    question: Which timekeepers are registered in the legal timekeeping system?
  - id: getTimekeepers(EffectiveDate={EffectiveDate},FirmId='{FirmId}',InvoiceId='{InvoiceId}',TimekeeperClassificationId='{TimekeeperClassificationId}',TimekeeperId='{TimekeeperId}')
    intent: Get one timekeeper entry
    question: What are the details of a single timekeeper entry?
  - id: getTimekeepers(EffectiveDate={EffectiveDate},FirmId='{FirmId}',InvoiceId='{InvoiceId}',TimekeeperClassificationId='{TimekeeperClassificationId}',TimekeeperId='{TimekeeperId}')Matter
    intent: Get the matter a timekeeper entry belongs to
    question: Which matter does a timekeeper entry on an invoice belong to?
  - id: getTimekeepers(EffectiveDate={EffectiveDate},FirmId='{FirmId}',InvoiceId='{InvoiceId}',TimekeeperClassificationId='{TimekeeperClassificationId}',TimekeeperId='{TimekeeperId}')Invoice
    intent: Get the invoice a timekeeper entry belongs to
    question: Which invoice includes a particular timekeeper entry?
  - id: getTimekeepers(EffectiveDate={EffectiveDate},FirmId='{FirmId}',InvoiceId='{InvoiceId}',TimekeeperClassificationId='{TimekeeperClassificationId}',TimekeeperId='{TimekeeperId}')Firm
    intent: Get the firm a timekeeper entry belongs to
    question: Which firm is a timekeeper entry on an invoice for?
  - id: getTimekeepers(EffectiveDate={EffectiveDate},FirmId='{FirmId}',InvoiceId='{InvoiceId}',TimekeeperClassificationId='{TimekeeperClassificationId}',TimekeeperId='{TimekeeperId}')TimekeeperClassification
    intent: Get the classification of a timekeeper entry
    question: What classification is a timekeeper entry on an invoice given?
  - id: getTimekeepers(EffectiveDate={EffectiveDate},FirmId='{FirmId}',InvoiceId='{InvoiceId}',TimekeeperClassificationId='{TimekeeperClassificationId}',TimekeeperId='{TimekeeperId}')TimekeeperRateSheets
    intent: List rate sheets for a timekeeper entry
    question: Which rate sheets apply to a timekeeper entry on an invoice?
  phrasing_ops: 7
  slug: thomson-reuters-timekeepers-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Toc Novus Controller
  name: Thomson Reuters Toc Novus Controller API
  phrasing_intents:
  - id: getRulebookTocTreeUsingGET
    intent: Get a rulebook TOC node and its children
    question: Can I get the table of contents tree under a rulebook node?
  phrasing_ops: 1
  slug: thomson-reuters-toc-novus-controller-api
- baseURL: https://api.thomsonreuters.com/us/engagementmanager
  baseurl_source: declared
  description: Get authorization for all api's
  name: Thomson Reuters Token API
  phrasing_intents:
  - id: EmMainEndPointsExternalTokenTokenEndpoint
    intent: Exchange an API key for a JWT token
    question: How do I get a JWT access token for the external Engagement Manager API?
  - id: postToken
    intent: Issue an OAuth2 access token for ONESOURCE
    question: How do I get an access token to call the ONESOURCE APIs?
  phrasing_ops: 2
  slug: thomson-reuters-token-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Topics API from Thomson Reuters — 8 operation(s) for topics.
  name: Thomson Reuters Topics API
  phrasing_intents:
  - id: getTopics
    intent: List topics
    question: Which topics are ready to use?
  - id: getTopic
    intent: Get a topic
    question: What metadata is stored for one topic?
  - id: updateTopic
    intent: Hide or unhide a topic
    question: Can I hide a topic from the list?
  - id: getColumns
    intent: List record columns of a topic
    question: What record columns does a topic have?
  - id: getRecordsFromType
    intent: List records of a topic
    question: What records belong to a topic?
  - id: getUnavailableValues
    intent: List summaries of unavailable records
    question: Which records in a topic have unavailable information?
  - id: reprocess
    intent: Reprocess certain records of a topic
    question: Can I reprocess specific records of a topic?
  - id: getTopicDownload
    intent: List download tasks for a topic
    question: What download tasks exist for a topic?
  phrasing_ops: 10
  slug: thomson-reuters-topics-api
- baseURL: https://api.onesourcetax.com/trust-tax
  baseurl_source: contract
  description: The Transactions API from Thomson Reuters — 3 operation(s) for transactions.
  name: Thomson Reuters Transactions API
  phrasing_intents:
  - id: RetrievesTheTransactionStatus
    intent: Check a transaction's status
    question: Has my transaction been processed yet?
  - id: RetrievesTransactionTaxCodes
    intent: List tax codes for a transaction
    question: Which tax codes apply to a transaction in a given year?
  - id: UpdateExistingTransactionInformation
    intent: Update a trust transaction
    question: Can I correct the paid-to or paid-for details of a trust transaction?
  phrasing_ops: 3
  slug: thomson-reuters-transactions-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance/v2
  baseurl_source: declared
  description: The TransactionTypeMappings API from Thomson Reuters — 2 operation(s) for transactiontypemappings.
  name: Thomson Reuters Transaction Type Mappings API
  phrasing_intents:
  - id: TransactionTypeMappings_GettransactiontypeMaps
    intent: List transaction type maps for an allocation
    question: Which source transaction types map to which target transaction types in an allocation?
  - id: TransactionTypeMappings_CreateTransactiontypeMaps
    intent: Create transaction type maps
    question: How do I map several source transaction types to target types in an allocation?
  - id: TransactionTypeMappings_GettransactionMapInfoById
    intent: Get one transaction type map
    question: What source and target transaction types does a specific map use?
  - id: TransactionTypeMappings_UpdateTransactiontypeMap
    intent: Update a transaction type map
    question: How do I change the source or target transaction type of a map?
  - id: TransactionTypeMappings_DeleteTransactiontypeMap
    intent: Delete a transaction type map
    question: How do I remove a transaction type map from an allocation?
  phrasing_ops: 5
  slug: thomson-reuters-transactiontypemappings-api
- baseURL: https://api.thomsonreuters.com/us/engagementmanager
  baseurl_source: declared
  description: Get/Add/Edit/Delete Trial Balance accounts
  name: Thomson Reuters Trial Balance API
  phrasing_intents:
  - id: EmMainEndPointsExternalTaxCodeGetTaxEntityDefinitionsExternalEndpoint
    intent: List supported tax entity definitions
    question: Which tax vendor and entity type combinations can I apply to engagement accounts?
  - id: EmMainEndPointsExternalTBPeriodGetTBPriorPeriodExternalEndpoint
    intent: List trial balance periods for an engagement
    question: What time periods are configured for an engagement's trial balance?
  - id: EmMainEndPointsExternalTbGridGetTbGridConfigByBinderExternalEndpoint
    intent: List trial balance view configurations
    question: What trial balance views are configured for an engagement?
  - id: EmMainEndPointsExternalTbGridGetFilteredPagedTrialBalanceDataExternalEndpoint
    intent: Retrieve trial balance account data for a view
    question: How do I get account balances for a trial balance view?
  - id: EmMainEndPointsExternalAfGroupingScheduleGetBinderLevelExternalEndPoint
    intent: List account grouping schedules
    question: What account grouping schedules are configured for an engagement?
  - id: EmMainEndPointsExternalTaxCodeGetTaxCodeWithBinderExternalEndpoint
    intent: List tax codes configured for an engagement
    question: Which tax codes and subcodes are configured for an engagement?
  - id: EmMainEndPointsExternalAfGroupingScheduleLoadCodeSubcodeByGroupingScheduleKeyEndpoint
    intent: List grouping codes and subcodes for a schedule
    question: What grouping codes and subcodes make up a grouping schedule?
  - id: EmMainEndPointsExternalAccountSaveAccountExternalEndpoint
    intent: Create a trial balance account
    question: How do I add a new account to a trial balance?
  phrasing_ops: 22
  slug: thomson-reuters-trial-balance-api
- baseURL: https://api.thomsonreuters.com/gosystem/tax-returns
  baseurl_source: declared
  description: The Trial Balance Compute API from Thomson Reuters — 3 operation(s) for trial balance compute.
  name: Thomson Reuters Trial Balance Compute API
  phrasing_intents:
  - id: GetCombinedComputeInfo
    intent: Get compute status and options for a binder
    question: Is the trial balance compute finished for my binder?
  - id: PutComputeTransferOptions
    intent: Update compute transfer options for a binder
    question: How do I make computed data transfer to the organizer?
  - id: PostTrialBalanceComputation
    intent: Trigger a trial balance computation
    question: How do I kick off a trial balance computation for a binder?
  phrasing_ops: 3
  slug: thomson-reuters-trial-balance-compute-api
- baseURL: https://api.onesourcetax.com/trust-tax/administration
  baseurl_source: contract
  description: The Trust Users API from Thomson Reuters — 2 operation(s) for trust users.
  name: Thomson Reuters Trust Users API
  phrasing_intents:
  - id: AllowsAuthenticatedUsersToAccessTheUserDataBySpecificPANForAClient
    intent: List trust users for one PAN
    question: Which trust users are assigned to a particular PAN for a client?
  - id: AllowsAuthenticatedUsersToAccessTheUserDataForAClient
    intent: List trust users for a client
    question: Who are the trust users for a client?
  phrasing_ops: 2
  slug: thomson-reuters-trust-users-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: Operations related to updating documents
  name: Thomson Reuters Update Document API
  phrasing_intents:
  - id: putByIdActionCancel
    intent: Accept or reject an e-invoice
    question: Can I accept an e-invoice instead of rejecting it?
  - id: putByIdBusinessStatus
    intent: Accept or reject an e-invoice
    question: How do I accept an e-invoice through the business response?
  phrasing_ops: 2
  slug: thomson-reuters-update-document-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/efiles-api/v1
  baseurl_source: declared
  description: Use the UploadLinks endpoint to get a link to upload eFile content.
  name: Thomson Reuters Upload Links API
  phrasing_intents:
  - id: UploadLinks_GetOne
    intent: Get an upload link for an eFile
    question: How do I get a link to upload an eFile's content?
  phrasing_ops: 1
  slug: thomson-reuters-uploadlinks-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The User API from Thomson Reuters — 21 operation(s) for user.
  name: Thomson Reuters User API
  phrasing_intents:
  - id: User_LoginAsyncV1
    intent: Log a user into the application
    question: How do I log a user into the application with a username and password?
  - id: User_ValidateTokenV1
    intent: Validate a security token
    question: How do I check that my security token is still valid?
  - id: User_LogoutV1
    intent: Log out the current user
    question: How do I log out the currently authenticated user?
  - id: User_ValidateSession
    intent: Validate a GoFileRoom user session
    question: How do I check whether a GoFileRoom user's session is still valid?
  - id: getUserAvatar
    intent: Get a user's avatar
    question: How do I download the profile picture of a user?
  - id: getUserExperienceList
    intent: List a user's work experiences
    question: How do I see the past jobs and experience on a user's profile?
  - id: addUserExperience
    intent: Add a work experience to a user
    question: How do I add a job a user held in the past?
  - id: getUser_1
    intent: Get a user's profile
    question: How do I look up a user by their email address?
  phrasing_ops: 28
  slug: thomson-reuters-user-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: The user-controller API from Thomson Reuters — 9 operation(s) for user-controller.
  name: Thomson Reuters User Controller API
  phrasing_intents:
  - id: findByUsername
    intent: Get a user by username
    question: How do I look up a user's profile by their username?
  - id: save
    intent: Update a user's profile
    question: How do I change a user's job role or phone number?
  - id: unlinkPartner
    intent: Unlink a user from their partner
    question: How do I disconnect a user from their partner account?
  - id: unlinkGroups
    intent: Unlink a user from their groups
    question: How do I remove a user from their groups?
  - id: updatePassword
    intent: Change a user's password
    question: How do I change a user's password?
  - id: changeLinkPartner
    intent: Swap a user's partner link
    question: How do I switch a user's partner account?
  - id: linkPartner
    intent: Link a user to a partner
    question: How do I link a user to a partner account?
  - id: linkGroups
    intent: Link a user to groups
    question: How do I add a user to several groups at once?
  phrasing_ops: 12
  slug: thomson-reuters-user-controller-api
- baseURL: https://api.thomsonreuters.com/us/engagementmanager
  baseurl_source: declared
  description: Get/Add/Edit/Delete user and manage permissions
  name: Thomson Reuters User Management API
  phrasing_intents:
  - id: EmMainEndPointsExternalUserManagementGetAllUsersExternalEndpoint
    intent: List all users with permission groups
    question: Who are all the users in our organization and which permission groups do they have?
  - id: EmMainEndPointsExternalUserManagementGetGfrSecurityGroupsExternalEndpoint
    intent: List GoFileRoom file storage groups
    question: Which GoFileRoom security groups control document access?
  - id: EmMainEndPointsExternalUserManagementGetEmPermissionGroupsExternalEndpoint
    intent: List Engagement Manager permission groups
    question: What permission groups exist in Engagement Manager?
  - id: EmMainEndPointsExternalUserManagementCreateUserExternalEndpoint
    intent: Create a new user account
    question: How do I onboard a new user with permission groups and file storage access?
  - id: EmMainEndPointsExternalUserManagementUpdateUserExternalEndpoint
    intent: Update a user account
    question: How do I deactivate a user and record a reason?
  - id: EmMainEndPointsExternalUserManagementDeleteUsersExternalEndpoint
    intent: Delete user accounts
    question: How do I permanently remove former employees from both EmMain and GoFileRoom?
  - id: EmMainEndPointsExternalUserManagementGetUserDetailsEndpoint
    intent: Get a user's complete profile
    question: What permissions, file storage groups and account status does a user have?
  - id: EmMainEndPointsExternalUserManagementGetUsersByRoleIdExternalEndpoint
    intent: List users in a permission group
    question: Who are the users assigned to a particular permission group?
  phrasing_ops: 18
  slug: thomson-reuters-user-management-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: UserGroupAdministration
  name: Thomson Reuters User Group Administration API
  phrasing_intents:
  - id: UserGroupAdministration_GetAllGroups
    intent: List user groups
    question: Which user groups are available for management?
  - id: UserGroupAdministration_DeleteClientFlowUser
    intent: Delete a ClientFlow or GoFileRoom user
    question: How do I remove a ClientFlow user from the system?
  - id: UserGroupAdministration_GetUsers
    intent: List logged-in users
    question: Who is currently logged in to GoFileRoom or ClientFlow?
  - id: UserGroupAdministration_GetUser
    intent: Get a user (legacy endpoint)
    question: Can I look up a user with the older v1 user lookup?
  - id: UserGroupAdministration_GetUserV2
    intent: Get a user (v2 endpoint)
    question: Can I fetch a user with the v2 user lookup?
  - id: UserGroupAdministration_GetUserV3
    intent: Get a user (v3 endpoint)
    question: Can I fetch a user with the v3 user lookup?
  - id: UserGroupAdministration_GetUserV4
    intent: Get a user (v4 endpoint)
    question: Can I fetch a user with the v4 user lookup?
  - id: UserGroupAdministration_GetClientNameNumber
    intent: Get client names and numbers
    question: What client name and number belong to a given drawer?
  phrasing_ops: 35
  slug: thomson-reuters-usergroupadministration-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: Validate Registration numbers (VAT) with authorities like VIES, eVatR and HMRC.
  name: Thomson Reuters Vat Service API
  phrasing_intents:
  - id: vatvalidator_1
    intent: Validate a VAT registration number
    question: How do I check whether a VAT number is valid?
  - id: vatvalidator_2
    intent: Check a VAT validation request
    question: Has my VAT validation request finished yet?
  - id: vatvalidator_3
    intent: Get VAT validation results
    question: What did the VAT validation return for each number?
  phrasing_ops: 3
  slug: thomson-reuters-vat-service-api
- baseURL: https://api-apac.onesourcetax.com/fringe-benefits-tax/eap/benefits
  baseurl_source: declared
  description: The Vehicle Detail API from Thomson Reuters — 1 operation(s) for vehicle detail.
  name: Thomson Reuters Vehicle Detail API
  phrasing_intents:
  - id: VehicleDetails_GetBenefits
    intent: Get vehicle details for a reporting entity
    question: What vehicle details are available for a reporting entity?
  phrasing_ops: 1
  slug: thomson-reuters-vehicle-detail-api
- baseURL: https://api.thomsonreuters.com/regulatory-intelligence
  baseurl_source: declared
  description: Version Controller
  name: Thomson Reuters Version Controller API
  phrasing_intents:
  - id: getRootDocumentVersionsUsingGET
    intent: List versions of a document family
    question: What versions exist for a given document family?
  phrasing_ops: 1
  slug: thomson-reuters-version-controller-api
- baseURL: https://api.onesourcetax.com/data-hub/v1
  baseurl_source: contract
  description: The Versions API from Thomson Reuters — 9 operation(s) for versions.
  name: Thomson Reuters Versions API
  phrasing_intents:
  - id: getCollectionVersions
    intent: List all versions of a collection
    question: What versions exist for a collection and which is the latest?
  - id: deleteUnpublishedLatestVersion
    intent: Remove the unpublished latest version of a collection
    question: How do I delete the latest unpublished version of a collection?
  - id: getCollectionByVersion
    intent: Get one version of a collection
    question: What is the status of a specific version of a collection?
  - id: updateVersionDescription
    intent: Update a collection version's description
    question: How do I change the description on a collection version?
  - id: getRecordsetsInCollectionByVersion
    intent: List recordsets in a collection version
    question: Which recordsets are in a particular version of a collection?
  - id: getRecordsByVersion
    intent: List records in a collection version
    question: What records are in a specific version of a collection?
  - id: getCollectionsVersions
    intent: List all collection versions
    question: Which collections have versions, and what is their status?
  - id: getCollectionColumnsByVersion
    intent: List columns in a collection version
    question: What columns are in a particular version of a collection?
  phrasing_ops: 11
  slug: thomson-reuters-versions-api
- baseURL: https://api-emea.onesourcetax.com/indirect-tax-compliance
  baseurl_source: declared
  description: The WorkbookImports API from Thomson Reuters — 4 operation(s) for workbookimports.
  name: Thomson Reuters Workbook Imports API
  phrasing_intents:
  - id: WorkbookImports_GetSupportedImports
    intent: List import types for a return
    question: Which file types can I import into a return?
  - id: WorkbookImports_GetImportMedata
    intent: Get input parameters for an import type
    question: What input parameters does a given import type require?
  - id: WorkbookImports_GetImportData
    intent: Get the data for an import type
    question: How do I fetch the raw data behind an import type?
  - id: WorkbookImports_ImportData
    intent: Import data into calculations
    question: How do I load workbook data into calculations?
  - id: WorkbookImports_GetStatusForImport
    intent: Check the status of an import operation
    question: Has my workbook import finished?
  phrasing_ops: 5
  slug: thomson-reuters-workbookimports-api
- baseURL: https://api.thomsonreuters.com/gofileroom
  baseurl_source: declared
  description: The Workflow API from Thomson Reuters — 13 operation(s) for workflow.
  name: Thomson Reuters Workflow API
  phrasing_intents:
  - id: postFirmflowApiV1WorkflowCreateWorkflow
    intent: Create a workflow (V1)
    question: How do I create a new workflow in FirmFlow with the V1 API?
  - id: deleteFirmflowApiV1WorkflowDeleteWorkflow
    intent: Delete a workflow (V1)
    question: How do I delete a workflow by filing ID with the V1 API?
  - id: postFirmflowApiV1WorkflowDeleteWorkflows
    intent: Delete several workflows (V1)
    question: How do I delete multiple workflows at once with the V1 API?
  - id: postFirmflowApiV1WorkflowEditWorkflow
    intent: Edit a workflow (V1)
    question: How do I update a workflow's routing summary with the V1 API?
  - id: postFirmflowApiV2WorkflowEditWorkflow
    intent: Edit a workflow (V2)
    question: How do I edit a workflow using the V2 API?
  - id: postFirmflowApiV1WorkflowDeliveryAndDestinations
    intent: Get delivery instructions and destinations
    question: Where are the documents for a workflow being routed and who are the destinations?
  - id: Get_RoutingHistory
    intent: Get routing history for a workflow
    question: Who routed a workflow and when?
  - id: postFirmflowApiV1WorkflowRoutingHistoryByFilingIds
    intent: Get routing history for several workflows
    question: Can I get routing history for a list of filing IDs at once?
  phrasing_ops: 13
  slug: thomson-reuters-workflow-api
- baseURL: https://api.thomsonreuters.com/us/engagementmanager
  baseurl_source: declared
  description: Get/Add/Edit/Move workpapers and manage documents
  name: Thomson Reuters Workpapers API
  phrasing_intents:
  - id: EmMainEndPointsExternalWorkpapersGetBinderItemsExternalEndpoint
    intent: Get the full workpaper binder tree
    question: What folders and workpapers make up an engagement's binder?
  - id: EmMainEndPointsExternalWorkpapersGetWorkpaperFolderStructureExternalEndpoint
    intent: Get the workpaper folder hierarchy
    question: How are workpapers organized into folders within an engagement?
  - id: EmMainEndPointsExternalWorkpapersLoadAllWorkpaperPropertiesEndpoint
    intent: Get a workpaper's full properties
    question: What are all the properties of a specific workpaper?
  - id: EmMainEndPointsWorkPapersLoadEditableWorkpaperPropertiesExternalEndpoint
    intent: Get only a workpaper's editable properties
    question: Which fields can I edit on a workpaper?
  - id: EmMainEndPointsExternalBinderGetAllActiveSignOffsExternalEndpoint
    intent: List workpaper sign-off types
    question: What sign-off stages can I apply to workpapers, like Prepared or Review?
  - id: EmMainEndPointsExternalWorkpapersGetBinderItemsForMoveExternalEndpoint
    intent: List binder items for moving
    question: Which folders and workpapers can I move to another location?
  - id: EmMainEndPointsExternalWorkpapersAddWorkpaperUploadFileExternalEndpoint
    intent: Add a workpaper with a file upload
    question: How do I add a new workpaper with its file in one step?
  - id: EmMainEndPointsExternalWorkpapersAddWorkpaperMetadataExternalEndpoint
    intent: Add a workpaper with metadata only
    question: How do I create a workpaper entry for a file too large to upload in one request?
  phrasing_ops: 14
  slug: thomson-reuters-workpapers-api
- baseURL: https://api.onesourcetax.com/administration/v1/financial-hierarchies
  baseurl_source: declared
  description: Operations related to zones API controller
  name: Thomson Reuters Zones API Controller API
  phrasing_intents:
  - id: getCountryList
    intent: List countries with zones
    question: Which countries have zones defined for them?
  - id: getRegionsList
    intent: List regions within a country
    question: What regions or states exist within a country?
  phrasing_ops: 2
  slug: thomson-reuters-zones-api-controller-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/user-info-api/v1
  baseurl_source: declared
  description: Use the ActionItems endpoint to get the action items of a user in Legal Tracker.
  name: Thomson Reuters Action Items API
  phrasing_intents:
  - id: ActionItems_Get
    intent: List a user's action items
    question: What action items are assigned to a particular user?
  phrasing_ops: 1
  slug: thomson-reuters-action-items-api
- baseURL: https://api.thomsonreuters.com/legal-tracker/datawarehouse-api/odata/v1
  baseurl_source: declared
  description: The Org Units API from Thomson Reuters — 3 operation(s) for org units.
  name: Thomson Reuters Org Units API
  phrasing_intents:
  - id: getOrgUnits
    intent: List organizational units
    question: Which departments and offices are in our organization hierarchy?
  - id: getOrgUnits('{OrgUnitId}')
    intent: Get an organizational unit
    question: What details are stored for one department in the org chart?
  - id: getOrgUnits('{OrgUnitId}')Matters
    intent: List matters assigned to an org unit
    question: Which matters are assigned to a given department?
  phrasing_ops: 3
  slug: thomson-reuters-org-units-api
artifact_total: 528
asyncapis:
- description: ''
  name: Thomson Reuters Webhooks
  slug: thomson-reuters-webhooks
common:
- group: other
  href: https://artifacts.apis.io/thomson-reuters/capabilities/thomson-reuters-capability-edges.yml
  title: Thomson Reuters Business Capability Map
  type: CapabilityMap
  url: capabilities/thomson-reuters-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thomson-reuters/agentic-access/thomson-reuters-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thomson-reuters-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thomson-reuters/rules/thomson-reuters-rules.yml
  title: ''
  type: Spectral
  url: rules/thomson-reuters-rules.yml
- group: design
  href: https://artifacts.apis.io/thomson-reuters/json-ld/thomson-reuters-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thomson-reuters-context.jsonld
- group: design
  href: https://artifacts.apis.io/thomson-reuters/vocabulary/thomson-reuters-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thomson-reuters-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thomson-reuters/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thomson-reuters/asyncapi/thomson-reuters-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thomson-reuters-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thomson-reuters/data-model/thomson-reuters-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thomson-reuters-data-model.yml
- group: design
  href: https://artifacts.apis.io/thomson-reuters/conventions/thomson-reuters-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thomson-reuters-conventions.yml
- group: start
  href: https://artifacts.apis.io/thomson-reuters/sandbox/thomson-reuters-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thomson-reuters-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.thomsonreuters.com/pages/api-catalog/04c760fa-1cfc-51cc-94a2-661f2d266acc
- group: design
  href: https://artifacts.apis.io/thomson-reuters/lifecycle/thomson-reuters-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thomson-reuters-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thomson-reuters/errors/thomson-reuters-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thomson-reuters-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thomson-reuters/conformance/thomson-reuters-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thomson-reuters-conformance.yml
- group: other
  href: https://artifacts.apis.io/thomson-reuters/hosts/thomson-reuters-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thomson-reuters-hosts.yml
- group: build
  href: https://artifacts.apis.io/thomson-reuters/integrations/thomson-reuters-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/thomson-reuters-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thomson-reuters/vendors/thomson-reuters-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thomson-reuters-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.thomsonreuters.com/en/trust-center
- group: auth
  href: https://artifacts.apis.io/thomson-reuters/scopes/thomson-reuters-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thomson-reuters-scopes.yml
- group: auth
  href: https://artifacts.apis.io/thomson-reuters/authentication/thomson-reuters-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thomson-reuters-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/thomson-reuters/plans/thomson-reuters-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thomson-reuters-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thomson-reuters/rate-limits/thomson-reuters-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thomson-reuters-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thomson-reuters/finops/thomson-reuters-finops.yml
  title: ''
  type: FinOps
  url: finops/thomson-reuters-finops.yml
- group: auth
  href: https://artifacts.apis.io/thomson-reuters/security/thomson-reuters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thomson-reuters-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thomson-reuters
- group: company
  title: ''
  type: Website
  url: https://www.thomsonreuters.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.thomsonreuters.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.thomsonreuters.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thomsonreuters
- group: build
  title: ''
  type: Integrations
  url: https://www.thomsonreuters.com/en/apps#t=plp-products&sort=relevancy&layout=card&f:@tr_plp_producttype=[Apps]
- group: company
  title: ''
  type: Blog
  url: https://legal.thomsonreuters.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.thomsonreuters.com/pages/api-catalog
- group: start
  title: ''
  type: Login
  url: https://community.thomsonreuters.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://sales.legalsolutions.thomsonreuters.com/en-us/products/westlaw-edge/plans-pricing?segment=lawfirm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thomsonreuters.com/en/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thomsonreuters.com/en/terms-of-use.html
- group: operate
  title: ''
  type: Support
  url: https://developers.thomsonreuters.com/pages/sales-and-support
- group: operate
  title: ''
  type: Community
  url: https://community.thomsonreuters.com/
- group: commercial
  href: https://artifacts.apis.io/thomson-reuters/terms/thomson-reuters-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thomson-reuters-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thomson-reuters/privacy/thomson-reuters-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thomson-reuters-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thomson-reuters/compliance/thomson-reuters-compliance.yml
  title: ''
  type: Attestations
  url: compliance/thomson-reuters-compliance.yml
- group: other
  href: https://artifacts.apis.io/thomson-reuters/eligibility/thomson-reuters-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thomson-reuters-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thomson-reuters/data-license/thomson-reuters-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thomson-reuters-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thomsonreuters/claude-forge
created: '2026-03-16'
description: Thomson Reuters provides over 137 APIs across legal, tax and accounting, risk and fraud, and trade and supply industries through their global developer portal. APIs cover Westlaw legal research, Checkpoint tax content, ONESOURCE tax software, HighQ document management, Legal Tracker matter management, and risk and fraud solutions including identity verification and adverse media screening.
finops:
- has_sources: true
  method: derived
  name: Thomson Reuters Finops
  primary_unit: ''
  service_category: ''
  slug: thomson-reuters-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thomson-reuters.png
json_schemas:
- name: AccountModel
  property_count: 23
  slug: thomson-reuters-account-model
- name: AccountResponseModel
  property_count: 3
  slug: thomson-reuters-account-response-model
- name: ApiCollectionCollectionDTO
  property_count: 2
  slug: thomson-reuters-api-collection-collection-dto
- name: ApiCollectionCollectionItem
  property_count: 2
  slug: thomson-reuters-api-collection-collection-item
- name: ApiCollectionComparisonsResponse
  property_count: 2
  slug: thomson-reuters-api-collection-comparisons-response
- name: ApiCollectionCurrencyViewItem
  property_count: 2
  slug: thomson-reuters-api-collection-currency-view-item
- name: ApiCollectionFinancialHierarchyBranchResponse
  property_count: 2
  slug: thomson-reuters-api-collection-financial-hierarchy-branch-response
- name: ApiCollectionFinancialHierarchyNodeResponse
  property_count: 2
  slug: thomson-reuters-api-collection-financial-hierarchy-node-response
- name: ApiCollectionJobResponse
  property_count: 2
  slug: thomson-reuters-api-collection-job-response
- name: ApiCollectionTemplateMeta
  property_count: 2
  slug: thomson-reuters-api-collection-template-meta
- name: ApiCollectionTopicDTO
  property_count: 2
  slug: thomson-reuters-api-collection-topic-dto
- name: ApiCollectionTopicRecordDTO
  property_count: 2
  slug: thomson-reuters-api-collection-topic-record-dto
- name: ApiInfoResponse
  property_count: 3
  slug: thomson-reuters-api-info-response
- name: ApplicationResponse
  property_count: 9
  slug: thomson-reuters-application-response
- name: AssignGroupResponse
  property_count: 3
  slug: thomson-reuters-assign-group-response
- name: AuthTokenResponse
  property_count: 0
  slug: thomson-reuters-auth-token-response
- name: BlueprintId
  property_count: 2
  slug: thomson-reuters-blueprint-id
- name: BusinessResponse
  property_count: 2
  slug: thomson-reuters-business-response
- name: CalculateDueDateRequest
  property_count: 8
  slug: thomson-reuters-calculate-due-date-request
- name: CalculateRequest
  property_count: 5
  slug: thomson-reuters-calculate-request
- name: CalculateResponse
  property_count: 7
  slug: thomson-reuters-calculate-response
- name: CalculatedDueDateResponse
  property_count: 4
  slug: thomson-reuters-calculated-due-date-response
- name: ChartImportProcessResponse
  property_count: 3
  slug: thomson-reuters-chart-import-process-response
- name: CollectionDTO
  property_count: 6
  slug: thomson-reuters-collection-dto
- name: CollectionPatchRequestDTO
  property_count: 5
  slug: thomson-reuters-collection-patch-request-dto
- name: CollectionRecordsColumnDTO
  property_count: 1
  slug: thomson-reuters-collection-records-column-dto
- name: CollectionVersionDTO
  property_count: 12
  slug: thomson-reuters-collection-version-dto
- name: CommitRequest
  property_count: 7
  slug: thomson-reuters-commit-request
- name: CommitResponse
  property_count: 7
  slug: thomson-reuters-commit-response
- name: CompanyInfoCollection
  property_count: 1
  slug: thomson-reuters-company-info-collection
- name: CompanyOffice
  property_count: 11
  slug: thomson-reuters-company-office
- name: ComparisonDownloadResponse
  property_count: 1
  slug: thomson-reuters-comparison-download-response
- name: ComparisonsResponse
  property_count: 9
  slug: thomson-reuters-comparisons-response
- name: CountryCollection
  property_count: 1
  slug: thomson-reuters-country-collection
- name: CreateCollectionRequest
  property_count: 5
  slug: thomson-reuters-create-collection-request
- name: CreateComparisonsRequest
  property_count: 3
  slug: thomson-reuters-create-comparisons-request
- name: CreateOrUpdateJobRequest
  property_count: 6
  slug: thomson-reuters-create-or-update-job-request
- name: CreateOrganizationalUnitModel
  property_count: 3
  slug: thomson-reuters-create-organizational-unit-model
- name: CreatePracticeGroupModel
  property_count: 3
  slug: thomson-reuters-create-practice-group-model
- name: CreateUserModel
  property_count: 8
  slug: thomson-reuters-create-user-model
- name: CurrencyResponse
  property_count: 3
  slug: thomson-reuters-currency-response
- name: CustomLevel4NodeRequest
  property_count: 1
  slug: thomson-reuters-custom-level4-node-request
- name: CustomLevel4NodeResponse
  property_count: 3
  slug: thomson-reuters-custom-level4-node-response
- name: CustomViewDTO
  property_count: 3
  slug: thomson-reuters-custom-view-dto
- name: CustomViewResponseDTO
  property_count: 5
  slug: thomson-reuters-custom-view-response-dto
- name: DeleteGroupResponse
  property_count: 3
  slug: thomson-reuters-delete-group-response
- name: DocumentAction
  property_count: 1
  slug: thomson-reuters-document-action
- name: DocumentFileStatus
  property_count: 22
  slug: thomson-reuters-document-file-status
- name: EDocument
  property_count: 42
  slug: thomson-reuters-edocument
- name: EffectiveTaxRate
  property_count: 22
  slug: thomson-reuters-effective-tax-rate
- name: EfileAttachmentFormData
  property_count: 14
  slug: thomson-reuters-efile-attachment-form-data
- name: EfileAttachmentMetadata
  property_count: 10
  slug: thomson-reuters-efile-attachment-metadata
- name: EfileAttachmentUpdateFormData
  property_count: 9
  slug: thomson-reuters-efile-attachment-update-form-data
- name: EFileJurisdictionsRepresentation
  property_count: 1
  slug: thomson-reuters-efile-jurisdictions-representation
- name: EFileJurisdictionsSubmissionResponse
  property_count: 2
  slug: thomson-reuters-efile-jurisdictions-submission-response
- name: EFileJurisdictionsWrapperV2
  property_count: 1
  slug: thomson-reuters-efile-jurisdictions-wrapper-v2
- name: EFileRepresentation
  property_count: 2
  slug: thomson-reuters-efile-representation
- name: EFileRequest
  property_count: 5
  slug: thomson-reuters-efile-request
- name: EFileRequestV2
  property_count: 5
  slug: thomson-reuters-efile-request-v2
- name: EFileStatusAcknowledgementRepresentation
  property_count: 20
  slug: thomson-reuters-efile-status-acknowledgement-representation
- name: EFileStatusDetailsRepresentation
  property_count: 6
  slug: thomson-reuters-efile-status-details-representation
- name: EFileStatusQuery
  property_count: 4
  slug: thomson-reuters-efile-status-query
- name: EFileStatusesRepresentation
  property_count: 1
  slug: thomson-reuters-efile-statuses-representation
- name: EFileSubmissionDetails
  property_count: 1
  slug: thomson-reuters-efile-submission-details
- name: EFilesGenerationResponse
  property_count: 2
  slug: thomson-reuters-efiles-generation-response
- name: Export
  property_count: 5
  slug: thomson-reuters-export
- name: ExtractionResponse
  property_count: 12
  slug: thomson-reuters-extraction-response
- name: federalAdjustmentListRepresentation
  property_count: 1
  slug: thomson-reuters-federal-adjustment-list-representation
- name: Field
  property_count: 15
  slug: thomson-reuters-field
- name: FileRequest
  property_count: 4
  slug: thomson-reuters-file-request
- name: FileResponse
  property_count: 15
  slug: thomson-reuters-file-response
- name: FirmFlowReportRequestNewV2
  property_count: 42
  slug: thomson-reuters-firm-flow-report-request-new-v2
- name: FirmFlowReportRequestNewV3
  property_count: 42
  slug: thomson-reuters-firm-flow-report-request-new-v3
- name: FirmFlowReportRequest
  property_count: 33
  slug: thomson-reuters-firm-flow-report-request
- name: FirmFlowReportRequestV2
  property_count: 34
  slug: thomson-reuters-firm-flow-report-request-v2
- name: FirmOfficeProfile
  property_count: 31
  slug: thomson-reuters-firm-office-profile
- name: FirmProfile
  property_count: 27
  slug: thomson-reuters-firm-profile
- name: GetUserGroupResponseWraper
  property_count: 0
  slug: thomson-reuters-get-user-group-response-wraper
- name: GetUserResponse
  property_count: 9
  slug: thomson-reuters-get-user-response
- name: IdResponseString
  property_count: 1
  slug: thomson-reuters-id-response-string
- name: IngestionResponse
  property_count: 10
  slug: thomson-reuters-ingestion-response
- name: InvoicePaymentModel
  property_count: 20
  slug: thomson-reuters-invoice-payment-model
- name: JobResponse
  property_count: 10
  slug: thomson-reuters-job-response
- name: JurisdictionAttachmentCodeDetail
  property_count: 13
  slug: thomson-reuters-jurisdiction-attachment-code-detail
- name: Firm
  property_count: 27
  slug: thomson-reuters-legal-tracker-datawarehouse-firm
- name: InvoiceLine
  property_count: 32
  slug: thomson-reuters-legal-tracker-datawarehouse-invoice-line
- name: Invoice
  property_count: 52
  slug: thomson-reuters-legal-tracker-datawarehouse-invoice
- name: MatterCustomCurrencyField
  property_count: 43
  slug: thomson-reuters-legal-tracker-datawarehouse-matter-custom-currency-field
- name: MatterCustomDateField
  property_count: 23
  slug: thomson-reuters-legal-tracker-datawarehouse-matter-custom-date-field
- name: MatterCustomDropdownField
  property_count: 43
  slug: thomson-reuters-legal-tracker-datawarehouse-matter-custom-dropdown-field
- name: Matter
  property_count: 85
  slug: thomson-reuters-legal-tracker-datawarehouse-matter
- name: TimekeeperRateSheet
  property_count: 37
  slug: thomson-reuters-legal-tracker-datawarehouse-timekeeper-rate-sheet
- name: LoadStatus
  property_count: 46
  slug: thomson-reuters-load-status
- name: MatterUploadCreationModel
  property_count: 298
  slug: thomson-reuters-matter-upload-creation-model
- name: MatterUploadModel
  property_count: 306
  slug: thomson-reuters-matter-upload-model
- name: MatterUploadUpdateModel
  property_count: 297
  slug: thomson-reuters-matter-upload-update-model
- name: MetadataDTO
  property_count: 6
  slug: thomson-reuters-metadata-dto
- name: MetadataMinimalDTO
  property_count: 3
  slug: thomson-reuters-metadata-minimal-dto
- name: MultiStatusResponse
  property_count: 8
  slug: thomson-reuters-multi-status-response
- name: ObligationSearchResponse
  property_count: 2
  slug: thomson-reuters-obligation-search-response
- name: OpenTaxReturnResponseDto
  property_count: 5
  slug: thomson-reuters-open-tax-return-response-dto
- name: OperationModel
  property_count: 5
  slug: thomson-reuters-operation-model
- name: Option
  property_count: 10
  slug: thomson-reuters-option
- name: OrganizationalUnit
  property_count: 4
  slug: thomson-reuters-organizational-unit
- name: ParametersResponse
  property_count: 3
  slug: thomson-reuters-parameters-response
- name: PartnershipK1
  property_count: 13
  slug: thomson-reuters-partnership-k1
- name: PatchBluePrintNameDTO
  property_count: 2
  slug: thomson-reuters-patch-blue-print-name-dto
- name: PatchComparisonsRequest
  property_count: 1
  slug: thomson-reuters-patch-comparisons-request
- name: PatchIngestFileRequest
  property_count: 4
  slug: thomson-reuters-patch-ingest-file-request
- name: PatchTemplateRequest
  property_count: 4
  slug: thomson-reuters-patch-template-request
- name: Payable
  property_count: 25
  slug: thomson-reuters-payable
- name: PaymentModel
  property_count: 6
  slug: thomson-reuters-payment-model
- name: PermissionResponse
  property_count: 2
  slug: thomson-reuters-permission-response
- name: PostTemplatesResponse
  property_count: 1
  slug: thomson-reuters-post-templates-response
- name: PostUserGroupsRequestWrapper
  property_count: 1
  slug: thomson-reuters-post-user-groups-request-wrapper
- name: PredictiveFeedbackRequest
  property_count: 3
  slug: thomson-reuters-predictive-feedback-request
- name: PredictiveMappingRequest
  property_count: 3
  slug: thomson-reuters-predictive-mapping-request
- name: PredictiveMappingResponseFinancialHierarchyDto
  property_count: 2
  slug: thomson-reuters-predictive-mapping-response-financial-hierarchy-dto
- name: PrintLocatorRequest
  property_count: 13
  slug: thomson-reuters-print-locator-request
- name: PrintOptionsResponse
  property_count: 1
  slug: thomson-reuters-print-options-response
- name: PrintStatusResponse
  property_count: 1
  slug: thomson-reuters-print-status-response
- name: PrintV1Request
  property_count: 4
  slug: thomson-reuters-print-v1-request
- name: RecordsDTO
  property_count: 2
  slug: thomson-reuters-records-dto
- name: RecordsResponse
  property_count: 2
  slug: thomson-reuters-records-response
- name: ReportOptionsExportModel
  property_count: 25
  slug: thomson-reuters-report-options-export-model
- name: ReportOptionsWithFiltersModel
  property_count: 25
  slug: thomson-reuters-report-options-with-filters-model
- name: ResultsDownloadDTO
  property_count: 1
  slug: thomson-reuters-results-download-dto
- name: ResultsDTO
  property_count: 2
  slug: thomson-reuters-results-dto
- name: ResultsResponse
  property_count: 2
  slug: thomson-reuters-results-response
- name: ReverseRequest
  property_count: 7
  slug: thomson-reuters-reverse-request
- name: ReverseResponse
  property_count: 8
  slug: thomson-reuters-reverse-response
- name: SingleCollectionDTO
  property_count: 11
  slug: thomson-reuters-single-collection-dto
- name: SingleScriptedIntegrationResponse
  property_count: 6
  slug: thomson-reuters-single-scripted-integration-response
- name: StateCollection
  property_count: 1
  slug: thomson-reuters-state-collection
- name: StateProvisionDetail
  property_count: 74
  slug: thomson-reuters-state-provision-detail
- name: StateProvision
  property_count: 72
  slug: thomson-reuters-state-provision
- name: StatusResponse
  property_count: 8
  slug: thomson-reuters-status-response
- name: StatusWrapper
  property_count: 1
  slug: thomson-reuters-status-wrapper
- name: TaxProvisionDetail
  property_count: 107
  slug: thomson-reuters-tax-provision-detail
- name: TaxProvision
  property_count: 106
  slug: thomson-reuters-tax-provision
- name: TemplatePipeline
  property_count: 4
  slug: thomson-reuters-template-pipeline
- name: Template
  property_count: 11
  slug: thomson-reuters-template
- name: Ten99Control
  property_count: 8
  slug: thomson-reuters-ten99-control
- name: TopicDownloadDTO
  property_count: 4
  slug: thomson-reuters-topic-download-dto
- name: TopicDownloadListDTO
  property_count: 2
  slug: thomson-reuters-topic-download-list-dto
- name: TopicDTO
  property_count: 11
  slug: thomson-reuters-topic-dto
- name: TopicRecordValuesDTO
  property_count: 2
  slug: thomson-reuters-topic-record-values-dto
- name: TrackerODataResponseOfAPBatchModel
  property_count: 3
  slug: thomson-reuters-tracker-odata-response-of-apbatch-model
- name: TrackerODataResponseOfAPBatchRunModel
  property_count: 3
  slug: thomson-reuters-tracker-odata-response-of-apbatch-run-model
- name: TrackerODataResponseOfAPRouteModel
  property_count: 3
  slug: thomson-reuters-tracker-odata-response-of-aproute-model
- name: TrackerODataResponseOfInvoicePaymentModel
  property_count: 3
  slug: thomson-reuters-tracker-odata-response-of-invoice-payment-model
- name: TransactionExtractRequest
  property_count: 27
  slug: thomson-reuters-transaction-extract-request
- name: TransactionExtractResponse
  property_count: 2
  slug: thomson-reuters-transaction-extract-response
- name: TRTA.Athena.Models.Api.V4.Calculations.CalcSourceFieldDataResponse
  property_count: 3
  slug: thomson-reuters-trta-athena-models-api-v4-calculations-calc-source-field-data-response
- name: TRTA.Athena.Models.Api.V4.Calculations.CalculationSheetdataResponse
  property_count: 6
  slug: thomson-reuters-trta-athena-models-api-v4-calculations-calculation-sheetdata-response
- name: TRTA.Athena.Models.Api.V4.Calculations.CellSourceValueExportRequest
  property_count: 2
  slug: thomson-reuters-trta-athena-models-api-v4-calculations-cell-source-value-export-request
- name: TRTA.Athena.Models.Api.V4.Calculations.EfiledCalculationResult
  property_count: 22
  slug: thomson-reuters-trta-athena-models-api-v4-calculations-efiled-calculation-result
- name: TRTA.Athena.Models.Api.V4.Calculations.GetInsertSheet
  property_count: 9
  slug: thomson-reuters-trta-athena-models-api-v4-calculations-get-insert-sheet
- name: TRTA.Athena.Models.Api.V4.ChartOfAccounts.ChartOfAccountsCreateRequest
  property_count: 2
  slug: thomson-reuters-trta-athena-models-api-v4-chart-of-accounts-chart-of-accounts-create-request
- name: TRTA.Athena.Models.Api.V4.ChartOfAccounts.ChartOfAccountsPutRequest
  property_count: 2
  slug: thomson-reuters-trta-athena-models-api-v4-chart-of-accounts-chart-of-accounts-put-request
- name: TRTA.Athena.Models.Api.V4.ChartOfAccounts.ChartOfAccountsReponse
  property_count: 3
  slug: thomson-reuters-trta-athena-models-api-v4-chart-of-accounts-chart-of-accounts-reponse
- name: TRTA.Athena.Models.Api.V4.Common.OpertaionsResponse
  property_count: 2
  slug: thomson-reuters-trta-athena-models-api-v4-common-opertaions-response
- name: TRTA.Athena.Models.Api.V4.Datasets.DatasetDetail
  property_count: 9
  slug: thomson-reuters-trta-athena-models-api-v4-datasets-dataset-detail
- name: TRTA.Athena.Models.Api.V4.Datasets.Dataset
  property_count: 6
  slug: thomson-reuters-trta-athena-models-api-v4-datasets-dataset
- name: TRTA.Athena.Models.Api.V4.Datasets.NotesRequest
  property_count: 5
  slug: thomson-reuters-trta-athena-models-api-v4-datasets-notes-request
- name: TRTA.Athena.Models.Api.V4.Imports.CorporateTax.ImportTypeListReponse
  property_count: 1
  slug: thomson-reuters-trta-athena-models-api-v4-imports-corporate-tax-import-type-list-reponse
- name: TRTA.Athena.Models.Api.V4.Imports.CorporateTax.ImportTypeMetaDataListReponse
  property_count: 1
  slug: thomson-reuters-trta-athena-models-api-v4-imports-corporate-tax-import-type-meta-data-list-reponse
- name: TRTA.Athena.Models.Api.V4.Imports.CorporateTax.JournalsListResponse
  property_count: 1
  slug: thomson-reuters-trta-athena-models-api-v4-imports-corporate-tax-journals-list-response
- name: TRTA.Athena.Models.Api.V4.Imports
  property_count: 5
  slug: thomson-reuters-trta-athena-models-api-v4-imports
- name: TRTA.Athena.Models.Api.V4.Mappings.MappingCreateRequest
  property_count: 7
  slug: thomson-reuters-trta-athena-models-api-v4-mappings-mapping-create-request
- name: TRTA.Athena.Models.Api.V4.Mappings.MappingPutRequest
  property_count: 1
  slug: thomson-reuters-trta-athena-models-api-v4-mappings-mapping-put-request
- name: TRTA.Athena.Models.Api.V4.Mappings.Mapping
  property_count: 8
  slug: thomson-reuters-trta-athena-models-api-v4-mappings-mapping
- name: TRTA.Athena.Models.Api.V4.notes.ExportNotesRequest
  property_count: 18
  slug: thomson-reuters-trta-athena-models-api-v4-notes-export-notes-request
- name: TRTA.Athena.Models.Api.V4.notes.ExportNotesResponse
  property_count: 23
  slug: thomson-reuters-trta-athena-models-api-v4-notes-export-notes-response
- name: TRTA.Athena.Models.Api.V4.Queries.RollforwardRequest
  property_count: 4
  slug: thomson-reuters-trta-athena-models-api-v4-queries-rollforward-request
- name: TRTA.Athena.Models.Api.V4.Reports.ReportInput
  property_count: 2
  slug: thomson-reuters-trta-athena-models-api-v4-reports-report-input
- name: TRTA.Athena.Models.Api.V4.Reports.ReportListResponse
  property_count: 1
  slug: thomson-reuters-trta-athena-models-api-v4-reports-report-list-response
- name: TRTA.Athena.Models.Api.V4.Reports.ReportMetadata
  property_count: 4
  slug: thomson-reuters-trta-athena-models-api-v4-reports-report-metadata
- name: TRTA.Athena.Models.Api.V4.Reports.ReportOutput
  property_count: 7
  slug: thomson-reuters-trta-athena-models-api-v4-reports-report-output
- name: UpdateOrganizationalUnitModel
  property_count: 3
  slug: thomson-reuters-update-organizational-unit-model
- name: UpdatePracticeGroupModel
  property_count: 3
  slug: thomson-reuters-update-practice-group-model
- name: UpdateUserModel
  property_count: 8
  slug: thomson-reuters-update-user-model
- name: UserCollection
  property_count: 1
  slug: thomson-reuters-user-collection
- name: UserDetailsV3
  property_count: 37
  slug: thomson-reuters-user-details-v3
- name: UserIdModel
  property_count: 1
  slug: thomson-reuters-user-id-model
- name: User
  property_count: 17
  slug: thomson-reuters-user
- name: UsersAndGroupsResponse
  property_count: 1
  slug: thomson-reuters-users-and-groups-response
- name: Workflow.Wrapper.Model.Contract.External.InstanceSearchRequest
  property_count: 11
  slug: thomson-reuters-workflow-wrapper-model-contract-external-instance-search-request
- name: Workflow.Wrapper.Model.Contract.External.InstanceSearchResponse
  property_count: 2
  slug: thomson-reuters-workflow-wrapper-model-contract-external-instance-search-response
- name: Workflow.Wrapper.Model.Contract.External.TaskSearchRequest
  property_count: 10
  slug: thomson-reuters-workflow-wrapper-model-contract-external-task-search-request
- name: Workflow.Wrapper.Model.Contract.External.TaskSearchResponse
  property_count: 2
  slug: thomson-reuters-workflow-wrapper-model-contract-external-task-search-response
jsonld:
- class_count: 22
  name: Thomson Reuters Context
  property_count: 0
  slug: thomson-reuters-context
layout: provider
mcp_servers:
- description: ''
  name: Thomson Reuters MCP Server
  slug: thomson-reuters-mcp-yml
modified: '2026-10-20'
name: Thomson Reuters
nav: Providers
network: true
overview: 'Thomson Reuters publishes 134 API contracts, indexed on the [APIs.io](https://apis.io/) network as 324 APIs, including Datasets API, Exports API, Tax Return Import/Export API, and 321 more. Tagged areas include Legal, Tax, Finance, Risk Management, and Fraud Prevention.


  The Thomson Reuters catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Thomson Reuters'' developer surface includes sandbox, authentication, documentation, engineering blog, API reference, pricing, support, and 37 more developer resources.'
plans:
- name: Thomson Reuters Plans Pricing
  plan_count: 0
  slug: thomson-reuters-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Thomson Reuters Rate Limits
  slug: thomson-reuters-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Thomson Reuters API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 3
  slug: thomson-reuters-rules
scopes:
- name: Thomson Reuters Scopes
  scope_count: 1
  slug: thomson-reuters-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 51.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.88
  coverage:
    artifact_dirs: 44
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 74.7
    developer_ergonomics: 22.7
    discoverability: 69.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 90.3
      derived: 0
      marker_coverage: 91.3
      total: 321
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/thomson-reuters/thomson-reuters-2026-06-20T195310.png
security:
- kind: authentication
  name: Thomson Reuters Authentication
  slug: thomson-reuters-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Thomson Reuters Domain Security
  slug: thomson-reuters-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: indirect-tax-compliance-imports
  slug: thomson-reuters-indirect-tax-compliance-imports
  url: https://artifacts.apis.io/thomson-reuters/skills/thomson-reuters-indirect-tax-compliance-imports.md
- name: indirect-tax-compliance-reports
  slug: thomson-reuters-indirect-tax-compliance-reports
  url: https://artifacts.apis.io/thomson-reuters/skills/thomson-reuters-indirect-tax-compliance-reports.md
slug: thomson-reuters
tags:
- Legal
- Tax
- Finance
- Risk Management
- Fraud Prevention
- Compliance
- Data
website: https://www.thomsonreuters.com/
---
