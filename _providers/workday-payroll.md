---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Workday Payroll Agentic Access
  operation_count: 53
  slug: workday-payroll-agentic-access
  summary_line: 53 operations · 15 acting
api_count: 5
apis:
- baseURL: https://api.workday.com/asor/v1
  baseurl_source: contract
  description: To view and maintain Agent Definitions with the Agent System of Record.
  name: Workday Payroll Agent Definition API
  phrasing_intents:
  - id: getAgentDefinition
    intent: Get an agent definition with its skills and tools
    question: What skills and tools does my Workday agent definition include?
  - id: postAgentDefinition
    intent: Create or update an agent definition
    question: How do I register an agent with Workday that can call specific APIs?
  phrasing_ops: 2
  slug: workday-payroll-agentdefinition-api
- baseURL: https://api.workday.com/payroll/v1
  baseurl_source: declared
  description: Manage deduction codes and worker deductions
  name: Workday Payroll Deductions API
  phrasing_intents:
  - id: listWorkerDeductions
    intent: List a worker's payroll deductions
    question: What benefits, retirement and garnishment deductions does a worker have?
  - id: listDeductionCodes
    intent: List payroll deduction codes
    question: Which deduction codes are configured for payroll deductions?
  phrasing_ops: 2
  slug: workday-payroll-deductions-api
- baseURL: https://api.workday.com/payroll/v1
  baseurl_source: declared
  description: Manage earning codes and worker earnings
  name: Workday Payroll Earnings API
  phrasing_intents:
  - id: listWorkerEarnings
    intent: List a worker's earnings
    question: What regular pay, overtime and bonuses has a worker earned?
  - id: listEarningCodes
    intent: List earning codes
    question: Which earning codes define regular pay, overtime and bonuses?
  phrasing_ops: 2
  slug: workday-payroll-earnings-api
- baseURL: https://api.workday.com/payroll-input/v1
  baseurl_source: contract
  description: Manage batch submissions of payroll input data
  name: Workday Payroll Input Batches API
  phrasing_intents:
  - id: listInputBatches
    intent: List payroll input batches
    question: Which payroll input batches have been submitted and what is their status?
  - id: createInputBatch
    intent: Submit a payroll input batch
    question: How do I submit a batch of earnings and deductions for payroll processing?
  - id: getInputBatch
    intent: Check a payroll input batch
    question: Has my payroll input batch been processed yet?
  phrasing_ops: 3
  slug: workday-payroll-input-batches-api
- baseURL: https://api.workday.com/payroll-input/v1
  baseurl_source: contract
  description: Submit and manage one-time payment requests
  name: Workday Payroll One-Time Payments API
  phrasing_intents:
  - id: listOneTimePayments
    intent: List one-time payments
    question: Which one-time payments have I submitted?
  - id: createOneTimePayment
    intent: Submit a one-time payment
    question: How do I pay a worker a bonus or relocation allowance?
  - id: getOneTimePayment
    intent: Get a one-time payment
    question: What are the details of a one-time payment I submitted?
  - id: updateOneTimePayment
    intent: Update a pending one-time payment
    question: Can I change the amount of a one-time payment I already submitted?
  - id: deleteOneTimePayment
    intent: Delete a pending one-time payment
    question: Can I cancel a one-time payment before it's processed?
  phrasing_ops: 5
  slug: workday-payroll-one-time-payments-api
- baseURL: https://api.workday.com/payroll/v1
  baseurl_source: declared
  description: Configure and manage pay groups for organizing payroll
  name: Workday Payroll Pay Groups API
  phrasing_intents:
  - id: listPayGroups
    intent: List payroll pay groups
    question: Which pay groups are configured for payroll processing?
  - id: getPayGroup
    intent: Get a payroll pay group
    question: What are the settings of one pay group?
  - id: listPayGroupWorkers
    intent: List workers in a pay group
    question: Which employees are assigned to a pay group?
  phrasing_ops: 3
  slug: workday-payroll-pay-groups-api
- baseURL: https://api.workday.com/payroll/v1
  baseurl_source: declared
  description: Manage payroll processing runs and their lifecycle
  name: Workday Payroll Pay Runs API
  phrasing_intents:
  - id: listPayRuns
    intent: List payroll runs
    question: Which payroll runs have been processed for a pay group?
  - id: createPayRun
    intent: Start a payroll run
    question: How do I kick off a new payroll run for a pay group?
  - id: getPayRun
    intent: Get a payroll run
    question: What are the details of a specific payroll run?
  - id: updatePayRun
    intent: Update a payroll run
    question: Can I change the payment date of a payroll run?
  - id: completePayRun
    intent: Complete a payroll run
    question: How do I finalize a payroll run so payments go out?
  phrasing_ops: 5
  slug: workday-payroll-pay-runs-api
- baseURL: https://api.workday.com/payroll-results/v1
  baseurl_source: contract
  description: Manage worker payment election and distribution details
  name: Workday Payroll Payment Elections API
  phrasing_intents:
  - id: listWorkerPaymentElections
    intent: List a worker's payment elections
    question: Which direct deposit accounts and distribution amounts has a worker elected?
  phrasing_ops: 1
  slug: workday-payroll-payment-elections-api
- baseURL: https://api.workday.com/payroll-results/v1
  baseurl_source: contract
  description: Retrieve payment processing results and details
  name: Workday Payroll Payment Results API
  phrasing_intents:
  - id: listPayRunPayments
    intent: List payments from a pay run
    question: Which direct deposits and checks did a completed pay run generate?
  - id: getPayment
    intent: Get a payment transaction
    question: What amount and settlement status does a specific payment have?
  phrasing_ops: 2
  slug: workday-payroll-payment-results-api
- baseURL: https://api.workday.com/payroll-input/v1
  baseurl_source: contract
  description: Create and manage payroll adjustments and corrections
  name: Workday Payroll Adjustments API
  phrasing_intents:
  - id: listPayrollAdjustments
    intent: List payroll adjustments
    question: Which corrections have been made to our payroll data?
  - id: createPayrollAdjustment
    intent: Correct or reverse payroll data
    question: How do I correct a mistake in a worker's pay run?
  - id: getPayrollAdjustment
    intent: Get a payroll adjustment
    question: What are the details of a specific payroll adjustment?
  phrasing_ops: 3
  slug: workday-payroll-payroll-adjustments-api
