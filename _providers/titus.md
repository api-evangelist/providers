---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Titus Agentic Access
  operation_count: 34
  slug: titus-agentic-access
  summary_line: 34 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Titus provides payment orchestration APIs.
  name: Titus API
  slug: titus-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The Authorizations API from Titus — 4 operation(s) for authorizations.
  name: Titus Authorizations API
  phrasing_intents:
  - id: postV1Authorizations
    intent: Create an authorization
    question: How do I create an authorization for a customer?
  - id: getV1Authorizations
    intent: List authorizations
    question: Which authorizations are pending for a customer?
  - id: getV1AuthorizationsById
    intent: Get an authorization
    question: What is the status of a specific authorization?
  - id: postV1AuthorizationsByIdCapture
    intent: Capture an authorization
    question: How do I capture an authorized amount?
  - id: postV1AuthorizationsByIdVoid
    intent: Void an authorization
    question: How do I cancel an authorization before capture?
  phrasing_ops: 5
  slug: titus-authorizations-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The BusinessConnections API from Titus — 4 operation(s) for businessconnections.
  name: Titus Business Connections API
  phrasing_intents:
  - id: getV1BusinessConnections
    intent: List business connections
    question: Which businesses have I connected to my platform?
  - id: getV1BusinessConnectionsById
    intent: Get a business connection
    question: What details are stored for one business connection?
  - id: deleteV1BusinessConnectionsById
    intent: Delete a business connection by ID
    question: How do I disconnect a business by its connection ID?
  - id: postV1BusinessConnectionsConnectUrl
    intent: Generate a business connection URL
    question: How do I send a business to connect to my platform?
  - id: deleteV1BusinessConnectionsByExternalIdByExternalId
    intent: Delete a business connection by external ID
    question: Can I disconnect a business using the ID I set onboarding?
  phrasing_ops: 5
  slug: titus-businessconnections-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The Checkouts API from Titus — 6 operation(s) for checkouts.
  name: Titus Checkouts API
  phrasing_intents:
  - id: postV1Checkouts
    intent: Create a checkout
    question: How do I create a checkout for a customer?
  - id: getV1Checkouts
    intent: List checkouts
    question: Which checkouts have I created?
  - id: getV1CheckoutsById
    intent: Get a checkout
    question: What is the status of a checkout?
  - id: patchV1CheckoutsById
    intent: Update a checkout
    question: Can I change the amount or description on a checkout?
  - id: postV1CheckoutsByIdConfirm
    intent: Charge a card against a checkout
    question: How do I charge a card against a checkout?
  - id: postV1CheckoutsByIdCancel
    intent: Cancel a checkout
    question: Can I cancel a checkout that's still open?
  - id: getV1CheckoutsByIdManageTransactionLink
    intent: Get a manage transaction link
    question: How do I get a link to manage a transaction?
  - id: postV1CheckoutsByIdRefunds
    intent: Refund a checkout
    question: How do I refund a checkout?
  phrasing_ops: 9
  slug: titus-checkouts-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The Customers API from Titus — 6 operation(s) for customers.
  name: Titus Customers API
  phrasing_intents:
  - id: postV1Customers
    intent: Create a customer
    question: How do I add a new customer to Titus?
  - id: getV1Customers
    intent: List customers
    question: How do I find customers by email or phone number?
  - id: getV1CustomersById
    intent: Get a customer
    question: What details are stored for one customer?
  - id: patchV1CustomersById
    intent: Update a customer
    question: How do I change a customer's email or phone number?
  - id: postV1CustomersByIdPortalSession
    intent: Generate a customer portal URL
    question: How does a customer add or remove payment methods?
  - id: postV1CustomersByIdPaymentMethodSession
    intent: Generate a card-adding popup URL
    question: How do I get a customer to add a card to their account?
  - id: getV1CustomersByIdPaymentMethods
    intent: List a customer's saved cards
    question: Which cards has a customer saved?
  - id: postV1CustomersByIdPaymentMethodsByPaymentMethodIdDetach
    intent: Revoke off-session authorization for a card
    question: How do I stop a business from charging a customer's card off-session?
  phrasing_ops: 8
  slug: titus-customers-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The Listings API from Titus — 1 operation(s) for listings.
  name: Titus Listings API
  phrasing_intents:
  - id: getV1ListingsSearch
    intent: Get listing data for an address
    question: Is there a listing for a property at a given address?
  phrasing_ops: 1
  slug: titus-listings-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The PlatformPayouts API from Titus — 4 operation(s) for platformpayouts.
  name: Titus Platform Payouts API
  phrasing_intents:
  - id: getV1PlatformPayouts
    intent: List platform payouts
    question: Which payouts has my platform made?
  - id: getV1PlatformPayoutsBalance
    intent: Get the outstanding platform payout balance
    question: How much has my platform earned but not yet been paid out?
  - id: getV1PlatformPayoutsById
    intent: Get a platform payout
    question: What is the status of one platform payout?
  - id: getV1PlatformPayoutsByIdTransactions
    intent: List transactions in a platform payout
    question: Which transactions make up a particular platform payout?
  phrasing_ops: 4
  slug: titus-platformpayouts-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The Refunds API from Titus — 1 operation(s) for refunds.
  name: Titus Refunds API
  phrasing_intents:
  - id: getV1Refunds
    intent: List refunds across checkouts
    question: Which refunds have I issued across all my checkouts?
  - id: postV1Refunds
    intent: Refund a checkout
    question: How do I refund a customer's checkout?
  phrasing_ops: 2
  slug: titus-refunds-api
