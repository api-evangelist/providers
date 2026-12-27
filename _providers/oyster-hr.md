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
    agent_skills: partial
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 2
  name: Oyster HR Agentic Access
  operation_count: 141
  slug: oyster-hr-agentic-access
  summary_line: 141 operations · 65 acting · 2 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Authentication API from Oyster HR — 1 operation(s) for authentication.
  name: Oyster HR Authentication API
  phrasing_intents:
  - id: postOauth2Token
    intent: Get or refresh an OAuth access token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 1
  slug: oyster-hr-authentication-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Bank Accounts API from Oyster HR — 3 operation(s) for bank accounts.
  name: Oyster HR Bank Accounts API
  phrasing_intents:
  - id: getV1BankAccounts
    intent: List a company's bank accounts
    question: Which bank accounts does a company have set up?
  - id: postV1BankAccounts
    intent: Add a bank account to an engagement
    question: How do I add a new bank account for an engagement?
  - id: getV1BankAccountsRulesets
    intent: List bank account rulesets for a currency and country
    question: What bank account rulesets exist for a given currency and country?
  - id: deleteV1BankAccountsById
    intent: Delete a bank account
    question: Can I delete a bank account I no longer use?
  - id: getV1BankAccountsById
    intent: Get a bank account's details
    question: What are the details of a specific bank account?
  - id: patchV1BankAccountsById
    intent: Update a bank account
    question: How do I change whether a bank account is used for expenses?
  phrasing_ops: 6
  slug: oyster-hr-bank-accounts-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Benefits API from Oyster HR — 4 operation(s) for benefits.
  name: Oyster HR Benefits API
  phrasing_intents:
  - id: postV1BenefitsEngagementsByEngagementIdEnrollments
    intent: Request benefits for an engagement
    question: How do I provision benefits for an employee's engagement?
  - id: getV1BenefitsEngagementsByEngagementIdOfferings
    intent: List benefits available to an engagement
    question: Which benefits plans can an employee choose from?
  - id: getV1BenefitsEnrollmentsById
    intent: Get a benefits enrollment
    question: How do I look up one benefits enrollment?
  - id: getV1BenefitsRuleset
    intent: Get benefits provisioning rules
    question: What rules govern benefits requests?
  phrasing_ops: 4
  slug: oyster-hr-benefits-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Company API from Oyster HR — 1 operation(s) for company.
  name: Oyster HR Company API
  phrasing_intents:
  - id: getV1Company
    intent: Get the connected company's details
    question: What details are available for the company I'm connected to?
  phrasing_ops: 1
  slug: oyster-hr-company-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Consent API from Oyster HR — 1 operation(s) for consent.
  name: Oyster HR Consent API
  phrasing_intents:
  - id: deleteV1ConsentGrants
    intent: Revoke consent for an engagement
    question: How do I revoke a candidate's consent for an engagement?
  - id: postV1ConsentGrants
    intent: Grant consent for an engagement
    question: How do I record a candidate's consent for an engagement?
  phrasing_ops: 2
  slug: oyster-hr-consent-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: With the Contract Changes API, you can manage your team's contract change requests. You can access details of a specific request, cancel change requests, and view a list of all requests.
  name: Oyster HR Contract Changes API
  phrasing_intents:
  - id: getV1ContractChanges
    intent: List contract change requests
    question: Which contract change requests have been submitted for my team?
  - id: postV1ContractChanges
    intent: Request a contract change
    question: How do I request a raise or a job title change for a contractor?
  - id: getV1ContractChangesRulesets
    intent: Get contract change rules for a country
    question: What are the rules for requesting a contract change in a given country?
  - id: getV1ContractChangesById
    intent: Get a contract change request
    question: What are the details of one contract change request?
  - id: postV1ContractChangesByIdCancel
    intent: Cancel a contract change request
    question: How do I cancel a contract change request?
  phrasing_ops: 5
  slug: oyster-hr-contract-changes-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Cost Estimate API from Oyster HR — 2 operation(s) for cost estimate.
  name: Oyster HR Cost Estimate API
  phrasing_intents:
  - id: getV1HiringEmploymentsByIdCostEstimatesAnnually
    intent: Get annual cost estimates for an employment
    question: How much will a new hire cost me over a year?
  - id: getV1HiringEmploymentsByIdCostEstimatesMonthly
    intent: Get monthly cost estimates for an employment
    question: What is the monthly cost of a new hire?
  phrasing_ops: 2
  slug: oyster-hr-cost-estimate-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Credit notes API from Oyster HR — 4 operation(s) for credit notes.
  name: Oyster HR Credit notes API
  phrasing_intents:
  - id: getV1CreditNotes
    intent: List credit notes
    question: Which credit notes have been issued to employees?
  - id: getV1CreditNotesSourcesStatuses
    intent: List credit note statuses
    question: What statuses can a credit note have?
  - id: getV1CreditNotesSourcesTypes
    intent: List credit note types
    question: What types of credit notes exist?
  - id: getV1CreditNotesByIdentifier
    intent: Get a credit note
    question: Can I look up a credit note by its reference code?
  phrasing_ops: 4
  slug: oyster-hr-credit-notes-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Departments API from Oyster HR — 1 operation(s) for departments.
  name: Oyster HR Departments API
  phrasing_intents:
  - id: getV1Departments
    intent: List departments
    question: Which departments exist in our company?
  phrasing_ops: 1
  slug: oyster-hr-departments-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Employments API from Oyster HR — 20 operation(s) for employments.
  name: Oyster HR Employments API
  phrasing_intents:
  - id: patchV1EmploymentsByIdPersonalDetails
    intent: Update an employment's personal details
    question: How do I correct the full legal name on an employment?
  - id: postV1HiringEmployments
    intent: Create an employment
    question: How do I create a new employment record for an employee?
  - id: getV1HiringEmploymentsOnboardingForm
    intent: Get an employment onboarding form for a country
    question: What onboarding form do I need to collect for an employee in a given country?
  - id: getV1HiringEmploymentsRulesets
    intent: Get employment rules for a country
    question: What rules apply to an employment in a particular country and subdivision?
  - id: getV1HiringEmploymentsById
    intent: Retrieve an employment
    question: How do I look up the details of one employment?
  - id: patchV1HiringEmploymentsById
    intent: Update a draft employment
    question: How do I change the manager or role on a draft employment?
  - id: deleteV1HiringEmploymentsById
    intent: Delete a draft employment
    question: How do I delete a draft employment record?
  - id: getV1HiringEmploymentsByIdAgreements
    intent: List agreements for an employment
    question: Which hiring agreements exist for an employment?
  phrasing_ops: 25
  slug: oyster-hr-employments-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Engagements API from Oyster HR — 6 operation(s) for engagements.
  name: Oyster HR Engagements API
  phrasing_intents:
  - id: getV1Engagements
    intent: List engagements
    question: Which engagements are set up in Oyster?
  - id: getV1EngagementsById
    intent: Get an engagement
    question: What are the details of one engagement?
  - id: getV1EngagementsByIdAllowances
    intent: List an engagement's allowances
    question: What allowances are set up for an engagement?
  - id: getV1EngagementsByIdBonuses
    intent: List an engagement's bonuses
    question: Which bonuses are paid out on an engagement?
  - id: getV1EngagementsByIdDocuments
    intent: List an engagement's documents
    question: What documents are attached to an engagement?
  - id: getV1EngagementsByIdPayslips
    intent: List an engagement's payslips
    question: Which payslips have been issued for an engagement?
  phrasing_ops: 6
  slug: oyster-hr-engagements-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: Expenses API allows you to remotely manage expenses of your team. Approve or decline a specific expense, get info about a specific expense or receive real-time information about all expenses.
  name: Oyster HR Expenses API
  phrasing_intents:
  - id: getV1Expenses
    intent: List expenses across engagements
    question: Which expenses have been submitted across all engagements?
  - id: postV1Expenses
    intent: Submit an expense for an engagement
    question: How do I submit an expense for an employee engagement?
  - id: getV1ExpensesRuleset
    intent: Get the default expense ruleset
    question: What schemas and categories are in the default expense ruleset?
  - id: getV1ExpensesRulesetsById
    intent: Get a named expense ruleset
    question: What does a specific expense ruleset contain?
  - id: getV1ExpensesRulesetsByIdSourcesCategories
    intent: List expense categories
    question: Which expense categories are available?
  - id: deleteV1ExpensesById
    intent: Delete an unreviewed expense
    question: Can I delete an expense that hasn't been reviewed yet?
  - id: getV1ExpensesById
    intent: Get an expense
    question: How do I look up one expense by ID?
  - id: postV1ExpensesByIdApprove
    intent: Approve an expense
    question: How do I approve an expense?
  phrasing_ops: 9
  slug: oyster-hr-expenses-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Identity Verification API from Oyster HR — 4 operation(s) for identity verification.
  name: Oyster HR Identity Verification API
  phrasing_intents:
  - id: getV1EngagementsByIdIdentityVerification
    intent: Get the latest identity verification status
    question: Has the team member passed identity verification on this engagement?
  - id: postV1EngagementsByIdIdentityVerificationApproved
    intent: Submit a partner KYC approval
    question: How do I record a successful partner identity verification?
  - id: postV1EngagementsByIdIdentityVerificationDeclined
    intent: Submit a partner KYC decline
    question: How do I record a failed partner identity verification?
  - id: postV1EngagementsByIdIdentityVerificationSessions
    intent: Start an Oyster KYC session
    question: How do I send a team member an Oyster KYC link?
  phrasing_ops: 4
  slug: oyster-hr-identity-verification-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Invoices API from Oyster HR — 7 operation(s) for invoices.
  name: Oyster HR Invoices API
  phrasing_intents:
  - id: getV1Invoices
    intent: List company invoices
    question: Which invoices have been issued to a given customer?
  - id: getV1InvoicesSourcesStatuses
    intent: List invoice statuses
    question: What statuses can an invoice be in?
  - id: getV1InvoicesSourcesTypes
    intent: List invoice types
    question: What types of invoices exist?
  - id: getV1InvoicesByIdentifier
    intent: Get an invoice
    question: How do I look up one invoice by reference code?
  - id: postV1InvoicesByIdentifierApprove
    intent: Approve an invoice
    question: How do I approve an invoice so it can be paid?
  - id: getV1InvoicesByIdentifierBreakdown
    intent: Break down an invoice
    question: How is an invoice split across teams or payroll components?
  - id: postV1InvoicesByIdentifierDispute
    intent: Dispute an invoice
    question: How do I dispute an invoice I think is wrong?
  phrasing_ops: 7
  slug: oyster-hr-invoices-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Offboarding API from Oyster HR — 14 operation(s) for offboarding.
  name: Oyster HR Offboarding API
  phrasing_intents:
  - id: getV1Offboardings
    intent: List offboardings
    question: Which contractors and employees are on offboarding?
  - id: postV1OffboardingsContractorsResignations
    intent: Draft a contractor resignation
    question: How do I start a resignation for a contractor?
  - id: postV1OffboardingsContractorsTerminations
    intent: Draft a contractor termination
    question: How do I draft a termination for a contractor?
  - id: postV1OffboardingsEmploymentsResignations
    intent: Draft an employee resignation
    question: How do I draft a resignation for an employee?
  - id: postV1OffboardingsEmploymentsTerminations
    intent: Draft an employee termination
    question: How do I draft a termination for an employee?
  - id: postV1OffboardingsPayrollTeamMembersTerminations
    intent: Draft a payroll team member termination
    question: How do I draft a termination for a payroll team member?
  - id: getV1OffboardingsPayrollTeamMembersTerminationsRulesets
    intent: Get payroll team member termination rules
    question: What rules apply when terminating a payroll team member in a given country?
  - id: getV1OffboardingsSourcesByEmploymentTypeCategories
    intent: List offboarding categories
    question: What categories can I use when offboarding an employee?
  phrasing_ops: 14
  slug: oyster-hr-offboarding-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Operations API from Oyster HR — 1 operation(s) for operations.
  name: Oyster HR Operations API
  phrasing_intents:
  - id: getV1MetaOperationsByOperationKey
    intent: Look up an operation by key
    question: What does a given operation key describe?
  phrasing_ops: 1
  slug: oyster-hr-operations-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The @oysterhr/prepay API from Oyster HR — 13 operation(s) for @oysterhr/prepay.
  name: Oyster HR @oysterhr/prepay API
  phrasing_intents:
  - id: getV1Expenses
    intent: List expense reports
    question: How do I see all the expense reports for an engagement?
  - id: postV1Expenses
    intent: Submit an expense report
    question: How do I submit a receipt for a business expense?
  - id: deleteV1ExpensesById
    intent: Delete an unreviewed expense
    question: Can I delete an expense that hasn't been reviewed yet?
  - id: getV1ExpensesById
    intent: Get an expense report
    question: What are the details of one expense report?
  - id: postV1ExpensesByIdApprove
    intent: Approve an expense report
    question: How do I approve an expense so it can be reimbursed?
  - id: postV1ExpensesByIdDecline
    intent: Decline an expense report
    question: How do I reject an expense report?
  - id: getV1PublicHolidays
    intent: Get public holidays
    question: What public holidays fall between two dates?
  - id: getV1TimeOffEntitlements
    intent: List time off entitlements
    question: How much time off does each engagement have?
  phrasing_ops: 16
  slug: oyster-hr-oysterhr-prepay-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Payments API from Oyster HR — 6 operation(s) for payments.
  name: Oyster HR Payments API
  phrasing_intents:
  - id: getV1PaymentsChargeGroups
    intent: List charge groups
    question: Which charge groups have been created for my company?
  - id: getV1PaymentsChargeGroupsById
    intent: Get a charge group
    question: What is the status of a specific charge group?
  - id: getV1PaymentsChargeGroupsByIdCharges
    intent: List charges in a charge group
    question: Which charges make up a charge group?
  - id: deleteV1PaymentsChargeGroupsByIdWireSent
    intent: Revoke a wire sent confirmation
    question: Can I undo the wire sent confirmation on a charge group?
  - id: postV1PaymentsChargeGroupsByIdWireSent
    intent: Confirm a wire was sent for a charge group
    question: How do I mark a charge group as paid by wire?
  - id: getV1PaymentsChargesById
    intent: Get a payment charge
    question: What is the status and amount of a specific charge?
  - id: getV1PaymentsPayoutsById
    intent: Get a payout
    question: What is the status of a specific payout?
  phrasing_ops: 7
  slug: oyster-hr-payments-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Payroll API from Oyster HR — 3 operation(s) for payroll.
  name: Oyster HR Payroll API
  phrasing_intents:
  - id: getV1Payroll
    intent: List payrolls
    question: What payrolls have been run this month?
  - id: getV1PayrollById
    intent: Get a payroll
    question: How do I see the details of one payroll?
  - id: getV1PayrollByIdRecords
    intent: List the records of a payroll
    question: Which employees are included in a given payroll?
  phrasing_ops: 3
  slug: oyster-hr-payroll-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Payroll Changes API from Oyster HR — 6 operation(s) for payroll changes.
  name: Oyster HR Payroll Changes API
  phrasing_intents:
  - id: getV1PayrollChanges
    intent: List payroll changes
    question: What changes have been made to payroll for a given engagement?
  - id: postV1PayrollChanges
    intent: Record a payroll change
    question: How do I add a bonus or deduction to an employee's payroll?
  - id: getV1PayrollChangesRuleset
    intent: Get an engagement's payroll change rules
    question: What payroll change rules apply to an engagement?
  - id: getV1PayrollChangesRulesetsDefault
    intent: Get the default payroll change rules
    question: What are the default payroll change rules?
  - id: getV1PayrollChangesRulesetsDefaultSourcesTypes
    intent: List default payroll change types
    question: What payroll change types are available by default?
  - id: getV1PayrollChangesSourcesTypes
    intent: List payroll change source types
    question: What source types can I send payroll changes from?
  - id: deleteV1PayrollChangesById
    intent: Cancel a payroll change
    question: How do I cancel a payroll change?
  - id: getV1PayrollChangesById
    intent: Get a payroll change
    question: How do I look up one payroll change?
  phrasing_ops: 9
  slug: oyster-hr-payroll-changes-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Reseller API from Oyster HR — 2 operation(s) for reseller.
  name: Oyster HR Reseller API
  phrasing_intents:
  - id: getV1ResellerCustomers
    intent: List reseller customers
    question: Which customers does my reseller account have?
  - id: postV1ResellerCustomers
    intent: Create a reseller customer
    question: How do I add a new customer to my reseller account?
  - id: patchV1ResellerCustomersById
    intent: Update a reseller customer
    question: Can I change a customer's website or address on my reseller account?
  phrasing_ops: 3
  slug: oyster-hr-reseller-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: With the Time Off API, you can manage your team's time off requests. You can approve or decline specific time off requests, access information about a particular request, and get updates on all time o
  name: Oyster HR Time Off API
  phrasing_intents:
  - id: getV1PublicHolidays
    intent: List public holidays
    question: What public holidays fall between two dates?
  - id: getV1TimeOffEntitlements
    intent: List time off entitlements for all engagements
    question: How much time off does each engagement have?
  - id: getV1TimeOffEntitlementsById
    intent: Get time off entitlements for one engagement
    question: How much time off does a specific engagement have?
  - id: getV1TimeOffRequests
    intent: List all time off requests
    question: Which team members have requested time off?
  - id: postV1TimeOffRequests
    intent: Request time off
    question: How do I request time off for a team member?
  - id: getV1TimeOffRequestsById
    intent: Get one time off request
    question: What are the details of a specific time off request?
  - id: postV1TimeOffRequestsByIdApprove
    intent: Approve a time off request
    question: How do I approve a team member's time off request?
  - id: postV1TimeOffRequestsByIdAttachment
    intent: Upload an attachment to a time off request
    question: How do I attach supporting documents to a time off request?
  phrasing_ops: 10
  slug: oyster-hr-time-off-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Time Tracking API from Oyster HR — 8 operation(s) for time tracking.
  name: Oyster HR Time Tracking API
  phrasing_intents:
  - id: getV1TimeTrackingRulesetsByEngagementId
    intent: Get an engagement's time tracking rulesets
    question: What work schedules and entry types apply to a given engagement?
  - id: getV1TimeTrackingRulesetsByEngagementIdSourcesBySourceType
    intent: Get an engagement's entry types for a source type
    question: Which entry types are available for a specific source type on an engagement?
  - id: getV1TimeTrackingTimeSheets
    intent: List time sheets
    question: Which time sheets exist for my company?
  - id: postV1TimeTrackingTimeSheets
    intent: Create a time sheet
    question: How do I create a new time sheet for an engagement?
  - id: postV1TimeTrackingTimeSheetsEntries
    intent: Add a time sheet entry
    question: How do I record a worked day on a time sheet?
  - id: patchV1TimeTrackingTimeSheetsEntriesById
    intent: Update a time sheet entry
    question: Can I change the type or notes on an existing time sheet entry?
  - id: deleteV1TimeTrackingTimeSheetsEntriesById
    intent: Delete a time sheet entry
    question: Can I remove a single entry from a time sheet?
  - id: getV1TimeTrackingTimeSheetsById
    intent: Get a time sheet
    question: What entries are on a specific time sheet?
  phrasing_ops: 11
  slug: oyster-hr-time-tracking-api
