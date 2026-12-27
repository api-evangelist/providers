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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: PayFit Agentic Access
  operation_count: 17
  slug: payfit-agentic-access
  summary_line: 17 operations · 3 acting
api_count: 1
apis:
- description: OAuth 2.0 REST API for solution developers building integrations with PayFit. Once enabled by a customer, partners can synchronize collaborators, payroll journals, meal vouchers, and other HR data.
  name: PayFit Partner API
  slug: partner-api
- description: Private REST API for PayFit customers to access their own company data via long-lived private API keys, suitable for in-house scripts and direct integrations.
  name: PayFit Customer API
  slug: customer-api
- baseURL: https://partner-api.payfit.com
  baseurl_source: declared
  description: The Absences API from PayFit — 1 operation(s) for absences.
  name: PayFit Absences API
  phrasing_intents:
  - id: listAbsences
    intent: List absences taken by employees
    question: Which employees took absences this month?
  phrasing_ops: 1
  slug: payfit-absences-api
- baseURL: https://partner-api.payfit.com
  baseurl_source: declared
  description: The Collaborators API from PayFit — 2 operation(s) for collaborators.
  name: PayFit Collaborators API
  phrasing_intents:
  - id: listCollaborators
    intent: List employees
    question: Who are the employees in my company?
  - id: createCollaborator
    intent: Add an employee
    question: How do I add a new employee?
  - id: getCollaborator
    intent: Get an employee
    question: What details are stored for one employee?
  phrasing_ops: 3
  slug: payfit-collaborators-api
- baseURL: https://partner-api.payfit.com
  baseurl_source: declared
  description: The Company API from PayFit — 4 operation(s) for company.
  name: PayFit Company API
  phrasing_intents:
  - id: getCompany
    intent: Get company information
    question: What are the legal and contact details of my company in PayFit?
  - id: getCompanyAccounting
    intent: Get company accounting data
    question: What accounting data is available for my company?
  - id: getCompanyPayrollStatus
    intent: Get the company's payroll status
    question: Is the company's payroll ready to run?
  - id: getCompanyPaymentFile
    intent: Download the company payment file
    question: Where do I download the file of payments made to employees?
  phrasing_ops: 4
  slug: payfit-company-api
- baseURL: https://partner-api.payfit.com
  baseurl_source: declared
  description: The Contracts API from PayFit — 2 operation(s) for contracts.
  name: PayFit Contracts API
  phrasing_intents:
  - id: listContracts
    intent: List contracts
    question: Which contracts exist in my PayFit account?
  - id: createContract
    intent: Create a contract (France only)
    question: How do I create a new contract for an employee?
  - id: getContract
    intent: Get a contract by id
    question: How do I fetch one contract by its id?
  phrasing_ops: 3
  slug: payfit-contracts-api
- baseURL: https://partner-api.payfit.com
  baseurl_source: declared
  description: The Documents API from PayFit — 1 operation(s) for documents.
  name: PayFit Documents API
  phrasing_intents:
  - id: getDocument
    intent: Get a company document
    question: How do I download a payslip or contract document from a company?
  phrasing_ops: 1
  slug: payfit-documents-api
- baseURL: https://partner-api.payfit.com
  baseurl_source: declared
  description: The Insurance API from PayFit — 3 operation(s) for insurance.
  name: PayFit Insurance API
  phrasing_intents:
  - id: listHealthInsuranceContracts
    intent: List health insurance contracts
    question: Which health insurance contracts does my company offer employees?
  - id: updateHealthInsuranceAffiliation
    intent: Change an employee's health insurance contract
    question: Can I switch an employee to a different health insurance contract?
  - id: listProvidentFundContracts
    intent: List provident fund contracts
    question: What provident fund contracts does the company have?
  phrasing_ops: 3
  slug: payfit-insurance-api
- baseURL: https://partner-api.payfit.com
  baseurl_source: declared
  description: The Payslips API from PayFit — 2 operation(s) for payslips.
  name: PayFit Payslips API
  phrasing_intents:
  - id: listCollaboratorPayslips
    intent: List a collaborator's payslips
    question: What payslips has a particular employee received?
  - id: getCollaboratorPayslip
    intent: Get one collaborator payslip
    question: Can I fetch a single payslip for an employee?
  phrasing_ops: 2
  slug: payfit-payslips-api
artifact_total: 23
collections:
- collection_type: open
  name: PayFit Partner & Customer Absences API
  slug: open-payfit-absences-api
- collection_type: open
  name: PayFit Partner & Customer Absences Collaborators API
  slug: open-payfit-collaborators-api
- collection_type: open
  name: PayFit Partner & Customer Absences Company API
  slug: open-payfit-company-api
- collection_type: open
  name: PayFit Partner & Customer Absences Contracts API
  slug: open-payfit-contracts-api
- collection_type: open
  name: PayFit Partner & Customer Absences Documents API
  slug: open-payfit-documents-api
- collection_type: open
  name: PayFit Partner & Customer Absences Insurance API
  slug: open-payfit-insurance-api
- collection_type: open
  name: PayFit Partner & Customer Absences Payslips API
  slug: open-payfit-payslips-api
- collection_type: open
  name: PayFit Partner & Customer API
  slug: open-payfit
common:
- group: company
  title: ''
  type: Blog
  url: https://payfit.com/blog/
- group: other
  href: https://artifacts.apis.io/payfit/capabilities/payfit-capability-edges.yml
  title: PayFit Business Capability Map
  type: CapabilityMap
  url: capabilities/payfit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payfit/agentic-access/payfit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payfit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payfit/security/payfit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/payfit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/payfit/security/payfit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/payfit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/payfit/security/payfit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payfit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payfit/authentication/payfit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payfit-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PayFit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/payfit
- group: company
  title: ''
  type: Website
  url: https://payfit.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.payfit.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://payfit.com/uk/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.payfit.com/signup
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.payfit.io/llms.txt
- group: other
  href: https://artifacts.apis.io/payfit/compliance/payfit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/payfit-compliance.yml
created: '2026-05-11'
description: 'PayFit is a cloud-based payroll and HR platform serving small and mid-sized businesses in France, the United Kingdom, Spain, Germany, and Italy with automated payroll, expense management, leave and time tracking, and employee self-service. The platform handles country-specific payroll calculations, tax filings, and social declarations alongside core HR workflows. PayFit exposes two REST APIs: a Customer API authenticated via private API keys for direct company-data access, and a Partner API using OAuth 2.0 for integration developers building marketplace solutions.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payfit.png
layout: provider
modified: '2026-10-06'
name: PayFit
nav: Providers
network: true
overview: 'PayFit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Absences API, Collaborators API, Company API, and 6 more. Tagged areas include Payroll, Human Resources, Europe Payroll, Time and Attendance, and Employee Management.


  The PayFit catalog on APIs.io includes 1 Spectral governance ruleset.


  PayFit''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, and 10 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: PayFit API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: payfit-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 18.8
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.26
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 46.5
    developer_ergonomics: 12.8
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payfit/payfit-2026-06-20T191458.png
security:
- kind: authentication
  name: PayFit Authentication
  slug: payfit-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PayFit Domain Security
  slug: payfit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PayFit Vulnerability Disclosure
  slug: payfit-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: PayFit Trust Center
  slug: payfit-trust-center
  summary_line: ISO 27001
slug: payfit
tags:
- Payroll
- Human Resources
- Europe Payroll
- Time and Attendance
- Employee Management
website: https://payfit.com
---
