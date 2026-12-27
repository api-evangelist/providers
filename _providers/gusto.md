---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Gusto Agentic Access
  operation_count: 25
  slug: gusto-agentic-access
  summary_line: 25 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Gusto Embedded Payroll API enables platforms to build and embed modern payroll, benefits, and HR tooling into their own products. The API exposes endpoints for company onboarding, employee and con
  name: Gusto Embedded Payroll API
  slug: embedded-payroll-api
- description: The Gusto Embedded React SDK provides pre-built UI flows and components that platforms can drop into their own React applications to surface Gusto Embedded Payroll experiences (company onboarding, emp
  name: Gusto Embedded React SDK
  slug: embedded-react-sdk
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Companies API from Gusto — 4 operation(s) for companies.
  name: Gusto Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List partner-managed companies
    question: Which companies does my partner manage?
  - id: createPartnerManagedCompany
    intent: Create a partner-managed company
    question: How do I create a company my partner manages?
  - id: updateCompany
    intent: Update a company's details
    question: How do I change a company's details?
  - id: getFederalTaxDetails
    intent: Get a company's federal tax configuration
    question: What federal tax settings does a company have?
  phrasing_ops: 4
  slug: gusto-companies-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Contractors API from Gusto — 2 operation(s) for contractors.
  name: Gusto Contractors API
  phrasing_intents:
  - id: listContractors
    intent: List contractors
    question: Who are the contractors on my company's payroll?
  - id: createContractor
    intent: Add a contractor
    question: How do I add a new independent contractor to a company?
  - id: updateContractor
    intent: Update a contractor
    question: How do I change a contractor's details?
  phrasing_ops: 3
  slug: gusto-contractors-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Employees API from Gusto — 1 operation(s) for employees.
  name: Gusto Employees API
  phrasing_intents:
  - id: createSalaryEstimate
    intent: Estimate an employee's salary
    question: How do I estimate what an employee earns before I send them a pay run?
  phrasing_ops: 1
  slug: gusto-employees-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Flows API from Gusto — 1 operation(s) for flows.
  name: Gusto Flows API
  phrasing_intents:
  - id: createFlowLink
    intent: Generate a link to a payroll flow
    question: How do I send a contractor a link to pay or onboard?
  phrasing_ops: 1
  slug: gusto-flows-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Payrolls API from Gusto — 3 operation(s) for payrolls.
  name: Gusto Payrolls API
  phrasing_intents:
  - id: listPayrolls
    intent: List a company's payrolls
    question: What payrolls has my company run?
  - id: createOffCyclePayroll
    intent: Create an off-cycle payroll
    question: How do I pay employees outside of a scheduled payroll?
  - id: submitPayroll
    intent: Submit a payroll for processing
    question: How do I finalize a payroll so it can be paid out?
  - id: calculatePayroll
    intent: Calculate taxes and benefits for a payroll
    question: How do I figure out taxes and benefits before a payroll goes out?
  phrasing_ops: 4
  slug: gusto-payrolls-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Reports API from Gusto — 2 operation(s) for reports.
  name: Gusto Reports API
  phrasing_intents:
  - id: createReport
    intent: Request a custom report
    question: How do I generate a custom report for a company?
  - id: getReport
    intent: Check a custom report request
    question: Has my custom report finished processing?
  phrasing_ops: 2
  slug: gusto-reports-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Webhooks API from Gusto — 1 operation(s) for webhooks.
  name: Gusto Webhooks API
  phrasing_intents:
  - id: listEvents
    intent: List webhook events
    question: What webhook events have been sent to my endpoint in the last 30 days?
  phrasing_ops: 1
  slug: gusto-webhooks-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Bank Accounts API from Gusto — 3 operation(s) for bank accounts.
  name: Gusto Bank Accounts API
  phrasing_intents:
  - id: createBankAccount
    intent: Add a bank account to a company
    question: How do I add a bank account for a company?
  - id: verifyBankAccount
    intent: Verify a company bank account
    question: How do I verify the two deposits a company's bank account received?
  - id: deleteBankAccount
    intent: Disable a company bank account
    question: How do I disable a bank account for a company?
  phrasing_ops: 3
  slug: gusto-bank-accounts-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Contractor Payments API from Gusto — 2 operation(s) for contractor payments.
  name: Gusto Contractor Payments API
  phrasing_intents:
  - id: listContractorPayments
    intent: List contractor payments
    question: Which contractor payments have been made for my company?
  - id: createContractorPayment
    intent: Pay a contractor
    question: How do I pay a contractor through Gusto?
  - id: createContractorPaymentGroup
    intent: Pay several contractors at once
    question: Can I pay a group of contractors in one batch?
  phrasing_ops: 3
  slug: gusto-contractor-payments-api
- baseURL: https://api.gusto.com
  baseurl_source: declared
  description: The Pay Schedules API from Gusto — 2 operation(s) for pay schedules.
  name: Gusto Pay Schedules API
  phrasing_intents:
  - id: listPaySchedules
    intent: List a company's pay schedules
    question: What pay schedules are set up for a company?
  - id: createPaySchedule
    intent: Create a pay schedule
    question: How do I set up a new pay schedule for a company?
  - id: updatePaySchedule
    intent: Update a pay schedule
    question: Can I change an existing pay schedule?
  phrasing_ops: 3
  slug: gusto-pay-schedules-api
artifact_total: 31
collections:
- collection_type: open
  name: Gusto Embedded Payroll Webhooks
  slug: open-gusto-asyncapi
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts API
  slug: open-gusto-bankaccounts-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts Companies API
  slug: open-gusto-companies-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts ContractorPayments API
  slug: open-gusto-contractorpayments-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts Contractors API
  slug: open-gusto-contractors-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts Employees API
  slug: open-gusto-employees-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts Flows API
  slug: open-gusto-flows-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts Payrolls API
  slug: open-gusto-payrolls-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts PaySchedules API
  slug: open-gusto-payschedules-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts Reports API
  slug: open-gusto-reports-api
- collection_type: open
  name: Gusto Embedded Payroll BankAccounts Webhooks API
  slug: open-gusto-webhooks-api
- collection_type: open
  name: Gusto Embedded Payroll API
  slug: open-gusto
common:
- group: other
  href: https://artifacts.apis.io/gusto/capabilities/gusto-capability-edges.yml
  title: Gusto Business Capability Map
  type: CapabilityMap
  url: capabilities/gusto-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Gusto/embedded-react-sdk/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Gusto/embedded-react-sdk/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Gusto/embedded-react-sdk/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/gusto/agentic-access/gusto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gusto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gusto/security/gusto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gusto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gusto/security/gusto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gusto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gusto/security/gusto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gusto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gusto/authentication/gusto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gusto-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gustohq
- group: company
  title: ''
  type: Website
  url: https://gusto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gusto.com/embedded-payroll
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gusto.com/embedded-payroll
- group: start
  title: ''
  type: SignupURL
  url: https://gusto.com/embedded-payroll
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Gusto
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Gusto/gusto-python-client
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Gusto/gusto-typescript-client
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Gusto/gusto-ruby-client
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Gusto/gusto-java-client
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Gusto/gusto-csharp-client
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gusto.com/about/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gusto.com/about/terms
- group: operate
  title: ''
  type: Support
  url: https://support.gusto.com/
- group: company
  title: ''
  type: Blog
  url: https://gusto.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.gusto.com/login
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.gusto.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/gusto/terms/gusto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gusto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gusto/privacy/gusto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gusto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gusto/compliance/gusto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gusto-compliance.yml
- group: other
  href: https://artifacts.apis.io/gusto/eligibility/gusto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gusto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gusto/ai-preferences/gusto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gusto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gusto/data-license/gusto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gusto-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gusto/baerly-storage
created: '2026-05-05'
description: A cloud-based payroll, benefits, and human resources platform designed for small and medium-sized businesses. Gusto Embedded enables platforms to integrate payroll, tax filing, and HR workflows directly into their products via a REST API, React SDK, and webhooks.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gusto.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.api.gusto.com over HTTP.
  name: Gusto MCP Server
  slug: gusto
modified: '2026-05-30'
name: Gusto
nav: Providers
network: true
overview: 'Gusto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Embedded Payroll API, Companies API, Contractors API, and 9 more. Tagged areas include Human Resources, Payroll, Benefits, Enterprise Software, and Embedded Finance.


  The Gusto catalog on APIs.io includes 1 Spectral governance ruleset.


  Gusto''s developer surface includes authentication, documentation, support, engineering blog, and 29 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Gusto API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: gusto-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 18.8
      score: 30.9
      weight: 0.15
    - against: base
      contribution: 2.07
      facet: open_source
      score: 68.1
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.58
  coverage:
    artifact_dirs: 26
    catalog_earned: 38.5
    catalog_earned_first_party: 0.0
    catalog_gap: 76.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 53.2
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 55.1
    discoverability: 70.0
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 68.1
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gusto/gusto-2026-06-20T182442.png
security:
- kind: authentication
  name: Gusto Authentication
  slug: gusto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gusto Domain Security
  slug: gusto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gusto Vulnerability Disclosure
  slug: gusto-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Gusto Trust Center
  slug: gusto-trust-center
  summary_line: SOC 2, HIPAA
slug: gusto
tags:
- Human Resources
- Payroll
- Benefits
- Enterprise Software
- Embedded Finance
- Employee Benefits
website: https://gusto.com/
---
