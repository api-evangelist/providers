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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Grab Agentic Access
  operation_count: 12
  slug: grab-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- description: Grab ID is Grab's OAuth 2.0 / OpenID Connect identity provider. Partner applications use the Login With Grab flow to authenticate Grab consumers and obtain ID and access tokens scoped to a specific Gr
  name: Login With Grab (Grab ID) API
  slug: grab-id
- description: The GrabFood API lets merchant POS / SaaS partners receive, acknowledge, and fulfill GrabFood orders, manage menus and store status, and surface delivery status to the merchant.
  name: GrabFood API
  slug: grabfood
- description: The GrabMart API supports grocery, convenience, and retail merchants integrating with Grab's on-demand marketplace — including catalog ingestion, store-level inventory, order acknowledgement, and fulf
  name: GrabMart API
  slug: grabmart
- description: GrabExpress is Grab's on-demand same-city courier API for ecommerce, retail, and SaaS partners. Partners create delivery requests, fetch quotes, track couriers in real time, and receive webhook update
  name: GrabExpress API
  slug: grab-express
- description: The Farefeed API exposes ride pricing and supply information to ecosystem partners (e.g. mapping, navigation, planning apps) so they can render Grab fare estimates inline.
  name: Farefeed (Partner Ride Pricing) API
  slug: farefeed
- description: Partner Apps Integration lets third-party applications surface services inside the Grab consumer app via a partner-app framework — covering deep links, in-app activation, and event callbacks.
  name: Partner Apps Integration API
  slug: partner-apps
- description: The Grab For Business Partner API supports corporate travel, expense, and HR platforms that need to provision corporate Grab accounts, set ride policies, and pull employee trip and receipt data for ex
  name: Grab For Business Partner API
  slug: grab-for-business
- description: GrabGifts Integration enables partner platforms to issue and redeem Grab e-gift vouchers — used for employee rewards, customer incentives, and loyalty programs across SEA.
  name: GrabGifts Integration API
  slug: grabgifts
- description: GrabDefence exposes Grab's internal fraud, abuse, and risk evaluation platform as an API for partners — covering device risk scoring, account integrity checks, and transaction risk signals.
  name: GrabDefence Risk Evaluation API
  slug: grab-defence
- description: GrabPay QR exposes both merchant-presented (MPM) and consumer-presented (CPM) QR payment flows for in-store merchants accepting GrabPay across SEA.
  name: GrabPay QR API
  slug: grabpay-qr
- description: The One-Time Charge API supports online merchants charging GrabPay wallets via a redirect or app-to-app handoff checkout flow, with payment success and failure webhook notifications.
  name: GrabPay One-Time Charge API
  slug: grabpay-one-time-charge
- description: Tokenisation lets partner merchants store a customer's GrabPay payment instrument as a reusable token for recurring and one-click checkouts, with PCI-scope reduction.
  name: GrabPay Tokenisation API
  slug: grabpay-tokenisation
- description: The Grab POS API integrates physical point-of-sale terminals with GrabPay for in-store payment acceptance, including transaction lifecycle, refund, and reconciliation flows.
  name: Grab POS API
  slug: grab-pos
- description: The Points Earning and GrabRewards Tier APIs let ecosystem partners award GrabRewards points for qualifying activity and check a user's loyalty tier for tier-based offers.
  name: GrabRewards (Points Earning & Tier) APIs
  slug: grab-rewards
- description: Grab Kios Digital Products API powers digital-goods commerce for Grab Kios agents in Indonesia — covering top-ups for mobile credit, data packages, gaming credits, and digital vouchers.
  name: Grab Kios Digital Products API
  slug: grab-kios-digital-products
- description: The Biller Gateway API lets Grab Kios agents accept bill payments for electricity, water, multifinance, and other Indonesian billers, with inquiry, payment, and reversal operations.
  name: Grab Kios Biller Gateway API
  slug: grab-kios-biller-gateway
- baseURL: https://api.grab.com
  baseurl_source: declared
  description: The GrabExpress API from Grab — 3 operation(s) for grabexpress.
  name: Grab GrabExpress API
  phrasing_intents:
  - id: getDeliveryQuote
    intent: Get a GrabExpress delivery quote
    question: How much will it cost to deliver a package from point A to B?
  - id: createDelivery
    intent: Create a GrabExpress delivery order
    question: How do I book a courier to deliver a package?
  - id: getDelivery
    intent: Get a GrabExpress delivery's status
    question: Has my delivery been picked up yet?
  - id: cancelDelivery
    intent: Cancel a GrabExpress delivery
    question: How do I cancel a delivery I no longer need?
  phrasing_ops: 4
  slug: grab-grabexpress-api
