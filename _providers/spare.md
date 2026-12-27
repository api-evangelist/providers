---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Spare Agentic Access
  operation_count: 63
  slug: spare-agentic-access
  summary_line: 63 operations · 18 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Account API from Spare — 4 operation(s) for account.
  name: Spare Account API
  phrasing_intents:
  - id: getApiV10AisAccountGet
    intent: Get an AIS account (v1.0)
    question: Can I pull basic and detailed account information for a v1.0 AIS account?
  - id: getApiV10AisAccountList
    intent: List accounts (v1.0)
    question: How do I list a user's accounts with the v1.0 AIS endpoint?
  - id: getApiV20AisAccountGet
    intent: Get an AIS account (v2.0)
    question: Can I fetch a long-lived consent account with v2.0?
  - id: getApiV20AisAccountList
    intent: List accounts (v2.0)
    question: How do I list a user's accounts with the v2.0 AIS endpoint?
  phrasing_ops: 4
  slug: spare-account-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The AccountInformationReport API from Spare — 5 operation(s) for accountinformationreport.
  name: Spare AccountInformationReport API
  phrasing_intents:
  - id: postApiV10AisAccountInformationReportCreate
    intent: Request an account information report
    question: How do I request a report of my accounts' information for AIS?
  - id: getApiV10AisAccountInformationReportGet
    intent: Get an account information report
    question: Has my account information report finished?
  - id: getApiV10AisAccountInformationReportFile
    intent: Download an account information report
    question: How do I download the file of an account information report?
  - id: postApiV10AisAccountInformationReportList
    intent: List account information reports
    question: Which account information reports have I requested?
  - id: getApiV10AisAccountInformationReportStatus
    intent: Check an account information report job
    question: Is my account information report job done?
  phrasing_ops: 5
  slug: spare-accountinformationreport-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Balance API from Spare — 3 operation(s) for balance.
  name: Spare Balance API
  phrasing_intents:
  - id: getApiV10AisBalanceGet
    intent: Get an account's balance (v1.0)
    question: What is the current balance of an account?
  - id: getApiV10AisBalanceHistory
    intent: Get an account's balance history (v1.0)
    question: How has an account's balance changed over time?
  - id: getApiV20AisBalanceGet
    intent: Get an account's balance (v2.0)
    question: What is the current balance of an account with the v2.0 API?
  phrasing_ops: 3
  slug: spare-balance-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Beneficiary API from Spare — 1 operation(s) for beneficiary.
  name: Spare Beneficiary API
  phrasing_intents:
  - id: getApiV10AisBeneficiaryGet
    intent: Get a beneficiary of an account
    question: How do I look up a beneficiary on an account?
  phrasing_ops: 1
  slug: spare-beneficiary-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Cert API from Spare — 1 operation(s) for cert.
  name: Spare Cert API
  phrasing_intents:
  - id: getApiV10AuthenticationJwks
    intent: Get the JWKS for token and webhook verification
    question: Where do I get the public keys to verify access tokens and webhooks?
  phrasing_ops: 1
  slug: spare-cert-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Connection API from Spare — 4 operation(s) for connection.
  name: Spare Connection API
  phrasing_intents:
  - id: postApiV10AisConnectionCreate
    intent: Create an AIS connection
    question: How do I create a connection to a bank account information service provider?
  - id: getApiV10AisConnectionGet
    intent: Get an AIS connection
    question: How do I look up one AIS connection by its ID?
  - id: getApiV10AisConnectionList
    intent: List AIS connections
    question: Which AIS connections have I set up?
  - id: deleteApiV10AisConnectionDelete
    intent: Delete an AIS connection
    question: How do I delete an AIS connection?
  phrasing_ops: 4
  slug: spare-connection-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Consent API from Spare — 9 operation(s) for consent.
  name: Spare Consent API
  phrasing_intents:
  - id: postApiV10AisConsentCreate
    intent: Create a consent for a connection
    question: How do I create a consent for a connection with a provider?
  - id: getApiV10AisConsentList
    intent: List AIS consents
    question: Which AIS consents exist for a connection?
  - id: getApiV10AisConsentGet
    intent: Get an AIS consent
    question: What permissions does a particular AIS consent grant?
  - id: patchApiV10AisConsentRevoke
    intent: Revoke an AIS consent
    question: How do I revoke a customer's AIS consent?
  - id: postApiV10PisConsentCreate
    intent: Create a domestic payment consent
    question: How do I create a consent for a single domestic payment?
  - id: getApiV10PisConsentList
    intent: List PIS consents
    question: Which payment consents have been created for a connection?
  - id: getApiV10PisConsentGet
    intent: Get a PIS consent
    question: What are the details of a specific payment consent?
  - id: postApiV10AisConsentCreateShortLivedConsent
    intent: Create a one-day AIS consent
    question: Can I create a short-lived consent that expires in a day?
  phrasing_ops: 9
  slug: spare-consent-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Customer API from Spare — 5 operation(s) for customer.
  name: Spare Customer API
  phrasing_intents:
  - id: postApiV10AisCustomerCreate
    intent: Create a customer
    question: How do I add a new customer to Spare?
  - id: getApiV10AisCustomerList
    intent: List customers
    question: Which customers are in Spare?
  - id: getApiV10AisCustomerGet
    intent: Get a customer
    question: How do I look up a customer by ID?
  - id: patchApiV10AisCustomerUpdate
    intent: Update a customer
    question: How do I change a customer's email?
  - id: deleteApiV10AisCustomerDelete
    intent: Delete a customer
    question: How do I remove a customer?
  phrasing_ops: 5
  slug: spare-customer-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Parties API from Spare — 1 operation(s) for parties.
  name: Spare Parties API
  phrasing_intents:
  - id: getApiV10AisPartiesGet
    intent: Get the parties on an account
    question: Which parties are linked to an account in the AIS directory?
  phrasing_ops: 1
  slug: spare-parties-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Payment API from Spare — 2 operation(s) for payment.
  name: Spare Payment API
  phrasing_intents:
  - id: postApiV10PisPaymentList
    intent: List domestic payments
    question: Which domestic payments have been made to a given account?
  - id: getApiV10PisPaymentGet
    intent: Get a domestic payment
    question: How do I look up a single domestic payment by its ID?
  phrasing_ops: 2
  slug: spare-payment-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Provider API from Spare — 2 operation(s) for provider.
  name: Spare Provider API
  phrasing_intents:
  - id: getApiV10AisProviderList
    intent: List AIS open banking providers
    question: Which open banking providers are available in Bahrain for AIS?
  - id: getApiV10PisProviderList
    intent: List PIS open banking providers
    question: Which open banking providers are available in Bahrain for PIS?
  phrasing_ops: 2
  slug: spare-provider-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Request API from Spare — 11 operation(s) for request.
  name: Spare Request API
  phrasing_intents:
  - id: postApiV10AisRequestCreate
    intent: Request account information access
    question: How do I ask a user for consent to read their bank account data?
  - id: getApiV10AisRequestList
    intent: List account information access requests
    question: Which account information access requests have I created?
  - id: getApiV10AisRequestGet
    intent: Get an account information access request
    question: What permissions does a specific AIS request cover?
  - id: putApiV10AisRequestUpdate
    intent: Update an account information access request
    question: Can I extend the expiry date of an existing AIS request?
  - id: deleteApiV10AisRequestDelete
    intent: Delete an account information access request
    question: Can I cancel an account information access request before it is granted?
  - id: postApiV10PisRequestCreate
    intent: Request a payment
    question: How do I ask a user to pay me a specific amount?
  - id: getApiV10PisRequestList
    intent: List payment requests
    question: Which payment requests have I sent?
  - id: getApiV10PisRequestGet
    intent: Get a payment request
    question: What are the details of a payment request I sent?
  phrasing_ops: 11
  slug: spare-request-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The RiskReport API from Spare — 6 operation(s) for riskreport.
  name: Spare RiskReport API
  phrasing_intents:
  - id: getApiV10AisRiskReportCreate
    intent: Create an account information risk report
    question: How do I generate an account information risk report for a customer?
  - id: getApiV10AisRiskReportGet
    intent: Get an account information risk report
    question: How do I fetch an account information risk report by its ID?
  - id: getApiV10AisRiskReportExport
    intent: Export an account information risk report
    question: How do I download the data from an account information risk report?
  - id: postApiV10AisRiskReportList
    intent: List account information risk reports
    question: Which account information risk reports exist for a customer?
  - id: getApiV10AisRiskReportStatus
    intent: Check an account information risk report's status
    question: Has my account information risk report finished processing?
  - id: deleteApiV10AisRiskReportDelete
    intent: Delete an account information risk report
    question: How do I delete an account information risk report?
  phrasing_ops: 6
  slug: spare-riskreport-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Statement API from Spare — 1 operation(s) for statement.
  name: Spare Statement API
  phrasing_intents:
  - id: getApiV10AisStatementFile
    intent: Download an account statement
    question: How do I download an account statement for a given account?
  phrasing_ops: 1
  slug: spare-statement-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Token API from Spare — 2 operation(s) for token.
  name: Spare Token API
  phrasing_intents:
  - id: getApiV10AuthenticationToken
    intent: Get an API access token
    question: How do I get an access token for the Spare API?
  - id: getApiV10AuthenticationRefresh
    intent: Refresh an API access token
    question: Can I renew an expiring API access token?
  phrasing_ops: 2
  slug: spare-token-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Transaction API from Spare — 5 operation(s) for transaction.
  name: Spare Transaction API
  phrasing_intents:
  - id: getApiV10AisTransactionGet
    intent: Get a transaction (v1.0)
    question: How do I fetch one transaction's details with the v1.0 API?
  - id: postApiV10AisTransactionList
    intent: List transactions (v1.0)
    question: How do I list transactions for a bank account with the v1.0 API?
  - id: getApiV10AisTransactionSalaries
    intent: Get salary transactions (v1.0)
    question: How do I pull salary transactions for an account with the v1.0 API?
  - id: getApiV20AisTransactionGet
    intent: Get a transaction (v2.0)
    question: How do I fetch one transaction's details with the long-lived consent v2.0 API?
  - id: postApiV20AisTransactionList
    intent: List transactions (v2.0)
    question: How do I list transactions for a bank account with the long-lived consent v2.0 API?
  phrasing_ops: 5
  slug: spare-transaction-api