- baseURL: https://api.workday.com/payroll/v1
  baseurl_source: declared
  description: Trigger and monitor payroll calculation processes
  name: Workday Payroll Calculations API
  phrasing_intents:
  - id: calculatePayRun
    intent: Calculate a pay run
    question: How do I process earnings, deductions and taxes for a pay run?
  phrasing_ops: 1
  slug: workday-payroll-payroll-calculations-api
- baseURL: https://api.workday.com/payroll-results/v1
  baseurl_source: contract
  description: Access aggregated payroll result summaries
  name: Workday Payroll Summaries API
  phrasing_intents:
  - id: getPayRunResults
    intent: Get totals for a completed pay run
    question: What were the total earnings, deductions and taxes for a completed pay run?
  - id: listPayRunWorkerResults
    intent: List each worker's pay results for a pay run
    question: How do I see gross, deductions and net pay for every worker in a completed pay run?
  - id: getPayRunWorkerResult
    intent: Get one worker's pay results for a pay run
    question: What were the gross, deductions and net pay for a specific worker in a completed pay run?
  phrasing_ops: 3
  slug: workday-payroll-payroll-summaries-api
- baseURL: https://api.workday.com/payroll-results/v1
  baseurl_source: contract
  description: Access worker payslip and pay statement data
  name: Workday Payroll Payslips API
  phrasing_intents:
  - id: listWorkerPayslips
    intent: List a worker's payslips
    question: What earnings and deductions are on a worker's payslips?
  - id: getWorkerPayslip
    intent: Get a worker's payslip
    question: How do I see the net pay and taxes on one payslip?
  phrasing_ops: 2
  slug: workday-payroll-payslips-api
- baseURL: https://api.workday.com/payroll-input/v1
  baseurl_source: contract
  description: Submit supplemental earnings such as bonuses and commissions
  name: Workday Payroll Supplemental Earnings API
  phrasing_intents:
  - id: listSupplementalEarnings
    intent: List supplemental earnings
    question: Which bonuses and commissions have been submitted as supplemental earnings?
  - id: createSupplementalEarning
    intent: Submit a supplemental earning
    question: How do I add a bonus to a worker's next payroll run?
  - id: getSupplementalEarning
    intent: Get a supplemental earning
    question: What are the details of a specific supplemental earning?
  - id: deleteSupplementalEarning
    intent: Delete a pending supplemental earning
    question: Can I remove a supplemental earning before it's processed?
  phrasing_ops: 4
  slug: workday-payroll-supplemental-earnings-api
- baseURL: https://api.workday.com/tax/v1
  baseurl_source: contract
  description: View and manage tax calculation results
  name: Workday Payroll Tax Calculations API
  phrasing_intents:
  - id: listPayRunTaxResults
    intent: List tax results for a pay run
    question: What taxes were calculated for a completed pay run?
  - id: getWorkerTaxSummary
    intent: Get a worker's year-to-date tax summary
    question: How much has a worker had withheld in taxes so far this year?
  phrasing_ops: 2
  slug: workday-payroll-tax-calculations-api
- baseURL: https://api.workday.com/tax/v1
  baseurl_source: contract
  description: Access and manage worker tax elections (W-4, state forms)
  name: Workday Payroll Tax Elections API
  phrasing_intents:
  - id: listWorkerTaxElections
    intent: List a worker's tax elections
    question: What federal and state W-4 elections does a worker have on file?
  - id: createWorkerTaxElection
    intent: Submit a worker's tax election
    question: How do I submit a new W-4 or state withholding form for an employee?
  - id: getWorkerTaxElection
    intent: Get one worker tax election
    question: What does a specific tax election for an employee contain?
  phrasing_ops: 3
  slug: workday-payroll-tax-elections-api
- baseURL: https://api.workday.com/tax/v1
  baseurl_source: contract
  description: Access tax filing data and compliance reports
  name: Workday Payroll Tax Filing API
  phrasing_intents:
  - id: listTaxFilings
    intent: List tax filings
    question: Which quarterly and annual tax filings exist for a year?
  - id: getTaxFiling
    intent: Get a tax filing
    question: What are the details of a specific tax filing?
  phrasing_ops: 2
  slug: workday-payroll-tax-filing-api
- baseURL: https://api.workday.com/tax/v1
  baseurl_source: contract
  description: Retrieve tax jurisdiction and authority information
  name: Workday Payroll Tax Jurisdictions API
  phrasing_intents:
  - id: listTaxJurisdictions
    intent: List payroll tax jurisdictions
    question: Which federal, state and local tax jurisdictions are configured for payroll?
  - id: getTaxJurisdiction
    intent: Get a payroll tax jurisdiction
    question: What tax types and rates apply in a specific jurisdiction?
  phrasing_ops: 2
  slug: workday-payroll-tax-jurisdictions-api
- baseURL: https://api.workday.com/tax/v1
  baseurl_source: contract
  description: Manage worker tax withholding configurations
  name: Workday Payroll Tax Withholdings API
  phrasing_intents:
  - id: listWorkerTaxWithholdings
    intent: List a worker's tax withholdings
    question: What federal, state and local tax withholdings are configured for a worker?
  - id: getWorkerTaxWithholding
    intent: Get one worker's tax withholding
    question: What does a specific withholding rule look like for one worker?
  - id: updateWorkerTaxWithholding
    intent: Update a worker tax withholding
    question: How do I change an employee's filing status or allowances?
  phrasing_ops: 3
  slug: workday-payroll-tax-withholdings-api
- baseURL: https://api.workday.com/payroll-input/v1
  baseurl_source: contract
  description: Submit time off and leave inputs for payroll processing
  name: Workday Payroll Time Off Inputs API
  phrasing_intents:
  - id: listWorkerTimeOffInputs
    intent: List a worker's time off inputs
    question: Which time off inputs have been recorded for a worker?
  - id: createWorkerTimeOffInput
    intent: Submit a time off input for payroll
    question: How do I record a vacation day for a worker so it shows up in payroll?
  phrasing_ops: 2
  slug: workday-payroll-time-off-inputs-api
- baseURL: https://api.workday.com/payroll/v1
  baseurl_source: declared
  description: Access worker payroll data and compensation details
  name: Workday Payroll Workers API
  phrasing_intents:
  - id: getWorkerPayrollDetails
    intent: Get a worker's payroll details
    question: Which pay group and payment method is assigned to a worker?
  phrasing_ops: 1
  slug: workday-payroll-workers-api