- baseURL: https://api.grab.com
  baseurl_source: declared
  conformant_ops: 0
  description: The GrabID API from Grab — 4 operation(s) for grabid.
  name: Grab GrabID API
  phrasing_intents:
  - id: getOpenidConfiguration
    intent: Get the OpenID Connect discovery document
    question: Where is the OpenID Connect discovery document for GrabID?
  - id: authorize
    intent: Start the authorization code flow
    question: How do I begin the authorization code grant to get an ID token?
  - id: token
    intent: Exchange credentials for an access token
    question: How do I exchange an authorization code for an access token?
  - id: tokenInfo
    intent: Verify and decode an ID token
    question: How do I verify an ID token I received from a user?
  phrasing_ops: 4
  slug: grab-grabid-api
- baseURL: https://api.grab.com
  baseurl_source: declared
  description: The GrabPay API from Grab — 4 operation(s) for grabpay.
  name: Grab GrabPay API
  phrasing_intents:
  - id: chargeInit
    intent: Initiate a one-time GrabPay charge
    question: How do I start a one-time payment for a partner transaction?
  - id: chargeComplete
    intent: Complete a previously initiated charge
    question: How do I finalize a charge I started earlier?
  - id: getChargeStatus
    intent: Check a GrabPay charge's status
    question: Has a GrabPay charge been paid yet?
  - id: refund
    intent: Refund a GrabPay charge
    question: How do I refund a GrabPay charge?
  phrasing_ops: 4
  slug: grab-grabpay-api
artifact_total: 31
collections:
- collection_type: open
  name: Grab Partner APIs (GrabID, GrabPay, ) GrabExpress API
  slug: open-grab-grabexpress-api
- collection_type: open
  name: Grab Partner APIs (, GrabPay, ) GrabExpress GrabID API
  slug: open-grab-grabid-api
- collection_type: open
  name: Grab Partner APIs (GrabID, , ) GrabExpress GrabPay API
  slug: open-grab-grabpay-api
- collection_type: open
  name: Grab Partner APIs (GrabID, GrabPay, GrabExpress)
  slug: open-grab
common:
- group: commercial
  href: https://artifacts.apis.io/grab/plans/grab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grab/rate-limits/grab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grab/finops/grab-finops.yml
  title: ''
  type: FinOps
  url: finops/grab-finops.yml
- group: other
  href: https://artifacts.apis.io/grab/capabilities/grab-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/grab-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grab/agentic-access/grab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/grab/security/grab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grab/security/grab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/grab/authentication/grab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grab-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.grab.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.grab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.grab.com/docs
- group: other
  title: ''
  type: GrabPay
  url: https://www.grab.com/sg/pay/
- group: other
  title: ''
  type: GrabForBusiness
  url: https://business.grab.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.grab.com/sg/press/
- group: other
  title: ''
  type: Sustainability
  url: https://www.grab.com/sg/sustainability/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.grab.com/
- group: company
  title: ''
  type: Careers
  url: https://grab.careers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/grab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grabapp/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.grab.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.grab.com/sg/blog/feed/
created: '2026-05-23'
description: Grab is Southeast Asia's leading on-demand superapp, offering ride-hailing (GrabCar / GrabBike / GrabTaxi), food delivery (GrabFood), package delivery (GrabExpress), grocery and retail (GrabMart), digital payments (GrabPay), financial services (GrabFin), and a B2B / enterprise business unit (Grab for Business). Grab exposes a partner-grade developer platform at developer.grab.com covering ride pricing (Farefeed), delivery (Express, GrabFood, GrabMart), payments (GrabPay QR, One-Time Charge, Tokenisation, Grab POS), identity (Login with Grab), loyalty (GrabRewards / Points / GrabGifts), corporate accounts (Grab for Business), and digital products / bill payments via Grab Kios. The platform is OAuth 2.0 based with partner-issued client credentials.
finops:
- has_sources: false
  method: generated
  name: Grab Finops
  primary_unit: ''
  service_category: API
  slug: grab-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grab.png
layout: provider
modified: '2026-05-23'
name: Grab
nav: Providers
network: true
overview: 'Grab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including GrabExpress API, GrabID API, GrabPay API, and 16 more. Tagged areas include Ride Hailing, Food Delivery, Last Mile Delivery, Digital Payments, and Super App.


  The Grab catalog on APIs.io includes 1 Spectral governance ruleset.


  Grab''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 17 more developer resources.'
plans:
- name: Grab Plans Pricing
  plan_count: 1
  slug: grab-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Grab Rate Limits
  slug: grab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Grab API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: grab-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 19.5
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 47.6
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grab/grab-2026-06-20T182311.png
security:
- kind: authentication
  name: Grab Authentication
  slug: grab-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Grab Domain Security
  slug: grab-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Grab Vulnerability Disclosure
  slug: grab-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: grab
tags:
- Ride Hailing
- Food Delivery
- Last Mile Delivery
- Digital Payments
- Super App
- Southeast Asia
- Identity
- Loyalty
- QR Payments
- OAuth
- Mobility
- Authentication
website: https://www.grab.com/
---
