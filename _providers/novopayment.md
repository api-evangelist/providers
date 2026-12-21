---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 131
  human_in_the_loop: 1
  name: NovoPayment Agentic Access
  operation_count: 169
  slug: novopayment-agentic-access
  summary_line: 169 operations · 131 acting · 1 human-in-the-loop
api_count: 16
apis:
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: The Accounts API from NovoPayment — 12 operation(s) for accounts.
  name: NovoPayment Accounts API
  slug: novopayment-accounts-api
- baseURL: https://sandbox-api.novopayment.com/aliasdirectory/v1
  baseurl_source: declared
  description: Alias Administrator
  name: NovoPayment Alias Admin API
  slug: novopayment-alias-admin-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Balances API from NovoPayment — 6 operation(s) for balances.
  name: NovoPayment Balances API
  slug: novopayment-balances-api
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: The Card Batch API from NovoPayment — 3 operation(s) for card batch.
  name: NovoPayment Card Batch API
  slug: novopayment-card-batch-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Commercial API from NovoPayment — 1 operation(s) for commercial.
  name: NovoPayment Commercial API
  slug: novopayment-commercial-api
- baseURL: https://sandbox-api.novopayment.com/pushprovisioning/v1
  baseurl_source: declared
  description: The Credentials API from NovoPayment — 9 operation(s) for credentials.
  name: NovoPayment Credentials API
  slug: novopayment-credentials-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Customer API from NovoPayment — 1 operation(s) for customer.
  name: NovoPayment Customer API
  slug: novopayment-customer-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Customers API from NovoPayment — 11 operation(s) for customers.
  name: NovoPayment Customers API
  slug: novopayment-customers-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Decoderqr API from NovoPayment — 1 operation(s) for decoderqr.
  name: NovoPayment Decoderqr API
  slug: novopayment-decoderqr-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Device API from NovoPayment — 2 operation(s) for device.
  name: NovoPayment Device API
  slug: novopayment-device-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Documents API from NovoPayment — 2 operation(s) for documents.
  name: NovoPayment Documents API
  slug: novopayment-documents-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Expectedactivity API from NovoPayment — 1 operation(s) for expectedactivity.
  name: NovoPayment Expectedactivity API
  slug: novopayment-expectedactivity-api
- baseURL: https://sandbox-api.novopayment.com/aliasdirectory/v1
  baseurl_source: declared
  description: Favorites management
  name: NovoPayment Favorites API
  slug: novopayment-favorites-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Generateqr API from NovoPayment — 1 operation(s) for generateqr.
  name: NovoPayment Generateqr API
  slug: novopayment-generateqr-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Income API from NovoPayment — 1 operation(s) for income.
  name: NovoPayment Income API
  slug: novopayment-income-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Individuals API from NovoPayment — 1 operation(s) for individuals.
  name: NovoPayment Individuals API
  slug: novopayment-individuals-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Issuance API from NovoPayment — 6 operation(s) for issuance.
  name: NovoPayment Issuance API
  slug: novopayment-issuance-api
- baseURL: https://cert-api.novopayment.com
  baseurl_source: declared
  description: The Life Cycle Management API from NovoPayment — 5 operation(s) for life cycle management.
  name: NovoPayment Life Cycle Management API
  slug: novopayment-life-cycle-management-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Merchant API from NovoPayment — 1 operation(s) for merchant.
  name: NovoPayment Merchant API
  slug: novopayment-merchant-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Movements API from NovoPayment — 3 operation(s) for movements.
  name: NovoPayment Movements API
  slug: novopayment-movements-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Notifications API from NovoPayment — 1 operation(s) for notifications.
  name: NovoPayment Notifications API
  slug: novopayment-notifications-api
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: The Novopayment Account Cards API from NovoPayment — 14 operation(s) for novopayment account cards.
  name: NovoPayment Novopayment Account Cards API
  slug: novopayment-novopayment-account-cards-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Occupation API from NovoPayment — 2 operation(s) for occupation.
  name: NovoPayment Occupation API
  slug: novopayment-occupation-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Onboarding API from NovoPayment — 1 operation(s) for onboarding.
  name: NovoPayment Onboarding API
  slug: novopayment-onboarding-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Payment API from NovoPayment — 1 operation(s) for payment.
  name: NovoPayment Payment API
  slug: novopayment-payment-api
- baseURL: https://sandbox-api.novopayment.com/aliasdirectory/v1
  baseurl_source: declared
  description: Payment Instruments, cards management
  name: NovoPayment Payment Instruments API
  slug: novopayment-payment-instruments-api
- baseURL: https://sandbox-api.novopayment.com/paymentauthorizer/v1
  baseurl_source: declared
  description: The Paymentreverse API from NovoPayment — 1 operation(s) for paymentreverse.
  name: NovoPayment Paymentreverse API
  slug: novopayment-paymentreverse-api
