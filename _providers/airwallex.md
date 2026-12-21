---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Airwallex Agentic Access
  operation_count: 18
  slug: airwallex-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 1
apis:
- description: The Airwallex Payment Acceptance API enables businesses to accept online payments globally. Supports credit and debit cards, local payment methods, and 3D Secure. Available as hosted checkout or embed
  name: Airwallex Payment Acceptance API
  slug: payment-acceptance
- description: The Airwallex Global Accounts API enables businesses to create and manage multi-currency accounts. Supports account creation, balance management, account statements, and receiving funds in multiple cu
  name: Airwallex Global Accounts API
  slug: global-accounts
- description: The Airwallex Payouts API enables businesses to send cross-border payments to suppliers, contractors, and employees globally. Supports bank transfers to 150+ countries, bulk payouts, and beneficiary m
  name: Airwallex Payouts API
  slug: payouts
- description: The Airwallex FX API provides access to real-time foreign exchange rates and currency conversion. Supports spot conversions, rate quotes, and conversion history for 60+ currencies.
  name: Airwallex FX API
  slug: fx
- description: The Airwallex Issuing API enables businesses to create and manage virtual and physical corporate cards for employee spending. Supports card issuance, spend controls, transaction management, and expens
  name: Airwallex Issuing API
  slug: issuing
- description: The Airwallex Platform API enables businesses to embed financial services into their products. Supports merchant onboarding, sub-account management, platform payments, and split payouts for marketplac
  name: Airwallex Platform API
  slug: platform
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Authentication API from Airwallex — 1 operation(s) for authentication.
  name: Airwallex Authentication API
  phrasing_intents:
  - id: login
    intent: Obtain an API access token
    question: How do I get a bearer token to call the Airwallex API?
  phrasing_ops: 1
  slug: airwallex-authentication-api
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Balances API from Airwallex — 1 operation(s) for balances.
  name: Airwallex Balances API
  phrasing_intents:
  - id: getCurrentBalances
    intent: Check current account balances
    question: How much money is in my Airwallex account right now?
  phrasing_ops: 1
  slug: airwallex-balances-api
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Beneficiaries API from Airwallex — 3 operation(s) for beneficiaries.
  name: Airwallex Beneficiaries API
  phrasing_intents:
  - id: listBeneficiaries
    intent: List saved beneficiaries
    question: Which beneficiaries have I already saved in Airwallex?
  - id: createBeneficiary
    intent: Add a new beneficiary
    question: How do I add a new person or business I want to pay?
  - id: getBeneficiary
    intent: Look up one beneficiary
    question: What details are stored for a specific beneficiary?
  phrasing_ops: 3
  slug: airwallex-beneficiaries-api
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Customers API from Airwallex — 2 operation(s) for customers.
  name: Airwallex Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a payment customer
    question: How do I create a customer record for accepting payments in Airwallex?
  - id: getCustomer
    intent: Look up a payment customer
    question: What details do I have stored for an existing customer?
  phrasing_ops: 2
  slug: airwallex-customers-api
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Payment Intents API from Airwallex — 5 operation(s) for payment intents.
  name: Airwallex Payment Intents API
  phrasing_intents:
  - id: createPaymentIntent
    intent: Start a new payment
    question: How do I start collecting a payment from a customer in Airwallex?
  - id: getPaymentIntent
    intent: Check a payment's status
    question: Did a particular payment succeed or is it still pending?
  - id: confirmPaymentIntent
    intent: Confirm a payment
    question: How do I confirm a payment intent so the charge goes through?
  - id: capturePaymentIntent
    intent: Capture an authorized payment
    question: Can I collect funds on a payment that was only authorized?
  - id: cancelPaymentIntent
    intent: Cancel a payment
    question: Can I cancel a payment that has not been completed yet?
  phrasing_ops: 5
  slug: airwallex-payment-intents-api
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Payouts API from Airwallex — 2 operation(s) for payouts.
  name: Airwallex Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Send a payout
    question: How do I send a payout from my Airwallex account?
  - id: getPayout
    intent: Check a payout's status
    question: Has a payout I sent been completed yet?
  phrasing_ops: 2
  slug: airwallex-payouts-api
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Refunds API from Airwallex — 2 operation(s) for refunds.
  name: Airwallex Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a customer payment
    question: How do I refund a customer who paid through Airwallex?
  - id: getRefund
    intent: Check a refund's status
    question: Has a refund I issued been processed yet?
  phrasing_ops: 2
  slug: airwallex-refunds-api
- baseURL: https://api.airwallex.com/api/v1
  baseurl_source: declared
  description: The Transfers API from Airwallex — 2 operation(s) for transfers.
  name: Airwallex Transfers API
  phrasing_intents:
  - id: createTransfer
    intent: Send a transfer to a beneficiary
    question: How do I transfer money to a beneficiary with Airwallex?
  - id: getTransfer
    intent: Check a transfer's status
    question: Has a transfer I sent arrived yet?
  phrasing_ops: 2
  slug: airwallex-transfers-api
