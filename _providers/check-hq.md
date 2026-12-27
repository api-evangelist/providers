---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 0
  name: Check Agentic Access
  operation_count: 188
  slug: check-hq-agentic-access
  summary_line: 188 operations · 88 acting
api_count: 1
apis:
- description: The Check Payroll API is a comprehensive REST API for embedding end-to-end U.S. payroll inside another platform. It models companies, workplaces, employees, contractors, pay schedules, paydays, payrol
  name: Check Payroll API
  slug: payroll-api
- description: Check Components is a library of white-labeled, drop-in React UI elements that handle the highest-friction surfaces of embedded payroll — company onboarding, terms of service, bank linking, employee t
  name: Check Components
  slug: components
- description: The Check MCP Server exposes the Check Payroll API to AI tools and agents via the Model Context Protocol. It is offered as both a hosted (remote) endpoint requiring no infrastructure and a self-hosted
  name: Check MCP Server
  slug: mcp-server
- description: The Check Command-Line Interface is a Python-based CLI installed via the uv package manager that exposes 270 functions across 18 resource groups of the Check Payroll API. It is designed for shell scri
  name: Check CLI
  slug: cli
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Addresses API from Check — 1 operation(s) for addresses.
  name: Check Addresses API
  phrasing_intents:
  - id: validate-address
    intent: Validate an address
    question: How do I check whether an address is valid?
  phrasing_ops: 1
  slug: check-hq-addresses-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Agencies API from Check — 2 operation(s) for agencies.
  name: Check Agencies API
  phrasing_intents:
  - id: list-agencies
    intent: List agencies
    question: Which agencies are available for checking?
  - id: get-an-agency
    intent: Get an agency
    question: What details are stored for one agency?
  phrasing_ops: 2
  slug: check-hq-agencies-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Bank Accounts API from Check — 3 operation(s) for bank accounts.
  name: Check Bank Accounts API
  phrasing_intents:
  - id: create-a-bank-account
    intent: Add a bank account
    question: How do I add a bank account for an employee?
  - id: list-bank-accounts
    intent: List bank accounts
    question: Which bank accounts are set up for a company?
  - id: update-a-bank-account
    intent: Update a raw bank account
    question: Can I edit the details of a raw bank account?
  - id: delete-a-bank-account
    intent: Delete a bank account
    question: How do I remove a bank account?
  - id: reveal-account-number
    intent: Reveal a bank account number
    question: How do I get the real account number of a bank account?
  phrasing_ops: 5
  slug: check-hq-bank-accounts-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Benefits API from Check — 2 operation(s) for benefits.
  name: Check Benefits API
  phrasing_intents:
  - id: list-benefits
    intent: List employee benefits
    question: Which benefits does an employee have?
  - id: delete-an-employee-benefit
    intent: Delete an employee benefit
    question: How do I remove a benefit from an employee?
  phrasing_ops: 2
  slug: check-hq-benefits-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Communications API from Check — 2 operation(s) for communications.
  name: Check Communications API
  phrasing_intents:
  - id: list-communications
    intent: List communications
    question: How do I see all the emails and texts sent to a recipient?
  - id: get-a-communication
    intent: Get a communication
    question: How do I look up one email or text by its ID?
  phrasing_ops: 2
  slug: check-hq-communications-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Companies API from Check — 31 operation(s) for companies.
  name: Check Companies API
  phrasing_intents:
  - id: list-companies
    intent: List companies
    question: Which companies are set up in Check?
  - id: get_companies-company-id-credit-limit-usages
    intent: Check a company's credit limit usage
    question: How much of this company's credit limit has been used this week?
  - id: request-embedded-setup
    intent: Request embedded payroll setup for a company
    question: How do I get Check to set up payroll for a company I onboarded?
  - id: update-a-company
    intent: Update a company's profile
    question: How do I change a company's legal name or trade name?
  - id: company-business-details
    intent: Collect a company's core business details
    question: How do I collect the business details needed to onboard a company?
  - id: company-checklist-component
    intent: Generate a filing preparation checklist
    question: How do I generate a checklist for a company's tax filings?
  - id: company-connect-bank-account
    intent: Connect a company's bank account for payroll
    question: How do I connect a company's bank account so payroll can be funded?
  - id: company-employee-setup
    intent: Set company-defined employee attributes
    question: How do I define company-specific employee attributes for tax jurisdictions?
  phrasing_ops: 32
  slug: check-hq-companies-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Company Benefits API from Check — 2 operation(s) for company benefits.
  name: Check Company Benefits API
  phrasing_intents:
  - id: list-company-benefits
    intent: List a company's benefits
    question: What benefits does a company offer its employees?
  - id: delete-a-company-benefit
    intent: Delete a company benefit
    question: How do I remove a benefit from a company's offering?
  phrasing_ops: 2
  slug: check-hq-company-benefits-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Company Provided Documents API from Check — 1 operation(s) for company provided documents.
  name: Check Company Provided Documents API
  phrasing_intents:
  - id: create-a-company-provided-document
    intent: Create a company-provided document
    question: How do I create a document upload slot for a company?
  phrasing_ops: 1
  slug: check-hq-company-provided-documents-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Company Tax Elections API from Check — 1 operation(s) for company tax elections.
  name: Check Company Tax Elections API
  phrasing_intents:
  - id: list-company-tax-elections
    intent: List a company's tax elections
    question: Which taxes has a company elected to pay?
  - id: create-company-tax-elections
    intent: Set a company's tax elections
    question: Can I choose which tax codes a company files under?
  - id: update-company-tax-elections
    intent: Update a company's tax elections
    question: Can I change a company's tax elections after the fact?
  phrasing_ops: 3
  slug: check-hq-company-tax-elections-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Company Tax Params API from Check — 2 operation(s) for company tax params.
  name: Check Company Tax Params API
  phrasing_intents:
  - id: list-company-tax-parameters
    intent: List a company's tax parameters
    question: What tax parameters apply to a company in a given jurisdiction?
  - id: list-company-tax-parameter-settings
    intent: List a company's tax parameter settings
    question: Who set each tax parameter value for a company, and when?
  phrasing_ops: 2
  slug: check-hq-company-tax-params-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Contractor Payments API from Check — 3 operation(s) for contractor payments.
  name: Check Contractor Payments API
  phrasing_intents:
  - id: create-a-contractor-payment
    intent: Pay a contractor from a payroll
    question: How do I pay a contractor from a payroll run?
  - id: get-a-contractor-payment
    intent: Get a contractor payment
    question: What amount and status does a contractor payment have?
  - id: delete-a-contractor-payment
    intent: Delete a contractor payment
    question: Can I remove a contractor payment from a payroll?
  - id: get-a-paper-check-2
    intent: Get a paper check for a contractor payment
    question: How do I download the paper check for a contractor payment?
  phrasing_ops: 4
  slug: check-hq-contractor-payments-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Contractors API from Check — 7 operation(s) for contractors.
  name: Check Contractors API
  phrasing_intents:
  - id: list-contractors
    intent: List contractors
    question: Which contractors are on file for a company?
  - id: list-contractor-forms
    intent: List a contractor's forms
    question: What forms does a contractor need to fill out?
  - id: submit-a-contractor-form
    intent: Submit a contractor form
    question: How do I submit a contractor's onboarding form?
  - id: generate-contractor-onboard-link
    intent: Generate an onboard link for a contractor
    question: How do I send a contractor a link to onboard?
  - id: list-contractor-payments
    intent: List a contractor's payments
    question: Which payments have been made to a contractor?
  - id: get-a-contractor-pay-statement
    intent: Get a contractor's pay statement
    question: How do I download a contractor's paystub?
  - id: reveal-contractor-ssn
    intent: Reveal a contractor's SSN
    question: How do I unmask a contractor's SSN?
  phrasing_ops: 7
  slug: check-hq-contractors-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Corrections API from Check — 10 operation(s) for corrections.
  name: Check Corrections API
  phrasing_intents:
  - id: create-a-correction
    intent: Create a payroll correction
    question: How do I correct a company's pay history for a tax year?
  - id: list-corrections
    intent: List payroll corrections
    question: Which payroll corrections have I created for a company?
  - id: get-a-correction
    intent: Get a payroll correction
    question: What are the details of a payroll correction I created?
  - id: update-a-correction
    intent: Update a draft payroll correction
    question: Can I change the settlement date on a correction before it's approved?
  - id: delete-a-correction
    intent: Delete a draft payroll correction
    question: Can I delete a payroll correction that hasn't been approved yet?
  - id: approve-a-correction
    intent: Approve a payroll correction
    question: How do I approve a payroll correction so it can move money?
  - id: preview-a-correction
    intent: Preview a payroll correction
    question: Can I see how a payroll correction would rebalance closed quarters before approving it?
  - id: get-a-correction-receipt
    intent: Get a payroll correction receipt
    question: Where do I get the tax rollup for a payroll correction?
  phrasing_ops: 13
  slug: check-hq-corrections-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Documents API from Check — 7 operation(s) for documents.
  name: Check Documents API
  phrasing_intents:
  - id: list-company-authorization-documents
    intent: List a company's authorization documents
    question: Which authorization documents has a company filed?
  - id: list-company-tax-documents
    intent: List a company's tax documents
    question: What tax documents has a company filed?
  - id: list-contractor-tax-documents
    intent: List contractors' tax documents
    question: Which contractors have filed tax documents for a company?
  - id: list-employee-tax-documents
    intent: List employees' tax documents
    question: What tax documents have employees filed?
  - id: list-setup-documents
    intent: List setup documents
    question: What setup documents has Check generated for a company?
  - id: get-a-setup-document
    intent: Get a setup document
    question: When was a specific setup document generated?
  - id: download-a-setup-document
    intent: Download a setup document
    question: Can I download a setup document as a file?
  phrasing_ops: 7
  slug: check-hq-documents-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Earning Codes API from Check — 2 operation(s) for earning codes.
  name: Check Earning Codes API
  phrasing_intents:
  - id: create-an-earning-code
    intent: Create an earning code
    question: How do I add a new earning code for a company?
  - id: list-earning-codes
    intent: List earning codes
    question: Which earning codes are set up for my company?
  - id: get-an-earning-code
    intent: Get an earning code
    question: What type and calculation overrides does a specific earning code have?
  phrasing_ops: 3
  slug: check-hq-earning-codes-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Earning Rates API from Check — 2 operation(s) for earning rates.
  name: Check Earning Rates API
  phrasing_intents:
  - id: create-an-earning-rate
    intent: Create an earning rate
    question: How do I set a piecework rate for a contractor?
  - id: list-earning-rates
    intent: List earning rates
    question: What hourly and piecework rates are set for my employees?
  - id: get-an-earning-rate
    intent: Get an earning rate
    question: What does one earning rate include?
  - id: update-an-earning-rate
    intent: Update an earning rate
    question: Can I deactivate an earning rate without deleting it?
  phrasing_ops: 4
  slug: check-hq-earning-rates-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Employee Tax Elections API from Check — 1 operation(s) for employee tax elections.
  name: Check Employee Tax Elections API
  phrasing_intents:
  - id: list-employee-tax-elections
    intent: List employee tax elections
    question: Which tax elections apply to an employee as of a given date?
  - id: update-employee-tax-elections
    intent: Update employee tax elections
    question: How do I change an employee's tax elections?
  phrasing_ops: 2
  slug: check-hq-employee-tax-elections-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Employee Tax Params API from Check — 4 operation(s) for employee tax params.
  name: Check Employee Tax Params API
  phrasing_intents:
  - id: bulk-get-employee-tax-params
    intent: List all employees' tax parameters
    question: What tax parameters apply to every employee in a company?
  - id: bulk-get-employee-tax-parameter-settings
    intent: List all employee tax parameter settings
    question: Which employee tax parameter settings exist across the company?
  - id: bulk-update-employee-tax-parameters
    intent: Update many employees' tax parameters
    question: How do I bulk update tax parameters for several employees?
  - id: list-employees-tax-parameters
    intent: List one employee's tax parameters
    question: What tax parameters apply to a specific employee?
  - id: list-employee-tax-parameter-settings
    intent: List one employee's tax parameter settings
    question: Who set each of an employee's tax parameter values?
  phrasing_ops: 5
  slug: check-hq-employee-tax-params-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Employee Tax Statements API from Check — 2 operation(s) for employee tax statements.
  name: Check Employee Tax Statements API
  phrasing_intents:
  - id: list-employee-tax-statements
    intent: List employee tax statements
    question: How do I get tax statements for one employee?
  - id: employee-tax-statements-1
    intent: Get an employee tax statement
    question: Can I fetch one employee tax statement by ID?
  phrasing_ops: 2
  slug: check-hq-employee-tax-statements-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Employees API from Check — 5 operation(s) for employees.
  name: Check Employees API
  phrasing_intents:
  - id: list-employees
    intent: List employees
    question: Who are the employees at a company?
  - id: employee-tax-setup
    intent: Set up an employee's tax profile
    question: How do I collect a new employee's tax information?
  - id: employee-withholdings-setup
    intent: Complete federal and state withholding forms
    question: How do I get an employee to fill out their W-4?
  - id: get-an-employees-paystubs
    intent: List an employee's paystubs
    question: What paystubs have been issued to an employee?
  - id: reveal-employee-ssn
    intent: Reveal an employee's unmasked SSN
    question: How do I see the full SSN of an employee?
  phrasing_ops: 5
  slug: check-hq-employees-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The External Payrolls API from Check — 6 operation(s) for external payrolls.
  name: Check External Payrolls API
  phrasing_intents:
  - id: list-external-payrolls
    intent: List external payrolls
    question: Which external payrolls have been uploaded for a company?
  - id: create-an-external-payroll
    intent: Create an external payroll
    question: How do I import an external payroll from another payroll provider?
  - id: preview-an-external-payroll
    intent: Preview an external payroll
    question: What will an external payroll look like before I approve it?
  - id: get-an-external-payroll
    intent: Get an external payroll
    question: How do I view the items and payments on an external payroll?
  - id: update-an-external-payroll
    intent: Update an external payroll
    question: Can I change the payday on an external payroll that's attached to a correction?
  - id: delete-a-payroll-copy-1
    intent: Delete an external payroll
    question: How do I remove an external payroll I imported by mistake?
  - id: approve-an-external-payroll
    intent: Approve an external payroll
    question: How do I approve an external payroll so it can be processed?
  - id: reopen-a-pending-payroll
    intent: Reopen an approved external payroll
    question: How do I edit an external payroll after it has been approved?
  phrasing_ops: 9
  slug: check-hq-external-payrolls-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Filings API from Check — 4 operation(s) for filings.
  name: Check Filings API
  phrasing_intents:
  - id: list-company-filings
    intent: List a company's filings
    question: Which filings has a company submitted in a given year?
  - id: get-a-company-filing
    intent: Get a company filing
    question: What details are on a specific filing?
  - id: add-filing-blockers
    intent: Add blockers to a filing
    question: How do I block a filing so the customer must act?
  - id: remove-filing-blockers
    intent: Remove blockers from a filing
    question: Can I clear a blocker from a filing?
  phrasing_ops: 4
  slug: check-hq-filings-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Forms API from Check — 2 operation(s) for forms.
  name: Check Forms API
  phrasing_intents:
  - id: list-forms
    intent: List forms
    question: Which forms are available in a given state?
  - id: get-a-form
    intent: Get a form
    question: What does a specific form contain?
  phrasing_ops: 2
  slug: check-hq-forms-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Fulfillments API from Check — 3 operation(s) for fulfillments.
  name: Check Fulfillments API
  phrasing_intents:
  - id: get_fulfillments
    intent: List check fulfillments
    question: Which checks have been fulfilled for a company?
  - id: get_fulfillments-fulfillment
    intent: Get a check fulfillment
    question: What are the details of one fulfilled check?
  - id: get_fulfillments-fulfillment-receipt
    intent: Get a check fulfillment's receipt
    question: Where do I get the receipt for a fulfilled check?
  phrasing_ops: 3
  slug: check-hq-fulfillments-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Integrations API from Check — 6 operation(s) for integrations.
  name: Check Integrations API
  phrasing_intents:
  - id: list-integration-accesses
    intent: List integration access grants
    question: Which companies have granted integration access to a partner?
  - id: integration-partners
    intent: List integration partners
    question: Which integration partners are available?
  - id: get-an-integration-partner-copy
    intent: Get an integration partner
    question: What does a specific integration partner offer?
  - id: integration-partners-copy
    intent: Authorize an integration partner
    question: How do I let a partner access a company's data?
  - id: list-integration-permissions
    intent: List permissions granted to integrations
    question: Which integration partners have permissions on my account?
  - id: list-integration-permissions-copy
    intent: Get an integration permission
    question: What does a specific integration permission allow?
  phrasing_ops: 6
  slug: check-hq-integrations-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Logs API from Check — 2 operation(s) for logs.
  name: Check Logs API
  phrasing_intents:
  - id: list-logs
    intent: List API request logs
    question: Which API requests did my organization make recently?
  - id: get-a-log
    intent: Get an API request log
    question: How do I see the details of one API request log?
  phrasing_ops: 2
  slug: check-hq-logs-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Net Pay Splits API from Check — 1 operation(s) for net pay splits.
  name: Check Net Pay Splits API
  phrasing_intents:
  - id: create-net-pay-split
    intent: Split an employee's net pay across accounts
    question: How do I split an employee's net pay across several bank accounts?
  - id: list-net-pay-splits
    intent: List net pay splits
    question: How do I see how an employee's net pay is split across bank accounts?
  phrasing_ops: 2
  slug: check-hq-net-pay-splits-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Notifications API from Check — 2 operation(s) for notifications.
  name: Check Notifications API
  phrasing_intents:
  - id: list-notifications
    intent: List notifications
    question: Which notifications have been sent to a particular employee?
  - id: get-a-notification
    intent: Get a notification
    question: What does a single notification contain?
  phrasing_ops: 2
  slug: check-hq-notifications-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Pay Schedules API from Check — 3 operation(s) for pay schedules.
  name: Check Pay Schedules API
  phrasing_intents:
  - id: create-a-pay-schedule
    intent: Create a pay schedule
    question: How do I set up a new pay schedule for a company?
  - id: list-pay-schedules
    intent: List pay schedules
    question: Which pay schedules exist for a company?
  - id: get-a-pay-schedule
    intent: Get a pay schedule
    question: What frequency and first payday does a pay schedule have?
  - id: delete-a-pay-schedule
    intent: Delete a pay schedule
    question: Can I delete a pay schedule I no longer use?
  - id: get-paydays
    intent: List pay schedule paydays
    question: When are the paydays and approval deadlines for a pay schedule?
  phrasing_ops: 5
  slug: check-hq-pay-schedules-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Payments API from Check — 4 operation(s) for payments.
  name: Check Payments API
  phrasing_intents:
  - id: list-payments
    intent: List payments
    question: Which payments were made to a contractor?
  - id: cancel-a-payment
    intent: Cancel a payment
    question: How do I cancel a failed payment?
  - id: refund-a-payment
    intent: Refund a payment
    question: Can I refund a payment to a contractor?
  - id: retry-a-payment
    intent: Retry a payment
    question: Can I retry a payment with a different bank account?
  phrasing_ops: 4
  slug: check-hq-payments-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Payroll Items API from Check — 3 operation(s) for payroll items.
  name: Check Payroll Items API
  phrasing_intents:
  - id: create-a-payroll-item
    intent: Add a payroll item for an employee
    question: How do I record earnings for an employee on a payroll run?
  - id: list-payroll-items
    intent: List payroll items
    question: How do I see the earnings and deductions on a single employee's payroll item?
  - id: delete_payroll_items{payroll_item}-1
    intent: Delete payroll items by ID (legacy)
    question: Is there an older bulk payroll item delete that takes IDs in the query string?
  - id: delete-a-payroll-item
    intent: Delete a payroll item
    question: How do I remove one incorrect payroll item?
  - id: get-a-paper-check
    intent: Download a paper check for a payroll item
    question: How do I download the paper check for an employee's payroll item?
  phrasing_ops: 5
  slug: check-hq-payroll-items-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Payrolls API from Check — 12 operation(s) for payrolls.
  name: Check Payrolls API
  phrasing_intents:
  - id: create-payroll
    intent: Create a payroll
    question: How do I run a regular payroll for a company?
  - id: list-payrolls
    intent: List payrolls
    question: Which payrolls have been paid out?
  - id: get-payroll
    intent: Get a payroll
    question: What items and contractor payments are on a payroll?
  - id: update-payroll
    intent: Update a payroll
    question: Can I change the payday of an existing payroll?
  - id: delete-a-payroll
    intent: Delete a payroll
    question: Can I delete a payroll I no longer need?
  - id: approve-payroll
    intent: Approve a payroll
    question: How do I approve a payroll so it can be paid?
  - id: get-paper-checks
    intent: Generate paper checks for a payroll
    question: How do I generate paper checks for a payroll?
  - id: preview-payroll
    intent: Preview a payroll
    question: Can I see a preview of a payroll before approving it?
  phrasing_ops: 15
  slug: check-hq-payrolls-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Post Tax Deductions API from Check — 2 operation(s) for post tax deductions.
  name: Check Post Tax Deductions API
  phrasing_intents:
  - id: create-a-post-tax-deduction
    intent: Create a post-tax deduction
    question: How do I set up a child support garnishment deduction?
  - id: list-post-tax-deductions
    intent: List post-tax deductions
    question: Which post-tax deductions have been set up for an employee?
  - id: delete-a-post-tax-deduction
    intent: Delete a post-tax deduction
    question: How do I remove a post-tax deduction?
  phrasing_ops: 3
  slug: check-hq-post-tax-deductions-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Report Runs API from Check — 3 operation(s) for report runs.
  name: Check Report Runs API
  phrasing_intents:
  - id: create-a-report-run
    intent: Generate a payroll report
    question: How do I generate a payroll journal or summary report?
  - id: list-report-runs
    intent: List payroll report runs
    question: Which payroll reports have been generated for a company?
  - id: get-a-report-run
    intent: Get a report run
    question: Has my payroll report finished generating?
  - id: download-a-report-run
    intent: Download a completed report
    question: Where do I download the completed payroll report?
  phrasing_ops: 4
  slug: check-hq-report-runs-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Setups API from Check — 2 operation(s) for setups.
  name: Check Setups API
  phrasing_intents:
  - id: list-setups
    intent: List check setups
    question: Which check setups have been created most recently?
  - id: get-a-setup
    intent: Get a check setup
    question: What details does one check setup contain?
  phrasing_ops: 2
  slug: check-hq-setups-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Tax Packages API from Check — 3 operation(s) for tax packages.
  name: Check Tax Packages API
  phrasing_intents:
  - id: request-a-tax-package
    intent: Request a tax package
    question: How do I request a tax package for my company?
  - id: get-a-tax-package
    intent: Get a tax package
    question: What is the status of a tax package I requested?
  - id: download-a-tax-package
    intent: Download a tax package
    question: How do I download the ZIP of a finished tax package?
  phrasing_ops: 3
  slug: check-hq-tax-packages-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Taxes API from Check — 2 operation(s) for taxes.
  name: Check Taxes API
  phrasing_intents:
  - id: list-taxes
    intent: List payroll taxes Check tracks
    question: Which payroll taxes does Check support and remit?
  - id: get-a-tax
    intent: Get a payroll tax by ID
    question: How do I look up one payroll tax by its ID?
  phrasing_ops: 2
  slug: check-hq-taxes-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Usage API from Check — 2 operation(s) for usage.
  name: Check Usage API
  phrasing_intents:
  - id: list-usage-records
    intent: List usage records
    question: How do I see every usage record for a company?
  - id: list-usage-summaries
    intent: Summarize usage by category
    question: How do I get a usage summary per category?
  phrasing_ops: 2
  slug: check-hq-usage-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Webhook Configs API from Check — 2 operation(s) for webhook configs.
  name: Check Webhook Configs API
  phrasing_intents:
  - id: list-a-webhook-config
    intent: List webhook configurations
    question: Which webhook configs exist for my account?
  - id: delete-a-webhook-config
    intent: Delete a webhook config
    question: How do I remove a webhook config?
  - id: update-a-webhook-config
    intent: Update a webhook config
    question: How do I change the URL of a webhook config?
  phrasing_ops: 3
  slug: check-hq-webhook-configs-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Webhook Deliveries API from Check — 3 operation(s) for webhook deliveries.
  name: Check Webhook Deliveries API
  phrasing_intents:
  - id: list-webhook-deliveries
    intent: List webhook deliveries
    question: Which webhook deliveries did my provider send?
  - id: get-a-webhook-delivery
    intent: Get a webhook delivery
    question: What payload and status did a specific webhook delivery have?
  - id: retry-a-webhook-delivery-in-sandbox
    intent: Retry a webhook delivery
    question: Can I resend a failed webhook delivery in sandbox?
  phrasing_ops: 3
  slug: check-hq-webhook-deliveries-api
