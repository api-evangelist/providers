---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 2
  name: TD Bank Agentic Access
  operation_count: 32
  slug: td-bank-agentic-access
  summary_line: 32 operations · 7 acting · 2 human-in-the-loop
api_count: 8
apis:
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: FDX v6.2 Transactions endpoint that returns posted and pending transaction data for a consented account — amounts, dates, descriptions, merchant fields, status — with support for pagination, date-rang
  name: TD Bank Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions in an account
    question: How do I pull all transactions for one of my customer's accounts?
  - id: getTransaction
    intent: Get one transaction
    question: Can I fetch a single transaction by its ID?
  - id: getTransactionImage
    intent: Download a transaction receipt image
    question: Can I download the image of a transaction receipt?
  phrasing_ops: 3
  slug: transactions-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: FDX v6.2 Statements endpoint that lists available statement periods for a consented account and lets consumers retrieve the statement PDF. Supports the standard FDX statement metadata model.
  name: TD Bank Statements API
  phrasing_intents:
  - id: listStatements
    intent: List statements for an account
    question: What statements are available for a given account?
  - id: getStatement
    intent: Get one statement
    question: How do I fetch a single statement by its ID?
  phrasing_ops: 2
  slug: statements-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: FDX v6.2 Tax Forms endpoint that lists tax forms (e.g. 1099-INT, 1099-DIV) issued for a consented TD account in a given year and lets consumers retrieve the form PDF.
  name: TD Bank Tax Forms API
  phrasing_intents:
  - id: listTaxForms
    intent: List tax forms for an account
    question: What tax forms are available for an account?
  - id: getTaxForm
    intent: Get a tax form
    question: How do I retrieve one tax form for an account?
  phrasing_ops: 2
  slug: tax-forms-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: 'TD Open Banking Rewards API v1.0.0 returns reward program and membership information for the currently authenticated user — designed to track rewards participation across travel, retail, and merchant '
  name: TD Bank Rewards API
  phrasing_intents:
  - id: listRewardsPrograms
    intent: List loyalty rewards programs
    question: Which rewards programs are available to me?
  - id: getRewardsProgram
    intent: Get one rewards program
    question: What are the rules of a specific rewards program?
  phrasing_ops: 2
  slug: rewards-api
- baseURL: https://api.openbanking.amcb.developer.td.com/notifications/v1
  baseurl_source: declared
  description: Notifications API — retrieves alerts about significant changes on the TD/Akoya network, including planned/unplanned maintenance outages and consent events (revoked or modified consumer consents). Lets
  name: TD Bank Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List account notifications
    question: What notifications have been sent about my accounts?
  - id: getNotification
    intent: Get one account notification
    question: Can I read a single notification by its ID?
  phrasing_ops: 2
  slug: notifications-api