artifact_total: 324
collections:
- collection_type: postman
  name: Workday Payroll Input Deductions agentDefinition API
  slug: postman-workday-payroll-agentdefinition-api
- collection_type: postman
  name: Workday Payroll Input Deductions API
  slug: postman-workday-payroll-deductions-api
- collection_type: postman
  name: Workday Payroll Input Deductions Earnings API
  slug: postman-workday-payroll-earnings-api
- collection_type: postman
  name: Workday Payroll Input Deductions Input Batches API
  slug: postman-workday-payroll-input-batches-api
- collection_type: postman
  name: Workday Payroll Input Deductions One-Time Payments API
  slug: postman-workday-payroll-one-time-payments-api
- collection_type: postman
  name: Workday Payroll Input Deductions Pay Groups API
  slug: postman-workday-payroll-pay-groups-api
- collection_type: postman
  name: Workday Payroll Input Deductions Pay Runs API
  slug: postman-workday-payroll-pay-runs-api
- collection_type: postman
  name: Workday Payroll Input Deductions Payment Elections API
  slug: postman-workday-payroll-payment-elections-api
- collection_type: postman
  name: Workday Payroll Input Deductions Payment Results API
  slug: postman-workday-payroll-payment-results-api
- collection_type: postman
  name: Workday Payroll Input Deductions Payroll Adjustments API
  slug: postman-workday-payroll-payroll-adjustments-api
- collection_type: postman
  name: Workday Payroll Input Deductions Payroll Calculations API
  slug: postman-workday-payroll-payroll-calculations-api
- collection_type: postman
  name: Workday Payroll Input Deductions Payroll Summaries API
  slug: postman-workday-payroll-payroll-summaries-api
- collection_type: postman
  name: Workday Payroll Input Deductions Payslips API
  slug: postman-workday-payroll-payslips-api
- collection_type: postman
  name: Workday Payroll Input Deductions Supplemental Earnings API
  slug: postman-workday-payroll-supplemental-earnings-api
- collection_type: postman
  name: Workday Payroll Input Deductions Tax Calculations API
  slug: postman-workday-payroll-tax-calculations-api
- collection_type: postman
  name: Workday Payroll Input Deductions Tax Elections API
  slug: postman-workday-payroll-tax-elections-api
- collection_type: postman
  name: Workday Payroll Input Deductions Tax Filing API
  slug: postman-workday-payroll-tax-filing-api
- collection_type: postman
  name: Workday Payroll Input Deductions Tax Jurisdictions API
  slug: postman-workday-payroll-tax-jurisdictions-api
- collection_type: postman
  name: Workday Payroll Input Deductions Tax Withholdings API
  slug: postman-workday-payroll-tax-withholdings-api
- collection_type: postman
  name: Workday Payroll Input Deductions Time Off Inputs API
  slug: postman-workday-payroll-time-off-inputs-api
- collection_type: postman
  name: Workday Payroll Input Deductions Workers API
  slug: postman-workday-payroll-workers-api
- collection_type: open
  name: Workday Payroll Input Deductions agentDefinition API
  slug: open-workday-payroll-agentdefinition-api
- collection_type: open
  name: Workday Payroll Input Deductions API
  slug: open-workday-payroll-deductions-api
- collection_type: open
  name: Workday Payroll Input Deductions Earnings API
  slug: open-workday-payroll-earnings-api
- collection_type: open
  name: Workday Payroll Input Deductions Input Batches API
  slug: open-workday-payroll-input-batches-api
- collection_type: open
  name: Workday Payroll Input Deductions One-Time Payments API
  slug: open-workday-payroll-one-time-payments-api
- collection_type: open
  name: Workday Payroll Input Deductions Pay Groups API
  slug: open-workday-payroll-pay-groups-api
- collection_type: open
  name: Workday Payroll Input Deductions Pay Runs API
  slug: open-workday-payroll-pay-runs-api
- collection_type: open
  name: Workday Payroll Input Deductions Payment Elections API
  slug: open-workday-payroll-payment-elections-api
- collection_type: open
  name: Workday Payroll Input Deductions Payment Results API
  slug: open-workday-payroll-payment-results-api
- collection_type: open
  name: Workday Payroll Input Deductions Payroll Adjustments API
  slug: open-workday-payroll-payroll-adjustments-api
- collection_type: open
  name: Workday Payroll Input Deductions Payroll Calculations API
  slug: open-workday-payroll-payroll-calculations-api
- collection_type: open
  name: Workday Payroll Input API
  slug: open-workday-payroll-payroll-input
- collection_type: open
  name: Workday Payroll Results API
  slug: open-workday-payroll-payroll-results
- collection_type: open
  name: Workday Payroll Input Deductions Payroll Summaries API
  slug: open-workday-payroll-payroll-summaries-api
- collection_type: open
  name: Workday Payroll API
  slug: open-workday-payroll-payroll
- collection_type: open
  name: Workday Payroll Input Deductions Payslips API
  slug: open-workday-payroll-payslips-api
- collection_type: open
  name: Workday Payroll Input Deductions Supplemental Earnings API
  slug: open-workday-payroll-supplemental-earnings-api
- collection_type: open
  name: Workday Payroll Input Deductions Tax Calculations API
  slug: open-workday-payroll-tax-calculations-api
- collection_type: open
  name: Workday Payroll Input Deductions Tax Elections API
  slug: open-workday-payroll-tax-elections-api
- collection_type: open
  name: Workday Payroll Input Deductions Tax Filing API
  slug: open-workday-payroll-tax-filing-api
- collection_type: open
  name: Workday Payroll Input Deductions Tax Jurisdictions API
  slug: open-workday-payroll-tax-jurisdictions-api
- collection_type: open
  name: Workday Payroll Input Deductions Tax Withholdings API
  slug: open-workday-payroll-tax-withholdings-api
- collection_type: open
  name: Workday Payroll Workday Tax API
  slug: open-workday-payroll-tax
- collection_type: open
  name: Workday Payroll Input Deductions Time Off Inputs API
  slug: open-workday-payroll-time-off-inputs-api
- collection_type: open
  name: Workday Payroll Input Deductions Workers API
  slug: open-workday-payroll-workers-api
