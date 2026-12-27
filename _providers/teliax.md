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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 233
  human_in_the_loop: 3
  name: Teliax Agentic Access
  operation_count: 467
  slug: teliax-agentic-access
  summary_line: 467 operations · 233 acting · 3 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Tenant-wide activity journal (read-only)
  name: Teliax Activity Journal API
  phrasing_intents:
  - id: list_6
    intent: List activity journal entries
    question: What activity has happened on my TN recently?
  - id: export
    intent: Export the activity journal as CSV
    question: Can I download the activity journal as a CSV?
  - id: events
    intent: Poll the activity journal event feed
    question: How do I get new activity journal events since a cursor?
  phrasing_ops: 3
  slug: teliax-activity-journal-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Submit and track bulk inventory operations (metadata, PIN, CNAM) with order references.
  name: Teliax Bulk Operations API
  phrasing_intents:
  - id: retryFailed
    intent: Retry failed items in a bulk order
    question: How do I retry the items that failed in a bulk order?
  - id: cancel_1
    intent: Cancel a queued or running bulk operation
    question: How do I stop a bulk operation that is still queued or running?
  - id: submit_1
    intent: Submit a bulk operation
    question: How do I submit a large number of inventory items for processing?
  - id: preview
    intent: Preview a bulk operation
    question: What will a bulk operation cost and how many items will it touch before I submit it?
  - id: list_7
    intent: List bulk operations
    question: Which bulk operations have I submitted recently?
  - id: get_3
    intent: Get a bulk operation's details
    question: How many items have been processed in a bulk order so far?
  - id: items
    intent: Page the results of a bulk operation
    question: Which individual items succeeded or failed in a bulk operation?
  phrasing_ops: 7
  slug: teliax-bulk-operations-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Bulk port project management
  name: Teliax Bulk Port API
  phrasing_intents:
  - id: getProject_1
    intent: Get a bulk port project
    question: What status is a bulk port project in?
  - id: updateProject
    intent: Update a bulk port project
    question: Can I change the status of a bulk port project?
  - id: deleteProject
    intent: Delete a bulk port project
    question: Can I delete a bulk port project?
  - id: updateProjectDetail
    intent: Update one TN in a bulk port project
    question: Can I correct the phone number on a single line in a bulk port project?
  - id: getAutoActivationSettings
    intent: Get a bulk port project's auto-activation
    question: Is auto-activation on for a bulk port project?
  - id: updateAutoActivationSettings
    intent: Update a bulk port project's auto-activation
    question: Can I schedule a bulk port project to activate automatically?
  - id: getWorkflowRules
    intent: List bulk port workflow rules
    question: What workflow automation rules apply to my bulk port projects?
  - id: createWorkflowRule
    intent: Create a bulk port workflow rule
    question: Can I create a workflow automation rule for bulk port projects?
  phrasing_ops: 36
  slug: teliax-bulk-port-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Background job monitoring and management
  name: Teliax Bulk Port Jobs API
  phrasing_intents:
  - id: retryFailedJob
    intent: Retry one failed port job
    question: How do I retry a single TN port job that failed?
  - id: retryAllFailedForProject
    intent: Retry all failed TNs in a project
    question: Can I retry every failed TN port in a project at once?
  - id: getJobStats
    intent: Get overall port job statistics
    question: What are the overall statistics for all TN port jobs?
  - id: getJobsByState
    intent: List port jobs in a given state
    question: Which TN port jobs are still pending?
  - id: getProjectJobStatus
    intent: Get the status of a port project
    question: What is the current status of a TN port project?
  - id: getFailedJobs
    intent: List failed port jobs
    question: Which port jobs failed to complete?
  - id: cancelJob
    intent: Cancel a TN port job
    question: How do I cancel a TN port job that is still running?
  phrasing_ops: 7
  slug: teliax-bulk-port-jobs-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Carrier coordination email (#336)
  name: Teliax Carrier Email API
  phrasing_intents:
  - id: list_3
    intent: List carrier coordination emails on a project
    question: What emails have been sent for a port project?
  - id: send
    intent: Send a carrier coordination email
    question: How do I send a carrier coordination email with files attached?
  - id: lsrPreview
    intent: Preview a filled LSR form for a port project
    question: Can I see what an LSR form for a port will look like before sending it?
  - id: get_2
    intent: Fetch a carrier coordination email
    question: Can I read the body of a carrier email I sent?
  - id: downloadAttachment
    intent: Download an email attachment
    question: How do I download an attachment from a carrier email?
  - id: prefill
    intent: Get suggested subject and body for a carrier email
    question: What subject and body does the carrier email compose modal suggest?
  phrasing_ops: 6
  slug: teliax-carrier-email-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Authenticated NANPA FGD assignment reference data; not carrier routing configuration
  name: Teliax CIC Reference Data API
  phrasing_intents:
  - id: resolve
    intent: Resolve up to 100 CICs at once
    question: Can I resolve a batch of CIC assignments in a single request?
  - id: list_1
    intent: Search CIC assignments by name
    question: Which CIC assignments are currently active?
  - id: detail
    intent: Inspect one CIC assignment
    question: What does a single CIC assignment contain?
  phrasing_ops: 3
  slug: teliax-cic-reference-data-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: Caller Name lookups and Robocall Mitigation scoring via TransUnion TruContact.
  name: Teliax CNAM API
  phrasing_intents:
  - id: cnamLookup
    intent: Look up a caller name by phone number
    question: How do I get the caller name for a phone number with just the number?
  - id: identityLookupGet
    intent: Look up CNAM and robocall risk for a call
    question: How do I get the caller name and robocall risk score for a call between two numbers?
  - id: identityLookupPost
    intent: Look up CNAM and robocall risk with call-validation data
    question: How do I send STIR/SHAKEN call-validation data along with a CNAM lookup?
  phrasing_ops: 3
  slug: teliax-cnam-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Account API from Teliax — 4 operation(s) for customer/account.
  name: Teliax Customer/Account API
  phrasing_intents:
  - id: getV1AccountCapacity
    intent: Get my account's capacity ceilings
    question: What are my per-class and per-direction channel and CPS limits?
  - id: getV1CustomersMeBalance
    intent: Get my prepaid balance
    question: How much prepaid credit is left on my account?
  - id: getV1CustomersMeUtilization
    intent: Get my capacity utilization
    question: How much of my capacity am I currently using?
  - id: getV1Scopes
    intent: List the scope catalog
    question: Which scopes exist in the platform registry?
  phrasing_ops: 4
  slug: teliax-customer-account-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Analytics API from Teliax — 5 operation(s) for customer/analytics.
  name: Teliax Customer/Analytics API
  phrasing_intents:
  - id: getV1CdrDetails
    intent: List call detail records
    question: How do I pull my call detail records for a date range?
  - id: getV1CdrExport
    intent: Export call detail records as CSV
    question: How do I download my call detail records as a CSV file?
  - id: getV1CdrExportJobsByJobId
    intent: Check a CDR export job
    question: Has my CDR export finished?
  - id: getV1CdrStatistics
    intent: Get call statistics for a date range
    question: What are my total call minutes and connect rates for last month?
  - id: getV1CdrTrends
    intent: Get call trend data for charts
    question: How have my call volumes trended day by day over the last quarter?
  phrasing_ops: 5
  slug: teliax-customer-analytics-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/ApiKeys API from Teliax — 4 operation(s) for customer/apikeys.
  name: Teliax Customer/Api Keys API
  phrasing_intents:
  - id: getV1CustomersByIdApiKeys
    intent: List a customer's API keys
    question: Which API keys does my customer have, and what scopes do they carry?
  - id: getV1CustomersByIdApiKeysAudit
    intent: Audit all API keys for a customer
    question: What has happened across every API key for my customer recently?
  - id: getV1CustomersByIdApiKeysByKeyId
    intent: Get one API key's metadata
    question: What scopes does a specific API key have?
  - id: getV1CustomersByIdApiKeysByKeyIdAudit
    intent: Show audit history for one API key
    question: What happened to one particular API key, such as when it was rotated or revoked?
  phrasing_ops: 4
  slug: teliax-customer-apikeys-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Billing API from Teliax — 7 operation(s) for customer/billing.
  name: Teliax Customer/Billing API
  phrasing_intents:
  - id: getV1BillingBalance
    intent: Check my current balance
    question: What is my current balance and credit limit?
  - id: getV1BillingLedger
    intent: List my per-SKU ledger entries
    question: How much have I spent on each SKU this period?
  - id: getV1BillingLedgerStatement
    intent: Get a per-SKU statement for a date range
    question: Can I get a rolled-up statement for a date range?
  - id: getV1Invoices
    intent: List my invoices
    question: Which invoices have I been billed?
  - id: getV1InvoicesById
    intent: Get an invoice in full
    question: Can I see the full details of an invoice?
  - id: getV1InvoicesByIdHtml
    intent: Render an invoice as HTML
    question: Can I get an invoice as a branded HTML document?
  - id: getV1InvoicesByIdPdf
    intent: Render an invoice as PDF
    question: Can I download an invoice as a PDF?
  phrasing_ops: 7
  slug: teliax-customer-billing-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Messaging API from Teliax — 25 operation(s) for customer/messaging.
  name: Teliax Customer/Messaging API
  phrasing_intents:
  - id: getV1Messages
    intent: List inbound and outbound messages
    question: Which text messages have I sent and received?
  - id: postV1Messages
    intent: Send an SMS from one of my numbers
    question: How do I send an SMS from a number assigned to my account?
  - id: getV1MessagesStats
    intent: Get message totals and per-campaign counts
    question: How many messages have I sent and failed overall?
  - id: getV1MessagesById
    intent: Get one message by UUID
    question: What is the status of a specific message I sent?
  - id: getV1MessagingBrands
    intent: List my registered 10DLC brands
    question: Which 10DLC brands are registered to my account?
  - id: postV1MessagingBrands
    intent: Register a new 10DLC brand
    question: How do I register a new 10DLC brand for my account?
  - id: postV1MessagingBrandsLink
    intent: Link an existing TCR brand to my account
    question: How do I link a brand already registered at TCR into my account?
  - id: getV1MessagingBrandsLookupByTcrBrandId
    intent: Look up a TCR brand by ID
    question: Can I read a 10DLC brand's details from TCR without it being registered in my account?
  phrasing_ops: 33
  slug: teliax-customer-messaging-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Network API from Teliax — 2 operation(s) for customer/network.
  name: Teliax Customer/Network API
  phrasing_intents:
  - id: getV1NetworkIngressIps
    intent: List SIP ingress servers
    question: Which SIP edge servers should I point my trunk at?
  - id: getV1NetworkVendorIps
    intent: List origination IPs
    question: Which IP addresses must I whitelist for SIP origination?
  phrasing_ops: 2
  slug: teliax-customer-network-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Numbers API from Teliax — 21 operation(s) for customer/numbers.
  name: Teliax Customer/Numbers API
  phrasing_intents:
  - id: numberOperationsRecent
    intent: List recent number operations
    question: What number operations have been run recently?
  - id: numberOperationsCapabilities
    intent: Read number operation capabilities
    question: Which number operations can I perform?
  - id: numberOperationsEditState
    intent: Read the edit state of a number operation
    question: What is the current edit state of a number operation?
  - id: numberOperationsInline
    intent: Apply a number operation inline
    question: How do I apply a number operation like a port or transfer in one step?
  - id: numberOperationsPreview
    intent: Preview a number operation
    question: Can I preview a number operation before applying it?
  - id: numberOperationsGet
    intent: Get the status of a number operation
    question: Has my number request finished, and what state is it in?
  - id: numberOperationsItems
    intent: List items of a number operation
    question: Which items did a number operation succeed or fail on?
  - id: numberOperationsResultsCSV
    intent: Download a number operation's results as CSV
    question: Can I download the results of a number operation as a CSV?
  phrasing_ops: 26
  slug: teliax-customer-numbers-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Porting API from Teliax — 30 operation(s) for customer/porting.
  name: Teliax Customer/Porting API
  phrasing_intents:
  - id: postV1PortingPreview
    intent: Preview portability for numbers
    question: Can I check whether a list of numbers can be ported before creating a request?
  - id: getV1PortingRequests
    intent: List port-in requests
    question: What port-in requests do I have open?
  - id: postV1PortingRequests
    intent: Create a port-in draft
    question: How do I start a port-in request for a desired due date?
  - id: getV1PortingRequestsById
    intent: Get a port-in request
    question: What is the status of one port-in request?
  - id: deleteV1PortingRequestsById
    intent: Delete a port-in draft
    question: Can I delete a port-in draft I haven't submitted yet?
  - id: postV1PortingRequestsByIdActionsByActionIdRespond
    intent: Respond to a managed port action
    question: How do I acknowledge a pending action in a port request?
  - id: postV1PortingRequestsByIdActivate
    intent: Activate ported numbers
    question: How do I activate numbers that have reached FOC?
  - id: putV1PortingRequestsByIdAutoActivation
    intent: Set auto-activation for a port
    question: Can a port-in request activate numbers automatically?
  phrasing_ops: 35
  slug: teliax-customer-porting-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Team API from Teliax — 9 operation(s) for customer/team.
  name: Teliax Customer/Team API
  phrasing_intents:
  - id: getV1CustomersByIdHubspotContacts
    intent: List HubSpot contacts for team invites
    question: Which HubSpot contacts can I suggest when inviting team members?
  - id: getV1CustomersByIdInvitations
    intent: List pending team invitations
    question: Who has been invited to my team but hasn't accepted yet?
  - id: deleteV1CustomersByIdInvitationsByInvitationId
    intent: Revoke a pending team invitation
    question: How do I cancel an invitation I sent to a team member?
  - id: getV1CustomersByIdMembers
    intent: List team members
    question: Who are the current members of my team?
  - id: deleteV1CustomersByIdMembersByUserId
    intent: Remove a team member
    question: How do I remove someone from my team?
  - id: putV1CustomersByIdMembersByUserIdRole
    intent: Assign a role to a team member
    question: How do I give a team member a specific role?
  - id: getV1CustomersByIdRoles
    intent: List roles in a customer account
    question: What roles exist in my customer account?
  - id: postV1CustomersByIdRoles
    intent: Create a custom role
    question: How do I create a custom role with its own scope set?
  phrasing_ops: 12
  slug: teliax-customer-team-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: The Customer/Trunks API from Teliax — 14 operation(s) for customer/trunks.
  name: Teliax Customer/Trunks API
  phrasing_intents:
  - id: getV1Trunks
    intent: List my SIP trunk groups
    question: Which SIP trunk groups do I own?
  - id: postV1Trunks
    intent: Create a SIP trunk group
    question: How do I create a new SIP trunk group?
  - id: getV1TrunksByTrunkId
    intent: Get one SIP trunk group
    question: What are the settings of one of my SIP trunk groups?
  - id: putV1TrunksByTrunkId
    intent: Update a SIP trunk group
    question: How do I rename a SIP trunk group or change its settings?
  - id: deleteV1TrunksByTrunkId
    intent: Delete a SIP trunk group
    question: How do I delete a SIP trunk group?
  - id: getV1TrunksByTrunkIdCascadePreview
    intent: Preview what a trunk deletion would cascade
    question: Before deleting a trunk, can I see how many source IPs and DNIS routes would be affected?
  - id: getV1TrunksByTrunkIdCredentials
    intent: List SIP credentials on a trunk
    question: Which SIP Digest credentials are set up on my trunk?
  - id: postV1TrunksByTrunkIdCredentials
    intent: Create SIP credentials on a trunk
    question: How do I create a SIP digest credential for my owned trunk?
  phrasing_ops: 24
  slug: teliax-customer-trunks-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: Do Not Originate checks — determine whether a phone number is flagged as one that should never appear as a caller ID.
  name: Teliax DNO API
  phrasing_intents:
  - id: dnoCheck
    intent: Check if a number is Do Not Originate
    question: Is this phone number on the Do Not Originate list?
  phrasing_ops: 1
  slug: teliax-dno-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Geographic inventory visualization data
  name: Teliax Inventory Map API
  phrasing_intents:
  - id: getMapData
    intent: Get inventory map data by region
    question: How much inventory is available in each state or LATA?
  - id: getAvailableStates
    intent: List states with inventory
    question: Which states have inventory available?
  - id: getAvailableRateCenters
    intent: List rate centers with inventory
    question: Which rate centers have inventory in a given state?
  - id: getAvailableLatas
    intent: List LATAs with inventory
    question: Which LATAs have inventory available?
  phrasing_ops: 4
  slug: teliax-inventory-map-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Generate and download inventory reports
  name: Teliax Inventory Reports API
  phrasing_intents:
  - id: generateNrufReport
    intent: Generate an NRUF report for a SPID
    question: Can I get an FCC Form 502 (NRUF) XLSX for a service provider?
  phrasing_ops: 1
  slug: teliax-inventory-reports-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Operator-facing job run lifecycle (sync history, attempts, warnings)
  name: Teliax Job Runs API
  phrasing_intents:
  - id: acknowledge
    intent: Acknowledge a job run's warnings or failure
    question: How do I acknowledge a job run that failed or has warnings?
  - id: list
    intent: List job runs
    question: Which job runs have failed or warned for my customer?
  phrasing_ops: 2
  slug: teliax-job-runs-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: LERG telecom routing data — table metadata, NPA-NXX lookups, switch data, tandem relationships, and complex cross-table queries.
  name: Teliax LERG API
  phrasing_intents:
  - id: listTables
    intent: List all LERG tables
    question: Which LERG tables are available for querying?
  - id: getTableInfo
    intent: Get LERG table metadata
    question: What fields and record count does a particular LERG table have?
  - id: getTableSchema
    intent: Get LERG table field definitions
    question: What data types and nullability do the fields of a LERG table have?
  - id: queryLerg6Fast
    intent: Fast LERG 6 lookups by NPA and NXX
    question: How do I look up LERG 6 data for a specific area code and exchange in under a microsecond?
  - id: queryTable
    intent: Query any LERG table with filters
    question: How do I filter records in a LERG table and pick which fields to return?
  - id: complexQuery
    intent: Run complex LERG queries with joins
    question: How do I run a LERG query with joins across tables?
  - id: queryTandem
    intent: Find tandem switch relationships
    question: Which carrier and switch route through a given tandem switch?
  phrasing_ops: 7
  slug: teliax-lerg-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: GraphQL interface for flexible LERG data queries with field selection, filtering, pagination, nested relationships, and dynamic joins.
  name: Teliax LERG GraphQL API
  phrasing_intents:
  - id: graphqlPlayground
    intent: Open the LERG GraphiQL playground
    question: How do I explore the LERG GraphQL schema interactively?
  - id: graphqlQuery
    intent: Run an LERG GraphQL query
    question: How do I look up a carrier's LERG record by its name?
  phrasing_ops: 2
  slug: teliax-lerg-graphql-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: Local Routing Number lookups — resolve a phone number to the switch that currently serves it, with porting metadata.
  name: Teliax LRN API
  phrasing_intents:
  - id: lrnLookupByPath
    intent: Look up the LRN for a phone number
    question: How do I find the LRN for a ported US number?
  phrasing_ops: 1
  slug: teliax-lrn-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: LSMS database queries — relationship lookups across phone numbers, LRNs, SPIDs, and service providers via REST or GraphQL.
  name: Teliax LSMS API
  phrasing_intents:
  - id: lsmsListPhoneNumbers
    intent: List phone numbers by LRN or SPID
    question: Which phone numbers are served by a given LRN?
  - id: lsmsListSpids
    intent: List SPIDs by LRN or phone number
    question: What SPIDs are tied to a given LRN?
  - id: lsmsListLrns
    intent: List LRNs by SPID or phone number
    question: Which LRNs belong to a given SPID?
  - id: lsmsGraphql
    intent: Query LSMS data with GraphQL
    question: Can I look up a phone number's subscription version with GraphQL?
  phrasing_ops: 4
  slug: teliax-lsms-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Customer-safe TNIQ-managed carrier and NPAC processing
  name: Teliax Managed Port Processing API
  phrasing_intents:
  - id: get_1
    intent: Poll a port project's managed processing state
    question: What is the current state of my port project's managed processing?
  - id: submit
    intent: Submit a port project for managed processing
    question: How do I hand a completed port project over to TNIQ for carrier routing?
  - id: satisfy
    intent: Answer an open managed processing action
    question: How do I respond to a customer action that needs satisfying in a port project?
  phrasing_ops: 3
  slug: teliax-managed-port-processing-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: 10DLC brand registration and management
  name: Teliax Messaging Brands API
  phrasing_intents:
  - id: getBrand
    intent: Get a 10DLC brand
    question: What details are on file for a 10DLC brand I registered?
  - id: updateBrand
    intent: Update a 10DLC brand
    question: How do I change the legal name or vertical on a brand?
  - id: deleteBrand
    intent: Delete a 10DLC brand
    question: Can I delete a brand that still has campaigns?
  - id: revet
    intent: Resubmit a brand for verification
    question: How do I resubmit a brand for verification after changes?
  - id: bindBrandApplication
    intent: Bind a consumer application to a brand
    question: Can I attach a consumer application to an existing brand without resubmitting to TCR?
  - id: listBrands
    intent: List 10DLC brands
    question: Which 10DLC brands belong to my customer?
  - id: createBrand
    intent: Register a new 10DLC brand
    question: How do I register a new brand with the Campaign Registry?
  - id: submitVetting
    intent: Request external vetting for a brand
    question: How do I ask an external vet to review my brand?
  phrasing_ops: 20
  slug: teliax-messaging-brands-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: 10DLC campaign management and phone number assignment
  name: Teliax Messaging Campaigns API
  phrasing_intents:
  - id: getCampaign
    intent: Get a messaging campaign
    question: What is the status of a messaging campaign I registered?
  - id: updateCampaign
    intent: Update a messaging campaign
    question: How do I change the message flow of an existing campaign?
  - id: resubmitCampaign
    intent: Resubmit a messaging campaign to MNOs
    question: How do I resend a campaign to the mobile network operators after fixing it?
  - id: bindCampaignApplication
    intent: Bind a consumer application to a campaign
    question: How do I associate a consumer application with an existing campaign?
  - id: backfillCnpRegistration
    intent: Register existing campaigns with the customer's CNP
    question: How do I register all my existing campaigns with the customer's connectivity partner?
  - id: listCampaigns
    intent: List messaging campaigns
    question: Which messaging campaigns do I have registered?
  - id: createCampaign
    intent: Register a new messaging campaign
    question: How do I register a new 10DLC campaign with TCR?
  - id: transferCampaign
    intent: Transfer a campaign to another customer
    question: How do I re-home a campaign to a different customer?
  phrasing_ops: 24
  slug: teliax-messaging-campaigns-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: 'TCR reference data: use cases, verticals, entity types'
  name: Teliax Messaging Enums API
  phrasing_intents:
  - id: getVerticals
    intent: List TCR brand verticals
    question: Which verticals can I send messaging campaigns to?
  - id: getUseCases
    intent: List TCR campaign use cases
    question: What use cases can I send messaging campaigns for?
  - id: getMnos
    intent: List mobile network operators
    question: Which mobile network operators can I send messages to?
  - id: getEntityTypes
    intent: List TCR brand entity types
    question: What entity types can I use for messaging?
  - id: listCnps
    intent: List connectivity partners
    question: Which connectivity partners are available for messaging?
  phrasing_ops: 5
  slug: teliax-messaging-enums-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Per-SPID NNID hold policy, collision-safe backfill, and overwrite findings (#245)
  name: Teliax Messaging NNID Hold API
  phrasing_intents:
  - id: setPolicy
    intent: Enable or disable NNID hold for a SPID
    question: How do I turn on NNID hold for a service provider ID?
  - id: reclaim
    intent: Return numbers to the SPID's hold NNID
    question: How do I push numbers back to my SPID's hold number?
  - id: commitBackfill
    intent: Push eligible numbers to the hold NNID
    question: How do I finalize a backfill of numbers to the hold NNID?
  - id: previewBackfill
    intent: Preview numbers a backfill would touch
    question: Which numbers would a backfill touch for my SPID?
  - id: resolveFinding
    intent: Mark an NNID overwrite finding as resolved
    question: How do I close an NNID overwrite finding after review?
  - id: listPolicies
    intent: List NNID hold policies
    question: Which SPIDs have NNID hold enabled?
  - id: listFindings
    intent: List NNID overwrite findings
    question: Which numbers are currently in NNID overwrite findings?
  phrasing_ops: 7
  slug: teliax-messaging-nnid-hold-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: 'nnSR overwrite-request approval queue: list, approve, reject, LOA attach (#245 W3)'
  name: Teliax Messaging NNID Overwrite Requests API
  phrasing_intents:
  - id: reject
    intent: Reject an NNID overwrite request
    question: How do I decline a number ownership overwrite request?
  - id: uploadLoa_1
    intent: Upload a letter of authorization for an NNID request
    question: How do I attach a signed LOA to a pending number ownership request?
  - id: approve
    intent: Approve an NNID overwrite request
    question: How do I approve a number ownership overwrite request?
  - id: list_5
    intent: List NNID overwrite requests
    question: Which number ownership overwrite requests are still pending?
  phrasing_ops: 4
  slug: teliax-messaging-nnid-overwrite-requests-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: NetNumber ID management for SMS provisioning
  name: Teliax Messaging NNIDs API
  phrasing_intents:
  - id: getNnid
    intent: Get an NNID
    question: How do I look up one NNID for a customer?
  - id: updateNnid
    intent: Update an NNID
    question: How do I change the description or carrier code of an NNID?
  - id: deleteNnid
    intent: Delete an NNID
    question: How do I remove an NNID from a customer?
  - id: listNnids
    intent: List a customer's NNIDs
    question: Which NNIDs does a customer have?
  - id: createNnid
    intent: Add an NNID for a customer
    question: How do I add a new NNID for a customer?
  phrasing_ops: 5
  slug: teliax-messaging-nnids-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Assign or remove NNIDs on phone numbers (nnSR push)
  name: Teliax Messaging Number NNID API
  phrasing_intents:
  - id: assign
    intent: Assign an NNID to phone numbers
    question: How do I link an NNID to a set of phone numbers?
  - id: remove
    intent: Remove an NNID from phone numbers
    question: How do I unlink an NNID from phone numbers?
  - id: getPush
    intent: Check an NNID push status
    question: Did my NNID assignment push go through?
  phrasing_ops: 3
  slug: teliax-messaging-number-nnid-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Search and query number inventory
  name: Teliax Number Inventory API
  phrasing_intents:
  - id: updatePortOutPin
    intent: Set or clear a port-out PIN
    question: How do I protect a number from being ported out by setting a PIN?
  - id: updateMetadata
    intent: Update metadata on a number
    question: Can I attach custom metadata to an assigned number?
  - id: updateMetadataById
    intent: Update metadata on a number by record ID
    question: Can I update a number's metadata using its record ID instead of its number?
  - id: snapbackEligibility
    intent: Check if a ported-out number can snap back
    question: Can a number I ported out recently be snapped back in?
  - id: initiateSnapback
    intent: Start a snapback project for a number
    question: How do I queue a recently ported-out number for snapback?
  - id: reserveNumber
    intent: Reserve a number for an application
    question: How do I reserve a number for my application?
  - id: releaseNumber
    intent: Release a number back to the pool
    question: How do I release a number back into the available pool?
  - id: reassignNumber
    intent: Reassign a number to another application
    question: Can I transfer a number from one application to another in one transaction?
  phrasing_ops: 21
  slug: teliax-number-inventory-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Three-phase inventory audit operations
  name: Teliax Number Inventory Audit API
  phrasing_intents:
  - id: rejectAudit
    intent: Discard a staging inventory audit
    question: How do I throw away the staging data of an inventory audit?
  - id: commitAudit
    intent: Commit staging inventory audit to live
    question: How do I make staging inventory changes live?
  - id: startAudit
    intent: Start an inventory audit for a SPID
    question: How do I audit the inventory of a SPID against staging?
  - id: getAuditStatus
    intent: Check an inventory audit's status
    question: Has my inventory audit finished yet?
  - id: cancelAudit
    intent: Cancel a running inventory audit
    question: How do I stop an inventory audit that is still running?
  - id: getDiffSummary
    intent: Summarize staging vs live inventory changes
    question: What changed between staging and live inventory?
  - id: downloadDiffReport
    intent: Download the inventory audit diff report
    question: Can I download the full Excel report of an audit's changes?
  - id: getAuditHistory
    intent: List recent inventory audits for a SPID
    question: What inventory audits have been run for my SPID recently?
  phrasing_ops: 8
  slug: teliax-number-inventory-audit-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Query-based inventory search with powerful filter language
  name: Teliax Number Inventory Query API
  phrasing_intents:
  - id: queryInventory
    intent: Query the number inventory
    question: How do I search the inventory of phone numbers?
  - id: validateQuery
    intent: Validate an inventory query
    question: Can I check my inventory query syntax without running it?
  - id: exportInventoryToCsv
    intent: Export inventory results as CSV
    question: How do I download inventory results as a CSV file?
  - id: aggregateInventory
    intent: Count inventory numbers by dimension
    question: How many inventory numbers do I have in each location?
  phrasing_ops: 4
  slug: teliax-number-inventory-query-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Port-out release project management for NPAC releases
  name: Teliax Port-Out Release API
  phrasing_intents:
  - id: updateDetail
    intent: Update subscriber data for a TN in a port-out release
    question: How do I fix the subscriber address on a number I'm releasing to NPAC?
  - id: getProjects_1
    intent: List port-out release projects
    question: Which port-out release projects exist for my customer?
  - id: createProject_2
    intent: Create a port-out release project
    question: How do I create a new project to release losing numbers to NPAC?
  - id: submitProject_1
    intent: Submit a port-out release project to NPAC
    question: How do I submit all the numbers in a port-out release project to NPAC?
  - id: retryFailedTns
    intent: Retry failed numbers in a port-out release
    question: How do I retry the numbers in a port-out release that failed?
  - id: lookupTns
    intent: Look up TNs for a port-out release
    question: How do I get SPID and subscriber data for numbers I want to release?
  - id: getProject_2
    intent: Get a port-out release project
    question: What are the details of one port-out release project?
  - id: getProjectDetails_2
    intent: List the numbers in a port-out release project
    question: Which numbers are in a given port-out release project?
  phrasing_ops: 8
  slug: teliax-port-out-release-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Supporting documents (LOA/BILL/CSR/OTHER) for LNP port-in projects
  name: Teliax Port Project Documents API
  phrasing_intents:
  - id: upload
    intent: Upload a supporting document to a port-in project
    question: How do I upload a utility bill or ID to a port-in project?
  - id: list_4
    intent: List documents for a port-in project
    question: What documents have been uploaded to a port-in project?
  - id: download
    intent: Download a port-in project document
    question: How do I download a supporting document for a port-in project?
  - id: delete_1
    intent: Delete a document from a port-in project
    question: How do I remove a supporting document from a port-in project?
  phrasing_ops: 4
  slug: teliax-port-project-documents-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: The port-protection-rule-controller API from Teliax — 3 operation(s) for port-protection-rule-controller.
  name: Teliax Port Protection Rule Controller API
  phrasing_intents:
  - id: get
    intent: Get a port protection rule
    question: What action and hold period does a port protection rule have?
  - id: update
    intent: Update a port protection rule
    question: How do I change the action on a port protection rule?
  - id: delete
    intent: Delete a port protection rule
    question: How do I remove a port protection rule?
  - id: list_2
    intent: List port protection rules
    question: Which port protection rules are in effect for my account?
  - id: create
    intent: Create a port protection rule
    question: How do I block calls to a number with a port protection rule?
  - id: effective
    intent: See the effective port protection rule for a number
    question: What port protection rule is actually in effect for a number?
  phrasing_ops: 6
  slug: teliax-port-protection-rule-controller-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Queue async reports that are emailed to the requesting user as CSV/XLSX attachments.
  name: Teliax Reports API
  phrasing_intents:
  - id: listMyJobs
    intent: List my report jobs
    question: Which report jobs have I queued recently?
  - id: queueJob
    intent: Queue a report job
    question: How do I get a report emailed to me when it's ready?
  - id: getJob
    intent: Check a report job's status
    question: Has my queued report finished generating?
  phrasing_ops: 3
  slug: teliax-reports-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Resp Org Change workflow management
  name: Teliax ROC API
  phrasing_intents:
  - id: removeTfns
    intent: Remove TFNs from an open ROC transaction
    question: How do I take a TFN off an ROC request that's still open?
  - id: cancelRoc
    intent: Cancel an ROC request
    question: How do I cancel an ROC request before Somos processes it?
  - id: processInboundRoc
    intent: Approve or deny an inbound ROC per TFN
    question: How do I approve or deny an inbound ROC request from Somos?
  - id: checkoutInboundRoc
    intent: Check inbound ROC into a project
    question: Is inbound ROC for a project checked in before it can be processed?
  - id: checkinInboundRoc
    intent: Check an inbound ROC back in
    question: How do I check an inbound ROC back in?
  - id: handleWebhook
    intent: Receive ROC status change push notifications
    question: How does my system get notified when an inbound ROC status changes?
  - id: syncFromSomos
    intent: Sync ROC requests from Somos
    question: How do I pull ROC requests from Somos into my system?
  - id: listProjects
    intent: List ROC projects
    question: Which ROC requests have I created?
  phrasing_ops: 20
  slug: teliax-roc-api
- baseURL: https://api.telique.ringer.tel
  baseurl_source: declared
  description: Toll-free number routing — CIC lookups, ROR lookups, and CPR inspection.
  name: Teliax Route Link API
  phrasing_intents:
  - id: lookupCic
    intent: Look up the carrier code for a toll-free call
    question: Which carrier will a toll-free call from a given ANI and LATA be routed to?
  - id: lookupCicRor
    intent: Look up CIC and responsible organization
    question: What carrier and responsible organization serve a toll-free 800 number?
  - id: lookupRor
    intent: Look up the responsible organization for a toll-free number
    question: Which organization is responsible for a toll-free number?
  - id: lookupTfnsByRor
    intent: List toll-free numbers assigned to an organization
    question: Which toll-free numbers belong to a responsible organization?
  - id: lookupCprsByRor
    intent: List template CPRs assigned to an organization
    question: Which template CRN identifiers have CPRs assigned to an organization?
  - id: dumpCpr
    intent: Dump the CPR decision tree for a toll-free number
    question: What does the decision tree look like for a toll-free number?
  phrasing_ops: 6
  slug: teliax-routelink-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Service Order Administration endpoints for Local Number Portability
  name: Teliax SOA Operations API
  phrasing_intents:
  - id: release
    intent: Release a number from a port request
    question: How do I release a number from a port request I already filed?
  - id: removeLrn
    intent: Remove an existing LRN
    question: How do I remove an LRN that's no longer in use?
  - id: createLrn
    intent: Create a new LRN
    question: How do I create a new Local Routing Number?
  - id: intraSp
    intent: Transfer a number within the same SP
    question: Can I update a number's LRN without a full port order?
  - id: acknowledgeEvent
    intent: Acknowledge an SOA event
    question: How do I acknowledge an SOA event I received?
  - id: disconnect
    intent: Disconnect a number from service
    question: How do I disconnect a number from service?
  - id: create_1
    intent: Create a port request (deprecated)
    question: Is the old port request endpoint still supported?
  - id: removeConflict
    intent: Remove a number from conflict status
    question: How do I take a number out of conflict status?
  phrasing_ops: 16
  slug: teliax-soa-operations-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: TCR webhook event receiver and event history
  name: Teliax TCR Webhooks API
  phrasing_intents:
  - id: sendMockWebhook
    intent: Trigger a mock webhook
    question: How do I test my webhook endpoint against TCR?
  - id: listSubscriptions
    intent: List webhook subscriptions
    question: Which URLs are my TCR webhook subscriptions registered to?
  - id: listEventTypes
    intent: List available webhook event types
    question: What webhook event types can TCR send?
  - id: getCampaignEvents
    intent: List a campaign's webhook events
    question: Which webhook events has TCR sent for a campaign?
  - id: getBrandEvents
    intent: List a brand's webhook events
    question: Which webhook events has TCR sent for a brand?
  phrasing_ops: 5
  slug: teliax-tcr-webhooks-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Authenticated read-only CIC, NNID, Resp Org, and NPAC SPID reference directories
  name: Teliax Telecom Reference Data API
  phrasing_intents:
  - id: resolveSpids
    intent: Resolve SPIDs to NPAC identities
    question: How do I turn a list of SPIDs into NPAC registration identities?
  - id: resolveRespOrgs
    intent: Resolve Resp Org IDs to directory identities
    question: How do I resolve a batch of Resp Org IDs to directory identities?
  - id: resolveNnids
    intent: Resolve NNIDs to GCMR identities
    question: How do I resolve NNIDs to GCMR directory identities?
  - id: spids
    intent: Search published SPID registration identities
    question: Which SPIDs are registered in NPAC for a given region?
  - id: spid
    intent: Inspect one SPID registration identity
    question: What contacts are published for a SPID?
  - id: respOrgs
    intent: Search published Resp Org identities
    question: Which Resp Org identities are published for a given entity?
  - id: respOrg
    intent: Inspect one Resp Org identity
    question: What address and contacts are published for a Resp Org?
  - id: nnids
    intent: Search the GCMR directory
    question: Which NNIDs are published in the GCMR directory?
  phrasing_ops: 9
  slug: teliax-telecom-reference-data-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Toll-free number management via Somos TFN Registry
  name: Teliax Toll Free API
  phrasing_intents:
  - id: listTemplates
    intent: List CPR templates for a RespOrg
    question: Which toll-free templates are available for my RespOrg?
  - id: updateTemplate
    intent: Update an existing CPR template
    question: How do I change the carrier or effective date on a CPR template I already have?
  - id: createTemplate
    intent: Create a new CPR template
    question: How do I create a new toll-free template for a RespOrg?
  - id: unlockTemplate
    intent: Unlock a template after editing
    question: How do I unlock a CPR template so I can edit it again?
  - id: lockTemplate
    intent: Lock a template for editing
    question: How do I lock a CPR template so no one else edits it?
  - id: queryNumbers
    intent: Check toll-free number status
    question: What is the status of my toll-free numbers in the registry?
  - id: disconnectTemplate
    intent: Disconnect a CPR template
    question: How do I disconnect a toll-free template from Somos?
  - id: listDrafts
    intent: List template drafts
    question: Which template drafts do I have saved?
  phrasing_ops: 36
  slug: teliax-toll-free-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: Toll-free number inventory synchronization
  name: Teliax Toll-Free Sync API
  phrasing_intents:
  - id: rejectSync
    intent: Discard staged toll-free sync results
    question: How do I throw away a toll-free inventory sync I staged but don't want to apply?
  - id: commitSync
    intent: Apply a staged toll-free sync to live inventory
    question: How do I make the staged toll-free inventory changes live?
  - id: startSync
    intent: Start a toll-free inventory sync
    question: How do I kick off a background sync of my toll-free inventory?
  - id: getSyncStatus
    intent: Check a toll-free sync's progress
    question: Is my toll-free inventory sync still running or has it finished?
  - id: cancelSync
    intent: Cancel a running toll-free sync
    question: How do I stop a toll-free inventory sync that's still running?
  - id: getDiff
    intent: Summarize toll-free sync changes
    question: What changed between my live toll-free inventory and the staged sync results?
  - id: downloadDiff
    intent: Download a toll-free sync diff as Excel
    question: Can I download the toll-free sync results as an Excel workbook?
  - id: getSyncHistory
    intent: List recent toll-free sync jobs
    question: What toll-free inventory syncs have I run recently?
  phrasing_ops: 8
  slug: teliax-toll-free-sync-api
- baseURL: https://api.tniq.ringer.tel
  baseurl_source: contract
  description: The trans-union-cnam-controller API from Teliax — 3 operation(s) for trans-union-cnam-controller.
  name: Teliax Trans Union Cnam Controller API
  phrasing_intents:
  - id: activateCnam
    intent: Activate caller name for a number
    question: How do I make a number show its caller name on incoming calls?
  - id: queryCnam
    intent: Look up the caller name shown for a number
    question: What name does CNAM currently show for a given number?
  - id: deactivateCnam
    intent: Deactivate caller name for a number
    question: How do I stop a number from showing its caller name?
  phrasing_ops: 3
  slug: teliax-trans-union-cnam-controller-api
artifact_total: 142
common:
- group: other
  href: https://artifacts.apis.io/teliax/capabilities/teliax-capability-edges.yml
  title: Teliax Business Capability Map
  type: CapabilityMap
  url: capabilities/teliax-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/teliax/agentic-access/teliax-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teliax-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/teliax/rate-limits/teliax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teliax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teliax/plans/teliax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teliax-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teliax/rules/teliax-rules.yml
  title: ''
  type: Spectral
  url: rules/teliax-rules.yml
- group: design
  href: https://artifacts.apis.io/teliax/rules/teliax-ringer-oapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/teliax-ringer-oapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/teliax/json-ld/teliax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teliax-context.jsonld
- group: agent
  href: https://artifacts.apis.io/teliax/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/teliax/conventions/teliax-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/teliax-conventions.yml
- group: design
  href: https://artifacts.apis.io/teliax/conventions/teliax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teliax-conventions.yml
- group: auth
  href: https://artifacts.apis.io/teliax/scopes/teliax-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/teliax-scopes.yml
- group: operate
  href: https://artifacts.apis.io/teliax/lifecycle/teliax-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/teliax-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/teliax/lifecycle/teliax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teliax-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/teliax/errors/teliax-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teliax-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teliax/conformance/teliax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teliax-conformance.yml
- group: other
  href: https://artifacts.apis.io/teliax/overlays/teliax-telique-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/teliax-telique-overlay.yaml
- group: build
  href: https://artifacts.apis.io/teliax/mcp/teliax-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/teliax-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/teliax/mcp/teliax-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teliax-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teliax/well-known/teliax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teliax-well-known.yml
- group: other
  href: https://artifacts.apis.io/teliax/hosts/teliax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teliax-hosts.yml
- group: other
  href: https://artifacts.apis.io/teliax/vendors/teliax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teliax-vendors.yml
- group: build
  href: https://artifacts.apis.io/teliax/packages/teliax-packages.yml
  title: ''
  type: SDKs
  url: packages/teliax-packages.yml
- group: build
  href: https://artifacts.apis.io/teliax/packages/teliax-packages.yml
  title: ''
  type: Packages
  url: packages/teliax-packages.yml
- group: auth
  href: https://artifacts.apis.io/teliax/authentication/teliax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teliax-authentication.yml
- group: auth
  href: https://artifacts.apis.io/teliax/security/teliax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teliax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teliax.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/teliax/ringer-oapi/blob/5ba0143e6b8246571905b37f17b8719a6e8ceaf2/.spectral.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ringer.tel/
- group: company
  title: ''
  type: Blog
  url: https://ringer.tel/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ringer.tel/ringer-business/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.teliax.com/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ringer.tel/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ringer.tel/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teliax
- group: commercial
  href: https://artifacts.apis.io/teliax/terms/teliax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teliax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teliax/privacy/teliax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teliax-privacy-policy.yml
created: '2026-10-09'
description: 'Teliax is a wholesale and carrier-grade telecommunications provider that now operates as Ringer Network Solutions: www.teliax.com redirects to ringer.tel, whose homepage lists ''Ringer Network Solutions (formerly Teliax) - Wholesale and carrier-grade services'' alongside Ringer Business (formerly Leap Telecom) and Ringer Mobile. Products include SIP trunking, wholesale voice, toll-free services, access homing tandem, hosted PBX, MS Teams integration, private-label CPaaS and TeliQue telecom data services, with developer documentation for Ringer APIs (TeliQue, TNIQ, WARP) at docs.ringer.tel and the ringer-oapi repository in the Teliax Inc. GitHub organization.'
finops:
- has_sources: true
  method: derived
  name: Teliax Finops
  primary_unit: ''
  service_category: ''
  slug: teliax-finops
  template: true
image: https://ringer.tel/hs-fs/hubfs/Ringer_Primary-Color.png
json_schemas:
- name: AutoActivationSettingsResponse
  property_count: 9
  slug: teliax-auto-activation-settings-response
- name: BulkOperationResponse
  property_count: 16
  slug: teliax-bulk-operation-response
- name: CarrierEmailDto
  property_count: 17
  slug: teliax-carrier-email-dto
- name: CarrierEmailPrefillResponse
  property_count: 2
  slug: teliax-carrier-email-prefill-response
- name: CarrierEmailSendRequest
  property_count: 8
  slug: teliax-carrier-email-send-request
- name: CicDirectoryDetailDto
  property_count: 17
  slug: teliax-cic-directory-detail-dto
- name: CicResolveRequest
  property_count: 1
  slug: teliax-cic-resolve-request
- name: CicResolveResponse
  property_count: 2
  slug: teliax-cic-resolve-response
- name: ComplexQueryRequest
  property_count: 6
  slug: teliax-complex-query-request
- name: CprDumpResponse
  property_count: 6
  slug: teliax-cpr-dump-response
- name: CreateBulkOperationRequest
  property_count: 4
  slug: teliax-create-bulk-operation-request
- name: DnoLookupResponse
  property_count: 7
  slug: teliax-dno-lookup-response
- name: FailedJobResponse
  property_count: 5
  slug: teliax-failed-job-response
- name: github_com_ringer-warp_api-gateway_internal_models.APIKeyAudit
  property_count: 13
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-apikey-audit
- name: github_com_ringer-warp_api-gateway_internal_models.APIKey
  property_count: 16
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-apikey
- name: github_com_ringer-warp_api-gateway_internal_models.APIResponse
  property_count: 4
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-apiresponse
- name: github_com_ringer-warp_api-gateway_internal_models.Assignment
  property_count: 30
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-assignment
- name: github_com_ringer-warp_api-gateway_internal_models.AssignmentWithUsages
  property_count: 32
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-assignment-with-usages
- name: github_com_ringer-warp_api-gateway_internal_models.Balance
  property_count: 6
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-balance
- name: github_com_ringer-warp_api-gateway_internal_models.CallStatistics
  property_count: 17
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-call-statistics
- name: github_com_ringer-warp_api-gateway_internal_models.CDRCursorPage
  property_count: 4
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-cdrcursor-page
- name: github_com_ringer-warp_api-gateway_internal_models.CDRExportJobRef
  property_count: 2
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-cdrexport-job-ref
- name: github_com_ringer-warp_api-gateway_internal_models.CDRExportJobStatus
  property_count: 5
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-cdrexport-job-status
- name: github_com_ringer-warp_api-gateway_internal_models.LedgerStatement
  property_count: 5
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-ledger-statement
- name: github_com_ringer-warp_api-gateway_internal_models.RoleListItem
  property_count: 11
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-role-list-item
- name: github_com_ringer-warp_api-gateway_internal_models.RoleWithScopes
  property_count: 10
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-role-with-scopes
- name: github_com_ringer-warp_api-gateway_internal_models.TrendDataPoint
  property_count: 9
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-trend-data-point
- name: github_com_ringer-warp_api-gateway_internal_models.TrunkGroup
  property_count: 22
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-trunk-group
- name: github_com_ringer-warp_api-gateway_internal_models.TrunkGroupWithIPs
  property_count: 23
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-trunk-group-with-ips
- name: github_com_ringer-warp_api-gateway_internal_models.UseCaseInfo
  property_count: 5
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-use-case-info
- name: github_com_ringer-warp_api-gateway_internal_models.VendorOriginationIPsResponse
  property_count: 3
  slug: teliax-github-com-ringer-warp-api-gateway-internal-models-vendor-origination-ips-response
- name: github_com_ringer-warp_api-gateway_internal_networkinfo.IngressInfo
  property_count: 4
  slug: teliax-github-com-ringer-warp-api-gateway-internal-networkinfo-ingress-info
- name: github_com_ringer-warp_api-gateway_internal_repository.InvoiceDetail
  property_count: 18
  slug: teliax-github-com-ringer-warp-api-gateway-internal-repository-invoice-detail
- name: github_com_ringer-warp_api-gateway_internal_repository.InvoiceListItem
  property_count: 10
  slug: teliax-github-com-ringer-warp-api-gateway-internal-repository-invoice-list-item
- name: github_com_ringer-warp_api-gateway_internal_repository.MemberEntry
  property_count: 8
  slug: teliax-github-com-ringer-warp-api-gateway-internal-repository-member-entry
- name: github_com_ringer-warp_api-gateway_internal_repository.Message
  property_count: 14
  slug: teliax-github-com-ringer-warp-api-gateway-internal-repository-message
- name: github_com_ringer-warp_api-gateway_internal_repository.MessageStats
  property_count: 6
  slug: teliax-github-com-ringer-warp-api-gateway-internal-repository-message-stats
- name: github_com_ringer-warp_api-gateway_internal_repository.MessagingNumber
  property_count: 8
  slug: teliax-github-com-ringer-warp-api-gateway-internal-repository-messaging-number
- name: github_com_ringer-warp_api-gateway_internal_repository.PortRequest
  property_count: 12
  slug: teliax-github-com-ringer-warp-api-gateway-internal-repository-port-request
- name: github_com_ringer-warp_api-gateway_internal_tniq.ProjectStatistics
  property_count: 13
  slug: teliax-github-com-ringer-warp-api-gateway-internal-tniq-project-statistics
- name: IdentityRequest
  property_count: 8
  slug: teliax-identity-request
- name: internal_handlers.AccountCapacityResponse
  property_count: 24
  slug: teliax-internal-handlers-account-capacity-response
- name: internal_handlers.APIKeyWithScopesResponse
  property_count: 2
  slug: teliax-internal-handlers-apikey-with-scopes-response
- name: internal_handlers.balancePayload
  property_count: 3
  slug: teliax-internal-handlers-balance-payload
- name: internal_handlers.BulkAssignRequest
  property_count: 12
  slug: teliax-internal-handlers-bulk-assign-request
- name: internal_handlers.createMessageRequest
  property_count: 4
  slug: teliax-internal-handlers-create-message-request
- name: internal_handlers.createRoleRequest
  property_count: 4
  slug: teliax-internal-handlers-create-role-request
- name: internal_handlers.InvitationSummary
  property_count: 11
  slug: teliax-internal-handlers-invitation-summary
- name: internal_handlers.loaRequest
  property_count: 4
  slug: teliax-internal-handlers-loa-request
- name: internal_handlers.ManagedPortResponse
  property_count: 9
  slug: teliax-internal-handlers-managed-port-response
- name: internal_handlers.PortingDetailResponse
  property_count: 6
  slug: teliax-internal-handlers-porting-detail-response
- name: internal_handlers.PortingGroupDetailsRequest
  property_count: 7
  slug: teliax-internal-handlers-porting-group-details-request
- name: internal_handlers.scopeCategoryDTO
  property_count: 2
  slug: teliax-internal-handlers-scope-category-dto
- name: internal_handlers.TrunkUpdateResult
  property_count: 23
  slug: teliax-internal-handlers-trunk-update-result
- name: internal_handlers.utilizationPayload
  property_count: 10
  slug: teliax-internal-handlers-utilization-payload
- name: InventoryMapRequestDto
  property_count: 10
  slug: teliax-inventory-map-request-dto
- name: JobResponse
  property_count: 5
  slug: teliax-job-response
- name: JobRunAckResponse
  property_count: 4
  slug: teliax-job-run-ack-response
- name: JobRunDto
  property_count: 16
  slug: teliax-job-run-dto
- name: JobStatsResponse
  property_count: 10
  slug: teliax-job-stats-response
- name: LrnListResponse
  property_count: 3
  slug: teliax-lrn-list-response
- name: LrnLookupResponse
  property_count: 5
  slug: teliax-lrn-lookup-response
- name: LsrPreviewRequest
  property_count: 2
  slug: teliax-lsr-preview-request
- name: LsrPreviewResponse
  property_count: 2
  slug: teliax-lsr-preview-response
- name: PageBulkOperationItemResponse
  property_count: 11
  slug: teliax-page-bulk-operation-item-response
- name: PageBulkOperationResponse
  property_count: 11
  slug: teliax-page-bulk-operation-response
- name: PageCicDirectorySummaryDto
  property_count: 11
  slug: teliax-page-cic-directory-summary-dto
- name: PhoneNumberListResponse
  property_count: 3
  slug: teliax-phone-number-list-response
- name: PortProjectDetailResponse
  property_count: 45
  slug: teliax-port-project-detail-response
- name: PortProjectDetail
  property_count: 78
  slug: teliax-port-project-detail
- name: PortProjectResponse
  property_count: 51
  slug: teliax-port-project-response
- name: ProjectJobStatusResponse
  property_count: 7
  slug: teliax-project-job-status-response
- name: QueryResponse
  property_count: 7
  slug: teliax-query-response
- name: RetryJobResponse
  property_count: 5
  slug: teliax-retry-job-response
- name: SoaQueryResponse
  property_count: 17
  slug: teliax-soa-query-response
- name: SpidListResponse
  property_count: 3
  slug: teliax-spid-list-response
- name: TandemQueryResponse
  property_count: 3
  slug: teliax-tandem-query-response
- name: TollFreePtrOperationDto
  property_count: 27
  slug: teliax-toll-free-ptr-operation-dto
jsonld:
- class_count: 120
  name: Teliax Context
  property_count: 593
  slug: teliax-context
layout: provider
mcp_servers:
- description: 'Ringer''s (formerly Teliax) official MCP server for Telique telecom data (LRN, CNAM, DNO, LERG, RouteLink toll-free, LSMS/LERG GraphQL). It ships two ways: a hosted OAuth-protected remote endpoint and '
  name: Telique MCP Server
  slug: telique
modified: '2026-10-09'
name: Teliax
nav: Providers
network: true
overview: 'Teliax publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Activity Journal API, Bulk Operations API, Bulk Port API, and 45 more. Tagged areas include Company, Telecommunications, Voice, SIP Trunking, and Toll-Free.


  The Teliax catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Teliax''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 31 more developer resources.'
plans:
- name: Teliax Plans Pricing
  plan_count: 2
  slug: teliax-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Teliax Rate Limits
  slug: teliax-rate-limits
rules:
- authorship: provider
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Teliax — ringer oapi rules
  rule_count: 9
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 4
  slug: teliax-ringer-oapi-spectral-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Teliax API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 3
  slug: teliax-rules
scopes:
- name: Teliax Scopes
  scope_count: 22
  slug: teliax-scopes
  summary_line: 22 scopes
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.4
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.28
  coverage:
    artifact_dirs: 35
    catalog_earned: 94.0
    catalog_earned_first_party: 34.0
    catalog_gap: 21.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 72.7
    contract_quality: 66.3
    developer_ergonomics: 36.6
    discoverability: 73.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 14.6
      total: 48
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/teliax/teliax-2026-10-11T130732.png
security:
- kind: authentication
  name: Teliax Authentication
  slug: teliax-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Teliax Domain Security
  slug: teliax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: teliax-10dlc-brand-and-campaign
  slug: teliax-10dlc-brand-and-campaign
  url: https://artifacts.apis.io/teliax/skills/teliax-10dlc-brand-and-campaign.md
- name: teliax-bulk-port-project
  slug: teliax-bulk-port-project
  url: https://artifacts.apis.io/teliax/skills/teliax-bulk-port-project.md
- name: teliax-phone-number-intelligence-lookup
  slug: teliax-phone-number-intelligence-lookup
  url: https://artifacts.apis.io/teliax/skills/teliax-phone-number-intelligence-lookup.md
- name: teliax-toll-free-routing-resolution
  slug: teliax-toll-free-routing-resolution
  url: https://artifacts.apis.io/teliax/skills/teliax-toll-free-routing-resolution.md
- name: teliax-warp-number-operation
  slug: teliax-warp-number-operation
  url: https://artifacts.apis.io/teliax/skills/teliax-warp-number-operation.md
slug: teliax
tags:
- Company
- Telecommunications
- Voice
- SIP Trunking
- Toll-Free
- Wholesale Carrier
- CPaaS
website: https://www.teliax.com/
---