- description: TD Merchant Solutions Recurring Payment API (Worldline-backed gateway) — lets merchants schedule and process recurring membership / subscription card payments. Supports API Passcode, Username/Password
  name: TD Online Mart Recurring Payment API
  slug: td-online-mart-recurring-payment-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Apps API from TD Bank — 2 operation(s) for apps.
  name: TD Bank Apps API
  phrasing_intents:
  - id: listApps
    intent: List apps on the TD/Akoya network
    question: Which apps have been created on the TD/Akoya network?
  - id: createApp
    intent: Create an app on the TD/Akoya network
    question: How do I register a new app on the TD/Akoya network?
  - id: getApp
    intent: Get an app on the TD/Akoya network
    question: What are the details of a specific app?
  - id: updateApp
    intent: Update an app on the TD/Akoya network
    question: How do I change an app's redirect URIs?
  phrasing_ops: 4
  slug: td-bank-apps-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Bill Payments API from TD Bank — 1 operation(s) for bill payments.
  name: TD Bank Bill Payments API
  phrasing_intents:
  - id: listBillPayments
    intent: List bill payments for an account
    question: What bill payments has a customer made on their account?
  phrasing_ops: 1
  slug: td-bank-bill-payments-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Clusters API from TD Bank — 2 operation(s) for clusters.
  name: TD Bank Clusters API
  phrasing_intents:
  - id: listAppClusters
    intent: List FDX clusters a fintech app has purchased
    question: Which FDX data clusters has my app purchased?
  - id: listClusterEntities
    intent: List entities that support a cluster
    question: Which data entities support a given FDX cluster?
  phrasing_ops: 2
  slug: td-bank-clusters-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Consents API from TD Bank — 2 operation(s) for consents.
  name: TD Bank Consents API
  phrasing_intents:
  - id: getConsent
    intent: Get a consent's details
    question: What does a specific consent cover and when does it expire?
  - id: revokeConsent
    intent: Revoke a consent
    question: How do I stop a data provider from accessing a user's data?
  - id: listConsentRevocations
    intent: List revoked consents
    question: Which consents have been revoked and when?
  phrasing_ops: 3
  slug: td-bank-consents-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Customers API from TD Bank — 2 operation(s) for customers.
  name: TD Bank Customers API
  phrasing_intents:
  - id: listAccountCustomers
    intent: List the account holders of an account
    question: Who are the account holders on a given account?
  - id: getCurrentCustomer
    intent: Get the customer I am signed in as
    question: Which customer record am I currently signed in as?
  phrasing_ops: 2
  slug: td-bank-customers-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Payees API from TD Bank — 1 operation(s) for payees.
  name: TD Bank Payees API
  phrasing_intents:
  - id: listPayees
    intent: List bill pay payees
    question: Which payees are set up on my bill pay account?
  phrasing_ops: 1
  slug: td-bank-payees-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Service Tokens API from TD Bank — 1 operation(s) for service tokens.
  name: TD Bank Service Tokens API
  phrasing_intents:
  - id: createServiceToken
    intent: Get a service token for the utility APIs
    question: How do I get a client credentials token for the Apps Management and Notifications APIs?
  phrasing_ops: 1
  slug: td-bank-service-tokens-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Subscriptions API from TD Bank — 1 operation(s) for subscriptions.
  name: TD Bank Subscriptions API
  phrasing_intents:
  - id: listAppSubscriptions
    intent: List an app's subscriptions
    question: Which subscriptions does a given app have?
  phrasing_ops: 1
  slug: td-bank-subscriptions-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Tokens API from TD Bank — 3 operation(s) for tokens.
  name: TD Bank Tokens API
  phrasing_intents:
  - id: pushedAuthorizationRequest
    intent: Request an authorization request URI
    question: How do I start an OAuth flow for the FDX Data APIs?
  - id: createToken
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: revokeToken
    intent: Revoke an access token
    question: How do I invalidate an access token for the FDX Data APIs?
  phrasing_ops: 3
  slug: td-bank-tokens-api
- baseURL: https://api.openbanking.amcb.developer.td.com/fdx/v6
  baseurl_source: declared
  description: The Accounts API from TD Bank, for accounts.
  name: TD Bank Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List my consented accounts
    question: Which accounts have I consented to share with an app?
  - id: getAccount
    intent: Get an account's details
    question: What is the current balance and status of one account?
  - id: getAccountContact
    intent: Get an account's contact details
    question: Who is the contact person for an account?
  phrasing_ops: 3
  slug: td-bank-accounts-api
artifact_total: 74
asyncapis:
- description: ''
  name: Td Bank Webhooks
  slug: td-bank-webhooks
collections:
- collection_type: open
  name: TD Bank Account Basic API
  slug: open-td-bank-account-basic-api
- collection_type: open
  name: TD Bank Account Detailed API
  slug: open-td-bank-account-detailed-api
- collection_type: open
  name: TD Bank Account Basic Accounts API
  slug: open-td-bank-accounts-api
- collection_type: open
  name: TD Bank Account Basic Accounts Apps API
  slug: open-td-bank-apps-api
- collection_type: open
  name: TD Bank Apps Management API
  slug: open-td-bank-apps-management-api
- collection_type: open
  name: TD Bank Bill Payment API
  slug: open-td-bank-bill-payment-api
- collection_type: open
  name: TD Bank Account Basic Accounts Bill Payments API
  slug: open-td-bank-bill-payments-api
- collection_type: open
  name: TD Bank Account Basic Accounts Clusters API
  slug: open-td-bank-clusters-api
- collection_type: open
  name: TD Bank Consent API
  slug: open-td-bank-consent-api
- collection_type: open
  name: TD Bank Account Basic Accounts Consents API
  slug: open-td-bank-consents-api
- collection_type: open
  name: TD Bank Customer API
  slug: open-td-bank-customer-api
- collection_type: open
  name: TD Bank Account Basic Accounts Customers API
  slug: open-td-bank-customers-api
- collection_type: open
  name: TD Bank Account Basic Accounts Notifications API
  slug: open-td-bank-notifications-api
- collection_type: open
  name: TD Bank Account Basic Accounts Payees API
  slug: open-td-bank-payees-api
- collection_type: open
  name: TD Bank Account Basic Accounts Rewards API
  slug: open-td-bank-rewards-api
- collection_type: open
  name: TD Bank Service Token API
  slug: open-td-bank-service-token-api
- collection_type: open
  name: TD Bank Account Basic Accounts Service Tokens API
  slug: open-td-bank-service-tokens-api