artifact_total: 91
asyncapis:
- description: ''
  name: Airwallex Webhooks
  slug: airwallex-webhooks
collections:
- collection_type: postman
  name: Airwallex Open Authentication API
  slug: postman-airwallex-authentication-api
- collection_type: postman
  name: Airwallex Open Authentication Balances API
  slug: postman-airwallex-balances-api
- collection_type: postman
  name: Airwallex Open Authentication Beneficiaries API
  slug: postman-airwallex-beneficiaries-api
- collection_type: postman
  name: Airwallex Open Authentication Customers API
  slug: postman-airwallex-customers-api
- collection_type: postman
  name: Airwallex Open Authentication Payment Intents API
  slug: postman-airwallex-payment-intents-api
- collection_type: postman
  name: Airwallex Open Authentication Payouts API
  slug: postman-airwallex-payouts-api
- collection_type: postman
  name: Airwallex Open Authentication Refunds API
  slug: postman-airwallex-refunds-api
- collection_type: postman
  name: Airwallex Open Authentication Transfers API
  slug: postman-airwallex-transfers-api
- collection_type: open
  name: Airwallex Open Authentication API
  slug: open-airwallex-authentication-api
- collection_type: open
  name: Airwallex Open Authentication Balances API
  slug: open-airwallex-balances-api
- collection_type: open
  name: Airwallex Open Authentication Beneficiaries API
  slug: open-airwallex-beneficiaries-api
- collection_type: open
  name: Airwallex Open Authentication Customers API
  slug: open-airwallex-customers-api
- collection_type: open
  name: Airwallex Open Authentication Payment Intents API
  slug: open-airwallex-payment-intents-api
- collection_type: open
  name: Airwallex Open Authentication Payouts API
  slug: open-airwallex-payouts-api
- collection_type: open
  name: Airwallex Open Authentication Refunds API
  slug: open-airwallex-refunds-api
- collection_type: open
  name: Airwallex Open Authentication Transfers API
  slug: open-airwallex-transfers-api
- collection_type: open
  name: Airwallex Open API
  slug: open-airwallex
common:
- group: other
  href: https://artifacts.apis.io/airwallex/capabilities/airwallex-capability-edges.yml
  title: Airwallex Business Capability Map
  type: CapabilityMap
  url: capabilities/airwallex-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/airwallex/finops/airwallex-finops.yml
  title: ''
  type: FinOps
  url: finops/airwallex-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.airwallex.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/airwallex/overview
- group: agent
  href: https://artifacts.apis.io/airwallex/agentic-access/airwallex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airwallex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/security/airwallex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/airwallex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/security/airwallex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airwallex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/security/airwallex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airwallex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/authentication/airwallex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airwallex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airwallex
- group: start
  title: ''
  type: Portal
  url: https://www.airwallex.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airwallex.com/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.airwallex.com/docs/api#/Introduction
- group: auth
  title: ''
  type: Authentication
  url: https://www.airwallex.com/docs/api#/Payment_Acceptance/Authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airwallex.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airwallex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airwallex.com/terms/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.airwallex.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airwallex
- group: build
  title: Airwallex CLI
  type: CLI
  url: https://github.com/airwallex/airwallex-cli
- group: build
  title: Magento Plugin
  type: SDKs
  url: https://github.com/airwallex/paymentacceptance-plugin-magento
- group: build
  title: Salesforce Commerce Cloud
  type: SDKs
  url: https://github.com/airwallex/airwallex-salesforce-commerce-cloud-cartridge
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/airwallex/refs/heads/main/rules/airwallex-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/airwallex/refs/heads/main/vocabulary/airwallex-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.airwallex.com/integrations
- group: build
  href: https://artifacts.apis.io/airwallex/packages/airwallex-packages.yml
  title: ''
  type: Packages
  url: packages/airwallex-packages.yml
- group: build
  href: https://artifacts.apis.io/airwallex/packages/airwallex-packages.yml
  title: Airwallex first-party SDKs
  type: SDKs
  url: packages/airwallex-packages.yml
- group: agent
  href: https://artifacts.apis.io/airwallex/well-known/airwallex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airwallex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/well-known/airwallex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airwallex-security.txt
- group: auth
  title: Bug Bounty Program Rules
  type: Security
  url: https://help.airwallex.com/hc/en-gb/articles/900004502526-Bug-Bounty-Program-Rules
- group: auth
  title: Airwallex Trust Center
  type: Compliance
  url: https://security.airwallex.com/