common:
- group: commercial
  href: https://artifacts.apis.io/workday-payroll/plans/workday-payroll-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-payroll-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workday-payroll/rate-limits/workday-payroll-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workday-payroll-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workday-payroll/finops/workday-payroll-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-payroll-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-payroll/capabilities/workday-payroll-capability-edges.yml
  title: Workday Payroll Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-payroll-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-payroll/overview
- group: agent
  href: https://artifacts.apis.io/workday-payroll/agentic-access/workday-payroll-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-payroll-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-payroll/security/workday-payroll-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-payroll-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-payroll/security/workday-payroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-payroll-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-payroll/authentication/workday-payroll-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-payroll-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://newsroom.workday.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.workday.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.workday.com/developer/studio/en-us/getting-started.html
- group: auth
  title: ''
  type: Authentication
  url: https://doc.workday.com/admin-guide/en-us/authentication/authentication.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workday.com/
- group: auth
  title: ''
  type: Security
  url: https://www.workday.com/en-us/why-workday/security.html
- group: design
  href: https://artifacts.apis.io/workday-payroll/json-ld/workday-payroll-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-payroll-context.jsonld
- group: docs
  href: https://artifacts.apis.io/workday-payroll/json-schema/workday-payroll-pay-run-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-payroll-pay-run-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-payroll/json-schema/workday-payroll-payslip-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/workday-payroll-payslip-schema.json
- group: design
  href: https://artifacts.apis.io/workday-payroll/json-structure/workday-payroll-pay-run-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/workday-payroll-pay-run-structure.json
- group: design
  href: https://artifacts.apis.io/workday-payroll/json-structure/workday-payroll-payslip-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/workday-payroll-payslip-structure.json
- group: build
  href: https://artifacts.apis.io/workday-payroll/examples/workday-payroll-pay-run-example.json
  title: ''
  type: Examples
  url: examples/workday-payroll-pay-run-example.json
- group: build
  href: https://artifacts.apis.io/workday-payroll/examples/workday-payroll-payslip-example.json
  title: ''
  type: Examples
  url: examples/workday-payroll-payslip-example.json
- group: design
  href: https://artifacts.apis.io/workday-payroll/rules/workday-payroll-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-payroll-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-payroll/vocabulary/workday-payroll-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-payroll-vocabulary.yml
- group: build
  title: Report-as-a-Service Python Client
  type: Tools
  url: https://github.com/Workday/raas-python
- group: build
  title: Workday Everywhere SDK
  type: Tools
  url: https://github.com/Workday/everywhere
- group: build
  title: Agent System of Record API
  type: Tools
  url: https://github.com/Workday/asor
- group: other
  href: https://artifacts.apis.io/workday-payroll/privacy/workday-payroll-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-payroll-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-payroll/compliance/workday-payroll-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-payroll-compliance.yml
created: '2024-01-01'
description: Workday Payroll provides comprehensive APIs for managing payroll operations, employee compensation, tax calculations, and payment processing within the Workday platform.
examples:
- key_count: 6
  name: Payroll Calculation Status Example
  slug: payroll-calculation-status-example
- key_count: 4
  name: Payroll Create Pay Run Request Example
  slug: payroll-create-pay-run-request-example
- key_count: 2
  name: Payroll Deduction Code Collection Example
  slug: payroll-deduction-code-collection-example
- key_count: 5
  name: Payroll Deduction Code Example
  slug: payroll-deduction-code-example
- key_count: 2
  name: Payroll Deduction Code Ref Example
  slug: payroll-deduction-code-ref-example
- key_count: 2
  name: Payroll Deduction Collection Example
  slug: payroll-deduction-collection-example
- key_count: 7
  name: Payroll Deduction Example
  slug: payroll-deduction-example
- key_count: 2
  name: Payroll Earning Code Collection Example
  slug: payroll-earning-code-collection-example
- key_count: 5
  name: Payroll Earning Code Example
  slug: payroll-earning-code-example
- key_count: 2
  name: Payroll Earning Code Ref Example
  slug: payroll-earning-code-ref-example
- key_count: 2
  name: Payroll Earning Collection Example
  slug: payroll-earning-collection-example
- key_count: 7
  name: Payroll Earning Example
  slug: payroll-earning-example
- key_count: 2
  name: Payroll Input Adjustment Collection Example
  slug: payroll-input-adjustment-collection-example
- key_count: 12
  name: Payroll Input Adjustment Example
  slug: payroll-input-adjustment-example
- key_count: 9
  name: Payroll Input Create Adjustment Request Example
  slug: payroll-input-create-adjustment-request-example
- key_count: 2
  name: Payroll Input Create Input Batch Request Example
  slug: payroll-input-create-input-batch-request-example
- key_count: 6
  name: Payroll Input Create One Time Payment Request Example
  slug: payroll-input-create-one-time-payment-request-example
- key_count: 7
  name: Payroll Input Create Supplemental Earning Request Example
  slug: payroll-input-create-supplemental-earning-request-example
- key_count: 5
  name: Payroll Input Create Time Off Input Request Example
  slug: payroll-input-create-time-off-input-request-example
- key_count: 2
  name: Payroll Input Input Batch Collection Example
  slug: payroll-input-input-batch-collection-example
- key_count: 9
  name: Payroll Input Input Batch Example
  slug: payroll-input-input-batch-example
- key_count: 7
  name: Payroll Input Input Record Example
  slug: payroll-input-input-record-example
- key_count: 2
  name: Payroll Input One Time Payment Collection Example
  slug: payroll-input-one-time-payment-collection-example
- key_count: 10
  name: Payroll Input One Time Payment Example
  slug: payroll-input-one-time-payment-example
- key_count: 2
  name: Payroll Input Supplemental Earning Collection Example
  slug: payroll-input-supplemental-earning-collection-example
- key_count: 10
  name: Payroll Input Supplemental Earning Example
  slug: payroll-input-supplemental-earning-example
- key_count: 2
  name: Payroll Input Time Off Input Collection Example
  slug: payroll-input-time-off-input-collection-example
- key_count: 8
  name: Payroll Input Time Off Input Example
  slug: payroll-input-time-off-input-example
- key_count: 3
  name: Payroll Input Update One Time Payment Request Example
  slug: payroll-input-update-one-time-payment-request-example
- key_count: 2
  name: Payroll Input Worker Ref Example
  slug: payroll-input-worker-ref-example
