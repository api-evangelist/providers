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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 92
  human_in_the_loop: 0
  name: Wingspan Agentic Access
  operation_count: 172
  slug: wingspan-agentic-access
  summary_line: 172 operations · 92 acting
api_count: 1
apis:
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Includes endpoints for managing 1099 forms.
  name: Wingspan 1099 Operations API
  phrasing_intents:
  - id: getForm1099PDF
    intent: Download a contractor's 1099 PDF
    question: Where can I download a contractor's 1099 for last year?
  - id: getFormW9PDF
    intent: Download a contractor's W-9 PDF
    question: Can I download the W-9 a contractor submitted?
  - id: calculate1099Amounts
    intent: Calculate a contractor's 1099 amounts
    question: How much will go on a contractor's 1099 this year?
  - id: remail1099Form
    intent: Re-mail a contractor's 1099
    question: A contractor moved — can I mail their 1099 to a new address?
  - id: markUndelivered1099Form
    intent: Mark a mailed 1099 as undelivered
    question: What do I do when a mailed 1099 comes back returned?
  - id: listCalculation1099Batches
    intent: List bulk 1099 calculation batches
    question: Which bulk 1099 calculation runs have I created?
  - id: createCalculation1099Batch
    intent: Start a bulk 1099 calculation batch
    question: How do I calculate 1099s for all my contractors at once?
  - id: getCalculation1099Batch
    intent: Get a bulk 1099 calculation batch
    question: What's the status of my 1099 calculation batch?
  phrasing_ops: 22
  slug: wingspan-1099-operations-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: These endpoints cater to fetching, storing, and managing documents related to electronic signatures, including retrieval of signing URLs and saving e-signed documents.
  name: Wingspan Banking Management API
  phrasing_intents:
  - id: listBankStatements
    intent: List my bank statements
    question: Which monthly bank statements are available on my account?
  - id: getBankStatement
    intent: Get a bank statement
    question: What's in one specific bank statement?
  - id: downloadBankStatementAsPDF
    intent: Download a bank statement PDF
    question: How do I download a bank statement as a PDF for my accountant?
  - id: getApplicationLink
    intent: Get a clearing account application link
    question: How does a member apply for a clearing bank account?
  - id: getBankingInstitution
    intent: Look up a bank by routing number
    question: Which bank does a routing number belong to?
  - id: listDebitCards
    intent: List a member's payout debit cards
    question: Which debit cards can a member receive payouts to?
  - id: createDebitCard
    intent: Add a payout debit card
    question: How do I add a debit card to receive instant payouts?
  - id: getDebitCard
    intent: Get a payout debit card
    question: What's on file for one of a member's payout cards?
  phrasing_ops: 11
  slug: wingspan-banking-management-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: This category includes endpoints for managing bulk operations like bulk payables, bulk invoices, and bulk collaborator management.
  name: Wingspan Bulk Operations API
  phrasing_intents:
  - id: listPayableBatches
    intent: List bulk payable import batches
    question: Which bulk payable batches have I created so far?
  - id: createPayableBatch
    intent: Start a bulk payable import batch
    question: How do I import a lot of contractor payables at once?
  - id: getPayableBatch
    intent: Get a bulk payable batch
    question: What is the status of one specific bulk payable batch?
  - id: updatePayableBatch
    intent: Update a bulk payable batch's status or labels
    question: How do I mark a bulk payable batch ready to process?
  - id: deletePayableBatch
    intent: Delete a bulk payable batch
    question: Can I throw away a bulk payable batch I no longer need?
  - id: listPayableBatchItems
    intent: List the payables in a bulk batch
    question: Which payables are inside a given bulk payable batch?
  - id: createPayableBatchItem
    intent: Add a payable to a bulk batch
    question: How do I add one contractor payment to a bulk payable batch?
  - id: getPayableBatchItem
    intent: Get a bulk payable batch's import summary
    question: How did my bulk payable import go — how many rows succeeded or failed?
  phrasing_ops: 35
  slug: wingspan-bulk-operations-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Encompasses endpoints for banking-related operations such as managing bank cards, statements, instant payouts, and banking institutions..
  name: Wingspan Client Management API
  phrasing_intents:
  - id: listMemberClientAssociations
    intent: List my client relationships
    question: Which clients am I connected to as a member?
  - id: establishMemberClientAssociation
    intent: Link a member to a client
    question: How do I connect with a new client so I can invoice them?
  - id: getMemberClientAssociation
    intent: Get a member-client relationship
    question: What's on file for one of my client relationships?
  - id: updateMemberClientAssociation
    intent: Update a member-client relationship
    question: Can I change the billing email on a client relationship?
  - id: deleteMemberClientAssociation
    intent: Remove a member-client relationship
    question: How do I disconnect from a client?
  - id: createClientDeduction
    intent: Create a client deduction
    question: As a client, how do I deduct an amount from what I pay a member?
  - id: listClientDeductions
    intent: List client deductions
    question: Which deductions has a client set up?
  - id: getClientDeduction
    intent: Get a client deduction
    question: What are the terms of a client deduction?
  phrasing_ops: 12
  slug: wingspan-client-management-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: This category includes endpoints that manage relationships and interactions with collaborators. This includes collaborator settings, and various operations related to collaborators.
  name: Wingspan Collaborator Management API
  phrasing_intents:
  - id: createDeductionCollaborator
    intent: Add a deduction to a contractor's pay
    question: How do I withhold a fixed amount from a contractor's future payments?
  - id: listDeductionCollaborators
    intent: List contractor deductions
    question: Which deductions are set up against my contractors' pay?
  - id: getDeductionCollaborator
    intent: Get a contractor deduction
    question: What are the terms of one collaborator deduction?
  - id: updateDeductionCollaborator
    intent: Edit a contractor deduction
    question: Can I change the amount on an existing collaborator deduction?
  - id: deleteDeductionCollaborator
    intent: Delete a contractor deduction
    question: How do I stop deducting from a contractor's pay?
  - id: getEventAssociatedCollaborator
    intent: List a contractor's activity events
    question: What has happened on a contractor's account recently?
  - id: getCollaborator
    intent: Get a contractor's record
    question: What's on file for a particular contractor?
  - id: updateCollaborator
    intent: Update a contractor's details
    question: How do I update a contractor's W-9 information?
  phrasing_ops: 17
  slug: wingspan-collaborator-management-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Focuses on endpoints for managing custom fields related to payments and collaborators.
  name: Wingspan Custom Field Management API
  phrasing_intents:
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a custom field like a cost center to payables?
  - id: listCustomFields
    intent: List custom fields
    question: Which custom fields have I defined for payments?
  - id: getCustomField
    intent: Get a custom field
    question: What type and key does a custom field have?
  - id: updateCustomField
    intent: Edit a custom field
    question: Can I rename a custom field?
  - id: deleteCustomField
    intent: Delete a custom field
    question: How do I permanently delete a custom field?
  phrasing_ops: 5
  slug: wingspan-custom-field-management-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Deprecated Endpoints.
  name: Wingspan Deprecated API
  phrasing_intents:
  - id: getInstantPayoutInformation
    intent: Get instant payout setup (deprecated)
    question: What's my current instant payout configuration on the legacy endpoint?
  - id: deleteInstantPayoutInformation
    intent: Remove instant payout setup (deprecated)
    question: How do I turn off instant payouts on the legacy endpoint?
  - id: updateInstantPayoutInformation
    intent: Set up instant payout (deprecated)
    question: How did the old instant payout setup take an external account token?
  - id: createCustomDataCollaboratorMember
    intent: Create a legacy collaborator custom data field
    question: How were custom fields created under the old additional-data endpoint?
  - id: listCustomDataCollaboratorMembers
    intent: List legacy collaborator custom data fields
    question: Which additional-data fields exist in the old collaborator settings?
  - id: getCustomDataCollaboratorMember
    intent: Get a legacy collaborator custom data field
    question: Can I look up one legacy additional-data field?
  - id: updateCustomDataCollaboratorMember
    intent: Edit a legacy collaborator custom data field
    question: Can I rename a legacy additional-data field?
  - id: deleteCustomDataCollaboratorMember
    intent: Delete a legacy collaborator custom data field
    question: Can I remove an old additional-data field?
  phrasing_ops: 8
  slug: wingspan-deprecated-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Focuses on endpoints for managing eligibility requirements and custom fields related to payments.
  name: Wingspan Document Signing and Eligibility API
  phrasing_intents:
  - id: establishEligibilityRequirement
    intent: Create a contractor eligibility requirement
    question: How do I require contractors to sign a document template?
  - id: listEligibilityRequirements
    intent: List contractor eligibility requirements
    question: What must contractors complete before they can work with me?
  - id: getEligibilityRequirement
    intent: Get a contractor eligibility requirement
    question: What does a particular eligibility requirement involve?
  - id: updateEligibilityRequirement
    intent: Edit a contractor eligibility requirement
    question: How do I swap the document template on an eligibility requirement?
  - id: deleteEligibilityRequirement
    intent: Delete a contractor eligibility requirement
    question: Can I drop an onboarding requirement I no longer need?
  - id: createPaymentEligibilityRequirement
    intent: Add a payment eligibility rule
    question: How do I block payments until a contractor field has a certain value?
  - id: listPaymentEligibilityRequirements
    intent: List payment eligibility rules
    question: Which conditions must be met before a contractor can be paid?
  - id: getPaymentEligibilityRequirement
    intent: Get a payment eligibility rule
    question: What does one payment eligibility rule check?
  phrasing_ops: 14
  slug: wingspan-document-signing-and-eligibility-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: 'Covers endpoints related to invoice creation, retrieval, and management. This includes both member and client invoices, along with specific actions like sending invoices by email and managing invoice '
  name: Wingspan Invoice Management API
  phrasing_intents:
  - id: getMemberInvoices
    intent: List my invoices as a member
    question: Which invoices have I sent to my clients?
  - id: createInvoice
    intent: Create an invoice for a client
    question: How do I bill a client for work I did?
  - id: getInvoice
    intent: Get one of my invoices
    question: What are the details of one invoice I sent?
  - id: updateInvoice
    intent: Edit one of my invoices
    question: How do I change the due date on an invoice I already sent?
  - id: deleteInvoice
    intent: Delete one of my invoices
    question: Can I delete an invoice I created by mistake?
  - id: listGeneratedInvoices
    intent: List invoices I owe as a client
    question: Which invoices have contractors sent me to pay?
  - id: createGeneratedInvoice
    intent: Create an invoice on a client's behalf
    question: Can a client generate an invoice for a contractor to get paid?
  - id: getGeneratedInvoice
    intent: Get an invoice addressed to me as a client
    question: What does a bill from my contractor contain?
  phrasing_ops: 24
  slug: wingspan-invoice-management-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Endpoint that provides a comprehensive list of available Merchant Category Codes.
  name: Wingspan Merchant Category Codes API
  phrasing_intents:
  - id: getMerchantCategoryCodes
    intent: List merchant category codes
    question: Which merchant category codes are available?
  phrasing_ops: 1
  slug: wingspan-merchant-category-codes-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Endpoints dealing with payables, including creating, listing, updating, and deleting payables. It also includes summary endpoints and immediate payroll payables.
  name: Wingspan Payables Management API
  phrasing_intents:
  - id: listSummaryPayables
    intent: Summarize all payables
    question: How much do I owe contractors in total right now?
  - id: getApprovedPayables
    intent: List approved payables ready to pay
    question: Which approved payables will go out in the next immediate payroll?
  - id: listPayables
    intent: List a client's payables
    question: Which payables do I have as a client?
  - id: createPayable
    intent: Create a payable to pay a contractor
    question: How do I set up a payment to a contractor?
  - id: getPayable
    intent: Get a payable
    question: What's the status of a specific contractor payable?
  - id: updatePayable
    intent: Update a payable
    question: How do I change the due date on a contractor payable?
  - id: deletePayable
    intent: Delete a payable
    question: How do I cancel a payable before it's paid?
  - id: executeApprovedPayrollTransaction
    intent: Pay all approved payables now
    question: How do I pay out every approved payable at once?
  phrasing_ops: 8
  slug: wingspan-payables-management-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Covers endpoints that manage payout settings and related configurations.
  name: Wingspan Payroll Settings API
  phrasing_intents:
  - id: getPayrollSetting
    intent: Get payroll settings
    question: What payroll schedule and funding source am I using?
  - id: updatePayrollSetting
    intent: Update payroll settings
    question: How do I change how often payroll runs?
  phrasing_ops: 2
  slug: wingspan-payroll-settings-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Includes endpoints for generating various reports and analytics, such as payables reports, collaborators reports, and aging reports.
  name: Wingspan Reporting and Analytics API
  phrasing_intents:
  - id: listDetailedInformationCollaborators
    intent: Report on all contractors
    question: Can I pull a detailed report on all my contractors?
  - id: getSummarizedReport
    intent: Summarize payables by contractor
    question: How much is owed to each contractor?
  - id: getPayrollDetailedReport
    intent: Report payables in a payroll run
    question: What was paid in a specific payroll run?
  - id: listAgingReportPayables
    intent: Run the payables aging report
    question: Which payables have been outstanding the longest?
  - id: listAgingReportLineItems
    intent: Run the line-item aging report
    question: Which individual line items have been open too long?
  phrasing_ops: 5
  slug: wingspan-reporting-and-analytics-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Covers endpoints that manage service statuses and related configurations.
  name: Wingspan Service Settings API
  phrasing_intents:
  - id: getServiceStatus
    intent: Check payments service status
    question: Is the payments service up right now?
  phrasing_ops: 1
  slug: wingspan-service-settings-api
