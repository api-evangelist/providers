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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: The Authorization API issues OAuth2 access tokens for the SVB commercial banking platform (now part of First Citizens). Partners exchange client credentials at /v1/security/oauth/token for a bearer to
  name: SVB Authorization API
  slug: svb-authorization-api
- description: The Account Balance API returns current and available balance information for SVB commercial deposit accounts. Clients query /v1/accounts/balances to retrieve real-time balance positions for cash mana
  name: SVB Account Balance API
  slug: svb-account-balance-api
- description: The Account Transfer API moves funds between a client's own SVB accounts. Partners create transfers at /v1/payment/account-transfers and retrieve transfer status by id, enabling internal book transfer
  name: SVB Account Transfer API
  slug: svb-account-transfer-api
- description: The ACH Transfers API (v2.1) originates domestic ACH credits and debits, verified ACH transfers, and IAT (International ACH Transaction) domestic entries. It exposes /v2/transfer/domestic-achs, /v2/tr
  name: SVB ACH Transfers API
  slug: svb-ach-transfers-api
- description: The Instant Payments API sends and tracks real-time payments over U.S. instant rails. Partners create payments at /v1/payment/instant-payments and retrieve payment status by id for immediate, irrevoca
  name: SVB Instant Payments API
  slug: svb-instant-payments-api
- description: The Wires API (v2.1) initiates and manages domestic and international wire transfers. Partners create wires at /v2/payment/wires, retrieve wire status by id, and cancel pending wires, supporting high-
  name: SVB Wires API
  slug: svb-wires-api
- description: The Stop Payment API places and inspects stop-payment orders on checks drawn against SVB commercial accounts. Partners create stop requests at /v1/payment/stop-checks and retrieve stop status by id to
  name: SVB Stop Payment API
  slug: svb-stop-payment-api
- description: The Virtual Cards API (v2.0) issues and manages virtual card numbers (VCN) for accounts-payable, procurement, and travel spend. It exposes /v2/card/virtualcards plus authorizations, clearings, real-ca
  name: SVB Virtual Cards API
  slug: svb-virtual-cards-api
- description: The Webhook API (v2.0) delivers asynchronous event notifications for payment and account activity. Partners manage event-types, events, publishers, and subscriptions under /v2/event/*, creating subscr
  name: SVB Webhook API
  slug: svb-webhook-api
- description: The Reference API provides look-up and reachability data supporting the payment products. It exposes /v1/reference/reachability/instant-payments/{creditor_agent_id} so partners can verify whether a re
  name: SVB Reference API
  slug: svb-reference-api
artifact_total: 14
asyncapis:
- description: ''
  name: First Citizens Bancshares Webhooks
  slug: first-citizens-bancshares-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.firstcitizens.com/wealth/insights
- group: start
  title: ''
  type: Signup
  url: https://digitalbanking.firstcitizens.com/FCBTC_AutoEnroll/SignUp.html
- group: auth
  href: https://artifacts.apis.io/first-citizens-bancshares/security/first-citizens-bancshares-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/first-citizens-bancshares-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://firstcitizensbank.responsibledisclosure.com
- group: auth
  href: https://artifacts.apis.io/first-citizens-bancshares/security/first-citizens-bancshares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-citizens-bancshares-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/first-citizens-bancshares/authentication/first-citizens-bancshares-authentication.yml
  title: ''
  type: Authentication
  url: authentication/first-citizens-bancshares-authentication.yml
- group: design
  href: https://artifacts.apis.io/first-citizens-bancshares/asyncapi/first-citizens-bancshares-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/first-citizens-bancshares-webhooks.yml
- group: design
  href: https://artifacts.apis.io/first-citizens-bancshares/lifecycle/first-citizens-bancshares-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/first-citizens-bancshares-lifecycle.yml
- group: operate
  title: ''
  type: DeprecationPolicy
  url: https://developer.svb.com/apis/commercial-banking-apis/ach-transfers/2.1/ach-transfers-v2-migration-guide
- group: start
  href: https://artifacts.apis.io/first-citizens-bancshares/sandbox/first-citizens-bancshares-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/first-citizens-bancshares-sandbox.yml
- group: design
  href: https://artifacts.apis.io/first-citizens-bancshares/conventions/first-citizens-bancshares-conventions.yml
  title: ''
  type: Conventions
  url: conventions/first-citizens-bancshares-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-citizens-bancshares/conformance/first-citizens-bancshares-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-citizens-bancshares-conformance.yml
- group: agent
  href: https://artifacts.apis.io/first-citizens-bancshares/well-known/first-citizens-bancshares-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-citizens-bancshares-well-known.yml
- group: auth
  href: https://artifacts.apis.io/first-citizens-bancshares/well-known/first-citizens-bancshares-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-citizens-bancshares-security.txt
- group: agent
  href: https://artifacts.apis.io/first-citizens-bancshares/llms/first-citizens-bancshares-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-citizens-bancshares-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.firstcitizens.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.svb.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.svb.com/apis/docs-home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/svb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/first-citizens-bank
- group: operate
  title: ''
  type: Support
  url: https://developer.svb.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firstcitizens.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firstcitizens.com/privacy
- group: commercial
  href: https://artifacts.apis.io/first-citizens-bancshares/terms/first-citizens-bancshares-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/first-citizens-bancshares-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/first-citizens-bancshares/privacy/first-citizens-bancshares-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/first-citizens-bancshares-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/first-citizens-bancshares/eligibility/first-citizens-bancshares-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/first-citizens-bancshares-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/first-citizens-bancshares/ai-preferences/first-citizens-bancshares-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/first-citizens-bancshares-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/first-citizens-bancshares/data-license/first-citizens-bancshares-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/first-citizens-bancshares-data-license.yml
created: '2025-03-01'
description: First Citizens BancShares is a super-regional financial holding company (parent of First-Citizens Bank & Trust) providing general banking, trust, investment, insurance, and asset-management services to individuals, businesses, and professionals. Its programmable surface runs through Silicon Valley Bank (SVB) — acquired in 2023 and now a division of First Citizens — whose Apigee-backed developer portal at developer.svb.com publishes a family of commercial banking REST APIs covering authorization, account balance, transfers, ACH, instant payments, wires, stop payment, virtual cards, webhooks, and reference/reachability. Access is partner-gated (commercial onboarding); consumer account data is reachable via the Plaid aggregator.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/first-citizens-bancshares.png
layout: provider
modified: '2026-07-23'
name: First Citizens BancShares
nav: Providers
network: true
overview: 'First Citizens BancShares is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Commercial Banking, Payments, and ACH.


  The First Citizens BancShares catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  First Citizens BancShares'' developer surface includes engineering blog, signup flow, authentication, sandbox, documentation, support, and 22 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 20.4
      score: 26.9
      weight: 0.15
    base: 34.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 20.9
    discoverability: 78.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-citizens-bancshares/first-citizens-bancshares-2026-06-20T181238.png
security:
- kind: authentication
  name: First Citizens BancShares Authentication
  slug: first-citizens-bancshares-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: First Citizens BancShares Domain Security
  slug: first-citizens-bancshares-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: First Citizens BancShares Vulnerability Disclosure
  slug: first-citizens-bancshares-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: first-citizens-bancshares
tags:
- Banking
- Financial Services
- Commercial Banking
- Payments
- ACH
- Wire Transfers
- Virtual Cards
- Open Banking
- Trust
- Investment
- Insurance
- United States
- Super Regional
website: https://www.firstcitizens.com
---
