---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Financial Data Exchange (FDX) Agentic Access
  operation_count: 9
  slug: fdx-agentic-access
  summary_line: 9 operations
api_count: 3
apis:
- description: 'RESTful endpoints for retrieving consumer transaction histories including pending and posted transactions, transaction categorization, merchant data, and transaction amounts across deposit, loan, and '
  name: FDX Transactions API
  slug: fdx-transactions-api
- description: RESTful endpoints for retrieving investment account data including holdings, positions, investment transactions, cost basis, and portfolio composition. Covers brokerage, retirement, and managed invest
  name: FDX Investment API
  slug: fdx-investment-api
- description: RESTful endpoints for retrieving insurance policy information including policy coverage details, premium schedules, claims history, and beneficiary data under the FDX insurance data cluster.
  name: FDX Insurance API
  slug: fdx-insurance-api
- description: RESTful endpoints for retrieving consumer tax data including tax document metadata and structured tax form data (1099s, W-2s, and related forms) as defined by the FDX US Tax Data specification and the
  name: FDX Tax API
  slug: fdx-tax-api
- description: RESTful endpoints introduced in FDX API v6.0 for retrieving permissioned payroll data including employment records, pay stubs, income verification, and direct deposit details, supporting lending and p
  name: FDX Payroll API
  slug: fdx-payroll-api
- description: 'RESTful endpoints implementing the FDX Consent API Behavioral Specification for managing user permissions and consent events. Enables data recipients to initiate consent, query active consent grants, '
  name: FDX Consent API
  slug: fdx-consent-api
- baseURL: https://api.financialdataexchange.org
  baseurl_source: declared
  description: Search and view customer accounts
  name: Financial Data Exchange (FDX) Account Information API
  slug: fdx-account-information-api
- baseURL: https://api.financialdataexchange.org
  baseurl_source: declared
  description: Search and retrieve account statements
  name: Financial Data Exchange (FDX) Account Statements API
  slug: fdx-account-statements-api
- baseURL: https://api.financialdataexchange.org
  baseurl_source: declared
  description: Search and view account transactions
  name: Financial Data Exchange (FDX) Account Transactions API
  slug: fdx-account-transactions-api
- baseURL: https://api.financialdataexchange.org
  baseurl_source: declared
  description: Search and view asset transfer networks networks
  name: Financial Data Exchange (FDX) Asset Transfer Networks Information API
  slug: fdx-asset-transfer-networks-information-api
- baseURL: https://api.financialdataexchange.org
  baseurl_source: declared
  description: Search and view account payment networks
  name: Financial Data Exchange (FDX) Payment Networks Information API
  slug: fdx-payment-networks-information-api
- baseURL: https://api.financialdataexchange.org
  baseurl_source: declared
  description: Search and view customer or customers
  name: Financial Data Exchange (FDX) Personal Information API
  slug: fdx-personal-information-api
artifact_total: 120
collections:
- collection_type: open
  name: FDX V6.0.0 Account Information API
  slug: open-fdx-account-information-api
- collection_type: open
  name: FDX V6.0.0 Account Information Account Statements API
  slug: open-fdx-account-statements-api
- collection_type: open
  name: FDX V6.0.0 Account Information Account Transactions API
  slug: open-fdx-account-transactions-api
- collection_type: open
  name: FDX V6.0.0 Account Information Asset Transfer Networks Information API
  slug: open-fdx-asset-transfer-networks-information-api
- collection_type: open
  name: FDX V6.0.0 Account Information Payment Networks Information API
  slug: open-fdx-payment-networks-information-api
- collection_type: open
  name: FDX V6.0.0 Account Information Personal Information API
  slug: open-fdx-personal-information-api
common:
- group: agent
  href: https://artifacts.apis.io/fdx/llms/fdx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fdx-llms.txt
- group: agent
  href: https://artifacts.apis.io/fdx/well-known/fdx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fdx-well-known.yml
- group: design
  href: https://artifacts.apis.io/fdx/rules/fdx-rules.yml
  title: ''
  type: Spectral
  url: rules/fdx-rules.yml
- group: design
  href: https://artifacts.apis.io/fdx/rules/fdx-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fdx-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fdx/json-ld/fdx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fdx-context.jsonld
- group: design
  href: https://artifacts.apis.io/fdx/vocabulary/fdx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fdx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fdx/data-model/fdx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fdx-data-model.yml