- baseURL: https://api.wingspan.app
  baseurl_source: declared
  description: Operations related to Wingspan Wallet
  name: Wingspan Wallet API
  phrasing_intents:
  - id: listStoredWingspanWalletCards
    intent: List my Wingspan Wallet cards
    question: Which Wingspan Wallet cards do I have?
  - id: createStoredWingspanWalletCard
    intent: Issue a Wingspan Wallet card
    question: How do I get a new Wingspan Wallet card?
  - id: getStoredWingspanWalletCard
    intent: Get a Wingspan Wallet card
    question: What's the status of one of my wallet cards?
  - id: updateStoredWingspanWalletCard
    intent: Freeze or change a wallet card's status
    question: Can I freeze my wallet card if I lose it?
  - id: deleteStoredWingspanWalletCard
    intent: Delete a Wingspan Wallet card
    question: How do I get rid of a wallet card I don't use?
  - id: requestCardAuthentication
    intent: Send a wallet card verification code
    question: How do I get a verification code to see my full card details?
  - id: validateReceiveToken
    intent: Verify a wallet card code to get a token
    question: What do I do with the verification code I received for my card?
  phrasing_ops: 7
  slug: wingspan-wingspan-wallet-api
artifact_total: 58
asyncapis:
- description: ''
  name: Wingspan Webhooks
  slug: wingspan-webhooks
