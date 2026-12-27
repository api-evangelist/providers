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
    agent_skills: platform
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Inscribe Agentic Access
  operation_count: 43
  slug: inscribe-agentic-access
  summary_line: 43 operations · 17 acting
api_count: 2
apis:
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  description: Bank account objects are created to store bank account data. These objects describe characteristics of bank accounts, such as the account name, number, and type. You can get and list bank accounts usi
  name: Inscribe Bank Accounts API
  phrasing_intents:
  - id: getBankAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer have on file?
  - id: getBankAccount
    intent: Retrieve one bank account
    question: How do I look up a single bank account for a customer?
  phrasing_ops: 2
  slug: inscribe-bank-accounts-api
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  description: Collect sessions allow you to automate each step of your document collection process, from customer contact to fraud checks and verification. Sessions are identified by an id.
  name: Inscribe Collect Sessions API
  phrasing_intents:
  - id: createSession
    intent: Start a document collection session
    question: How do I start a document collection session for a customer?
  - id: getCollectSessions
    intent: List document collection sessions
    question: Which document collection sessions are still open for my customers?
  - id: getCollectSession
    intent: Get a document collection session
    question: What documents are still outstanding on a collection session?
  - id: updateCollectSession
    intent: Expire or reactivate a collection session
    question: How do I mark a collection session as expired?
  - id: addDocumentRequest
    intent: Add a document request to a session
    question: How do I ask a customer for an additional document during a collection session?
  - id: deleteDocumentRequest
    intent: Remove a document request from a session
    question: How do I remove a document request from a collection session?
  phrasing_ops: 6
  slug: inscribe-collect-sessions-api
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  description: Credit Insights provides inferred creditworthiness datapoints relating to a specific customer or bank account.
  name: Inscribe Credit Insights API
  phrasing_intents:
  - id: getBankAccountCreditAnalysis
    intent: Get creditworthiness insights for a bank account
    question: How creditworthy is a customer based on one bank account?
  - id: getBankAccountCreditAnalysisCashflowInsights
    intent: Get cashflow insights for a bank account
    question: What are the cashflow and balance trends for a customer's bank account?
  - id: getBankAccountCreditAnalysisExpenditureInsights
    intent: Get expenditure insights for a bank account
    question: How much does a customer spend from one bank account?
  - id: getBankAccountCreditAnalysisIncomeInsights
    intent: Get income insights for a bank account
    question: What income does a customer have from one bank account?
  - id: getBankAccountCreditAnalysisLoanInsights
    intent: Get loan insights for a bank account
    question: What loans does a customer hold, based on one bank account?
  - id: getBankAccountCreditAnalysisRiskInsights
    intent: Get risk insights for a bank account
    question: What risks are flagged for a customer from one bank account?
  - id: getCustomerCreditAnalysis
    intent: Get creditworthiness insights for a customer
    question: How creditworthy is a customer across all their bank accounts?
  - id: getCustomerCreditAnalysisCashflowInsights
    intent: Get cashflow insights for a customer
    question: What are a customer's cashflow and balance trends across all accounts?
  phrasing_ops: 12
  slug: inscribe-credit-insights-api
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  description: Customer objects are created to easily track and store documents. You can create, get, update, delete, and list your customers. Customers are identified by an id.
  name: Inscribe Customers API
  phrasing_intents:
  - id: addCustomer
    intent: Create a customer
    question: How do I add a new customer to track documents?
  - id: getCustomers
    intent: List customers
    question: Which customers have been added to our account?
  - id: getCustomer
    intent: Retrieve a customer
    question: What are the details of one customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change the notes on an existing customer?
  - id: deleteCustomer
    intent: Delete a customer and its documents
    question: Can I permanently remove a customer and all its documents?
  phrasing_ops: 5
  slug: inscribe-customers-api
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  description: Document objects are created to store a document. You can create, get, delete, and list your documents against a customer. Documents are identified by an id.
  name: Inscribe Documents API
  phrasing_intents:
  - id: uploadDocuments
    intent: Upload documents for a customer
    question: How do I upload a customer's ID or bank statement for fraud review?
  - id: getDocuments
    intent: List a customer's uploaded documents
    question: Which documents has a customer uploaded to Inscribe?
  - id: getDocumentResults
    intent: Get the results of a processed document
    question: What did Inscribe find when it processed a customer's uploaded document?
  - id: updateDocument
    intent: Set a review status on a document
    question: How do I mark a document as reviewed or change its review status?
  - id: deleteDocument
    intent: Delete a customer's document
    question: How do I delete a document a customer uploaded?
  phrasing_ops: 5
  slug: inscribe-documents-api
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  description: 'This endpoint allows you to associate open banking data with an Inscribe customer. There are 2 types of open banking data supported: Plaid and MX. Credit insights for this customer are then generated '
  name: Inscribe Open Banking API
  phrasing_intents:
  - id: getOpenBankingData
    intent: List a customer's open banking data
    question: What open banking data has been uploaded for a customer?
  - id: uploadInscribeOpenBankingData
    intent: Upload open banking data in Inscribe format
    question: How do I upload open banking data in the Inscribe Financial Data Format?
  - id: uploadMXAggregatedOpenBankingData
    intent: Upload MX aggregated open banking data
    question: How do I upload MX aggregated data for a customer?
  - id: uploadPlaidAssetReportOpenBankingData
    intent: Upload a Plaid Asset Report as open banking data
    question: How do I upload a Plaid Asset Report to a customer?
  - id: deleteOpenBankingData
    intent: Delete open banking data and its accounts
    question: How do I permanently delete open banking data and its accounts?
  - id: uploadPlaidAssetReport
    intent: Upload a Plaid asset report to a customer
    question: How do I load a Plaid Asset Report so Credit Insights can analyze it?
  - id: getPlaidAssetReport
    intent: List a customer's Plaid Asset Reports
    question: What Plaid Asset Reports exist for a customer?
  - id: deletePlaidAssetReport
    intent: Delete a Plaid Asset Report (deprecated)
    question: How do I permanently delete a Plaid Asset Report?
  phrasing_ops: 8
  slug: inscribe-open-banking-api
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Reachability Check API from Inscribe — 1 operation(s) for reachability check.
  name: Inscribe Reachability Check API
  phrasing_intents:
  - id: reachability-check
    intent: Check that Inscribe services are reachable
    question: Is it possible to reach Inscribe's services from my infrastructure?
  phrasing_ops: 1
  slug: inscribe-reachability-check-api