- group: agent
  href: https://artifacts.apis.io/airwallex/mcp/airwallex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airwallex-mcp.yml
- group: build
  href: https://artifacts.apis.io/airwallex/mcp/airwallex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/airwallex-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/airwallex/llms/airwallex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airwallex-llms.txt
- group: agent
  href: https://artifacts.apis.io/airwallex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/airwallex/conformance/airwallex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airwallex-conformance.yml
- group: design
  href: https://artifacts.apis.io/airwallex/errors/airwallex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airwallex-problem-types.yml
- group: build
  href: https://artifacts.apis.io/airwallex/errors/airwallex-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/airwallex-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/airwallex/lifecycle/airwallex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airwallex-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airwallex.com
- group: operate
  title: Airwallex API versioning and migration policy
  type: Deprecation
  url: https://www.airwallex.com/docs/api/versioning
- group: operate
  href: https://artifacts.apis.io/airwallex/changelog/airwallex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airwallex-changelog.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/scopes/airwallex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airwallex-scopes.yml
- group: design
  href: https://artifacts.apis.io/airwallex/conventions/airwallex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airwallex-conventions.yml
- group: design
  href: https://artifacts.apis.io/airwallex/conventions/airwallex-conventions.yml
  title: request_id idempotency contract
  type: Idempotency
  url: conventions/airwallex-conventions.yml
- group: start
  href: https://artifacts.apis.io/airwallex/sandbox/airwallex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/airwallex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/airwallex/components/airwallex-components.yml
  title: ''
  type: Components
  url: components/airwallex-components.yml
- group: design
  href: https://artifacts.apis.io/airwallex/data-model/airwallex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airwallex-data-model.yml
- group: design
  href: https://artifacts.apis.io/airwallex/asyncapi/airwallex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airwallex-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/airwallex/rate-limits/airwallex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airwallex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airwallex/plans/airwallex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airwallex-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/airwallex/examples/
  title: ''
  type: Examples
  url: examples/
- group: docs
  title: ''
  type: APIReference
  url: https://www.airwallex.com/docs/api/introduction
- group: start
  title: ''
  type: Quickstart
  url: https://www.airwallex.com/docs/api/getting_started
- group: operate
  title: ''
  type: Support
  url: https://help.airwallex.com/hc/en-gb
- group: start
  title: ''
  type: SignUp
  url: https://www.airwallex.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.airwallex.com/app/login
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kinlaneapi/airwallex/overview
- group: commercial
  href: https://artifacts.apis.io/airwallex/terms/airwallex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airwallex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airwallex/privacy/airwallex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airwallex-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/airwallex/deprecation/airwallex-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/airwallex-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/airwallex/eligibility/airwallex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airwallex-eligibility.yml
created: '2025-02-17'
description: Airwallex is a financial technology company that specializes in providing global payment solutions for businesses. Their platform enables companies to accept payments, manage multi-currency accounts, convert currencies at competitive rates, send cross-border payments, issue corporate cards, and embed financial services into their own products. Airwallex serves businesses in over 150 countries with APIs for payment acceptance, FX, accounts, transfers, and embedded finance.
examples:
- key_count: 7
  name: Airwallex Account Example
  slug: airwallex-account-example
- key_count: 8
  name: Airwallex Fx Quote Example
  slug: airwallex-fx-quote-example
- key_count: 13
  name: Airwallex Payment Intent Example
  slug: airwallex-payment-intent-example
- key_count: 12
  name: Airwallex Transfer Example
  slug: airwallex-transfer-example
features:
- description: Accept payments in 180+ currencies via cards and local payment methods.
  name: Global Payment Acceptance
- description: Hold, manage, and convert funds in 60+ currencies.
  name: Multi-Currency Accounts
- description: Send payments to 150+ countries with competitive FX rates.
  name: Cross-Border Payouts
- description: Real-time currency conversion at competitive exchange rates.
  name: FX Conversion
- description: Issue virtual and physical Visa cards for employee spending.
  name: Corporate Card Issuing
- description: Embed Airwallex financial services into your own platform.
  name: Embedded Finance
- description: iOS, Android, React Native, and Flutter SDKs for in-app payments.
  name: Mobile SDKs
- description: Real-time event notifications for payment status changes.
  name: Webhooks
- description: Built-in fraud detection and risk scoring via the Airwallex Risk SDK.
  name: Risk Management
finops:
- has_sources: true
  method: derived
  name: Airwallex Finops
  primary_unit: transaction
  service_category: ''
  slug: airwallex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airwallex.png
integrations:
- description: Airwallex payment plugin for Magento/Adobe Commerce stores.
  name: Magento
- description: Airwallex payment cartridge for Salesforce Commerce Cloud.
  name: Salesforce Commerce Cloud
