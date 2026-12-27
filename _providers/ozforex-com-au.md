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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: mostly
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: OFX Agentic Access
  operation_count: 93
  slug: ozforex-com-au-agentic-access
  summary_line: 93 operations · 23 acting
api_count: 13
apis:
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: Create and manage payment beneficiaries, obtain quotes to convert between currencies, book deals and transfers, and track their status on the OFX international payments network.
  name: OFX Payments API
  slug: payments
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: Manage OFX users connected on behalf of a partner, used together with the Payments API under the payments+users scope.
  name: OFX Users API
  slug: users
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: Retrieve OFX real-time customer exchange rates between currency pairs for display in partner applications.
  name: OFX Rates API
  slug: rates
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Account Access API from OFX, for account access.
  name: OFX Account Access API
  slug: ozforex-com-au-account-access-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Accounts API from OFX, for accounts.
  name: OFX Accounts API
  slug: ozforex-com-au-accounts-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Balances API from OFX, for balances.
  name: OFX Balances API
  slug: ozforex-com-au-balances-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Bank Accounts API from OFX, for bank accounts.
  name: OFX Bank Accounts API
  slug: ozforex-com-au-bank-accounts-api
- baseURL: https://beta.api.ofx.com/v1/business
  baseurl_source: declared
  description: The Beneficiaries API from OFX, for beneficiaries.
  name: OFX Beneficiaries API
  slug: ozforex-com-au-beneficiaries-api
- baseURL: https://beta.api.ofx.com/v1/business
  baseurl_source: declared
  description: The Conversions API from OFX, for conversions.
  name: OFX Conversions API
  slug: ozforex-com-au-conversions-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Deals API from OFX, for deals.
  name: OFX Deals API
  slug: ozforex-com-au-deals-api
- baseURL: https://beta.api.ofx.com/v1/business
  baseurl_source: declared
  description: The Events API from OFX, for events.
  name: OFX Events API
  slug: ozforex-com-au-events-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Payment Batches API from OFX, for payment batches.
  name: OFX Payment Batches API
  slug: ozforex-com-au-payment-batches-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Quotes API from OFX, for quotes.
  name: OFX Quotes API
  slug: ozforex-com-au-quotes-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Reference API from OFX, for reference.
  name: OFX Reference API
  slug: ozforex-com-au-reference-api
- baseURL: https://beta.api.ofx.com/v1/business
  baseurl_source: declared
  description: The Subscriptions API from OFX, for subscriptions.
  name: OFX Subscriptions API
  slug: ozforex-com-au-subscriptions-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Transactions API from OFX, for transactions.
  name: OFX Transactions API
  slug: ozforex-com-au-transactions-api
- baseURL: https://sandbox.api.ofx.com/v1
  baseurl_source: declared
  description: The Virtual Accounts API from OFX, for virtual accounts.
  name: OFX Virtual Accounts API
  slug: ozforex-com-au-virtual-accounts-api
- baseURL: https://beta.api.ofx.com/v1/business
  baseurl_source: declared
  description: The Wallets API from OFX, for wallets.
  name: OFX Wallets API
  slug: ozforex-com-au-wallets-api
artifact_total: 57
common:
- group: agent
  href: https://artifacts.apis.io/ozforex-com-au/agentic-access/ozforex-com-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ozforex-com-au-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ozforex-com-au/rate-limits/ozforex-com-au-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ozforex-com-au-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ozforex-com-au/plans/ozforex-com-au-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ozforex-com-au-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/rules/ozforex-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/ozforex-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/json-ld/ozforex-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ozforex-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/vocabulary/ozforex-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ozforex-com-au-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ozforex-com-au/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/data-model/ozforex-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ozforex-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/conventions/ozforex-com-au-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ozforex-com-au-conventions.yml
- group: start
  href: https://artifacts.apis.io/ozforex-com-au/sandbox/ozforex-com-au-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ozforex-com-au-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/ozforex-com-au/lifecycle/ozforex-com-au-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ozforex-com-au-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ofx.com/
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/lifecycle/ozforex-com-au-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ozforex-com-au-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/errors/ozforex-com-au-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ozforex-com-au-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/errors/ozforex-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ozforex-com-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ozforex-com-au/conformance/ozforex-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ozforex-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ozforex-com-au/well-known/ozforex-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ozforex-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/ozforex-com-au/hosts/ozforex-com-au-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ozforex-com-au-hosts.yml
- group: build
  href: https://artifacts.apis.io/ozforex-com-au/integrations/ozforex-com-au-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ozforex-com-au-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ozforex-com-au/vendors/ozforex-com-au-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ozforex-com-au-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ozforex-com-au/scopes/ozforex-com-au-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ozforex-com-au-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ozforex-com-au/authentication/ozforex-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ozforex-com-au-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ofx.com/en-au/
- group: auth
  href: https://artifacts.apis.io/ozforex-com-au/security/ozforex-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ozforex-com-au-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ofx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.ofx.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ofx.com/overview
- group: start
  title: ''
  type: SignUp
  url: https://developer.ofx.com/accounts/create
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ofx.com/en-au/business/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.ofx.com/en-au/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.ofx.com/en-au/business/help/
- group: company
  title: ''
  type: Blog
  url: https://www.ofx.com/en-au/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.ofx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ofx.com/en-au/legal/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/5029148-5335b616-4585-46b3-9f29-98f367ced5f2
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ofx.com/en-au/legal/privacy-policy/
created: '2026-12-23'
description: OFX (legal entity OzForex Limited in Australia, ABN 65 092 375 703; formerly branded OzForex, whose ozforex.com.au domain now redirects to ofx.com) is an ASX-listed international payments and foreign exchange company offering a Global Business Account, multi-currency accounts, FX payments, corporate cards and spend management to businesses and individuals. Through the OFX Developer Portal it publishes a Payments API (quotes, beneficiaries, deals and transfers), a Rates API for its live customer FX rate feed, batch payments and users APIs, the newer NCP business APIs (wallets, conversions, beneficiaries, payments, webhooks), and PSD2-style AISP and PISP open banking APIs for third-party providers. Access is OAuth 2.0 and is granted to approved customers and partners, starting in a sandbox.
image: https://www.ofx.com/wp-content/uploads/2024/08/OFX_SOLO_LOGO_RGB.png
json_schemas:
- name: CreateConversionV2
  property_count: 3
  slug: ozforex-com-au-apiconversion-create-request-v2