- baseURL: https://api.oysterhr.com/v1
  baseurl_source: declared
  description: The Webhooks API from Oyster HR — 4 operation(s) for webhooks.
  name: Oyster HR Webhooks API
  phrasing_intents:
  - id: getV1Webhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: postV1Webhooks
    intent: Create a webhook endpoint
    question: How do I receive webhooks from Oyster?
  - id: getV1WebhooksDispatches
    intent: List webhook dispatches
    question: Which webhook dispatches has my developer app received?
  - id: deleteV1WebhooksById
    intent: Delete a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  - id: patchV1WebhooksById
    intent: Update a webhook endpoint
    question: Can I change the URL or shared secret of an existing webhook?
  - id: postV1WebhooksByIdTest
    intent: Send a test payload to a webhook
    question: Can I test a webhook endpoint before it goes live?
  phrasing_ops: 6
  slug: oyster-hr-webhooks-api
artifact_total: 81
common:
- group: other
  href: https://artifacts.apis.io/oyster-hr/capabilities/oyster-hr-capability-edges.yml
  title: Oyster HR Business Capability Map
  type: CapabilityMap
  url: capabilities/oyster-hr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oyster-hr/agentic-access/oyster-hr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oyster-hr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oyster-hr/rules/oyster-hr-rules.yml
  title: ''
  type: Spectral
  url: rules/oyster-hr-rules.yml