- description: Payment gateway plugin for WooCommerce stores.
  name: WooCommerce
- description: Sync Airwallex transactions with Xero accounting software.
  name: Xero
- description: Accounting integration for Airwallex transactions.
  name: QuickBooks
- description: ERP integration for Airwallex payment data.
  name: NetSuite
json_schemas:
- name: Account
  property_count: 7
  slug: airwallex-account
- name: FxQuote
  property_count: 8
  slug: airwallex-fx-quote
- name: PaymentIntent
  property_count: 13
  slug: airwallex-payment-intent
- name: Transfer
  property_count: 12
  slug: airwallex-transfer
json_structures:
- name: Airwallex Account Structure
  property_count: 7
  slug: airwallex-account-structure
- name: Airwallex Fx Quote Structure
  property_count: 8
  slug: airwallex-fx-quote-structure
- name: Airwallex Payment Intent Structure
  property_count: 13
  slug: airwallex-payment-intent-structure
- name: Airwallex Transfer Structure
  property_count: 12
  slug: airwallex-transfer-structure
jsonld:
- class_count: 6
  name: Airwallex Context
  property_count: 19
  slug: airwallex-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.airwallex.com requiring OAuth; 2 tools listed.
  name: Airwallex MCP Server
  slug: airwallex-mcp-yml
modified: '2026-04-19'
name: Airwallex
nav: Providers
network: true
overview: 'Airwallex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Balances API, Beneficiaries API, and 11 more. Tagged areas include Cross-Border Payments, Fintech, Foreign Exchange, Payments, and Global.


  The Airwallex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Airwallex''s developer surface includes authentication, developer portal, getting-started guide, documentation, pricing, engineering blog, CLI, and 55 more developer resources.'
plans:
- name: Airwallex Plans Pricing
  plan_count: 11
  slug: airwallex-plans-pricing
- name: Airwallex Price Estimates
  plan_count: 0
  slug: airwallex-price-estimates
random_paper: 9
rate_limits:
- limit_count: 8
  name: Airwallex Rate Limits
  slug: airwallex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Airwallex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: airwallex-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Airwallex API Rules
  rule_count: 32
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 17
  slug: airwallex-spectral-rules
scopes:
- name: Airwallex Scopes
  scope_count: 180
  slug: airwallex-scopes
  summary_line: 180 scopes
score:
  band: exemplar
  composite: 83.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.52
      facet: regulatory
      mean: 19.5
      score: 56.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 78.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 83.44
  coverage:
    artifact_dirs: 47
    catalog_earned: 84.0
    catalog_earned_first_party: 24.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 91.5
    contract_governance: 45.5
    contract_quality: 65.7
    developer_ergonomics: 95.9
    discoverability: 75.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 83.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 56.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airwallex/airwallex-2026-06-20T171444.png
security:
- kind: authentication
  name: Airwallex Authentication
  slug: airwallex-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Airwallex Domain Security
  slug: airwallex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Airwallex Vulnerability Disclosure
  slug: airwallex-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Airwallex Trust Center
  slug: airwallex-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 11
skills:
- name: awx-best-practices
  slug: airwallex-agentos-awx-best-practices
- name: beneficiary-creation
  slug: airwallex-agentos-beneficiary-creation
- name: card-provisioning
  slug: airwallex-agentos-card-provisioning
- name: contract-to-billing
  slug: airwallex-agentos-contract-to-billing
- name: manage-cashflow
  slug: airwallex-agentos-manage-cashflow
- name: airwallex-ai-provider-card-mit
  slug: airwallex-dev-ai-provider-card-mit
- name: airwallex-billing-checkout
  slug: airwallex-dev-billing-checkout
- name: airwallex-dropin
  slug: airwallex-dev-dropin
- name: airwallex-hpp
  slug: airwallex-dev-hpp
- name: airwallex-kyc
  slug: airwallex-dev-kyc
- name: airwallex-split-card
  slug: airwallex-dev-split-card
slug: airwallex
tags:
- Cross-Border Payments
- Fintech
- Foreign Exchange
- Payments
- Global
- Embedded Finance
- Multi-Currency
use_cases:
- description: Accept global payments on e-commerce stores and marketplaces.
  name: E-Commerce Checkout
- description: Pay international suppliers and contractors efficiently.
  name: Cross-Border B2B Payments
- description: Issue cards and track employee spending globally.
  name: Employee Expense Management
- description: Manage treasury operations across multiple currencies.
  name: Multi-Currency Treasury
- description: Collect and distribute payments to marketplace sellers.
  name: Marketplace Split Payments
- description: Embed payment processing into SaaS platforms.
  name: SaaS Platform Monetization
- description: Pay remote workers and freelancers in their local currencies.
  name: Freelancer Payouts
website: https://www.airwallex.com/
---