- baseURL: https://ob.tryspare.com/api/v1.0/authentication
  baseurl_source: declared
  description: The Direct Debit API from Spare — 1 operation(s) for direct debit.
  name: Spare Direct Debit API
  phrasing_intents:
  - id: getApiV10AisDirectDebitGet
    intent: List direct debit mandates on an account
    question: Which direct debit mandates are set up on a customer's account?
  phrasing_ops: 1
  slug: spare-direct-debit-api
artifact_total: 43
asyncapis:
- description: ''
  name: Spare Webhooks
  slug: spare-webhooks
collections:
- collection_type: open
  name: Information Account API
  slug: open-spare-account-api
- collection_type: open
  name: Information Account AccountInformationReport API
  slug: open-spare-accountinformationreport-api
- collection_type: open
  name: Information Account Balance API
  slug: open-spare-balance-api
- collection_type: open
  name: Information Account Beneficiary API
  slug: open-spare-beneficiary-api
- collection_type: open
  name: Information Account Cert API
  slug: open-spare-cert-api
- collection_type: open
  name: Information Account Connection API
  slug: open-spare-connection-api
- collection_type: open
  name: Information Account Consent API
  slug: open-spare-consent-api
- collection_type: open
  name: Information Account Customer API
  slug: open-spare-customer-api