- group: design
  href: https://artifacts.apis.io/oyster-hr/json-ld/oyster-hr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oyster-hr-context.jsonld
- group: design
  href: https://artifacts.apis.io/oyster-hr/vocabulary/oyster-hr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oyster-hr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oyster-hr/data-model/oyster-hr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oyster-hr-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oysterhr.com/
- group: design
  href: https://artifacts.apis.io/oyster-hr/errors/oyster-hr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oyster-hr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oyster-hr/conformance/oyster-hr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oyster-hr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oyster-hr/llms/oyster-hr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oyster-hr-llms.txt
- group: other
  href: https://artifacts.apis.io/oyster-hr/hosts/oyster-hr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oyster-hr-hosts.yml
- group: other
  href: https://artifacts.apis.io/oyster-hr/vendors/oyster-hr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oyster-hr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.oysterhr.com/legal-notices/terms
- group: operate
  title: ''
  type: Support
  url: https://support.oysterhr.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://www.oysterhr.com/library/register-a-company-in-india
- group: auth
  title: ''
  type: Security
  url: https://www.oysterhr.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oysterhr.com/trust/privacy-notice
- group: auth
  href: https://artifacts.apis.io/oyster-hr/authentication/oyster-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oyster-hr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oyster-hr/security/oyster-hr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oyster-hr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oyster-hr/security/oyster-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oyster-hr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oysterhr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oysterhr.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/oysterhr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oysterhr