collections:
- collection_type: postman
  name: Wingspan Payments 1099 Operations API
  slug: postman-wingspan-1099-operations-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Banking Management API
  slug: postman-wingspan-banking-management-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Bulk Operations API
  slug: postman-wingspan-bulk-operations-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Client Management API
  slug: postman-wingspan-client-management-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Collaborator Management API
  slug: postman-wingspan-collaborator-management-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Custom Field Management API
  slug: postman-wingspan-custom-field-management-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Deprecated API
  slug: postman-wingspan-deprecated-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Document Signing and Eligibility API
  slug: postman-wingspan-document-signing-and-eligibility-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Invoice Management API
  slug: postman-wingspan-invoice-management-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Merchant Category Codes API
  slug: postman-wingspan-merchant-category-codes-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Payables Management API
  slug: postman-wingspan-payables-management-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Payroll Settings API
  slug: postman-wingspan-payroll-settings-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Reporting and Analytics API
  slug: postman-wingspan-reporting-and-analytics-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Service Settings API
  slug: postman-wingspan-service-settings-api
- collection_type: postman
  name: Wingspan Payments 1099 Operations Wingspan Wallet API
  slug: postman-wingspan-wingspan-wallet-api
- collection_type: open
  name: Wingspan Payments 1099 Operations API
  slug: open-wingspan-1099-operations-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Banking Management API
  slug: open-wingspan-banking-management-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Bulk Operations API
  slug: open-wingspan-bulk-operations-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Client Management API
  slug: open-wingspan-client-management-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Collaborator Management API
  slug: open-wingspan-collaborator-management-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Custom Field Management API
  slug: open-wingspan-custom-field-management-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Deprecated API
  slug: open-wingspan-deprecated-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Document Signing and Eligibility API
  slug: open-wingspan-document-signing-and-eligibility-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Invoice Management API
  slug: open-wingspan-invoice-management-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Merchant Category Codes API
  slug: open-wingspan-merchant-category-codes-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Payables Management API
  slug: open-wingspan-payables-management-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Payroll Settings API
  slug: open-wingspan-payroll-settings-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Reporting and Analytics API
  slug: open-wingspan-reporting-and-analytics-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Service Settings API
  slug: open-wingspan-service-settings-api