- collection_type: open
  name: TD Bank Account Basic Accounts Statements API
  slug: open-td-bank-statements-api
- collection_type: open
  name: TD Bank Account Basic Accounts Subscriptions API
  slug: open-td-bank-subscriptions-api
- collection_type: open
  name: TD Bank Account Basic Accounts Tax Forms API
  slug: open-td-bank-tax-forms-api
- collection_type: open
  name: TD Bank Token API
  slug: open-td-bank-token-api
- collection_type: open
  name: TD Bank Account Basic Accounts Tokens API
  slug: open-td-bank-tokens-api
- collection_type: open
  name: TD Bank Account Basic Accounts Transactions API
  slug: open-td-bank-transactions-api
common:
- group: auth
  title: ''
  type: Security
  url: https://www.td.com/us/en/commercial-banking/security
- group: design
  href: https://artifacts.apis.io/td-bank/rules/td-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/td-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/td-bank/rules/td-bank-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/td-bank-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/td-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/td-bank/asyncapi/td-bank-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/td-bank-webhooks.yml
- group: design
  href: https://artifacts.apis.io/td-bank/data-model/td-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/td-bank-data-model.yml
- group: operate
  href: https://artifacts.apis.io/td-bank/changelog/td-bank-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/td-bank-changelog.yml
- group: design
  href: https://artifacts.apis.io/td-bank/conventions/td-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/td-bank-conventions.yml
- group: start
  href: https://artifacts.apis.io/td-bank/sandbox/td-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/td-bank-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/td-bank/lifecycle/td-bank-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/td-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/td-bank/lifecycle/td-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/td-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/td-bank/conformance/td-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/td-bank-conformance.yml
- group: other
  href: https://artifacts.apis.io/td-bank/overlays/td-bank-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/td-bank-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/td-bank/llms/td-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/td-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/td-bank/hosts/td-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/td-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/td-bank/integrations/td-bank-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/td-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/td-bank/vendors/td-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/td-bank-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.td.com/us/en/personal-banking/help-center
- group: start
  title: ''
  type: SignUp
  url: https://www.td.com/ca/en/investing/direct-investing/registered-accounts/rdsp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.td.com/ca/en/investing/direct-investing/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.td.com/ca/en/global-investment-solutions/about-us/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.td.com/ca/en/asset-management/resources/about-us/team/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.td.com/ca/en/about-td/for-investors/investor-relations/share-information/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.td.com/ca/en/asset-management/insights/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akoya.com/guides/getting-started
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/td-bank/overview
- group: company
  title: ''
  type: Website
  url: https://www.td.com/
- group: other
  href: https://artifacts.apis.io/td-bank/capabilities/td-bank-capability-edges.yml
  title: TD Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/td-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/td-bank/agentic-access/td-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/td-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/td-bank/security/td-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/td-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/td-bank/authentication/td-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/td-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/td-bank/scopes/td-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/td-bank-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.td.com
- group: start
  title: ''
  type: SandboxURL
  url: https://api.openbanking.amcb.developer.td.com/sandbox
- group: other
  title: ''
  type: ProductionURL
  url: https://api.openbanking.amcb.developer.td.com
- group: other
  title: ''
  type: Standards
  url: https://financialdataexchange.org/
- group: other
  title: ''
  type: AggregatorNetwork
  url: https://akoya.com/
- group: company
  title: ''
  type: PartnerAggregator
  url: https://plaid.com/institutions/td-bank/
- group: other
  title: ''
  type: CompanyURL
  url: https://www.td.com/us/en/
- group: other
  title: ''
  type: ParentCompanyURL
  url: https://www.td.com/
- group: company
  title: ''
  type: NewsRoom
  url: https://td.mediaroom.com/
- group: other
  title: ''
  type: Stories
  url: https://stories.td.com/us/en
- group: build
  title: ''
  type: GitHub
  url: https://github.com/TD-Bank
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.td.com/us/en/personal-banking/privacy
- group: design
  href: https://artifacts.apis.io/td-bank/vocabulary/td-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/td-bank-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/td-bank/json-ld/td-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/td-bank-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/td-bank/plans/td-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/td-bank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/td-bank/rate-limits/td-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/td-bank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/td-bank/finops/td-bank-finops.yml
  title: ''
  type: FinOps
  url: finops/td-bank-finops.yml
- group: design
  href: https://artifacts.apis.io/td-bank/rules/td-bank-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/td-bank-rules.yml
- group: commercial
  href: https://artifacts.apis.io/td-bank/terms/td-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/td-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/td-bank/eligibility/td-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/td-bank-eligibility.yml
coverage:
  checked: '2026-12-11'
  detail: TD Bank's public website provides no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://www.td.com
  reason: no-developer-program
  state: none