- group: company
  title: ''
  type: Blog
  url: https://www.oysterhr.com/library
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oysterhr.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oysterhr.com/
- group: other
  title: ''
  type: X
  url: https://x.com/oyster_hr
- group: commercial
  href: https://artifacts.apis.io/oyster-hr/plans/oyster-hr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oyster-hr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oyster-hr/rate-limits/oyster-hr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oyster-hr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oyster-hr/finops/oyster-hr-finops.yml
  title: ''
  type: FinOps
  url: finops/oyster-hr-finops.yml
- group: commercial
  href: https://artifacts.apis.io/oyster-hr/terms/oyster-hr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oyster-hr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oyster-hr/privacy/oyster-hr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oyster-hr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oyster-hr/eligibility/oyster-hr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oyster-hr-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oysterhr/llm.rb
created: '2026-06-13'
description: Global employment platform with a REST API for hiring international employees, managing contracts, processing global payroll, and ensuring local compliance in 180+ countries. The API enables integration with HRIS and payroll systems, time-off management, expense management, invoicing, benefits, offboarding, and provides embeddable web components for partners and resellers.
finops:
- has_sources: true
  method: derived
  name: Oyster HR Finops
  primary_unit: employee
  service_category: ''
  slug: oyster-hr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oyster-hr.png