- key_count: 2
  name: Payroll Pay Group Collection Example
  slug: payroll-pay-group-collection-example
- key_count: 8
  name: Payroll Pay Group Example
  slug: payroll-pay-group-example
- key_count: 2
  name: Payroll Pay Group Ref Example
  slug: payroll-pay-group-ref-example
- key_count: 2
  name: Payroll Pay Period Example
  slug: payroll-pay-period-example
- key_count: 2
  name: Payroll Pay Run Collection Example
  slug: payroll-pay-run-collection-example
- key_count: 15
  name: Payroll Pay Run Example
  slug: payroll-pay-run-example
- key_count: 2
  name: Payroll Results Pay Period Example
  slug: payroll-results-pay-period-example
- key_count: 10
  name: Payroll Results Pay Run Result Example
  slug: payroll-results-pay-run-result-example
- key_count: 2
  name: Payroll Results Payment Collection Example
  slug: payroll-results-payment-collection-example
- key_count: 2
  name: Payroll Results Payment Election Collection Example
  slug: payroll-results-payment-election-collection-example
- key_count: 10
  name: Payroll Results Payment Election Example
  slug: payroll-results-payment-election-example
- key_count: 11
  name: Payroll Results Payment Example
  slug: payroll-results-payment-example
- key_count: 2
  name: Payroll Results Payslip Collection Example
  slug: payroll-results-payslip-collection-example
- key_count: 6
  name: Payroll Results Payslip Deduction Line Example
  slug: payroll-results-payslip-deduction-line-example
- key_count: 5
  name: Payroll Results Payslip Earning Line Example
  slug: payroll-results-payslip-earning-line-example
- key_count: 16
  name: Payroll Results Payslip Example
  slug: payroll-results-payslip-example
- key_count: 4
  name: Payroll Results Payslip Tax Line Example
  slug: payroll-results-payslip-tax-line-example
- key_count: 2
  name: Payroll Results Worker Ref Example
  slug: payroll-results-worker-ref-example
- key_count: 2
  name: Payroll Results Worker Result Collection Example
  slug: payroll-results-worker-result-collection-example
- key_count: 8
  name: Payroll Results Worker Result Example
  slug: payroll-results-worker-result-example
- key_count: 2
  name: Payroll Update Pay Run Request Example
  slug: payroll-update-pay-run-request-example
- key_count: 2
  name: Payroll Worker Collection Example
  slug: payroll-worker-collection-example
- key_count: 9
  name: Payroll Worker Payroll Details Example
  slug: payroll-worker-payroll-details-example
- key_count: 2
  name: Payroll Worker Ref Example
  slug: payroll-worker-ref-example
- key_count: 9
  name: Tax Create Tax Election Request Example
  slug: tax-create-tax-election-request-example
- key_count: 2
  name: Tax Tax Election Collection Example
  slug: tax-tax-election-collection-example
- key_count: 12
  name: Tax Tax Election Example
  slug: tax-tax-election-example
- key_count: 2
  name: Tax Tax Filing Collection Example
  slug: tax-tax-filing-collection-example
- key_count: 13
  name: Tax Tax Filing Example
  slug: tax-tax-filing-example
- key_count: 2
  name: Tax Tax Jurisdiction Collection Example
  slug: tax-tax-jurisdiction-collection-example
- key_count: 8
  name: Tax Tax Jurisdiction Example
  slug: tax-tax-jurisdiction-example
- key_count: 2
  name: Tax Tax Jurisdiction Ref Example
  slug: tax-tax-jurisdiction-ref-example
- key_count: 2
  name: Tax Tax Result Collection Example
  slug: tax-tax-result-collection-example
- key_count: 6
  name: Tax Tax Result Example
  slug: tax-tax-result-example
- key_count: 2
  name: Tax Tax Withholding Collection Example
  slug: tax-tax-withholding-collection-example
- key_count: 9
  name: Tax Tax Withholding Example
  slug: tax-tax-withholding-example
- key_count: 4
  name: Tax Update Tax Withholding Request Example
  slug: tax-update-tax-withholding-request-example
- key_count: 2
  name: Tax Worker Ref Example
  slug: tax-worker-ref-example
- key_count: 11
  name: Tax Worker Tax Summary Example
  slug: tax-worker-tax-summary-example
- key_count: 2
  name: Workday Payroll Create One Time Payment Example
  slug: workday-payroll-create-one-time-payment-example
- key_count: 2
  name: Workday Payroll Get Worker Payslip Example
  slug: workday-payroll-get-worker-payslip-example
- key_count: 2
  name: Workday Payroll List Pay Runs Example
  slug: workday-payroll-list-pay-runs-example
- key_count: 15
  name: Workday Payroll Pay Run Example
  slug: workday-payroll-pay-run-example
- key_count: 16
  name: Workday Payroll Payslip Example
  slug: workday-payroll-payslip-example
features:
- description: Process payroll across multiple countries with configurable calculation logic, pay components, and statutory rules.
  name: Global Payroll Engine
- description: Create, schedule, and execute payroll runs with full visibility into calculation status and results.
  name: Pay Run Management
- description: Configure and apply earnings, deductions, accumulations, and balances per worker, organization, or pay group.
  name: Earnings and Deductions
- description: Automated tax calculations and withholdings with support for federal, state, local, and international jurisdictions.
  name: Tax Calculation and Withholding
- description: Submit one-time payments, retroactive adjustments, and supplemental earnings outside of scheduled pay runs.
  name: Payroll Input Processing
- description: Produce worker-facing payslips and pay statements with detailed breakdowns of earnings, deductions, and taxes.
  name: Payslip Generation
- description: Generate statutory and compliance reports including tax filings, year-end forms, and audit trails.
  name: Compliance Reporting
- description: Surface pay history, payslips, and tax documents to workers via Workday Mobile and the Workday user experience.
  name: Worker Self-Service
finops:
- has_sources: true
  method: generated
  name: Workday Payroll Finops
  primary_unit: ''
  service_category: Payroll SaaS
  slug: workday-payroll-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-payroll.png
integrations:
- description: Integrated source of worker, organization, compensation, and time tracking data feeding payroll calculations.
  name: Workday Human Capital Management
- description: Posts payroll journal entries and accruals into the Workday general ledger.
  name: Workday Financial Management
- description: Feeds approved time and absence data into payroll calculations.
  name: Workday Time Tracking
