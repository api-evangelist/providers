---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.5
  scored_at: '2026-12-26'
api_count: 21
apis:
- description: The CALC Labor Ceiling Rates tool is a pricing research tool located on buy.gsa.gov to support government acquisition professionals in services pricing business intelligence.
  name: Contract-Awarded Labor Category (CALC) API
  slug: calc-api
- description: GSA Fleet provides leasing services for a wide variety of vehicle and fuel types for participating federal agencies with full-service leases at all-inclusive rates.
  name: GSA Fleet Vehicles / Vehicle Leasing
  slug: fleet-vehicles-api
- description: The Federal Hierarchy For Official Use Only (FOUO) API allows U.S. Government users to obtain Federal Organization details down to the office level.
  name: SAM.gov Federal Hierarchy FOUO API
  slug: samgov-fh-fouo-api
- description: Federal Hierarchy public API allows non-federal users to obtain Federal Organization details (Departments/Ind. Agency and SubTier).
  name: SAM.gov Federal Hierarchy Public API
  slug: samgov-fh-public-api
- description: Get Opportunities API provides all the published opportunity details based on the request parameters. This API requires pagination.
  name: SAM.gov Get Opportunities Public API
  slug: samgov-get-opportunities-api
- description: PSC API provides PSC data (PSC Code, PSC Name, PSC Full Name, Status, Parent PSC Code, Start Date, End Date and updated date) based on the request parameters with pagination support.
  name: SAM.gov Product Service Codes (PSC) API
  slug: samgov-psc-api
- description: The Public Location Services API provides Location Services data (Country, State, City, ZIP) for validating location data submitted to SAM.gov. Supports United States and, with GENC updates, Foreign C
  name: SAM.gov Public Location Services API
  slug: samgov-location-services-api
- description: 'Exposes the type-ahead suggestions that can appear below your search box as searchers enter their search terms. RETIRED: probed 2026-09-12 — https://open.gsa.gov/api/searchgov-suggestions/ and its Ope'
  name: Search.gov Type-Ahead Suggestions API
  slug: searchgov-suggestions-api
- description: The Rate Query API offered by TMSS 2.0 is used to retrieve shipment cost for a regular Household Goods (HHG) shipment or for an Extended Storage (EXSTG) shipment for Federal Civilian Agencies.
  name: TMSS 2.0 Rate Query API
  slug: tmss-rate-query-api