json_schemas:
- name: agreements
  property_count: 0
  slug: oyster-hr-agreements
- name: asyncResponse
  property_count: 1
  slug: oyster-hr-async-response
- name: bankAccount
  property_count: 7
  slug: oyster-hr-bank-account
- name: bankAccounts
  property_count: 0
  slug: oyster-hr-bank-accounts
- name: benefitsOffering
  property_count: 2
  slug: oyster-hr-benefits-offering
- name: chargeDetails
  property_count: 7
  slug: oyster-hr-charge-details
- name: company
  property_count: 4
  slug: oyster-hr-company
- name: contractChange
  property_count: 12
  slug: oyster-hr-contract-change
- name: creditNote
  property_count: 12
  slug: oyster-hr-credit-note
- name: creditNotes
  property_count: 0
  slug: oyster-hr-credit-notes
- name: departments
  property_count: 0
  slug: oyster-hr-departments
- name: employmentCostEstimate
  property_count: 10
  slug: oyster-hr-employment-cost-estimate
- name: employment
  property_count: 11
  slug: oyster-hr-employment
- name: endClient
  property_count: 6
  slug: oyster-hr-end-client
- name: endClients
  property_count: 0
  slug: oyster-hr-end-clients
- name: engagement
  property_count: 13
  slug: oyster-hr-engagement