- description: Provides benefit elections and deductions consumed by payroll.
  name: Workday Benefits
- description: Visual integration tool for building inbound and outbound payroll integrations.
  name: Workday Studio
- description: Pre-built integrations to third-party payroll providers and tax filing services.
  name: Workday Cloud Connect for Third-Party Payroll
- description: Generates ACH and international payment files for direct deposit and payroll disbursements.
  name: Banking and Payment Networks
json_schemas:
- name: CalculationStatus
  property_count: 6
  slug: payroll-calculation-status
- name: CreatePayRunRequest
  property_count: 4
  slug: payroll-create-pay-run-request
- name: DeductionCodeCollection
  property_count: 2
  slug: payroll-deduction-code-collection
- name: DeductionCodeRef
  property_count: 2
  slug: payroll-deduction-code-ref
- name: DeductionCode
  property_count: 5
  slug: payroll-deduction-code
- name: DeductionCollection
  property_count: 2
  slug: payroll-deduction-collection
- name: Deduction
  property_count: 7
  slug: payroll-deduction
- name: EarningCodeCollection
  property_count: 2
  slug: payroll-earning-code-collection
- name: EarningCodeRef
  property_count: 2
  slug: payroll-earning-code-ref
- name: EarningCode
  property_count: 5
  slug: payroll-earning-code
- name: EarningCollection
  property_count: 2
  slug: payroll-earning-collection
- name: Earning
  property_count: 7
  slug: payroll-earning
- name: AdjustmentCollection
  property_count: 2
  slug: payroll-input-adjustment-collection
- name: Adjustment
  property_count: 12
  slug: payroll-input-adjustment
- name: CreateAdjustmentRequest
  property_count: 9
  slug: payroll-input-create-adjustment-request
- name: CreateInputBatchRequest
  property_count: 2
  slug: payroll-input-create-input-batch-request
- name: CreateOneTimePaymentRequest
  property_count: 6
  slug: payroll-input-create-one-time-payment-request
- name: CreateSupplementalEarningRequest
  property_count: 7
  slug: payroll-input-create-supplemental-earning-request
- name: CreateTimeOffInputRequest
  property_count: 5
  slug: payroll-input-create-time-off-input-request
- name: InputBatchCollection
  property_count: 2
  slug: payroll-input-input-batch-collection
- name: InputBatch
  property_count: 9
  slug: payroll-input-input-batch
- name: InputRecord
  property_count: 7
  slug: payroll-input-input-record
- name: OneTimePaymentCollection
  property_count: 2
  slug: payroll-input-one-time-payment-collection
- name: OneTimePayment
  property_count: 10
  slug: payroll-input-one-time-payment
- name: SupplementalEarningCollection
  property_count: 2
  slug: payroll-input-supplemental-earning-collection
- name: SupplementalEarning
  property_count: 10
  slug: payroll-input-supplemental-earning
- name: TimeOffInputCollection
  property_count: 2
  slug: payroll-input-time-off-input-collection
- name: TimeOffInput
  property_count: 8
  slug: payroll-input-time-off-input
- name: UpdateOneTimePaymentRequest
  property_count: 3
  slug: payroll-input-update-one-time-payment-request
- name: WorkerRef
  property_count: 2
  slug: payroll-input-worker-ref
- name: PayGroupCollection
  property_count: 2
  slug: payroll-pay-group-collection
- name: PayGroupRef
  property_count: 2
  slug: payroll-pay-group-ref
- name: PayGroup
  property_count: 8
  slug: payroll-pay-group
- name: PayPeriod
  property_count: 2
  slug: payroll-pay-period
- name: PayRunCollection
  property_count: 2
  slug: payroll-pay-run-collection
- name: PayRun
  property_count: 15
  slug: payroll-pay-run
- name: PayPeriod
  property_count: 2
  slug: payroll-results-pay-period
- name: PayRunResult
  property_count: 10
  slug: payroll-results-pay-run-result
- name: PaymentCollection
  property_count: 2
  slug: payroll-results-payment-collection
- name: PaymentElectionCollection
  property_count: 2
  slug: payroll-results-payment-election-collection
- name: PaymentElection
  property_count: 10
  slug: payroll-results-payment-election
- name: Payment
  property_count: 11
  slug: payroll-results-payment
- name: PayslipCollection
  property_count: 2
  slug: payroll-results-payslip-collection
- name: PayslipDeductionLine
  property_count: 6
  slug: payroll-results-payslip-deduction-line
- name: PayslipEarningLine
  property_count: 5
  slug: payroll-results-payslip-earning-line
- name: Payslip
  property_count: 16
  slug: payroll-results-payslip
- name: PayslipTaxLine
  property_count: 4
  slug: payroll-results-payslip-tax-line
- name: WorkerRef
  property_count: 2
  slug: payroll-results-worker-ref
- name: WorkerResultCollection
  property_count: 2
  slug: payroll-results-worker-result-collection
- name: WorkerResult
  property_count: 8
  slug: payroll-results-worker-result
- name: UpdatePayRunRequest
  property_count: 2
  slug: payroll-update-pay-run-request
- name: WorkerCollection
  property_count: 2
  slug: payroll-worker-collection
- name: WorkerPayrollDetails
  property_count: 9
  slug: payroll-worker-payroll-details
- name: WorkerRef
  property_count: 2
  slug: payroll-worker-ref
- name: CreateTaxElectionRequest
  property_count: 9
  slug: tax-create-tax-election-request
- name: TaxElectionCollection
  property_count: 2
  slug: tax-tax-election-collection
- name: TaxElection
  property_count: 12
  slug: tax-tax-election
- name: TaxFilingCollection
  property_count: 2
  slug: tax-tax-filing-collection
- name: TaxFiling
  property_count: 13
  slug: tax-tax-filing
- name: TaxJurisdictionCollection
  property_count: 2
  slug: tax-tax-jurisdiction-collection
- name: TaxJurisdictionRef
  property_count: 2
  slug: tax-tax-jurisdiction-ref
- name: TaxJurisdiction
  property_count: 8
  slug: tax-tax-jurisdiction
- name: TaxResultCollection
  property_count: 2
  slug: tax-tax-result-collection
- name: TaxResult
  property_count: 6
  slug: tax-tax-result
- name: TaxWithholdingCollection
  property_count: 2
  slug: tax-tax-withholding-collection