- collection_type: open
  name: Wingspan Payments 1099 Operations Wingspan Wallet API
  slug: open-wingspan-wingspan-wallet-api
common:
- group: commercial
  href: https://artifacts.apis.io/wingspan/plans/wingspan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wingspan-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wingspan/capabilities/wingspan-capability-edges.yml
  title: Wingspan Business Capability Map
  type: CapabilityMap
  url: capabilities/wingspan-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.wingspan.app/
- group: other
  href: https://artifacts.apis.io/wingspan/overlays/wingspan-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wingspan-payments-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wingspan/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wingspan.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wingspan.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wingspan.app/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wingspan.app/docs/get-started-with-the-wingspan-api
- group: operate
  title: ''
  type: Support
  url: https://www.wingspan.app/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.wingspan.app/en/
- group: company
  title: ''
  type: Blog
  url: https://www.wingspan.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wingspanHQ
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wingspan.app/pricing
- group: start
  title: ''
  type: Login
  url: https://my.wingspan.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wingspan.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wingspan.app/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wingspan.app/
- group: design
  href: https://artifacts.apis.io/wingspan/lifecycle/wingspan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wingspan-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/wingspan/authentication/wingspan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wingspan-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wingspan/security/wingspan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wingspan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wingspan/security/wingspan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wingspan-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.wingspan.app/security