- name: ConversionQuoteCreateRequest
  property_count: 6
  slug: ozforex-com-au-apiconversion-quote-create-request
- name: Beneficiary
  property_count: 31
  slug: ozforex-com-au-apipaytron-beneficiary
- name: ConversionRate
  property_count: 9
  slug: ozforex-com-au-apipaytron-conversion-rate
- name: ConversionQuote
  property_count: 13
  slug: ozforex-com-au-apipaytron-conversions-quote
- name: Conversion
  property_count: 15
  slug: ozforex-com-au-apipaytron-conversions
- name: Payment
  property_count: 33
  slug: ozforex-com-au-apipaytron-payment
- name: APIPaytronWebhookEvent
  property_count: 11
  slug: ozforex-com-au-apipaytron-webhook-event
- name: APIUserCompany
  property_count: 17
  slug: ozforex-com-au-apiuser-company
- name: Paytron User
  property_count: 47
  slug: ozforex-com-au-apiuser
- name: APIWallet
  property_count: 0
  slug: ozforex-com-au-apiwallet
- name: BeneficiaryRequiredDetailsResponseModel
  property_count: 2
  slug: ozforex-com-au-beneficiary-required-details-response-model
- name: ConversionLinks
  property_count: 1
  slug: ozforex-com-au-conversion-links
- name: Payment create request
  property_count: 18
  slug: ozforex-com-au-create-payment-request
- name: CreateSubscriptionRequest
  property_count: 1
  slug: ozforex-com-au-create-subscription-request
- name: CreateSubscriptionResponse
  property_count: 7
  slug: ozforex-com-au-create-subscription-response
- name: CreateWalletRequest
  property_count: 0
  slug: ozforex-com-au-create-wallet-request
- name: Currency rate
  property_count: 9
  slug: ozforex-com-au-currency-rate
- name: CurrentUserCompanyPermissions
  property_count: 12
  slug: ozforex-com-au-current-user-company-permissions
- name: Cursor
  property_count: 0
  slug: ozforex-com-au-cursor
- name: PaymentFee
  property_count: 11
  slug: ozforex-com-au-payment-fee
- name: PaymentTemplatesResponseModel
  property_count: 0
  slug: ozforex-com-au-payment-templates-response-model
- name: PaytronPaymentsLinks
  property_count: 7
  slug: ozforex-com-au-paytron-payment-links
- name: PaytronPaymentsCreateBeneficiariesJsonApiRequestModel
  property_count: 0
  slug: ozforex-com-au-paytron-payments-create-beneficiaries-json-api-request-model
- name: BeneficiariesResponseSchema
  property_count: 3
  slug: ozforex-com-au-paytron-payments-create-beneficiaries-json-api-response-model
- name: BeneficiariesResponseSchema
  property_count: 1
  slug: ozforex-com-au-paytron-payments-list-beneficiaries-response-model
- name: PurposeCodes
  property_count: 2
  slug: ozforex-com-au-purpose-codes
- name: SubscriptionListResponse
  property_count: 2
  slug: ozforex-com-au-subscription-list-response
- name: UpdateBeneficiary
  property_count: 1
  slug: ozforex-com-au-update-beneficiary
jsonld:
- class_count: 62
  name: Ozforex Com Au Context
  property_count: 286
  slug: ozforex-com-au-context
layout: provider
modified: '2026-12-23'
name: OFX
nav: Providers
network: true
overview: 'OFX publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Payments API, Users API, Rates API, and 15 more. Tagged areas include Company, Payments, Foreign Exchange, International Payments, and Money Transfer.


  The OFX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OFX''s developer surface includes sandbox, authentication, documentation, getting-started guide, signup flow, pricing, support, and 29 more developer resources.'
plans:
- name: OFX Plans Pricing
  plan_count: 3
  slug: ozforex-com-au-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: OFX Rate Limits
  slug: ozforex-com-au-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: OFX API Rules
  rule_count: 50
  severity_counts:
    error: 29
    hint: 0
    info: 5
    warn: 16
  slug: ozforex-com-au-rules
scopes:
- name: OFX Scopes
  scope_count: 8
  slug: ozforex-com-au-scopes
  summary_line: 8 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.4
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 62.2
    discoverability: 71.4
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OFX Authentication
  slug: ozforex-com-au-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: OFX Domain Security
  slug: ozforex-com-au-domain-security
  summary_line: DMARC
skill_count: 2
skills:
- name: ozforex-com-au-create-and-validate-beneficiary
  slug: ozforex-com-au-create-and-validate-beneficiary
  url: https://artifacts.apis.io/ozforex-com-au/skills/ozforex-com-au-create-and-validate-beneficiary.md
- name: ozforex-com-au-process-payment-batch
  slug: ozforex-com-au-process-payment-batch
  url: https://artifacts.apis.io/ozforex-com-au/skills/ozforex-com-au-process-payment-batch.md
slug: ozforex-com-au
tags:
- Company
- Payments
- Foreign Exchange
- International Payments
- Money Transfer
- Currency Rates
- Open Banking
- Financial Services
- Fintech
website: https://www.ofx.com/en-au/
---