- baseURL: https://api.gotitus.com
  baseurl_source: declared
  description: The Titus API API from Titus — 0 operation(s) for titus api.
  name: Titus Titus API
  slug: titus-titus-api-api
artifact_total: 16
asyncapis:
- description: ''
  name: Titus Webhooks
  slug: titus-webhooks
common:
- group: other
  href: https://artifacts.apis.io/titus/capabilities/titus-capability-edges.yml
  title: Titus Business Capability Map
  type: CapabilityMap
  url: capabilities/titus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/titus/agentic-access/titus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/titus-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/titus/plans/titus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/titus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/titus/rules/titus-rules.yml
  title: ''
  type: Spectral
  url: rules/titus-rules.yml
- group: design
  href: https://artifacts.apis.io/titus/vocabulary/titus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/titus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/titus/asyncapi/titus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/titus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/titus/conventions/titus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/titus-conventions.yml
- group: design
  href: https://artifacts.apis.io/titus/conventions/titus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/titus-conventions.yml
- group: design
  href: https://artifacts.apis.io/titus/errors/titus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/titus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/titus/conformance/titus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/titus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/titus/llms/titus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/titus-llms.txt
- group: agent
  href: https://artifacts.apis.io/titus/well-known/titus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/titus-well-known.yml
- group: other
  href: https://artifacts.apis.io/titus/hosts/titus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/titus-hosts.yml
- group: other
  href: https://artifacts.apis.io/titus/vendors/titus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/titus-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.gotitus.com`
- group: auth
  href: https://artifacts.apis.io/titus/authentication/titus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/titus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/titus/security/titus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/titus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gotitus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gotitus.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gotitus.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gotitus.com/get-started
- group: start
  title: ''
  type: Login
  url: https://www.gotitus.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gotitus.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gotitus.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.gotitus.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gotitus.com/terms
- group: commercial
  href: https://artifacts.apis.io/titus/terms/titus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/titus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/titus/privacy/titus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/titus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/titus/eligibility/titus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/titus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/titus/ai-preferences/titus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/titus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/titus/data-license/titus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/titus-data-license.yml
created: '2026-10-29'
description: Titus provides a flexible payment orchestration platform enabling businesses to integrate multiple payment methods, manage risk, and streamline checkout experiences. Founded with backing from Sequoia Capital, Titus offers APIs for payments, refunds, subscriptions, and reporting, targeting B2B SaaS and e‑commerce companies. The platform emphasizes developer-friendly documentation, robust security, and scalable infrastructure, supporting global merchants across various industries.
finops:
- has_sources: true
  method: derived
  name: Titus Finops
  primary_unit: ''
  service_category: ''
  slug: titus-finops
  template: true
image: https://www.gotitus.com/titus-business-og-image-v2.png
layout: provider
modified: '2026-10-29'
name: Titus
nav: Providers
network: true
overview: 'Titus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authorizations API, Business Connections API, Checkouts API, and 6 more. Tagged areas include Company, Payments, Fintech, Orchestration, and B2B.


  The Titus catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Titus'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 25 more developer resources.'
plans:
- name: Titus Plans Pricing
  plan_count: 3
  slug: titus-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Titus API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: titus-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.97
  coverage:
    artifact_dirs: 31
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 55.4
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/titus/titus-2026-11-03T144816.png
security:
- kind: authentication
  name: Titus Authentication
  slug: titus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Titus Domain Security
  slug: titus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: titus
tags:
- Company
- Payments
- Fintech
- Orchestration
- B2B
website: https://www.gotitus.com/
---