- group: design
  href: https://artifacts.apis.io/wingspan/conformance/wingspan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wingspan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wingspan/agentic-access/wingspan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wingspan-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/wingspan/packages/wingspan-packages.yml
  title: ''
  type: Packages
  url: packages/wingspan-packages.yml
- group: build
  href: https://artifacts.apis.io/wingspan/packages/wingspan-packages.yml
  title: ''
  type: SDKs
  url: packages/wingspan-packages.yml
- group: agent
  href: https://artifacts.apis.io/wingspan/mcp/wingspan-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wingspan-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wingspan/llms/wingspan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wingspan-llms.txt
- group: design
  href: https://artifacts.apis.io/wingspan/errors/wingspan-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wingspan-error-codes.yml
- group: start
  href: https://artifacts.apis.io/wingspan/sandbox/wingspan-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wingspan-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wingspan/conventions/wingspan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wingspan-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wingspan/rate-limits/wingspan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wingspan-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wingspan/asyncapi/wingspan-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wingspan-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wingspan/components/wingspan-components.yml
  title: ''
  type: Components
  url: components/wingspan-components.yml
- group: design
  href: https://artifacts.apis.io/wingspan/data-model/wingspan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wingspan-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wingspan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/wingspan/terms/wingspan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wingspan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wingspan/privacy/wingspan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wingspan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wingspan/compliance/wingspan-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wingspan-compliance.yml
- group: other
  href: https://artifacts.apis.io/wingspan/eligibility/wingspan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wingspan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wingspan/ai-preferences/wingspan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wingspan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wingspan/data-license/wingspan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wingspan-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wingspanhq/mcp-claude-plugin
created: '2026-07-17'
description: Wingspan is a contractor payments and payroll platform built for the independent workforce, giving enterprises a single system to onboard 1099 contractors, collect W-9 and compliance documents, run approval-based payroll, pay collaborators by ACH or instant payout, and file 1099 tax forms. Its REST Payments API (OpenAPI 3.1) covers payables, invoicing, collaborators and groups, payable/invoice/1099 batches, deductions, eligibility requirements, custom fields, reporting, and webhooks, with embeddable onboarding and payout-settings UIs.
finops:
- has_sources: true
  method: derived
  name: Wingspan Finops
  primary_unit: monthly active payee (map)
  service_category: ''
  slug: wingspan-finops
  template: false
image: https://www.wingspan.app/images/wingspan-logo.svg
layout: provider
modified: '2026-09-16'
name: Wingspan
nav: Providers
network: true
overview: 'Wingspan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including 1099 Operations API, Banking Management API, Bulk Operations API, and 12 more. Tagged areas include Company, Payments, Payroll, Contractors, and Invoicing.


  The Wingspan catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wingspan''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 37 more developer resources.'
plans:
- name: Wingspan Plans Pricing
  plan_count: 7
  slug: wingspan-plans-pricing
- name: Wingspan Price Estimates
  plan_count: 0
  slug: wingspan-price-estimates
random_paper: 31
rate_limits:
- limit_count: 2
  name: Wingspan Rate Limits
  slug: wingspan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Wingspan API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 10
  slug: wingspan-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.2
  coverage:
    artifact_dirs: 42
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 60.6
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/wingspan/wingspan-2026-08-17T082930.png
security:
- kind: authentication
  name: Wingspan Authentication
  slug: wingspan-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wingspan Domain Security
  slug: wingspan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wingspan Trust Center
  slug: wingspan-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: Manage 1099 tax forms for contractors
  slug: wingspan-1099-tax-forms
  url: https://artifacts.apis.io/wingspan/skills/wingspan-1099-tax-forms.md
- name: Bulk-import payables with batches
  slug: wingspan-bulk-payables-batch
  url: https://artifacts.apis.io/wingspan/skills/wingspan-bulk-payables-batch.md
- name: Invite and pay a contractor with Wingspan
  slug: wingspan-invite-and-pay-contractor
  url: https://artifacts.apis.io/wingspan/skills/wingspan-invite-and-pay-contractor.md
slug: wingspan
tags:
- Company
- Payments
- Payroll
- Contractors
- Invoicing
- Tax
- Fintech
- Freelance Economy
website: https://www.wingspan.app/
---