created: '2025-05-03'
description: TD Bank, N.A. (America's Most Convenient Bank) is the U.S. retail and commercial subsidiary of Toronto-Dominion Bank, serving more than 10 million customers from Maine to Florida through roughly 1,100 branches. TD's Open Banking developer portal (hosted at developer.td.com / openbanking.amcb.developer.td.com) exposes an FDX-aligned API suite — Account Basic, Account Detailed, Customer, Transactions, Statements, Tax Forms, Bill Payment, Rewards — plus Consent, Token, Service Token, Apps Management, and Notifications utility APIs that are operated for vetted fintechs and data aggregators via the Akoya Data Access Network. TD also exposes TD Online Mart Recurring Payment APIs through its US/Canadian Merchant Solutions (Worldline-backed).
examples:
- key_count: 10
  name: TD Bank Account Example
  slug: td-bank-account-example
- key_count: 7
  name: TD Bank Consent Example
  slug: td-bank-consent-example
- key_count: 5
  name: TD Bank Customer Example
  slug: td-bank-customer-example
- key_count: 8
  name: TD Bank Notification Example
  slug: td-bank-notification-example
- key_count: 5
  name: TD Bank Token Example
  slug: td-bank-token-example
- key_count: 10
  name: TD Bank Transaction Example
  slug: td-bank-transaction-example
finops:
- has_sources: true
  method: generated
  name: TD Bank Finops
  primary_unit: ''
  service_category: Financial Services / Banking / Open Banking
  slug: td-bank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/td-bank.png
json_schemas:
- name: AccountDetailed
  property_count: 14
  slug: td-bank-account-detailed
- name: AccountList
  property_count: 2
  slug: td-bank-account-list
- name: TD Bank FDX Account
  property_count: 11
  slug: td-bank-account
- name: App
  property_count: 5
  slug: td-bank-app
- name: BillPayment
  property_count: 8
  slug: td-bank-bill-payment
- name: ConsentRevocation
  property_count: 4
  slug: td-bank-consent-revocation
- name: TD Bank FDX Consent
  property_count: 7
  slug: td-bank-consent
- name: TD Bank FDX Customer
  property_count: 5
  slug: td-bank-customer
- name: Notification
  property_count: 8
  slug: td-bank-notification
- name: Payee
  property_count: 5
  slug: td-bank-payee
- name: RewardProgram
  property_count: 7
  slug: td-bank-reward-program
- name: Statement
  property_count: 4
  slug: td-bank-statement
- name: TaxForm
  property_count: 4
  slug: td-bank-tax-form
- name: TransactionList
  property_count: 2
  slug: td-bank-transaction-list
- name: TD Bank FDX Transaction
  property_count: 10
  slug: td-bank-transaction
json_structures:
- name: TD Bank Account Structure
  property_count: 0
  slug: td-bank-account-structure
jsonld:
- class_count: 0
  name: Td Bank Context
  property_count: 7
  slug: td-bank-context
layout: provider
modified: '2026-05-23'
name: TD Bank
nav: Providers
network: true
overview: 'TD Bank publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Transactions API, Statements API, Tax Forms API, and 13 more. Tagged areas include Account Aggregation, AML, Akoya, Banking, and Bank Secrecy Act.


  The TD Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  TD Bank''s developer surface includes changelog, sandbox, support, signup flow, pricing, engineering blog, getting-started guide, and 45 more developer resources.'
plans:
- name: TD Bank Plans Pricing
  plan_count: 3
  slug: td-bank-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: TD Bank Rate Limits
  slug: td-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TD Bank — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: td-bank-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: TD Bank API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: td-bank-rules
scopes:
- name: TD Bank Scopes
  scope_count: 9
  slug: td-bank-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 20.4
      score: 30.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.98
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 60.4
    developer_ergonomics: 47.1
    discoverability: 82.1
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/td-bank/td-bank-2026-08-17T082254.png
security:
- kind: authentication
  name: TD Bank Authentication
  slug: td-bank-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: TD Bank Domain Security
  slug: td-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: td-bank-manage-apps
  slug: td-bank-manage-apps
  url: https://artifacts.apis.io/td-bank/skills/td-bank-manage-apps.md
- name: td-bank-token-management
  slug: td-bank-token-management
  url: https://artifacts.apis.io/td-bank/skills/td-bank-token-management.md
slug: td-bank
tags:
- Account Aggregation
- AML
- Akoya
- Banking
- Bank Secrecy Act
- Bill Payments
- Consent
- Consumer Banking
- FDX
- Financial Services
- Merchant Solutions
- Notification
- Open Banking
- Payments
- Rewards
- Tax Forms
- Token Management
- Transaction
website: https://www.td.com/
---