- baseURL: https://api.checkhq.com
  baseurl_source: declared
  description: The Workplaces API from Check — 2 operation(s) for workplaces.
  name: Check Workplaces API
  phrasing_intents:
  - id: create-a-workplace
    intent: Create a workplace
    question: How do I add a new workplace for payroll?
  - id: list-workplaces
    intent: List workplaces
    question: Which workplaces exist in my company?
  - id: update-a-workplace
    intent: Update a workplace
    question: Can I change the address of an existing workplace?
  phrasing_ops: 3
  slug: check-hq-workplaces-api
artifact_total: 64
common:
- group: operate
  href: https://artifacts.apis.io/check-hq/rate-limits/check-hq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/check-hq-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/check-hq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/check-hq/cli/check-hq-cli.yml
  title: ''
  type: CLI
  url: cli/check-hq-cli.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.checkhq.com/reference/versioning
- group: design
  href: https://artifacts.apis.io/check-hq/lifecycle/check-hq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/check-hq-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/check-hq/integrations/check-hq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/check-hq-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.checkhq.com/docs/employee-onboarding-api
- group: other
  href: https://artifacts.apis.io/check-hq/capabilities/check-hq-capability-edges.yml
  title: Check Business Capability Map
  type: CapabilityMap
  url: capabilities/check-hq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/check-hq/agentic-access/check-hq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/check-hq-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/check-hq/rules/check-hq-rules.yml
  title: ''
  type: Spectral
  url: rules/check-hq-rules.yml