- name: TaxWithholding
  property_count: 9
  slug: tax-tax-withholding
- name: UpdateTaxWithholdingRequest
  property_count: 4
  slug: tax-update-tax-withholding-request
- name: WorkerRef
  property_count: 2
  slug: tax-worker-ref
- name: WorkerTaxSummary
  property_count: 11
  slug: tax-worker-tax-summary
- name: agentCardAndTools_a5967cb3b88b10001f7a6900b0d90000
  property_count: 18
  slug: workday-payroll-agent-card-and-tools-a5967cb3b88b10001f7a6900b0d90000
- name: Workday Payroll Pay Run
  property_count: 15
  slug: workday-payroll-pay-run
- name: Workday Payroll Payslip
  property_count: 16
  slug: workday-payroll-payslip
json_structures:
- name: Payroll Calculation Status Structure
  property_count: 6
  slug: payroll-calculation-status-structure
- name: Payroll Create Pay Run Request Structure
  property_count: 4
  slug: payroll-create-pay-run-request-structure
- name: Payroll Deduction Code Collection Structure
  property_count: 2
  slug: payroll-deduction-code-collection-structure
- name: Payroll Deduction Code Ref Structure
  property_count: 2
  slug: payroll-deduction-code-ref-structure
- name: Payroll Deduction Code Structure
  property_count: 5
  slug: payroll-deduction-code-structure
- name: Payroll Deduction Collection Structure
  property_count: 2
  slug: payroll-deduction-collection-structure
- name: Payroll Deduction Structure
  property_count: 7
  slug: payroll-deduction-structure
- name: Payroll Earning Code Collection Structure
  property_count: 2
  slug: payroll-earning-code-collection-structure
- name: Payroll Earning Code Ref Structure
  property_count: 2
  slug: payroll-earning-code-ref-structure
- name: Payroll Earning Code Structure
  property_count: 5
  slug: payroll-earning-code-structure
- name: Payroll Earning Collection Structure
  property_count: 2
  slug: payroll-earning-collection-structure
- name: Payroll Earning Structure
  property_count: 7
  slug: payroll-earning-structure
- name: Payroll Input Adjustment Collection Structure
  property_count: 2
  slug: payroll-input-adjustment-collection-structure
- name: Payroll Input Adjustment Structure
  property_count: 12
  slug: payroll-input-adjustment-structure
- name: Payroll Input Create Adjustment Request Structure
  property_count: 9
  slug: payroll-input-create-adjustment-request-structure
- name: Payroll Input Create Input Batch Request Structure
  property_count: 2
  slug: payroll-input-create-input-batch-request-structure
- name: Payroll Input Create One Time Payment Request Structure
  property_count: 6
  slug: payroll-input-create-one-time-payment-request-structure
- name: Payroll Input Create Supplemental Earning Request Structure
  property_count: 7
  slug: payroll-input-create-supplemental-earning-request-structure
- name: Payroll Input Create Time Off Input Request Structure
  property_count: 5
  slug: payroll-input-create-time-off-input-request-structure
- name: Payroll Input Input Batch Collection Structure
  property_count: 2
  slug: payroll-input-input-batch-collection-structure
- name: Payroll Input Input Batch Structure
  property_count: 9
  slug: payroll-input-input-batch-structure
- name: Payroll Input Input Record Structure
  property_count: 7
  slug: payroll-input-input-record-structure
- name: Payroll Input One Time Payment Collection Structure
  property_count: 2
  slug: payroll-input-one-time-payment-collection-structure
- name: Payroll Input One Time Payment Structure
  property_count: 10
  slug: payroll-input-one-time-payment-structure
- name: Payroll Input Supplemental Earning Collection Structure
  property_count: 2
  slug: payroll-input-supplemental-earning-collection-structure
- name: Payroll Input Supplemental Earning Structure
  property_count: 10
  slug: payroll-input-supplemental-earning-structure
- name: Payroll Input Time Off Input Collection Structure
  property_count: 2
  slug: payroll-input-time-off-input-collection-structure
- name: Payroll Input Time Off Input Structure
  property_count: 8
  slug: payroll-input-time-off-input-structure
- name: Payroll Input Update One Time Payment Request Structure
  property_count: 3
  slug: payroll-input-update-one-time-payment-request-structure
- name: Payroll Input Worker Ref Structure
  property_count: 2
  slug: payroll-input-worker-ref-structure
- name: Payroll Pay Group Collection Structure
  property_count: 2
  slug: payroll-pay-group-collection-structure
- name: Payroll Pay Group Ref Structure
  property_count: 2
  slug: payroll-pay-group-ref-structure
- name: Payroll Pay Group Structure
  property_count: 8
  slug: payroll-pay-group-structure
- name: Payroll Pay Period Structure
  property_count: 2
  slug: payroll-pay-period-structure
- name: Payroll Pay Run Collection Structure
  property_count: 2
  slug: payroll-pay-run-collection-structure
- name: Payroll Pay Run Structure
  property_count: 15
  slug: payroll-pay-run-structure
- name: Payroll Results Pay Period Structure
  property_count: 2
  slug: payroll-results-pay-period-structure
- name: Payroll Results Pay Run Result Structure
  property_count: 10
  slug: payroll-results-pay-run-result-structure
- name: Payroll Results Payment Collection Structure
  property_count: 2
  slug: payroll-results-payment-collection-structure
- name: Payroll Results Payment Election Collection Structure
  property_count: 2
  slug: payroll-results-payment-election-collection-structure
- name: Payroll Results Payment Election Structure
  property_count: 10
  slug: payroll-results-payment-election-structure
- name: Payroll Results Payment Structure
  property_count: 11
  slug: payroll-results-payment-structure
- name: Payroll Results Payslip Collection Structure
  property_count: 2
  slug: payroll-results-payslip-collection-structure
- name: Payroll Results Payslip Deduction Line Structure
  property_count: 6
  slug: payroll-results-payslip-deduction-line-structure
- name: Payroll Results Payslip Earning Line Structure
  property_count: 5
  slug: payroll-results-payslip-earning-line-structure
- name: Payroll Results Payslip Structure
  property_count: 16
  slug: payroll-results-payslip-structure
- name: Payroll Results Payslip Tax Line Structure
  property_count: 4
  slug: payroll-results-payslip-tax-line-structure