- collection_type: open
  name: Information Account DirectDebit API
  slug: open-spare-directdebit-api
- collection_type: open
  name: Information Account Parties API
  slug: open-spare-parties-api
- collection_type: open
  name: Information Account Payment API
  slug: open-spare-payment-api
- collection_type: open
  name: Information Account Provider API
  slug: open-spare-provider-api
- collection_type: open
  name: Information Account Request API
  slug: open-spare-request-api
- collection_type: open
  name: Information Account RiskReport API
  slug: open-spare-riskreport-api
- collection_type: open
  name: Information Account Statement API
  slug: open-spare-statement-api
- collection_type: open
  name: Information Account Token API
  slug: open-spare-token-api
- collection_type: open
  name: Information Account Transaction API
  slug: open-spare-transaction-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spare/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://tryspare.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/spare/capabilities/spare-capability-edges.yml
  title: Spare Business Capability Map
  type: CapabilityMap
  url: capabilities/spare-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/spare/overlays/spare-bahrain-ais-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spare-bahrain-ais-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/spare/security/spare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spare-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spare/security/spare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spare-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/spare/agentic-access/spare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spare/authentication/spare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spare-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tryspare.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tryspare.com/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tryspare.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tryspare.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tryspare.com/docs/auth-flow
- group: operate
  title: ''
  type: Support
  url: https://docs.tryspare.com/docs/support