- group: design
  href: https://artifacts.apis.io/check-hq/json-ld/check-hq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/check-hq-context.jsonld
- group: design
  href: https://artifacts.apis.io/check-hq/vocabulary/check-hq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/check-hq-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/check-hq/data-model/check-hq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/check-hq-data-model.yml
- group: design
  href: https://artifacts.apis.io/check-hq/conventions/check-hq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/check-hq-conventions.yml
- group: design
  href: https://artifacts.apis.io/check-hq/errors/check-hq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/check-hq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/check-hq/conformance/check-hq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/check-hq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/check-hq/llms/check-hq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/check-hq-llms.txt
- group: other
  href: https://artifacts.apis.io/check-hq/hosts/check-hq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/check-hq-hosts.yml
- group: other
  href: https://artifacts.apis.io/check-hq/vendors/check-hq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/check-hq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.checkhq.com/company/terms
- group: auth
  title: ''
  type: Security
  url: https://www.checkhq.com/company/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.checkhq.com/company/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.checkhq.com/company/press
- group: auth
  href: https://artifacts.apis.io/check-hq/authentication/check-hq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/check-hq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/check-hq/security/check-hq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/check-hq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/check-hq/security/check-hq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/check-hq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.checkhq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.checkhq.com
- group: start
  title: ''
  type: Portal
  url: https://console.checkhq.com