- group: design
  href: https://artifacts.apis.io/fdx/conformance/fdx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fdx-conformance.yml
- group: other
  href: https://artifacts.apis.io/fdx/hosts/fdx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fdx-hosts.yml
- group: other
  href: https://artifacts.apis.io/fdx/vendors/fdx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fdx-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://financialdataexchange.org/about-fdx/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.financialdataexchange.org/setup-navigation
- group: docs
  title: ''
  type: Documentation
  url: https://developer.financialdataexchange.org/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/financial-data-exchange-fdx/overview
- group: other
  href: https://artifacts.apis.io/fdx/capabilities/fdx-capability-edges.yml
  title: Financial Data Exchange (FDX) Business Capability Map
  type: CapabilityMap
  url: capabilities/fdx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fdx/agentic-access/fdx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fdx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fdx/security/fdx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fdx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fdx/authentication/fdx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fdx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fdx/scopes/fdx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fdx-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://financialdataexchange.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.financialdataexchange.org
- group: start
  title: ''
  type: OnboardingPortal
  url: https://onboarding.financialdataexchange.org
- group: start
  title: ''
  type: Registry
  url: https://registry.financialdataexchange.org
- group: company
  title: ''
  type: Blog
  url: https://financialdataexchange.org/fdx-feed/
- group: other
  title: ''
  type: Membership
  url: https://financialdataexchange.org/about-fdx/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/plaid/core-exchange
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@financialdataexchange
- group: commercial
  title: ''
  type: LicenseAgreement
  url: https://financialdataexchange.org/fdx-api-license-agreement/
- group: auth
  title: ''
  type: Authentication
  url: https://financialdataexchange.org
- group: commercial
  href: https://artifacts.apis.io/fdx/plans/fdx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fdx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fdx/rate-limits/fdx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fdx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fdx/finops/fdx-finops.yml
  title: ''
  type: FinOps
  url: finops/fdx-finops.yml
coverage:
  checked: '2026-12-08'
  detail: Developer portal pages are JavaScript-rendered single-page apps with no machine-readable spec.
  evidence:
  - status: 200
    url: https://developer.financialdataexchange.org
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Financial Data Exchange (FDX) is a non-profit industry standards body operating in the US and Canada that produces the FDX API, a royalty-free REST standard for consumer-permissioned financial data sharing. The FDX API defines interoperable endpoints covering deposit accounts, loan accounts, investment accounts, insurance policies, tax data, payroll data, reward programs, and consent management, enabling data providers (financial institutions), data access platforms (aggregators), and data recipients (fintechs) to exchange consumer financial data without exposing user credentials. As of early 2026 over 130 million consumer accounts are connected via the FDX API across 200+ member organizations including Bank of America, Chase, Citi, Wells Fargo, Plaid, and MX. FDX API v6.5 is the current stable release.
finops:
- has_sources: false
  method: generated
  name: Financial Data Exchange (FDX) Finops
  primary_unit: ''
  service_category: ''
  slug: fdx-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fdx.png
json_schemas:
- name: Account Contact entity
  property_count: 4
  slug: fdx-account-contact
- name: Payment Networks entity
  property_count: 2
  slug: fdx-account-payment-network-list
- name: Account With Details entity
  property_count: 0
  slug: fdx-account-with-details
- name: Account Category type
  property_count: 0
  slug: fdx-accountcategory
- name: Account Contact entity
  property_count: 4
  slug: fdx-accountcontact
- name: Account Descriptor entity
  property_count: 7
  slug: fdx-accountdescriptor
- name: Account Holder entity
  property_count: 1
  slug: fdx-accountholder
- name: Account Holder Relationship
  property_count: 0
  slug: fdx-accountholderrelationship
- name: Payment Networks entity
  property_count: 1
  slug: fdx-accountpaymentnetworklist
- name: Accounts entity
  property_count: 2
  slug: fdx-accounts
- name: Accounts entity
  property_count: 1
  slug: fdx-accounts
- name: Account Status
  property_count: 0
  slug: fdx-accountstatus
- name: Account entity
  property_count: 0
  slug: fdx-accountwithdescriptor
- name: Account With Details entity
  property_count: 0
  slug: fdx-accountwithdetails
- name: Address
  property_count: 7
  slug: fdx-address