- name: enrollment
  property_count: 8
  slug: oyster-hr-enrollment
- name: expense
  property_count: 13
  slug: oyster-hr-expense
- name: expenses
  property_count: 0
  slug: oyster-hr-expenses
- name: identityVerification
  property_count: 3
  slug: oyster-hr-identity-verification
- name: invoiceBreakdown
  property_count: 0
  slug: oyster-hr-invoice-breakdown
- name: invoice
  property_count: 17
  slug: oyster-hr-invoice
- name: invoices
  property_count: 0
  slug: oyster-hr-invoices
- name: meta
  property_count: 10
  slug: oyster-hr-meta
- name: offboarding
  property_count: 9
  slug: oyster-hr-offboarding
- name: offboardings
  property_count: 0
  slug: oyster-hr-offboardings
- name: operation
  property_count: 3
  slug: oyster-hr-operation
- name: paymentsGroupItems
  property_count: 0
  slug: oyster-hr-payments-group-items
- name: paymentsGroup
  property_count: 8
  slug: oyster-hr-payments-group
- name: paymentsGroups
  property_count: 0
  slug: oyster-hr-payments-groups
- name: payoutDetails
  property_count: 5
  slug: oyster-hr-payout-details
- name: payrollChange
  property_count: 8
  slug: oyster-hr-payroll-change