- baseURL: https://api.inscribe.ai/api/v2
  baseurl_source: declared
  description: Transaction objects are created to store transaction data. These objects describe characteristics of transactions, such as the date, amount, description, and category. You can list all of your transac
  name: Inscribe Transactions API
  phrasing_intents:
  - id: getBankAccountTransactions
    intent: List transactions for a bank account
    question: What transactions sit on a customer's bank statement?
  - id: getCustomerTransactions
    intent: List a customer's transactions across data sources
    question: Which transactions belong to a customer overall, from all data sources?
  - id: recategorizeTransactions
    intent: Recategorize a batch of transactions
    question: How do I reassign a batch of transactions to a different category?
  - id: getTransactionCategories
    intent: List transaction categories
    question: What transaction categories does Inscribe use for enrichment?
  phrasing_ops: 4
  slug: inscribe-transactions-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/inscribe/agentic-access/inscribe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inscribe-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/inscribe/rules/inscribe-rules.yml
  title: ''
  type: Spectral
  url: rules/inscribe-rules.yml
- group: design
  href: https://artifacts.apis.io/inscribe/json-ld/inscribe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inscribe-context.jsonld
- group: design
  href: https://artifacts.apis.io/inscribe/vocabulary/inscribe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inscribe-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inscribe/data-model/inscribe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inscribe-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.inscribe.ai/disclosures
- group: design
  href: https://artifacts.apis.io/inscribe/errors/inscribe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inscribe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inscribe/conformance/inscribe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inscribe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inscribe/llms/inscribe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inscribe-llms.txt
- group: auth
  href: https://artifacts.apis.io/inscribe/well-known/inscribe-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inscribe-status-security.txt
- group: auth
  href: https://artifacts.apis.io/inscribe/well-known/inscribe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inscribe-security.txt
- group: agent
  href: https://artifacts.apis.io/inscribe/well-known/inscribe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inscribe-well-known.yml
- group: other
  href: https://artifacts.apis.io/inscribe/hosts/inscribe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inscribe-hosts.yml
- group: other
  href: https://artifacts.apis.io/inscribe/vendors/inscribe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inscribe-vendors.yml
- group: build
  href: https://artifacts.apis.io/inscribe/packages/inscribe-packages.yml
  title: ''
  type: SDKs
  url: packages/inscribe-packages.yml
- group: build
  href: https://artifacts.apis.io/inscribe/packages/inscribe-packages.yml
  title: ''
  type: Packages
  url: packages/inscribe-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.inscribe.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inscribe.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.inscribe.ai/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inscribe.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inscribe.ai/pricing