- baseURL: https://sandbox-api.novopayment.com/paymentauthorizer/v1
  baseurl_source: declared
  description: The Payments API from NovoPayment — 3 operation(s) for payments.
  name: NovoPayment Payments API
  slug: novopayment-payments-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Personal API from NovoPayment — 8 operation(s) for personal.
  name: NovoPayment Personal API
  slug: novopayment-personal-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Query Status Transaction
  name: NovoPayment Query API
  slug: novopayment-query-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Recipients API from NovoPayment — 1 operation(s) for recipients.
  name: NovoPayment Recipients API
  slug: novopayment-recipients-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Regulatoryassessment API from NovoPayment — 1 operation(s) for regulatoryassessment.
  name: NovoPayment Regulatoryassessment API
  slug: novopayment-regulatoryassessment-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Rtp reverse
  name: NovoPayment Reverse API
  slug: novopayment-reverse-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Rtp Send Money operations
  name: NovoPayment Rtp Send API
  slug: novopayment-rtp-send-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Sendpayment API from NovoPayment — 1 operation(s) for sendpayment.
  name: NovoPayment Sendpayment API
  slug: novopayment-sendpayment-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Session API from NovoPayment — 2 operation(s) for session.
  name: NovoPayment Session API
  slug: novopayment-session-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Settings API from NovoPayment — 4 operation(s) for settings.
  name: NovoPayment Settings API
  slug: novopayment-settings-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Transaction Summary
  name: NovoPayment Summary API
  slug: novopayment-summary-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Support API from NovoPayment — 4 operation(s) for support.
  name: NovoPayment Support API
  slug: novopayment-support-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Terms API from NovoPayment — 1 operation(s) for terms.
  name: NovoPayment Terms API
  slug: novopayment-terms-api
- baseURL: https://sandbox-api.novopayment.com/oauth2/v1
  baseurl_source: declared
  description: The Token API from NovoPayment — 1 operation(s) for token.
  name: NovoPayment Token API
  slug: novopayment-token-api
- baseURL: https://cert-api.novopayment.com
  baseurl_source: declared
  description: The Tokenization Process API from NovoPayment — 11 operation(s) for tokenization process.
  name: NovoPayment Tokenization Process API
  slug: novopayment-tokenization-process-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Transaction API from NovoPayment — 1 operation(s) for transaction.
  name: NovoPayment Transaction API
  slug: novopayment-transaction-api
- baseURL: https://sandbox-api.novopayment.com/operations/v1
  baseurl_source: declared
  description: The Try it out! API from NovoPayment — 6 operation(s) for try it out!.
  name: NovoPayment Try it out! API
  slug: novopayment-try-it-out-api
- baseURL: https://sandbox-api.novopayment.com/pushprovisioning/v1
  baseurl_source: declared
  description: The Universal API from NovoPayment — 1 operation(s) for universal.
  name: NovoPayment Universal API
  slug: novopayment-universal-api
- baseURL: https://sandbox-api.novopayment.com/profiles/v1
  baseurl_source: declared
  description: The User API from NovoPayment — 1 operation(s) for user.
  name: NovoPayment User API
  slug: novopayment-user-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Usercreation API from NovoPayment — 1 operation(s) for usercreation.
  name: NovoPayment Usercreation API
  slug: novopayment-usercreation-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Inquiry API
  slug: inquiry-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Security API
  slug: security-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Alias Remote API
  slug: alias-remote-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Card File eCommerce Tokenization API
  slug: card-file-ecommerce-tokenization-api
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: Exchange Rates
  name: NovoPayment Exchange API
  slug: novopayment-exchange-api
artifact_total: 66
asyncapis:
- description: ''
  name: Novopayment Webhooks
  slug: novopayment-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/novopayment/agentic-access/novopayment-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/novopayment-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/novopayment/rules/novopayment-rules.yml
  title: ''
  type: Spectral
  url: rules/novopayment-rules.yml
- group: design
  href: https://artifacts.apis.io/novopayment/json-ld/novopayment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/novopayment-context.jsonld
- group: design
  href: https://artifacts.apis.io/novopayment/vocabulary/novopayment-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novopayment-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/novopayment/lifecycle/novopayment-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/novopayment-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/novopayment/errors/novopayment-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/novopayment-problem-types.yml
- group: other
  href: https://artifacts.apis.io/novopayment/overlays/novopayment-accounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/novopayment-accounts-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/novopayment/integrations/novopayment-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/novopayment-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/novopayment/capabilities/novopayment-capability-edges.yml
  title: NovoPayment Business Capability Map
  type: CapabilityMap
  url: capabilities/novopayment-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/novopayment/authentication/novopayment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novopayment-authentication.yml
- group: auth
  href: https://artifacts.apis.io/novopayment/security/novopayment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novopayment-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novopayment
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novopayment_2/
- group: other
  title: ''
  type: X
  url: https://x.com/novopayment
- group: company
  title: ''
  type: Website
  url: https://novopayment.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.novopayment.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.novopayment.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.novopayment.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.novopayment.com/guides/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://developer.novopayment.com/user/register
