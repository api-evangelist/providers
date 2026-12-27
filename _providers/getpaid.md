---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: GetPaid Agentic Access
  operation_count: 16
  slug: getpaid-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: Getpaid accounts created for sellers so they can start accepting payments and receiving payouts.
  name: GetPaid Accounts API
  phrasing_intents:
  - id: query_accounts
    intent: Query accounts
    question: How do I find accounts that match certain filters?
  - id: get_account_themes
    intent: Get an account's themes
    question: What themes are configured for a seller's account?
  phrasing_ops: 2
  slug: getpaid-accounts-api
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: Onboarding applications to collect the necessary information from sellers to create their Getpaid accounts and start accepting payments.
  name: GetPaid Applications API
  phrasing_intents:
  - id: create_application
    intent: Start a seller onboarding or change request
    question: How do I start a new seller account onboarding?
  - id: get_application
    intent: Get an application's details
    question: What information is in a specific application?
  - id: refresh_application
    intent: Extend an application's lifespan
    question: How do I give a seller more time to finish an application?
  - id: cancel_application
    intent: Cancel an application
    question: How do I cancel a duplicate or abandoned application?
  - id: query_applications
    intent: Search applications
    question: Which applications are still in progress?
  phrasing_ops: 5
  slug: getpaid-applications-api
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: <!-- markdownlint-disable link-fragments --> In order to authenticate with Getpaid API you need to request an OAuth 2.0 access token using your client ID and secret by calling the [Request access toke
  name: GetPaid Authentication API
  phrasing_intents:
  - id: request_access_token
    intent: Request an OAuth access token
    question: How do I get an access token to call the Getpaid API?
  phrasing_ops: 1
  slug: getpaid-authentication-api
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: Payment checkout sessions for one-time payments that the buyer can complete using Getpaid hosted checkout.
  name: GetPaid Checkouts API
  phrasing_intents:
  - id: create_checkout
    intent: Create a payment checkout
    question: How do I create a checkout for a customer to pay a set amount?
  - id: get_checkout
    intent: Get a checkout
    question: What is the status of a checkout I created?
  - id: query_checkouts
    intent: List checkouts
    question: Which checkouts have been created in my account?
  phrasing_ops: 3
  slug: getpaid-checkouts-api
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: Create and manage payments initiated by the platform on behalf of the buyer. For recurring and unscheduled payments based on a previous standing instruction.
  name: GetPaid Payments API
  phrasing_intents:
  - id: create_payment
    intent: Create a payment for a buyer
    question: How do I create a payment on behalf of a buyer?
  - id: get_payment
    intent: Get a payment
    question: What is the status of a specific payment?
  - id: refund_payment
    intent: Refund a captured payment
    question: Can I refund a captured payment?
  - id: query_payments
    intent: Query payments
    question: Which payments have been captured?
  phrasing_ops: 4
  slug: getpaid-payments-api
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: List resources filtering and sorting them as needed.
  name: GetPaid Queries API
  phrasing_intents:
  - id: query_resources
    intent: Query checkouts or payments
    question: How do I find a customer's checkouts or payments?
  phrasing_ops: 1
  slug: getpaid-queries-api
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: Webhooks related to accepting payment events.
  name: GetPaid Accept payments webhooks API
  slug: getpaid-accept-payments-webhooks-api
- baseURL: https://api.getpaid.io
  baseurl_source: declared
  description: Webhooks related to onboarding and accounts events.
  name: GetPaid Onboard sellers webhooks API
  slug: getpaid-onboard-sellers-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Getpaid Webhooks
  slug: getpaid-webhooks
collections:
- collection_type: open
  name: Getpaid Accounts API
  slug: open-getpaid-accounts-api
- collection_type: open
  name: Getpaid Accounts Applications API
  slug: open-getpaid-applications-api
- collection_type: open
  name: Getpaid Accounts Authentication API
  slug: open-getpaid-authentication-api
- collection_type: open
  name: Getpaid Accounts Checkouts API
  slug: open-getpaid-checkouts-api
- collection_type: open
  name: Getpaid Accounts Payments API
  slug: open-getpaid-payments-api
- collection_type: open
  name: Getpaid Accounts Queries API
  slug: open-getpaid-queries-api
common:
- group: other
  href: https://artifacts.apis.io/getpaid/capabilities/getpaid-capability-edges.yml
  title: GetPaid Business Capability Map
  type: CapabilityMap
  url: capabilities/getpaid-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getpaid/plans/getpaid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getpaid-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.getpaid.io/
- group: other
  href: https://artifacts.apis.io/getpaid/overlays/getpaid-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getpaid-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getpaid.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getpaid.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getpaid.io/api
- group: start
  title: ''
  type: Quickstart
  url: https://docs.getpaid.io/integration/api
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.getpaid.io
- group: operate
  title: ''
  type: Support
  url: mailto:support@getpaid.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getpaid.io/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://docs.getpaid.io/integration/api/postman
- group: operate
  href: https://artifacts.apis.io/getpaid/changelog/getpaid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getpaid-changelog.yml
- group: auth
  href: https://artifacts.apis.io/getpaid/authentication/getpaid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getpaid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getpaid/scopes/getpaid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getpaid-scopes.yml
- group: agent
  href: https://artifacts.apis.io/getpaid/agentic-access/getpaid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getpaid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/getpaid/security/getpaid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getpaid-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/getpaid/well-known/getpaid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getpaid-well-known.yml
- group: design
  href: https://artifacts.apis.io/getpaid/conventions/getpaid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getpaid-conventions.yml
- group: design
  href: https://artifacts.apis.io/getpaid/conventions/getpaid-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getpaid-conventions.yml
- group: design
  href: https://artifacts.apis.io/getpaid/errors/getpaid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getpaid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getpaid/lifecycle/getpaid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getpaid-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/getpaid/sandbox/getpaid-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getpaid-sandbox.yml
- group: design
  href: https://artifacts.apis.io/getpaid/data-model/getpaid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getpaid-data-model.yml
- group: design
  href: https://artifacts.apis.io/getpaid/asyncapi/getpaid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getpaid-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/getpaid/mcp/getpaid-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/getpaid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getpaid/llms/getpaid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getpaid-llms.txt
- group: design
  href: https://artifacts.apis.io/getpaid/conformance/getpaid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getpaid-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getpaid.io/compliance
- group: agent
  href: https://artifacts.apis.io/getpaid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/getpaid/privacy/getpaid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getpaid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getpaid/compliance/getpaid-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getpaid-compliance.yml
created: '2026-07-17'
description: Getpaid is a licensed European (EEA) embedded-payments platform that lets software platforms and marketplaces process payments while keeping the merchant relationship and capturing the transaction margin. It provides white-labeled hosted checkout across 30+ payment methods, atomic real-time split settlement that distributes a single transaction across sellers, the platform and agents, seller onboarding with KYC/KYB, subscriptions and invoicing with SEPA Direct Debit, and an AI-native agent-payments API with scoped authority tokens and spending limits. The v2 REST API uses OAuth 2.0 client-credentials auth, cursor pagination, RFC 7807 problem-details errors, an idempotency-key header, and 10 webhook events. Getpaid is a PCI-DSS Level 1, GDPR- and PSD2/SCA-aligned licensed payment institution with hubs in Germany, Spain and Finland.
finops:
- has_sources: true
  method: derived
  name: GetPaid Finops
  primary_unit: ''
  service_category: ''
  slug: getpaid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getpaid.png
layout: provider
modified: '2026-07-19'
name: GetPaid
nav: Providers
network: true
overview: 'GetPaid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Applications API, Authentication API, and 5 more. Tagged areas include Company, Payments, Embedded Payments, Split Settlement, and Checkout.


  The GetPaid catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  GetPaid''s developer surface includes documentation, API reference, quickstart, signup flow, support, changelog, authentication, and 25 more developer resources.'
plans:
- name: GetPaid Plans Pricing
  plan_count: 0
  slug: getpaid-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: GetPaid API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 7
  slug: getpaid-rules
scopes:
- name: GetPaid Scopes
  scope_count: 4
  slug: getpaid-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 19.5
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.09
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 64.0
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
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
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getpaid/getpaid-2026-07-25T215736.png
security:
- kind: authentication
  name: GetPaid Authentication
  slug: getpaid-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: GetPaid Domain Security
  slug: getpaid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Accept a payment with a hosted checkout
  slug: getpaid-accept-a-payment
  url: https://artifacts.apis.io/getpaid/skills/getpaid-accept-a-payment.md
- name: Onboard a seller
  slug: getpaid-onboard-a-seller
  url: https://artifacts.apis.io/getpaid/skills/getpaid-onboard-a-seller.md
- name: Refund a captured payment
  slug: getpaid-refund-a-payment
  url: https://artifacts.apis.io/getpaid/skills/getpaid-refund-a-payment.md
slug: getpaid
tags:
- Company
- Payments
- Embedded Payments
- Split Settlement
- Checkout
- Marketplace
- Onboarding
- Subscription
- Agentic Payments
- Europe
website: https://www.getpaid.io/
---