- group: start
  title: ''
  type: Console
  url: https://console.checkhq.com/login
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.checkhq.com
- group: company
  title: ''
  type: Blog
  url: https://www.checkhq.com/resources
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.checkhq.com/resources/changelog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.checkhq.com
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.checkhq.com/docs/status-page
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/checkhq
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.checkhq.com/llms.txt
- group: company
  title: ''
  type: Careers
  url: https://www.checkhq.com/company/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/check-technologies
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/check-2a75
- group: other
  title: ''
  type: Customers
  url: ''
- group: other
  title: ''
  type: Funding
  url: ''
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/check-technologies/mcp-server-check
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://docs.checkhq.com/docs/overview
- group: commercial
  href: https://artifacts.apis.io/check-hq/terms/check-hq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/check-hq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/check-hq/privacy/check-hq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/check-hq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/check-hq/eligibility/check-hq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/check-hq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/check-hq/ai-preferences/check-hq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/check-hq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/check-hq/data-license/check-hq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/check-hq-data-license.yml
created: '2026-05-25'
description: Check is an embedded payroll infrastructure platform that allows vertical SaaS, HR, workforce management, and financial services companies to natively offer payroll inside their own products. Check provides a comprehensive REST API, a library of white-labeled React components (Check Components and Check Onboard), a CLI, and a Model Context Protocol (MCP) server that together cover company and employee onboarding, pay schedules, payroll preview and approval, contractor payments, tax calculation, multi-state withholdings, tax filings, tax deposits, money movement, paystubs, garnishments, post-tax deductions, net pay splits, benefits (health, 401k, workers' comp), W-2 and 1099 generation, and webhook event delivery. Check operates in all 50 U.S. states plus D.C., has been incubated and led-funded by Stripe (Series B and Series C), and powers payroll for partners such as Homebase, ServiceTitan, 7shifts, Housecall Pro, Wave, Zoho, and Procare — collectively paying more than 1M employees
  across 35,000+ businesses and moving $15B+ annually.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/check-hq.png
json_schemas:
- name: EarningRate
  property_count: 9
  slug: check-hq-earning-rate
- name: Log
  property_count: 13
  slug: check-hq-log
jsonld:
- class_count: 2
  name: Check Hq Context
  property_count: 21
  slug: check-hq-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at docs.checkhq.com over HTTP.
  name: Check MCP Server
  slug: check-hq
modified: '2026-07-12'
name: Check
nav: Providers
network: true
overview: 'Check publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Addresses API, Agencies API, Bank Accounts API, and 42 more. Tagged areas include Payroll, Embedded Payroll, Payroll Infrastructure, Payroll API, and Tax Filing.


  The Check catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Check''s developer surface includes CLI, getting-started guide, authentication, documentation, developer portal, developer console, sandbox, and 40 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 8
  name: Check Rate Limits
  slug: check-hq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Check API Rules
  rule_count: 50
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 12
  slug: check-hq-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 18.8
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.58
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 69.2
    discoverability: 68.3
    operational_transparency: 85.7
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/check-hq/check-hq-2026-06-20T174239.png
security:
- kind: authentication
  name: Check Authentication
  slug: check-hq-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Check Domain Security
  slug: check-hq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Check Vulnerability Disclosure
  slug: check-hq-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: check-hq-create-and-approve-payroll
  slug: check-hq-create-and-approve-payroll
  url: https://artifacts.apis.io/check-hq/skills/check-hq-create-and-approve-payroll.md
- name: check-hq-create-company-setup
  slug: check-hq-create-company-setup
  url: https://artifacts.apis.io/check-hq/skills/check-hq-create-company-setup.md
- name: check-hq-webhook-delivery-retry
  slug: check-hq-webhook-delivery-retry
  url: https://artifacts.apis.io/check-hq/skills/check-hq-webhook-delivery-retry.md
slug: check-hq
solutions:
- description: Drop-in Components let early-stage platforms launch payroll quickly without bespoke UI.
  name: Startups
- description: Flexible API enables deeply customized payroll experiences for large vertical SaaS and workforce platforms.
  name: Enterprise Platforms
- description: Couple scheduling and timekeeping with end-to-end payroll, taxes, and money movement.
  name: Workforce Management
- description: Embed native payroll inside industry-specific software for trades, hospitality, fitness, and more.
  name: Vertical SaaS
- description: Sync payroll journals and tax events into accounting platforms with workplace breakdowns.
  name: Accounting and Financial Management
tags:
- Payroll
- Embedded Payroll
- Payroll Infrastructure
- Payroll API
- Tax Filing
- Tax Calculation
- Money Movement
- Human Resources
- Workforce Management
- Fintech
- Compensation
- Benefits
- '1099'
- W-2
- Contractor Payments
- Embedded Finance
website: https://www.checkhq.com
---