- name: payrollChanges
  property_count: 0
  slug: oyster-hr-payroll-changes
- name: payrollRecords
  property_count: 0
  slug: oyster-hr-payroll-records
- name: payroll
  property_count: 5
  slug: oyster-hr-payroll
- name: payrolls
  property_count: 0
  slug: oyster-hr-payrolls
- name: publicHolidays
  property_count: 0
  slug: oyster-hr-public-holidays
- name: sourceOptions
  property_count: 0
  slug: oyster-hr-source-options
- name: timeOffEntitlement
  property_count: 10
  slug: oyster-hr-time-off-entitlement
- name: timeOffEntitlements
  property_count: 0
  slug: oyster-hr-time-off-entitlements
- name: timeOffRequest
  property_count: 18
  slug: oyster-hr-time-off-request
- name: timeOffRequests
  property_count: 0
  slug: oyster-hr-time-off-requests
- name: timeTrackingTimeSheet
  property_count: 19
  slug: oyster-hr-time-tracking-time-sheet
- name: timeTrackingTimeSheets
  property_count: 0
  slug: oyster-hr-time-tracking-time-sheets
- name: Token
  property_count: 6
  slug: oyster-hr-token
- name: webhookDispatches
  property_count: 0
  slug: oyster-hr-webhook-dispatches
- name: webhook
  property_count: 4
  slug: oyster-hr-webhook
- name: webhooks
  property_count: 0
  slug: oyster-hr-webhooks
jsonld:
- class_count: 58
  name: Oyster Hr Context
  property_count: 223
  slug: oyster-hr-context
layout: provider
modified: '2026-06-13'
name: Oyster HR
nav: Providers
network: true
overview: 'Oyster HR publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Authentication API, Bank Accounts API, Benefits API, and 21 more. Tagged areas include Human Resources, Global Employment, Payroll, Employer of Record, and Contractors.


  The Oyster HR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oyster HR''s developer surface includes support, signup flow, authentication, documentation, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Oyster HR Plans Pricing
  plan_count: 3
  slug: oyster-hr-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Oyster HR Rate Limits
  slug: oyster-hr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Oyster HR API Rules
  rule_count: 12
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 4
  slug: oyster-hr-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 18.8
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.9
  coverage:
    artifact_dirs: 35
    catalog_earned: 82.8
    catalog_earned_first_party: 12.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 29.5
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oyster-hr/oyster-hr-2026-06-20T191300.png
security:
- kind: authentication
  name: Oyster HR Authentication
  slug: oyster-hr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Oyster HR Domain Security
  slug: oyster-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Oyster HR Trust Center
  slug: oyster-hr-trust-center
  summary_line: SOC 2
slug: oyster-hr
tags:
- Human Resources
- Global Employment
- Payroll
- Employer of Record
- Contractors
- Compliance
- Remote Work
website: https://www.oysterhr.com/
---