- description: 'Offers sustainable guidance and tools for various roles via the Sustainable Facilities Tool (SFTool). RETIRED: probed 2026-09-12 — https://sftool.gov/developers returns HTTP 200 but serves a catch-all'
  name: Sustainable Facilities Tool API
  slug: sustainable-facilities-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: CKAN's Action API is a powerful, RPC-style API that exposes all of CKAN's core features to API clients.
  name: General Services Administration Action API
  phrasing_intents:
  - id: getActionTagList
    intent: List all tags in the catalog
    question: What tags are used across all datasets?
  - id: getActionStatusShow
    intent: Check the site status
    question: Is the data.gov site up and responding?
  - id: getActionPackageList
    intent: List all datasets in the catalog
    question: Which datasets are indexed in data.gov?
  - id: getActionPackageSearch
    intent: Search the data catalog for datasets
    question: Which datasets are about climate change?
  - id: getActionPackageShow
    intent: Get metadata for one dataset
    question: What metadata is stored for a specific dataset?
  - id: getActionPackageActivityList
    intent: List a dataset's activity stream
    question: What has happened to a dataset over time?
  - id: getActionPackageActivityListHtml
    intent: Render a dataset's activity stream as HTML
    question: Can I embed a dataset's activity feed as HTML?
  - id: getActionPackageAutocomplete
    intent: Autocomplete dataset names
    question: What dataset names start with a given string?
  phrasing_ops: 22
  slug: general-services-administration-action-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The admin API from General Services Administration — 2 operation(s) for admin.
  name: General Services Administration Admin API
  phrasing_intents:
  - id: getApiUmbrellaV1Admins
    intent: List admin accounts
    question: Which admin accounts exist in API Umbrella?
  - id: postApiUmbrellaV1Admins
    intent: Create an admin account
    question: How do I add a new admin user?
  - id: getApiUmbrellaV1AdminsById
    intent: Get an admin account
    question: What are the details of one admin account?
  - id: putApiUmbrellaV1AdminsById
    intent: Update an admin account
    question: How do I change an admin's details?
  - id: deleteApiUmbrellaV1AdminsById
    intent: Delete an admin account
    question: How do I remove an admin account?
  phrasing_ops: 5
  slug: general-services-administration-admin-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The admin_group API from General Services Administration — 2 operation(s) for admin_group.
  name: General Services Administration Admin Group API
  phrasing_intents:
  - id: getApiUmbrellaV1AdminGroups
    intent: List admin groups
    question: Which admin groups exist in API Umbrella?
  - id: postApiUmbrellaV1AdminGroups
    intent: Create an admin group
    question: How do I create a new admin group?
  - id: getApiUmbrellaV1AdminGroupsById
    intent: Get an admin group
    question: What are the details of one admin group?
  - id: putApiUmbrellaV1AdminGroupsById
    intent: Update an admin group
    question: How do I rename or edit an existing admin group?
  - id: deleteApiUmbrellaV1AdminGroupsById
    intent: Delete an admin group
    question: How do I remove an admin group?
  phrasing_ops: 5
  slug: general-services-administration-admin-group-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The admin_permission API from General Services Administration — 1 operation(s) for admin_permission.
  name: General Services Administration Admin Permission API
  phrasing_intents:
  - id: getApiUmbrellaV1AdminPermissions
    intent: List admin permissions
    question: Which permissions can admin users be granted?
  phrasing_ops: 1
  slug: general-services-administration-admin-permission-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Agencies API from General Services Administration — 1 operation(s) for agencies.
  name: General Services Administration Agencies API
  phrasing_intents:
  - id: getAgenciesByAgencyNameReportsByReportNameData
    intent: Get an agency's analytic report data
    question: How do I pull the data behind an agency's analytic report?
  phrasing_ops: 1
  slug: general-services-administration-agencies-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Analysis API from General Services Administration — 1 operation(s) for analysis.
  name: General Services Administration Analysis API
  phrasing_intents:
  - id: AnalysisController_getResults
    intent: Find scanning results for a domain
    question: Did the scanner find a Digital Analytics Program tag on a site?
  phrasing_ops: 1
  slug: general-services-administration-analysis-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The analytics API from General Services Administration — 2 operation(s) for analytics.
  name: General Services Administration Analytics API
  phrasing_intents:
  - id: getApiUmbrellaV1AnalyticsDrilldown
    intent: Drill down API Umbrella analytics
    question: How many requests did my API Umbrella proxy get in each hour over a date range?
  - id: getV0AnalyticsSummary
    intent: Summarize data.gov usage
    question: How many users and hits has data.gov had over time?
  phrasing_ops: 2
  slug: general-services-administration-analytics-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The api_scope API from General Services Administration — 2 operation(s) for api_scope.
  name: General Services Administration API Scope API
  phrasing_intents:
  - id: getApiUmbrellaV1ApiScopes
    intent: List API scopes
    question: Which API scopes are defined in API Umbrella?
  - id: postApiUmbrellaV1ApiScopes
    intent: Create an API scope
    question: How do I add a new API scope?
  - id: getApiUmbrellaV1ApiScopesById
    intent: Get an API scope
    question: What are the details of one API scope?
  - id: putApiUmbrellaV1ApiScopesById
    intent: Update an API scope
    question: How do I rename or edit an existing API scope?
  - id: deleteApiUmbrellaV1ApiScopesById
    intent: Delete an API scope
    question: How do I remove an API scope?
  phrasing_ops: 5
  slug: general-services-administration-api-scope-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Assistance Bulk Upload API from General Services Administration — 2 operation(s) for assistance bulk upload.
  name: General Services Administration Assistance Bulk Upload API
  phrasing_intents:
  - id: getGrantReportByReportNumberAndStatus
    intent: Get one Subaward report by report number
    question: Can I pull up a single Subaward report by its report number?
  - id: updateGrantsReport
    intent: Update a Subaward report
    question: Can I correct a Subaward report after it's been submitted?
  - id: deleteGrantReport
    intent: Delete a Subaward report
    question: Can I delete a Subaward report I submitted by mistake?
  - id: getGrantReport
    intent: Search Subaward reports
    question: Which Subaward reports have I submitted for a given FAIN?
  - id: saveGrantReport
    intent: Submit Subaward reports
    question: How do I submit Subaward reports for my assistance awards?
  phrasing_ops: 5
  slug: general-services-administration-assistance-bulk-upload-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Assistance Listings API from General Services Administration — 1 operation(s) for assistance listings.
  name: General Services Administration Assistance Listings API
  phrasing_intents:
  - id: searchAssistanceListings
    intent: Search assistance listings
    question: Which federal assistance programs are available to a particular beneficiary type?
  phrasing_ops: 1
  slug: general-services-administration-assistance-listings-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The attachments API from General Services Administration — 5 operation(s) for attachments.
  name: General Services Administration Attachments API
  phrasing_intents:
  - id: downloadAttchmentsUsingGET
    intent: Download all attachments of an opportunity
    question: How do I download every attachment on an opportunity?
  - id: getAttachmentUsingGET
    intent: Download a file attached to an opportunity resource
    question: How do I download a file attached to an opportunity?
  - id: createAttachmentUsingPOST
    intent: Add an attachment to an opportunity
    question: How do I upload a file as an attachment to an opportunity?
  - id: deleteAttachmentUsingDELETE
    intent: Delete an attachment from an opportunity
    question: How do I remove an attachment from an opportunity?
  - id: updateAttachmentUsingPATCH
    intent: Update an attachment on an opportunity
    question: How do I rename or relabel an existing attachment?
  - id: downloadAttachmentsAsZipUsingGET
    intent: Download all opportunity attachments as a zip
    question: How do I download every attachment of an opportunity as one zip file?
  phrasing_ops: 6
  slug: general-services-administration-attachments-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The BudgetAccountLongitudinalReport API from General Services Administration — 1 operation(s) for budgetaccountlongitudinalreport.
  name: General Services Administration Budget Account Longitudinal Report API
  phrasing_intents:
  - id: getBudgetAccountLongitudinalReportCollection
    intent: Get budget account longitudinal reports
    question: How has a budget account's status changed over time?
  phrasing_ops: 1
  slug: general-services-administration-budgetaccountlongitudinalreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The BudgetAuthorityFeed API from General Services Administration — 1 operation(s) for budgetauthorityfeed.
  name: General Services Administration Budget Authority Feed API
  phrasing_intents:
  - id: getBudgetAuthorityFeedCollection
    intent: List budget authority feed records
    question: Where can I get the latest budget authority feed records?
  phrasing_ops: 1
  slug: general-services-administration-budgetauthorityfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Bureaus API from General Services Administration — 2 operation(s) for bureaus.
  name: General Services Administration Bureaus API
  phrasing_intents:
  - id: getBureausCollection
    intent: List federal bureaus
    question: Which federal bureaus are included in the IT Collect Public By 2026 data?
  - id: getBureausItem
    intent: Get one bureau
    question: What is the name and description of a specific bureau?
  phrasing_ops: 2
  slug: general-services-administration-bureaus-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CioAuthority API from General Services Administration — 2 operation(s) for cioauthority.
  name: General Services Administration Cio Authority API
  phrasing_intents:
  - id: getCioAuthorityCollection
    intent: List CIO authority records
    question: Which federal agencies have CIO authority for fiscal year 2026?
  - id: getCioAuthorityItem
    intent: Get one CIO authority record
    question: What does the CIO authority record look like for a specific agency?
  phrasing_ops: 2
  slug: general-services-administration-cioauthority-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CioRating API from General Services Administration — 2 operation(s) for ciorating.
  name: General Services Administration Cio Rating API
  phrasing_intents:
  - id: getCioRatingCollection
    intent: List CIO ratings for a service
    question: What CIO ratings have been submitted for a federal agency's IT service?
  - id: getCioRatingItem
    intent: Get one CIO rating for an agency
    question: How do I look up a single CIO rating for one agency?
  phrasing_ops: 2
  slug: general-services-administration-ciorating-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CioRatingCountReport API from General Services Administration — 1 operation(s) for cioratingcountreport.
  name: General Services Administration Cio Rating Count Report API
  phrasing_intents:
  - id: getCioRatingCountReportCollection
    intent: Get CIO rating counts for an agency
    question: How many CIO-rated services does an agency have?
  phrasing_ops: 1
  slug: general-services-administration-cioratingcountreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CioRatingsFeed API from General Services Administration — 1 operation(s) for cioratingsfeed.
  name: General Services Administration Cio Ratings Feed API
  phrasing_intents:
  - id: getCioRatingsFeedCollection
    intent: List CIO ratings feed entries
    question: What CIO ratings feed entries are available for an agency?
  phrasing_ops: 1
  slug: general-services-administration-cioratingsfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The comment submission utilities API from General Services Administration — 3 operation(s) for comment submission utilities.
  name: General Services Administration comment submission utilities API
  phrasing_intents:
  - id: getAgencyCategories
    intent: List comment categories for an agency
    question: What categories can I submit comments under for a given agency?
  - id: GetSubmitterKey
    intent: Create a submission key for a comment
    question: How do I get a unique key to submit a comment?
  - id: postFileUploadUrls
    intent: Get a presigned URL to upload a comment file
    question: How do I upload a file attachment with my comment?
  phrasing_ops: 3
  slug: general-services-administration-comment-submission-utilities-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The comments API from General Services Administration — 2 operation(s) for comments.
  name: General Services Administration Comments API
  phrasing_intents:
  - id: getComments
    intent: List public comments on regulations
    question: How do I find public comments on a proposed rule?
  - id: postComments
    intent: Submit a public comment on a regulation
    question: How do I submit a comment on a proposed rule?
  - id: getCommentsByCommentId
    intent: Get a comment by ID
    question: How do I read the full text of one comment?
  phrasing_ops: 3
  slug: general-services-administration-comments-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The config API from General Services Administration — 2 operation(s) for config.
  name: General Services Administration Config API
  phrasing_intents:
  - id: getApiUmbrellaV1ConfigPendingChanges
    intent: Summarize pending config changes
    question: Which API and website backend changes are waiting to be published?
  - id: postApiUmbrellaV1ConfigPublish
    intent: Publish pending config changes
    question: How do I publish the API and website backend changes that are waiting?
  phrasing_ops: 2
  slug: general-services-administration-config-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The contact API from General Services Administration — 1 operation(s) for contact.
  name: General Services Administration Contact API
  phrasing_intents:
  - id: postApiUmbrellaV1Contact
    intent: Send a support email to the administrator
    question: How do I contact the website administrator for support?
  phrasing_ops: 1
  slug: general-services-administration-contact-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Contract API from General Services Administration — 2 operation(s) for contract.
  name: General Services Administration Contract API
  phrasing_intents:
  - id: getContractCollection
    intent: List contracts for a service
    question: Which contracts are on file for a given service?
  - id: getContractItem
    intent: Get one contract
    question: What are the details of a specific contract?
  phrasing_ops: 2
  slug: general-services-administration-contract-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The contract-award-controller API from General Services Administration — 2 operation(s) for contract-award-controller.
  name: General Services Administration Contract Award Controller API
  phrasing_intents:
  - id: getAwardDetails
    intent: Get a contract award extract
    question: How do I get the award details for a contract request?
  - id: downloadAwardData
    intent: Download a contract award extract from S3
    question: How do I download a contract award extract from S3?
  phrasing_ops: 2
  slug: general-services-administration-contract-award-controller-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Contracts Bulk Upload API from General Services Administration — 2 operation(s) for contracts bulk upload.
  name: General Services Administration Contracts Bulk Upload API
  phrasing_intents:
  - id: getContractReportByReportNumberAndStatus
    intent: Get a subcontract report by report number
    question: Can I look up one subcontract report by its report number?
  - id: updateContractsReport
    intent: Update a subcontract report
    question: Can I correct a subcontract report after it was submitted?
  - id: deleteContractReport
    intent: Delete a subcontract report
    question: Can I delete a subcontract report?
  - id: getContractReport
    intent: List subcontract reports
    question: Which subcontract reports have been submitted?
  - id: saveContractsReport
    intent: Submit subcontract reports
    question: How do I submit subcontract reports for contracts?
  phrasing_ops: 5
  slug: general-services-administration-contracts-bulk-upload-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The ContractsFeed API from General Services Administration — 1 operation(s) for contractsfeed.
  name: General Services Administration Contracts Feed API
  phrasing_intents:
  - id: getContractsFeedCollection
    intent: List contracts feed updates
    question: What contracts feed updates have come in since my last sync?
  phrasing_ops: 1
  slug: general-services-administration-contractsfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CostPoolFeed API from General Services Administration — 1 operation(s) for costpoolfeed.
  name: General Services Administration Cost Pool Feed API
  phrasing_intents:
  - id: getCostPoolFeedCollection
    intent: List cost pool feed records
    question: What cost pool feed records are available for an agency?
  phrasing_ops: 1
  slug: general-services-administration-costpoolfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CostPoolHistoryReport API from General Services Administration — 2 operation(s) for costpoolhistoryreport.
  name: General Services Administration Cost Pool History Report API
  phrasing_intents:
  - id: getCostPoolHistoryReportCollection
    intent: List cost pool history reports
    question: What cost pool history reports exist for an agency?
  - id: serviceCostPoolHistoryReportItem
    intent: Get a cost pool history report
    question: How do I look up one cost pool history report?
  phrasing_ops: 2
  slug: general-services-administration-costpoolhistoryreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CostPoolLongitudinalReport API from General Services Administration — 1 operation(s) for costpoollongitudinalreport.
  name: General Services Administration Cost Pool Longitudinal Report API
  phrasing_intents:
  - id: getCostPoolLongitudinalReportCollection
    intent: List cost pool longitudinal reports
    question: Can I get cost pool reports for a specific investment type?
  phrasing_ops: 1
  slug: general-services-administration-costpoollongitudinalreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The CX Collections API from General Services Administration — 3 operation(s) for cx collections.
  name: General Services Administration CX Collections API
  phrasing_intents:
  - id: getCxCollectionDetails
    intent: List CX collection details
    question: What details are stored for each CX collection?
  - id: getCxCollections
    intent: List CX collections
    question: Which CX collections exist?
  - id: getCxResponses
    intent: List CX responses
    question: What customer experience responses were collected?
  phrasing_ops: 3
  slug: general-services-administration-cx-collections-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Digital Registry API from General Services Administration — 1 operation(s) for digital registry.
  name: General Services Administration Digital Registry API
  phrasing_intents:
  - id: getWebsites
    intent: List websites registered in Touchpoints
    question: Which websites are registered in Touchpoints?
  phrasing_ops: 1
  slug: general-services-administration-digital-registry-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The dockets API from General Services Administration — 2 operation(s) for dockets.
  name: General Services Administration Dockets API
  phrasing_intents:
  - id: getDockets
    intent: List regulatory dockets
    question: Which regulatory dockets are open for comment?
  - id: getDocketsByDocketId
    intent: Get a regulatory docket
    question: What are the details of a specific docket?
  phrasing_ops: 2
  slug: general-services-administration-dockets-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The documents API from General Services Administration — 2 operation(s) for documents.
  name: General Services Administration Documents API
  phrasing_intents:
  - id: getDocuments
    intent: Search public documents
    question: How do I find Federal Register documents for a docket?
  - id: getDocumentsByDocumentId
    intent: Get a document's details
    question: What are the details of a specific document?
  phrasing_ops: 2
  slug: general-services-administration-documents-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Domain API from General Services Administration — 1 operation(s) for domain.
  name: General Services Administration Domain API
  phrasing_intents:
  - id: getDomainByDomainReportsByReportNameData
    intent: Get a domain's analytic report data
    question: How do I pull the data behind a specific analytics report for a domain?
  phrasing_ops: 1
  slug: general-services-administration-domain-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Download File Controller
  name: General Services Administration Download File Controller API
  phrasing_intents:
  - id: downloadUsingGET
    intent: Download an extract file
    question: How do I download a daily extract file for a given date?
  - id: downloadUsingPOST
    intent: Download an extract file with a request body
    question: Can I download an extract file by posting the filename in the body?
  phrasing_ops: 2
  slug: general-services-administration-download-file-controller-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Entity Management Controller
  name: General Services Administration Entity Management Controller API
  phrasing_intents:
  - id: getEntityManagementDataUsingGET
    intent: Search entity management records
    question: How do I find a business entity by UEI or DODAAC?
  - id: getEntityManagementDataUsingPOST
    intent: Search entity management records with a POST body
    question: Can I send a search body to find entity management records?
  phrasing_ops: 2
  slug: general-services-administration-entity-management-controller-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Entity Management Controller V 2
  name: General Services Administration Entity Management Controller V 2 API
  phrasing_intents:
  - id: getEntityManagementDataUsingGET_1
    intent: Search entity records by name or code
    question: Can I find a business by its legal name or DUNS number?
  - id: getEntityManagementDataUsingPOST_1
    intent: Search entity records with a POST body
    question: Can I send a search body to find entities instead of query parameters?
  phrasing_ops: 2
  slug: general-services-administration-entity-management-controller-v-2-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Entity Management Controller V 3
  name: General Services Administration Entity Management Controller V 3 API
  phrasing_intents:
  - id: getFileFromS3UsingGET
    intent: Download the full entity file via the GET endpoint
    question: Can I pull the complete entity information file out of S3 with the GET download-entities endpoint?
  - id: getFileFromS3UsingPOST
    intent: Download the full entity file via the POST endpoint
    question: Is there a POST version of the endpoint for downloading the entity file?
  - id: getEntityManagementDataUsingGET_2
    intent: Search entity management records
    question: How do I find an entity by UEI or DODAAC?
  - id: getEntityManagementDataUsingPOST_2
    intent: Search entity management details
    question: Which businesses registered under a given UEI or DODAAC?
  phrasing_ops: 4
  slug: general-services-administration-entity-management-controller-v-3-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Entity Management Controller V 4
  name: General Services Administration Entity Management Controller V 4 API
  phrasing_intents:
  - id: getFileFromS3UsingGET
    intent: Download entity data from S3
    question: How do I download the latest entity data file from S3?
  - id: getFileFromS3UsingPOST
    intent: Download entity data from S3 with a POST
    question: Can I POST a request to download the entity data file?
  - id: getEntityManagementDataUsingGET_4
    intent: Search entity management records
    question: How do I search entity management records by legal name?
  - id: getEntityManagementDataUsingPOST_4
    intent: Search entity management records with a POST body
    question: Can I send a POST body to search entity management records?
  phrasing_ops: 4
  slug: general-services-administration-entity-management-controller-v-4-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Operations pertaining to Entity Management Data
  name: General Services Administration Entity Management Extract Controller API
  phrasing_intents:
  - id: getFileFromS3UsingGET_1
    intent: Download the entity list file
    question: How do I download the entity information file from S3?
  - id: getFileFromS3UsingPOST_1
    intent: Download the entity list via POST
    question: Is there a POST form of the entity file download?
  phrasing_ops: 2
  slug: general-services-administration-entity-management-extract-controller-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Exclusions Api Controller V 4
  name: General Services Administration Exclusions API Controller V 4 API
  phrasing_intents:
  - id: getFileFromS3UsingGET
    intent: Download the V4 exclusion extract
    question: Where do I download the full exclusion extract file from?
  - id: getExclusionsDataUsingGET_2
    intent: Search excluded parties
    question: Which parties are excluded from federal contracts?
  phrasing_ops: 2
  slug: general-services-administration-exclusions-api-controller-v-4-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Forms (also called surveys) are used to collect user feedback. With a Touchpoints account, you can create a form, publish it in one of several digital formats and view form responses submitted by your
  name: General Services Administration Forms API
  phrasing_intents:
  - id: getForms
    intent: List forms I can access
    question: Which forms can I see with my API key?
  - id: getFormsByUuid
    intent: Get a form's details
    question: What are the details of a specific form?
  - id: getFormsByUuidResponses
    intent: List responses to a form
    question: How do I get the responses submitted to a form?
  phrasing_ops: 3
  slug: general-services-administration-forms-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The FundingSourceFeed API from General Services Administration — 1 operation(s) for fundingsourcefeed.
  name: General Services Administration Funding Source Feed API
  phrasing_intents:
  - id: getFundingSourceFeedCollection
    intent: List funding source feed records
    question: What funding sources are in the ITCollect Public feed?
  phrasing_ops: 1
  slug: general-services-administration-fundingsourcefeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The FundingSourceHistoryReport API from General Services Administration — 2 operation(s) for fundingsourcehistoryreport.
  name: General Services Administration Funding Source History Report API
  phrasing_intents:
  - id: getFundingSourceHistoryReportCollection
    intent: List funding source history reports
    question: Which funding sources were used by an agency over the years?
  - id: serviceFundingSourceHistoryReportItem
    intent: Get one funding source history report
    question: What funding source history is recorded for a specific report?
  phrasing_ops: 2
  slug: general-services-administration-fundingsourcehistoryreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The InvestmentTypeReport API from General Services Administration — 1 operation(s) for investmenttypereport.
  name: General Services Administration Investment Type Report API
  phrasing_intents:
  - id: getInvestmentTypeReportCollection
    intent: List investment type reports
    question: Can I list investment type reports for a single funding source?
  phrasing_ops: 1
  slug: general-services-administration-investmenttypereport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The ItTowerFeed API from General Services Administration — 1 operation(s) for ittowerfeed.
  name: General Services Administration It Tower Feed API
  phrasing_intents:
  - id: getItTowerFeedCollection
    intent: List IT Tower ledger feed items
    question: What IT Tower ledger entries are in the feed?
  phrasing_ops: 1
  slug: general-services-administration-ittowerfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The ITTowerHistoryReport API from General Services Administration — 2 operation(s) for ittowerhistoryreport.
  name: General Services Administration IT Tower History Report API
  phrasing_intents:
  - id: getITTowerHistoryReportCollection
    intent: List IT tower ledger histories
    question: What did each IT tower spend on IT over the years?
  - id: serviceITTowerHistoryReportItem
    intent: Get one IT tower history report
    question: What does a single IT tower history report contain?
  phrasing_ops: 2
  slug: general-services-administration-ittowerhistoryreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The ItTowerLongitudinalReport API from General Services Administration — 1 operation(s) for ittowerlongitudinalreport.
  name: General Services Administration It Tower Longitudinal Report API
  phrasing_intents:
  - id: getItTowerLongitudinalReportCollection
    intent: Get IT Tower longitudinal reports
    question: Which investments changed status in the IT Tower longitudinal report?
  phrasing_ops: 1
  slug: general-services-administration-ittowerlongitudinalreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The IVL API from General Services Administration — 4 operation(s) for ivl.
  name: General Services Administration IVL API
  phrasing_intents:
  - id: saveIVLOrganizationSettingsByIOrgIdUsingPUT
    intent: Save IVL settings for an organization
    question: How do I save IVL settings for an organization?
  - id: getIVLUsingGET
    intent: Get IVL for an opportunity
    question: What IVL settings does an opportunity have?
  - id: getIVLByDUNS
    intent: Get IVL for an opportunity by DUNS
    question: Can I look up an opportunity's IVL using its DUNS number?
  - id: deleteVendorUsingDELETE
    intent: Remove a vendor from an opportunity
    question: How do I remove a vendor from an opportunity?
  phrasing_ops: 4
  slug: general-services-administration-ivl-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Ledger API from General Services Administration — 2 operation(s) for ledger.
  name: General Services Administration Ledger API
  phrasing_intents:
  - id: getLedgerCollection
    intent: List ledger records for a service
    question: How do I see the ledger entries for a government service?
  - id: getLedgerItem
    intent: Get one ledger entry
    question: How do I look up a single ledger entry by agency ID?
  phrasing_ops: 2
  slug: general-services-administration-ledger-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The LedgerHistoryFeed API from General Services Administration — 1 operation(s) for ledgerhistoryfeed.
  name: General Services Administration Ledger History Feed API
  phrasing_intents:
  - id: getLedgerHistoryFeedCollection
    intent: List ledger history feeds
    question: Which ledger history feeds are available for a time period?
  phrasing_ops: 1
  slug: general-services-administration-ledgerhistoryfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The LongitudinalReport API from General Services Administration — 1 operation(s) for longitudinalreport.
  name: General Services Administration Longitudinal Report API
  phrasing_intents:
  - id: getLongitudinalReportCollection
    intent: List longitudinal funding reports
    question: Which investments have changed status in a longitudinal funding report?
  phrasing_ops: 1
  slug: general-services-administration-longitudinalreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Metric API from General Services Administration — 2 operation(s) for metric.
  name: General Services Administration Metric API
  phrasing_intents:
  - id: getMetricCollection
    intent: List metrics for an agency
    question: What metrics are tracked for a particular agency?
  - id: getMetricItem
    intent: Get one agency's metrics
    question: What metrics does a specific agency report?
  phrasing_ops: 2
  slug: general-services-administration-metric-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The MetricActual API from General Services Administration — 2 operation(s) for metricactual.
  name: General Services Administration Metric Actual API
  phrasing_intents:
  - id: getMetricActualCollection
    intent: List actuals for a metric
    question: What actual values have been reported for a metric?
  - id: getMetricActualItem
    intent: Get an agency's actual for a metric
    question: What actual value did an agency report for a metric?
  phrasing_ops: 2
  slug: general-services-administration-metricactual-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The MetricActualFeed API from General Services Administration — 1 operation(s) for metricactualfeed.
  name: General Services Administration Metric Actual Feed API
  phrasing_intents:
  - id: getMetricActualFeedCollection
    intent: List actuals feed records
    question: Can I pull the actuals feed for a specific metric?
  phrasing_ops: 1
  slug: general-services-administration-metricactualfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The MetricActualsCountReport API from General Services Administration — 1 operation(s) for metricactualscountreport.
  name: General Services Administration Metric Actuals Count Report API
  phrasing_intents:
  - id: getMetricActualsCountReportCollection
    intent: Get the metric actuals count report
    question: How many metric actuals counts were reported by an agency?
  phrasing_ops: 1
  slug: general-services-administration-metricactualscountreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The MetricFeed API from General Services Administration — 1 operation(s) for metricfeed.
  name: General Services Administration Metric Feed API
  phrasing_intents:
  - id: getMetricFeedCollection
    intent: List metric feed records
    question: Which agencies' metric feed records have been modified since a date?
  phrasing_ops: 1
  slug: general-services-administration-metricfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The OperationalAnalysis API from General Services Administration — 2 operation(s) for operationalanalysis.
  name: General Services Administration Operational Analysis API
  phrasing_intents:
  - id: getOperationalAnalysisCollection
    intent: List operational analysis for a service
    question: What operational analysis exists for a given service?
  - id: getOperationalAnalysisItem
    intent: Get one operational analysis record
    question: How do I read a single operational analysis record for a service?
  phrasing_ops: 2
  slug: general-services-administration-operationalanalysis-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The OperationalAnalysisFeed API from General Services Administration — 1 operation(s) for operationalanalysisfeed.
  name: General Services Administration Operational Analysis Feed API
  phrasing_intents:
  - id: getOperationalAnalysisFeedCollection
    intent: List operational analysis feeds
    question: What operational analysis feeds are available for an agency?
  phrasing_ops: 1
  slug: general-services-administration-operationalanalysisfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Opportunity API from General Services Administration — 14 operation(s) for opportunity.
  name: General Services Administration Opportunity API
  phrasing_intents:
  - id: archiveOpportunityUsingPOST
    intent: Archive a contract opportunity
    question: How do I archive a solicitation so it's no longer visible?
  - id: cancelOpportunityUsingPOST
    intent: Cancel a contract opportunity
    question: How do I cancel an opportunity that hasn't been awarded yet?
  - id: createOpportunityUsingPOST
    intent: Create a contract opportunity
    question: How do I create a new solicitation for a contract?
  - id: deleteOpportunityUsingDELETE
    intent: Delete a contract opportunity
    question: How do I permanently delete a solicitation?
  - id: getOpportunityHistoryUsingGET
    intent: Get an opportunity's history
    question: What changes have been made to an opportunity over time?
  - id: getOpportunityHistoryUsingGET_1
    intent: Check if a solicitation number is unique
    question: Is a solicitation number already used for this type of notice?
  - id: getRelatedOpportunitiesGET
    intent: List related contract opportunities
    question: What opportunities are related to a given solicitation?
  - id: publishOpportunityUsingPOST
    intent: Publish a contract opportunity
    question: How do I publish a solicitation so offerors can see it?
  phrasing_ops: 14
  slug: general-services-administration-opportunity-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The PerformanceGovId API from General Services Administration — 2 operation(s) for performancegovid.
  name: General Services Administration Performance Gov ID API
  phrasing_intents:
  - id: getPerformanceGovIdCollection
    intent: List PerformanceGov IDs
    question: Which PerformanceGov IDs are in the IT Collect Public database?
  - id: getPerformanceGovIdItem
    intent: Get one PerformanceGov ID
    question: What does a single PerformanceGov ID record contain?
  phrasing_ops: 2
  slug: general-services-administration-performancegovid-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Projects API from General Services Administration — 2 operation(s) for projects.
  name: General Services Administration Projects API
  phrasing_intents:
  - id: getProjectsCollection
    intent: List projects for a service
    question: What projects are listed under a given service?
  - id: getProjectsItem
    intent: Get one project
    question: How do I look up a single project by agency ID?
  phrasing_ops: 2
  slug: general-services-administration-projects-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The ProjectsFeed API from General Services Administration — 1 operation(s) for projectsfeed.
  name: General Services Administration Projects Feed API
  phrasing_intents:
  - id: getProjectsFeedCollection
    intent: List projects feed items
    question: What projects feed items have been modified since a date?
  phrasing_ops: 1
  slug: general-services-administration-projectsfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Rates API from General Services Administration — 5 operation(s) for rates.
  name: General Services Administration Rates API
  phrasing_intents:
  - id: getV2RatesCityByCityStateByStateYearByYear
    intent: Get per diem rates for one city
    question: What per diem rate applies to a trip to Chicago, Illinois, in fiscal year 2025?
  - id: getV2RatesStateByStateYearByYear
    intent: Get per diem rates for a whole state
    question: What are the per diem rates across all counties in California for fiscal year 2025?
  - id: getV2RatesZipByZipYearByYear
    intent: Get per diem rates for a ZIP code
    question: What are the per diem rates for a ZIP code in a given fiscal year?
  - id: getV2RatesConusLodgingByYear
    intent: Get continental US lodging rates by year
    question: What is the continental US lodging rate for fiscal year 2025?
  - id: getV2RatesConusZipcodesByYear
    intent: Map ZIP codes to destination IDs by year
    question: Which ZIP codes map to which destination IDs in fiscal year 2025?
  phrasing_ops: 5
  slug: general-services-administration-rates-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: Search submitted reports
  name: General Services Administration Report Search API
  phrasing_intents:
  - id: searchSubcontractingPlanReports
    intent: Search subcontracting plan reports
    question: Which subcontracting plan reports were submitted by a particular subcontractor?
  phrasing_ops: 1
  slug: general-services-administration-report-search-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Reports API from General Services Administration — 1 operation(s) for reports.
  name: General Services Administration Reports API
  phrasing_intents:
  - id: getReportsByReportNameData
    intent: Get data for an analytic report
    question: How do I pull the data behind an analytics report?
  phrasing_ops: 1
  slug: general-services-administration-reports-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The search API from General Services Administration — 2 operation(s) for search.
  name: General Services Administration Search API
  phrasing_intents:
  - id: getClicks
    intent: Send a click tracking event
    question: How do I send a click on a search result back to SearchGov?
  - id: getResultsI14y
    intent: Search a site's content
    question: How do I search a site's content through the SearchGov API?
  phrasing_ops: 2
  slug: general-services-administration-search-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The search-result API from General Services Administration — 2 operation(s) for search-result.
  name: General Services Administration Search Result API
  phrasing_intents:
  - id: getByWorkgroup}?search={keyword
    intent: Search a content type's listings by keyword
    question: Which listings in a content type match a keyword?
  - id: getByWorkgroupResourceByPid
    intent: Get a listing by PID
    question: How do I fetch one listing by its PID?
  phrasing_ops: 2
  slug: general-services-administration-search-result-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Services API from General Services Administration — 5 operation(s) for services.
  name: General Services Administration Services API
  phrasing_intents:
  - id: getServicesCollection
    intent: List services across agencies
    question: Which IT services are available across federal agencies?
  - id: getServicesItem
    intent: Get an agency's service details
    question: What does a specific agency's service record contain?
  - id: getServiceProviders
    intent: List service providers
    question: Which service providers are registered in Touchpoints?
  - id: getServices
    intent: List Touchpoints services
    question: Which services are registered in Touchpoints?
  - id: getServicesById
    intent: Get a Touchpoints service
    question: What are the details of one Touchpoints service?
  phrasing_ops: 5
  slug: general-services-administration-services-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Subaward Search Module API API from General Services Administration — 1 operation(s) for subaward search module api.
  name: General Services Administration Subaward Search Module API
  phrasing_intents:
  - id: search
    intent: Search subaward entries
    question: Can I search subawards by PIID or FAIN?
  phrasing_ops: 1
  slug: general-services-administration-subaward-search-module-api-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The SupplementalServicesFeed API from General Services Administration — 1 operation(s) for supplementalservicesfeed.
  name: General Services Administration Supplemental Services Feed API
  phrasing_intents:
  - id: getSupplementalServicesFeedCollection
    intent: List supplemental services reports
    question: Where can I see supplemental services data for the By 2026 report?
  phrasing_ops: 1
  slug: general-services-administration-supplementalservicesfeed-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The UiiLongitudinalReport API from General Services Administration — 1 operation(s) for uiilongitudinalreport.
  name: General Services Administration Uii Longitudinal Report API
  phrasing_intents:
  - id: getUiiLongitudinalReportCollection
    intent: List UII longitudinal reports
    question: Which investments had a change in status in their UII longitudinal report?
  phrasing_ops: 1
  slug: general-services-administration-uiilongitudinalreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The user API from General Services Administration — 2 operation(s) for user.
  name: General Services Administration User API
  phrasing_intents:
  - id: getApiUmbrellaV1Users
    intent: List API users and keys
    question: Which API users and keys does my admin account have access to?
  - id: postApiUmbrellaV1Users
    intent: Create an API user or key
    question: How do I create a new API key for a user?
  - id: getApiUmbrellaV1UsersById
    intent: Get an API user or key
    question: What are the details of one API user or key?
  - id: putApiUmbrellaV1UsersById
    intent: Update an API user or key
    question: How do I change the details of an existing API user?
  - id: deleteApiUmbrellaV1UsersById
    intent: Delete an API user or key
    question: How do I revoke an API key?
  phrasing_ops: 5
  slug: general-services-administration-user-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The user_role API from General Services Administration — 1 operation(s) for user_role.
  name: General Services Administration User Role API
  phrasing_intents:
  - id: getApiUmbrellaV1UserRoles
    intent: List user roles
    question: Which user roles can I assign to API Umbrella users?
  phrasing_ops: 1
  slug: general-services-administration-user-role-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The VarianceScoresCountReport API from General Services Administration — 1 operation(s) for variancescorescountreport.
  name: General Services Administration Variance Scores Count Report API
  phrasing_intents:
  - id: getVarianceScoresCountReportCollection
    intent: Get variance score counts by UII
    question: How many projects have a variance score for a given UII?
  phrasing_ops: 1
  slug: general-services-administration-variancescorescountreport-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The Website API from General Services Administration — 2 operation(s) for website.
  name: General Services Administration Website API
  phrasing_intents:
  - id: WebsiteController_getResults
    intent: Search websites scanned by Site Scanner
    question: Which federal websites were scanned for a given domain?
  - id: WebsiteController_getResultByUrl
    intent: Get one scanned website result
    question: What did the scanner find on a specific website?
  phrasing_ops: 2
  slug: general-services-administration-website-api
- baseURL: https://api.gsa.gov/acquisitiongateway/api/v4.0
  baseurl_source: declared
  description: The website_backend API from General Services Administration — 2 operation(s) for website_backend.
  name: General Services Administration Website Backend API
  phrasing_intents:
  - id: getApiUmbrellaV1WebsiteBackends
    intent: List website backends
    question: Which websites are configured as backends in API Umbrella?
  - id: postApiUmbrellaV1WebsiteBackends
    intent: Create a website backend
    question: How do I add a new website backend?
  - id: getApiUmbrellaV1WebsiteBackendsById
    intent: Get a website backend
    question: What are the details of one website backend?
  - id: putApiUmbrellaV1WebsiteBackendsById
    intent: Update a website backend
    question: How do I change an existing website backend?
  - id: deleteApiUmbrellaV1WebsiteBackendsById
    intent: Delete a website backend
    question: How do I remove a website backend?
  phrasing_ops: 5
  slug: general-services-administration-website-backend-api
- baseURL: https://api.gsa.gov/acquisition/calc/v3
  baseurl_source: declared
  description: The Api Umbrella API from General Services Administration — 2 operation(s) for api umbrella.
  name: General Services Administration Api Umbrella API
  phrasing_intents:
  - id: getApiUmbrellaV1Apis
    intent: List API backends
    question: Which API backends are configured in API Umbrella?
  - id: postApiUmbrellaV1Apis
    intent: Create an API backend
    question: How do I add a new API backend to API Umbrella?
  - id: getApiUmbrellaV1ApisById
    intent: Get an API backend
    question: What are the details of one API backend?
  - id: putApiUmbrellaV1ApisById
    intent: Update an API backend
    question: How do I change the configuration of an existing API backend?
  - id: deleteApiUmbrellaV1ApisById
    intent: Delete an API backend
    question: How do I remove an API backend?
  phrasing_ops: 5
  slug: general-services-administration-api-umbrella-api
- baseURL: https://api.gsa.gov/acquisition/calc/v3
  baseurl_source: declared
  description: The Funding Sources API from General Services Administration — 2 operation(s) for funding sources.
  name: General Services Administration Funding Sources API
  phrasing_intents:
  - id: getFundingSourcesCollection
    intent: List funding sources
    question: Which funding sources are available for IT projects?
  - id: getFundingSourcesItem
    intent: Get a funding source
    question: How do I look up one funding source by ID?
  phrasing_ops: 2
  slug: general-services-administration-funding-sources-api
artifact_total: 101
common:
- group: other
  href: https://artifacts.apis.io/general-services-administration/capabilities/general-services-administration-capability-edges.yml
  title: General Services Administration Business Capability Map
  type: CapabilityMap
  url: capabilities/general-services-administration-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-acquisition-gateway-listings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-acquisition-gateway-listings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-analytics-dap-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-analytics-dap-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-apidatagov-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-apidatagov-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-apidatagov-metrics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-apidatagov-metrics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-datagov-ckan-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-datagov-ckan-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-it-collect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-it-collect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-per-diem-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-per-diem-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-regulations-gov-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-regulations-gov-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-sam-entity-extracts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-sam-entity-extracts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-sam-entity-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-sam-entity-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-sam-exclusions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-sam-exclusions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-sam-opportunity-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-sam-opportunity-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-assistance-listings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-assistance-listings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-acquisition-subaward-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-acquisition-subaward-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-assistance-subaward-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-assistance-subaward-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-contract-awards-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-contract-awards-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-sam-subaward-bulkupload-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-sam-subaward-bulkupload-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-searchgov-clicks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-searchgov-clicks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-searchgov-results-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-searchgov-results-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-site-scanning-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-site-scanning-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-touchpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-touchpoints-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-services-administration/overlays/general-services-administration-sam-subcontracting-plan-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-services-administration-sam-subcontracting-plan-reports-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/general-services-administration/authentication/general-services-administration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/general-services-administration-authentication.yml
- group: auth
  href: https://artifacts.apis.io/general-services-administration/security/general-services-administration-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/general-services-administration-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/general-services-administration/security/general-services-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-services-administration-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gsa
- group: company
  title: ''
  type: Website
  url: https://open.gsa.gov/api/
- group: docs
  title: ''
  type: Documentation
  url: https://open.gsa.gov/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.gsa.gov/
- group: docs
  title: ''
  type: APIReference
  url: https://open.gsa.gov/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.data.gov/docs/developer-manual/
- group: start
  title: ''
  type: SignUp
  url: https://api.data.gov/signup/
- group: operate
  title: ''
  type: Support
  url: https://open.gsa.gov/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GSA
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gsa.gov/website-information/website-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gsa.gov/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.gsa.gov/blog
- group: auth
  title: ''
  type: Security
  url: https://gsa.gov/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/general-services-administration/well-known/general-services-administration-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/general-services-administration-security.txt
- group: agent
  href: https://artifacts.apis.io/general-services-administration/well-known/general-services-administration-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/general-services-administration-well-known.yml
- group: design
  href: https://artifacts.apis.io/general-services-administration/conformance/general-services-administration-conformance.yml
  title: ''
  type: Conformance
  url: conformance/general-services-administration-conformance.yml
- group: auth
  href: https://artifacts.apis.io/general-services-administration/conformance/general-services-administration-conformance.yml
  title: ''
  type: Compliance
  url: conformance/general-services-administration-conformance.yml
- group: build
  href: https://artifacts.apis.io/general-services-administration/packages/general-services-administration-packages.yml
  title: ''
  type: Packages
  url: packages/general-services-administration-packages.yml
- group: design
  href: https://artifacts.apis.io/general-services-administration/components/general-services-administration-components.yml
  title: ''
  type: Components
  url: components/general-services-administration-components.yml
- group: agent
  href: https://artifacts.apis.io/general-services-administration/mcp/general-services-administration-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/general-services-administration-mcp.yml
- group: build
  href: https://artifacts.apis.io/general-services-administration/mcp/general-services-administration-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/general-services-administration-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/general-services-administration/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/general-services-administration/llms/general-services-administration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/general-services-administration-llms.txt
- group: design
  href: https://artifacts.apis.io/general-services-administration/lifecycle/general-services-administration-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/general-services-administration-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/general-services-administration/changelog/general-services-administration-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/general-services-administration-changelog.yml
- group: design
  href: https://artifacts.apis.io/general-services-administration/errors/general-services-administration-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/general-services-administration-problem-types.yml
- group: design
  href: https://artifacts.apis.io/general-services-administration/conventions/general-services-administration-conventions.yml
  title: ''
  type: Conventions
  url: conventions/general-services-administration-conventions.yml
- group: start
  href: https://artifacts.apis.io/general-services-administration/sandbox/general-services-administration-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/general-services-administration-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/general-services-administration/rate-limits/general-services-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/general-services-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/general-services-administration/plans/general-services-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/general-services-administration-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/general-services-administration/data-model/general-services-administration-data-model.yml
  title: ''
  type: DataModel
  url: data-model/general-services-administration-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/general-services-administration/finops/general-services-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/general-services-administration-finops.yml
- group: commercial
  href: https://artifacts.apis.io/general-services-administration/terms/general-services-administration-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-services-administration-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-services-administration/privacy/general-services-administration-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-services-administration-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/general-services-administration/data-license/general-services-administration-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-services-administration-data-license.yml
created: '2024-12-03'
description: The General Services Administration (GSA) provides workplaces by constructing, managing, and preserving government buildings and by leasing and managing commercial real estate. GSA acquisition solutions offer private sector professional services, equipment, supplies, and IT to government organizations and the military. GSA also promotes management best practices and efficient government operations through the development of governmentwide policies, including a broad portfolio of public APIs.
finops:
- has_sources: true
  method: derived
  name: General Services Administration Finops
  primary_unit: ''
  service_category: ''
  slug: general-services-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/general-services-administration.png
layout: provider
mcp_servers:
- description: 'GSA''s Technology Transformation Services (GSA-TTS) is one of the few federal publishers shipping MCP servers, and two of them wrap GSA''s OWN APIs: the GSA Per Diem API and the Regulations.gov API. Bot'
  name: General Services Administration MCP Server
  slug: general-services-administration-mcp-yml
modified: '2026-09-12'
name: General Services Administration
nav: Providers
network: true
overview: 'General Services Administration publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 89 APIs, including Action API, Admin API, Admin Group API, and 86 more. Tagged areas include Federal Government, Procurement, Acquisition, Open Data, and Government.


  The General Services Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  General Services Administration''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 54 more developer resources.'
plans:
- name: General Services Administration Plans Pricing
  plan_count: 1
  slug: general-services-administration-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 8
  name: General Services Administration Rate Limits
  slug: general-services-administration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: General Services Administration API Rules
  rule_count: 50
  severity_counts:
    error: 25
    hint: 0
    info: 6
    warn: 19
  slug: general-services-administration-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.79
      facet: regulatory
      mean: 13.3
      score: 45.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.6
  coverage:
    artifact_dirs: 35
    catalog_earned: 59.5
    catalog_earned_first_party: 20.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 51.5
    developer_ergonomics: 64.5
    discoverability: 61.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 59.6
  provenance:
    conformance: first-party
    contracts:
      callable: 36.8
      derived: 4
      marker_coverage: 5.1
      total: 79
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 45.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/general-services-administration/general-services-administration-2026-06-20T181728.png
security:
- kind: authentication
  name: General Services Administration Authentication
  slug: general-services-administration-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: General Services Administration Domain Security
  slug: general-services-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: General Services Administration Vulnerability Disclosure
  slug: general-services-administration-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: audit-federal-websites
  slug: general-services-administration-audit-federal-websites
  url: https://artifacts.apis.io/general-services-administration/skills/general-services-administration-audit-federal-websites.md
- name: check-vendor-eligibility
  slug: general-services-administration-check-vendor-eligibility
  url: https://artifacts.apis.io/general-services-administration/skills/general-services-administration-check-vendor-eligibility.md
- name: find-contract-opportunities
  slug: general-services-administration-find-contract-opportunities
  url: https://artifacts.apis.io/general-services-administration/skills/general-services-administration-find-contract-opportunities.md
- name: look-up-travel-per-diem
  slug: general-services-administration-look-up-travel-per-diem
  url: https://artifacts.apis.io/general-services-administration/skills/general-services-administration-look-up-travel-per-diem.md
slug: general-services-administration
tags:
- Federal Government
- Procurement
- Acquisition
- Open Data
- Government
- SAM
- Travel
- Analytics
- API Management
website: https://open.gsa.gov/api/
---