- group: company
  title: ''
  type: Blog
  url: https://tryspare.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spare-technologies
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.sandbox.tryspare.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.tryspare.com/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/39844099/2sB2ixku9E
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.tryspare.com/sa/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terms.tryspare.com/sa/privacy/en
- group: agent
  href: https://artifacts.apis.io/spare/llms/spare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spare-llms.txt
- group: build
  href: https://artifacts.apis.io/spare/packages/spare-packages.yml
  title: ''
  type: Packages
  url: packages/spare-packages.yml
- group: build
  href: https://artifacts.apis.io/spare/packages/spare-packages.yml
  title: ''
  type: SDKs
  url: packages/spare-packages.yml
- group: auth
  href: https://artifacts.apis.io/spare/scopes/spare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spare-scopes.yml
- group: design
  href: https://artifacts.apis.io/spare/conventions/spare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spare-conventions.yml
- group: design
  href: https://artifacts.apis.io/spare/errors/spare-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/spare-error-codes.yml
- group: design
  href: https://artifacts.apis.io/spare/lifecycle/spare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spare-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spare/conformance/spare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spare-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tryspare.com/
- group: start
  href: https://artifacts.apis.io/spare/sandbox/spare-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spare-sandbox.yml
- group: design
  href: https://artifacts.apis.io/spare/data-model/spare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spare-data-model.yml
- group: agent
  href: https://artifacts.apis.io/spare/mcp/spare-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spare-mcp.yml
- group: design
  href: https://artifacts.apis.io/spare/asyncapi/spare-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spare-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/spare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/spare/terms/spare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spare/privacy/spare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spare/compliance/spare-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spare-compliance.yml
- group: other
  href: https://artifacts.apis.io/spare/eligibility/spare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spare/ai-preferences/spare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spare/data-license/spare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spare-data-license.yml
created: '2026-07-17'
description: Spare is a MENA-region open banking and open finance platform, licensed by the Central Bank of Bahrain as an Account Information Service Provider and Payment Initiation Service Provider (AISP/PISP) and permitted to test under the Saudi Central Bank (SAMA) regulatory sandbox. Spare exposes RESTful Account Information Services (AIS) — account details, balances, transactions, statements, beneficiaries, parties, direct debits, plus risk and affordability reports — and Payment Initiation Services (PIS) for domestic single, future-dated and standing-order payments, across separate Bahrain, KSA and UAE tenants hosted in-region for data-residency compliance. Developers authenticate with OAuth2 client credentials to obtain signed JWT bearer tokens, drive a customer to connection to consent to data flow, verify token and webhook signatures against a published JWKS, and integrate via official TypeScript, Java, .NET and PHP SDKs plus Postman collections.
image: https://files.readme.io/91c2031-small-Spare-logo-white3x.png
layout: provider
modified: '2026-10-06'
name: Spare
nav: Providers
network: true
overview: 'Spare publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, AccountInformationReport API, Balance API, and 14 more. Tagged areas include Open Banking, Open Finance, Account Information, Payment Initiation, and AISP.


  The Spare catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spare''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 34 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Spare API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 6
    warn: 6
  slug: spare-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.4
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.04
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 76.2
    discoverability: 78.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bahrain
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 58.8
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spare/spare-2026-08-17T082018.png
security:
- kind: authentication
  name: Spare Authentication
  slug: spare-authentication
  summary_line: oauth2/apiKey · 1 scheme
- kind: domain-security
  name: Spare Domain Security
  slug: spare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Spare Trust Center
  slug: spare-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Access a customer's bank account data (AIS)
  slug: spare-account-information-access
  url: https://artifacts.apis.io/spare/skills/spare-account-information-access.md
- name: Initiate a domestic payment (PIS)
  slug: spare-initiate-domestic-payment
  url: https://artifacts.apis.io/spare/skills/spare-initiate-domestic-payment.md
- name: Verify a KSA bank account (Account Verification)
  slug: spare-ksa-account-verification
  url: https://artifacts.apis.io/spare/skills/spare-ksa-account-verification.md
slug: spare
tags:
- Open Banking
- Open Finance
- Account Information
- Payment Initiation
- AISP
- PISP
- Consent
- Bank Data
- Transaction
- Balances
- Payments
- Fintech
- MENA
- Saudi Arabia
- Bahrain
- United Arab Emirates
website: https://tryspare.com
---