- name: AnnuityAccountDescriptor
  property_count: 2
  slug: fdx-annuityaccountdescriptor
- name: AnnuityAccountType
  property_count: 0
  slug: fdx-annuityaccounttype
- name: Asset Transfer Networks
  property_count: 1
  slug: fdx-asset-transfer-network-list
- name: Asset Transfer Network
  property_count: 6
  slug: fdx-assettransfernetwork
- name: Asset Transfer Networks
  property_count: 1
  slug: fdx-assettransfernetworklist
- name: Asset Transfer Type
  property_count: 0
  slug: fdx-assettransfertype
- name: CommercialAccountDescriptor
  property_count: 2
  slug: fdx-commercialaccountdescriptor
- name: CommercialAccountType
  property_count: 0
  slug: fdx-commercialaccounttype
- name: Content Types
  property_count: 0
  slug: fdx-contenttypes
- name: Currency entity
  property_count: 1
  slug: fdx-currency
- name: Customer entity.
  property_count: 1
  slug: fdx-customer
- name: Customer entity.
  property_count: 1
  slug: fdx-customer
- name: Customer Name entity
  property_count: 1
  slug: fdx-customername
- name: Customer entity
  property_count: 1
  slug: fdx-customerwithname
- name: Date String
  property_count: 0
  slug: fdx-datestring
- name: DebitCreditMemo
  property_count: 0
  slug: fdx-debitcreditmemo
- name: Delivery Address
  property_count: 2
  slug: fdx-deliveryaddress
- name: Delivery Address Type
  property_count: 0
  slug: fdx-deliveryaddresstype
- name: Deposit Account Details entity
  property_count: 2
  slug: fdx-depositaccount
- name: DepositAccountDescriptor
  property_count: 2
  slug: fdx-depositaccountdescriptor
- name: DepositAccountType
  property_count: 0
  slug: fdx-depositaccounttype
- name: Deposit Transaction entity
  property_count: 3
  slug: fdx-deposittransaction
- name: DigitalWalletDescriptor
  property_count: 2
  slug: fdx-digitalwalletdescriptor
- name: DigitalWalletType
  property_count: 0
  slug: fdx-digitalwallettype
- name: FI Attribute entity
  property_count: 2
  slug: fdx-fiattribute
- name: HATEOAS Link
  property_count: 4
  slug: fdx-hateoaslink
- name: HATEOAS links array
  property_count: 0
  slug: fdx-hateoaslinks
- name: Holding entity
  property_count: 14
  slug: fdx-holding
- name: Holding SubType
  property_count: 0
  slug: fdx-holdingsubtype
- name: Holding Type
  property_count: 0
  slug: fdx-holdingtype
- name: HTTP action type
  property_count: 0
  slug: fdx-httpaction
- name: Identifier
  property_count: 0
  slug: fdx-identifier
- name: Individual name
  property_count: 4
  slug: fdx-individualname
- name: InsuranceAccountDescriptor
  property_count: 2
  slug: fdx-insuranceaccountdescriptor
- name: InsuranceAccountType
  property_count: 0
  slug: fdx-insuranceaccounttype
- name: Interest Rate Type
  property_count: 0
  slug: fdx-interestratetype
- name: InvestmentAccount
  property_count: 4
  slug: fdx-investmentaccount
- name: InvestmentAccountDescriptor
  property_count: 2
  slug: fdx-investmentaccountdescriptor
- name: InvestmentAccountType
  property_count: 0
  slug: fdx-investmentaccounttype
- name: Investment Transaction entity
  property_count: 12
  slug: fdx-investmenttransaction
- name: Investment Transaction Type
  property_count: 0
  slug: fdx-investmenttransactiontype
- name: ISO 3166 Country Code
  property_count: 0
  slug: fdx-iso3166countrycode
- name: ISO 4217 Code
  property_count: 0
  slug: fdx-iso4217code
- name: LineOfCreditAccount
  property_count: 14
  slug: fdx-lineofcreditaccount
- name: LineOfCreditAccountDescriptor
  property_count: 2
  slug: fdx-lineofcreditaccountdescriptor
- name: LineOfCreditAccountType
  property_count: 0
  slug: fdx-lineofcreditaccounttype
- name: Line-Of-Credit Transaction entity
  property_count: 3
  slug: fdx-lineofcredittransaction