- group: auth
  href: https://artifacts.apis.io/inscribe/authentication/inscribe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inscribe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inscribe/security/inscribe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inscribe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inscribe/security/inscribe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inscribe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inscribe.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inscribe.ai/reference/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InscribeAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inscribeai/
- group: other
  title: ''
  type: X
  url: https://twitter.com/inscribeai
- group: company
  title: ''
  type: Blog
  url: https://www.inscribe.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inscribe.ai/
- group: commercial
  href: https://artifacts.apis.io/inscribe/plans/inscribe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inscribe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inscribe/rate-limits/inscribe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inscribe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inscribe/finops/inscribe-finops.yml
  title: ''
  type: FinOps
  url: finops/inscribe-finops.yml
- group: company
  href: https://artifacts.apis.io/inscribe/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/inscribe/json-ld/inscribe-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/inscribe-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/inscribe/terms/inscribe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inscribe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inscribe/compliance/inscribe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inscribe-compliance.yml
- group: other
  href: https://artifacts.apis.io/inscribe/eligibility/inscribe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inscribe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inscribe/ai-preferences/inscribe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inscribe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inscribe/data-license/inscribe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inscribe-data-license.yml
created: '2026-06-12'
description: Inscribe is an AI-powered document fraud detection platform founded in 2017, serving banks, credit unions, fintechs, and lending institutions. The platform uses agentic AI trained by fraud experts to detect forged, manipulated, and AI-generated documents including bank statements, pay stubs, tax forms, invoices, and identity documents. Inscribe's REST API provides programmatic access to fraud detection, document verification, credit insights, and transaction enrichment workflows at scale. Financial institutions integrate the API to automate underwriting, onboarding, KYC/KYB, and bank account verification decisions, with results delivered via webhook or polling. The platform processes millions of applications annually and serves notable customers including Bluevine, Ramp, Plaid, and BHG Financial.
finops:
- has_sources: true
  method: derived
  name: Inscribe Finops
  primary_unit: ''
  service_category: ''
  slug: inscribe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inscribe.png
json_schemas:
- name: BankAccount
  property_count: 2
  slug: inscribe-bank-account
- name: CreditAnalysisExpenditureInsights
  property_count: 6
  slug: inscribe-credit-analysis-expenditure-insights
- name: CreditAnalysisIncomeInsights
  property_count: 4
  slug: inscribe-credit-analysis-income-insights
- name: CreditAnalysisRiskInsights
  property_count: 17
  slug: inscribe-credit-analysis-risk-insights
- name: CustomerCreditAnalysisCashflowInsights
  property_count: 20
  slug: inscribe-customer-credit-analysis-cashflow-insights
- name: Customer
  property_count: 18
  slug: inscribe-customer
- name: Customers
  property_count: 2
  slug: inscribe-customers
- name: Document
  property_count: 25
  slug: inscribe-document
- name: Health
  property_count: 2
  slug: inscribe-health
- name: ListBankAccounts
  property_count: 3
  slug: inscribe-list-bank-accounts
- name: ListTransactions
  property_count: 3
  slug: inscribe-list-transactions
- name: MXAggregatedDataUploadRequest
  property_count: 2
  slug: inscribe-mxaggregated-data-upload-request
- name: TransactionCategories
  property_count: 1
  slug: inscribe-transaction-categories
jsonld:
- class_count: 9
  name: Inscribe Context
  property_count: 16
  slug: inscribe-context
layout: provider
modified: '2026-06-12'
name: Inscribe
nav: Providers
network: true
overview: 'Inscribe publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bank Accounts API, Collect Sessions API, Credit Insights API, and 5 more. Tagged areas include Fraud Prevention, Document Verification, Financial Services, KYC, and KYB.


  The Inscribe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inscribe''s developer surface includes support, pricing, authentication, documentation, engineering blog, and 36 more developer resources.'
plans:
- name: Inscribe Plans Pricing
  plan_count: 2
  slug: inscribe-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Inscribe Rate Limits
  slug: inscribe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Inscribe API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: inscribe-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.15
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.8
    catalog_earned_first_party: 8.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inscribe/inscribe-2026-06-20T183404.png
security:
- kind: authentication
  name: Inscribe Authentication
  slug: inscribe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Inscribe Domain Security
  slug: inscribe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inscribe Vulnerability Disclosure
  slug: inscribe-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: inscribe
tags:
- Fraud Prevention
- Document Verification
- Financial Services
- KYC
- KYB
- Bank Statements
- Paystubs
- Identity Verification
- Risk Management
- Fintech
- Artificial Intelligence
- Machine Learning
website: https://www.inscribe.ai/
---