- name: Payroll Results Worker Ref Structure
  property_count: 2
  slug: payroll-results-worker-ref-structure
- name: Payroll Results Worker Result Collection Structure
  property_count: 2
  slug: payroll-results-worker-result-collection-structure
- name: Payroll Results Worker Result Structure
  property_count: 8
  slug: payroll-results-worker-result-structure
- name: Payroll Update Pay Run Request Structure
  property_count: 2
  slug: payroll-update-pay-run-request-structure
- name: Payroll Worker Collection Structure
  property_count: 2
  slug: payroll-worker-collection-structure
- name: Payroll Worker Payroll Details Structure
  property_count: 9
  slug: payroll-worker-payroll-details-structure
- name: Payroll Worker Ref Structure
  property_count: 2
  slug: payroll-worker-ref-structure
- name: Tax Create Tax Election Request Structure
  property_count: 9
  slug: tax-create-tax-election-request-structure
- name: Tax Tax Election Collection Structure
  property_count: 2
  slug: tax-tax-election-collection-structure
- name: Tax Tax Election Structure
  property_count: 12
  slug: tax-tax-election-structure
- name: Tax Tax Filing Collection Structure
  property_count: 2
  slug: tax-tax-filing-collection-structure
- name: Tax Tax Filing Structure
  property_count: 13
  slug: tax-tax-filing-structure
- name: Tax Tax Jurisdiction Collection Structure
  property_count: 2
  slug: tax-tax-jurisdiction-collection-structure
- name: Tax Tax Jurisdiction Ref Structure
  property_count: 2
  slug: tax-tax-jurisdiction-ref-structure
- name: Tax Tax Jurisdiction Structure
  property_count: 8
  slug: tax-tax-jurisdiction-structure
- name: Tax Tax Result Collection Structure
  property_count: 2
  slug: tax-tax-result-collection-structure
- name: Tax Tax Result Structure
  property_count: 6
  slug: tax-tax-result-structure
- name: Tax Tax Withholding Collection Structure
  property_count: 2
  slug: tax-tax-withholding-collection-structure
- name: Tax Tax Withholding Structure
  property_count: 9
  slug: tax-tax-withholding-structure
- name: Tax Update Tax Withholding Request Structure
  property_count: 4
  slug: tax-update-tax-withholding-request-structure
- name: Tax Worker Ref Structure
  property_count: 2
  slug: tax-worker-ref-structure
- name: Tax Worker Tax Summary Structure
  property_count: 11
  slug: tax-worker-tax-summary-structure
- name: Workday Payroll Pay Run Structure
  property_count: 15
  slug: workday-payroll-pay-run-structure
- name: Workday Payroll Payslip Structure
  property_count: 16
  slug: workday-payroll-payslip-structure
jsonld:
- class_count: 0
  name: Workday Payroll Context
  property_count: 12
  slug: workday-payroll-context
- class_count: 23
  name: Workday Payroll Payroll Context
  property_count: 49
  slug: workday-payroll-payroll-context
- class_count: 19
  name: Workday Payroll Payroll Input Context
  property_count: 30
  slug: workday-payroll-payroll-input-context
- class_count: 14
  name: Workday Payroll Payroll Results Context
  property_count: 53
  slug: workday-payroll-payroll-results-context
- class_count: 15
  name: Workday Payroll Tax Context
  property_count: 46
  slug: workday-payroll-tax-context
layout: provider
modified: '2026-09-16'
name: Workday Payroll
nav: Providers
network: true
overview: 'Workday Payroll publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agent Definition API, Deductions API, Earnings API, and 18 more. Tagged areas include Compensation, Enterprise, Human Resources, Payroll, and Software-as-a-Service.


  The Workday Payroll catalog on APIs.io includes 5 JSON-LD contexts and 2 Spectral governance rulesets.


  Workday Payroll''s developer surface includes authentication, engineering blog, getting-started guide, code examples, tooling, and 27 more developer resources.'
plans:
- name: Workday Payroll Plans Pricing
  plan_count: 1
  slug: workday-payroll-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Workday Payroll Rate Limits
  slug: workday-payroll-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Workday Payroll — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: workday-payroll-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Workday Payroll API Rules
  rule_count: 69
  severity_counts:
    error: 21
    hint: 0
    info: 5
    warn: 43
  slug: workday-payroll-spectral-rules
score:
  band: developing
  composite: 44.0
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
    base: 43.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 81.3
    developer_ergonomics: 22.1
    discoverability: 62.5
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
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
screenshot: https://apis.io/screenshots/workday-payroll/workday-payroll-2026-06-20T201609.png
security:
- kind: authentication
  name: Workday Payroll Authentication
  slug: workday-payroll-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workday Payroll Domain Security
  slug: workday-payroll-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Payroll Trust Center
  slug: workday-payroll-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: workday-payroll
solutions:
- description: Full-service payroll solution for U.S. employers including federal, state, and local tax calculation and filing support.
  name: Workday Payroll for the U.S.
- description: Payroll solution covering Canadian federal and provincial requirements.
  name: Workday Payroll for Canada
- description: U.K. payroll with HMRC reporting and statutory pay support.
  name: Workday Payroll for the U.K.
- description: French payroll covering DSN reporting and statutory rules.
  name: Workday Payroll for France
- description: Connectors and data feeds for customers running payroll on a third-party provider while using Workday HCM.
  name: Workday Cloud Connect for Third-Party Payroll
tags:
- Compensation
- Enterprise
- Human Resources
- Payroll
- Software-as-a-Service
- Tax
use_cases:
- description: Run payroll for a global workforce across regions while standardizing on a single platform and data model.
  name: Multi-Country Payroll Operations
- description: Schedule, execute, and audit recurring payroll runs end-to-end with minimal manual intervention.
  name: Payroll Cycle Automation
- description: Submit bonuses, retroactive pay, and corrections programmatically through the Payroll Input API.
  name: One-Time Payments and Adjustments
- description: Calculate withholdings and produce data feeds for statutory tax filings and year-end reporting.
  name: Tax Filing and Compliance
- description: Sync payroll results into general ledger, banking, benefits, and analytics systems downstream of payroll runs.
  name: Pay Data Integration
- description: Provide workers with secure programmatic access to payslips, year-to-date totals, and tax forms.
  name: Worker Pay Transparency
website: https://www.workday.com/
---