- name: Line-Of-Credit Transaction Type
  property_count: 0
  slug: fdx-lineofcredittransactiontype
- name: Loan Account entity
  property_count: 16
  slug: fdx-loanaccount
- name: LoanAccountDescriptor
  property_count: 2
  slug: fdx-loanaccountdescriptor
- name: LoanAccountType
  property_count: 0
  slug: fdx-loanaccounttype
- name: Loan Transaction entity
  property_count: 2
  slug: fdx-loantransaction
- name: Loan Transaction Type
  property_count: 0
  slug: fdx-loantransactiontype
- name: Page Metadata
  property_count: 3
  slug: fdx-pagemetadata
- name: Paginated Array
  property_count: 1
  slug: fdx-paginatedarray
- name: Payment Network Supported by Account
  property_count: 5
  slug: fdx-paymentnetwork
- name: Payment Network Identifier Type
  property_count: 0
  slug: fdx-paymentnetworkidentifiertype
- name: Payment Network Type
  property_count: 0
  slug: fdx-paymentnetworktype
- name: Security ID entity
  property_count: 2
  slug: fdx-securityid
- name: Security ID Type
  property_count: 0
  slug: fdx-securityidtype
- name: Security Type
  property_count: 0
  slug: fdx-securitytype
- name: Statement PDF
  property_count: 0
  slug: fdx-statement-pdf
- name: Statement entity
  property_count: 6
  slug: fdx-statement
- name: Statement PDF
  property_count: 0
  slug: fdx-statementpdf
- name: Statements entity
  property_count: 2
  slug: fdx-statements
- name: Statements entity
  property_count: 1
  slug: fdx-statements
- name: String 255
  property_count: 0
  slug: fdx-string255
- name: String 64
  property_count: 0
  slug: fdx-string64
- name: Telephone Network
  property_count: 0
  slug: fdx-telephonenetwork
- name: Telephone Number
  property_count: 5
  slug: fdx-telephonenumber
- name: Telephone Number Purpose
  property_count: 0
  slug: fdx-telephonenumberpurpose
- name: Timestamp
  property_count: 0
  slug: fdx-timestamp
- name: Transaction
  property_count: 14
  slug: fdx-transaction
- name: Transactions entity
  property_count: 2
  slug: fdx-transactions
- name: Transactions entity
  property_count: 1
  slug: fdx-transactions
- name: Transaction Status
  property_count: 0
  slug: fdx-transactionstatus
- name: Unit Type
  property_count: 0
  slug: fdx-unittype
jsonld:
- class_count: 28
  name: Fdx Context
  property_count: 4
  slug: fdx-context
layout: provider
modified: '2026-06-13'
name: Financial Data Exchange (FDX)
nav: Providers
network: true
overview: 'Financial Data Exchange (FDX) publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account Information API, Account Statements API, Account Transactions API, and 9 more. Tagged areas include Financial Data, Open Banking, Open Finance, Financial Data Exchange, and Consumer-Permissioned.


  The Financial Data Exchange (FDX) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Financial Data Exchange (FDX)''s developer surface includes getting-started guide, documentation, authentication, engineering blog, YouTube channel, and 27 more developer resources.'
plans:
- name: Financial Data Exchange (FDX) Plans Pricing
  plan_count: 4
  slug: fdx-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: Financial Data Exchange (FDX) Rate Limits
  slug: fdx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Financial Data Exchange (FDX) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fdx-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Financial Data Exchange (FDX) API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 3
  slug: fdx-rules
scopes:
- name: Financial Data Exchange (FDX) Scopes
  scope_count: 3
  slug: fdx-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 20.4
      score: 17.6
      weight: 0.15
    base: 37.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.61
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 36.0
    discoverability: 80.4
    operational_transparency: 11.9
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fdx/fdx-2026-06-20T181106.png
security:
- kind: authentication
  name: Financial Data Exchange (FDX) Authentication
  slug: fdx-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Financial Data Exchange (FDX) Domain Security
  slug: fdx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fdx
tags:
- Financial Data
- Open Banking
- Open Finance
- Financial Data Exchange
- Consumer-Permissioned
- Account Data
- Transaction
- Investment
- Insurance
- Tax Data
- Payroll
- REST
- OAuth
- FAPI
- CFPB 1033
- Authentication
website: https://financialdataexchange.org
---