- group: start
  title: ''
  type: Login
  url: https://developer.novopayment.com/user
- group: operate
  title: ''
  type: Support
  url: https://novopayment.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.novopayment.com/terms-and-conditions-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.novopayment.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/novopayment/packages/novopayment-packages.yml
  title: ''
  type: Packages
  url: packages/novopayment-packages.yml
- group: build
  href: https://artifacts.apis.io/novopayment/packages/novopayment-packages.yml
  title: ''
  type: SDKs
  url: packages/novopayment-packages.yml
- group: agent
  href: https://artifacts.apis.io/novopayment/mcp/novopayment-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/novopayment-mcp.yml
- group: design
  href: https://artifacts.apis.io/novopayment/conformance/novopayment-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novopayment-conformance.yml
- group: auth
  href: https://artifacts.apis.io/novopayment/conformance/novopayment-conformance.yml
  title: ''
  type: Compliance
  url: conformance/novopayment-conformance.yml
- group: design
  href: https://artifacts.apis.io/novopayment/errors/novopayment-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/novopayment-error-codes.yml
- group: build
  href: https://artifacts.apis.io/novopayment/errors/novopayment-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/novopayment-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/novopayment/lifecycle/novopayment-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/novopayment-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/novopayment/conventions/novopayment-conventions.yml
  title: ''
  type: Conventions
  url: conventions/novopayment-conventions.yml
- group: design
  href: https://artifacts.apis.io/novopayment/data-model/novopayment-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novopayment-data-model.yml
- group: start
  href: https://artifacts.apis.io/novopayment/sandbox/novopayment-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/novopayment-sandbox.yml
- group: design
  href: https://artifacts.apis.io/novopayment/asyncapi/novopayment-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/novopayment-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/novopayment/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/plans/novopayment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novopayment-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novopayment/rate-limits/novopayment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novopayment-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/finops/novopayment-finops.yml
  title: ''
  type: FinOps
  url: finops/novopayment-finops.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/terms/novopayment-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/novopayment-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/novopayment/privacy/novopayment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/novopayment-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/novopayment/eligibility/novopayment-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/novopayment-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/novopayment/ai-preferences/novopayment-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/novopayment-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/data-license/novopayment-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/novopayment-data-license.yml
created: '2025-02-17'
description: NovoPayment is a Miami-headquartered banking-as-a-service and embedded-finance platform serving banks, fintechs, retailers and payment companies across the Americas. Its developer hub publishes an OAuth2-secured REST API suite spanning six product families — Card Solutions, Digital Banking, Digital Acquiring, Digital Wallets, Payments and Tokenization — covering card issuing and processing, digital account opening, KYC and compliance checks, customer and profile management, alias directories, real-time P2P payments, merchant-presented QR acceptance, payment authorization, and Visa/Mastercard token service provisioning including push provisioning to Apple Pay, Google Pay and Samsung Pay. Access runs through a self-service sandbox, with UAT and production promoted by request after project review.
finops:
- has_sources: true
  method: derived
  name: NovoPayment Finops
  primary_unit: ''
  service_category: ''
  slug: novopayment-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novopayment.png
jsonld:
- class_count: 120
  name: Novopayment Context
  property_count: 131
  slug: novopayment-context
layout: provider
modified: '2026-11-11'
name: NovoPayment
nav: Providers
network: true
overview: 'NovoPayment publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Accounts API, Alias Admin API, Balances API, and 49 more. Tagged areas include Payments, Banking as a Service, Embedded Finance, Card Issuing, and Digital Wallet.


  The NovoPayment catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NovoPayment''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, sandbox, and 38 more developer resources.'
plans:
- name: NovoPayment Plans Pricing
  plan_count: 0
  slug: novopayment-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: NovoPayment Rate Limits
  slug: novopayment-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: NovoPayment API Rules
  rule_count: 57
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 21
  slug: novopayment-rules
scopes:
- name: NovoPayment Scopes
  scope_count: 0
  slug: novopayment-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.06
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.7
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 68.9
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.3
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/novopayment/novopayment-2026-06-20T190444.png
security:
- kind: authentication
  name: NovoPayment Authentication
  slug: novopayment-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: NovoPayment Domain Security
  slug: novopayment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: novopayment-alias-real-time-payment
  slug: novopayment-alias-real-time-payment
- name: novopayment-card-issuing-lifecycle
  slug: novopayment-card-issuing-lifecycle
- name: novopayment-digital-account-onboarding
  slug: novopayment-digital-account-onboarding
- name: novopayment-merchant-payment-acceptance
  slug: novopayment-merchant-payment-acceptance
slug: novopayment
tags:
- Payments
- Banking as a Service
- Embedded Finance
- Card Issuing
- Digital Wallet
- Tokenization
- Real-Time Payments
- Onboarding
- KYC
- Latin America
- Fintech
- Digital Banking
website: https://novopayment.com/
---
