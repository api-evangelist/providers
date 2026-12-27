---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Statute-cited remote online notarization requirements for all 50 U.S. states and the District of Columbia: effective date, notary fee cap, identity-verification standard, record-retention period, sign'
  name: Remote online notarization requirements by U.S. jurisdiction
  slug: ron-laws-dataset
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: Room-level, hash-chained, KMS-sealed evidence manifests.
  name: SignSealShip Partner API Closing Passports API
  phrasing_intents:
  - id: postApiRoomsByRoomCodePassport
    intent: Seal a new version of a room's passport
    question: How do I mint a new Closing Passport version for a room?
  - id: getApiVerifyRoomByVerifyCode
    intent: Verify a passport version
    question: Is a passport version valid?
  - id: getApiVerifyRoomByVerifyCodePdf
    intent: Download a sealed passport certificate
    question: Can I download the sealed certificate behind a passport code?
  phrasing_ops: 3
  slug: signsealship-closing-passports-api
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: Verified Closing Rooms — one shareable page per transaction.
  name: SignSealShip Partner API Closing Rooms API
  phrasing_intents:
  - id: postApiRooms
    intent: Create a Verified Closing Room
    question: How do I create a Verified Closing Room?
  - id: getApiRooms
    intent: List my Verified Closing Rooms
    question: How many Verified Closing Rooms do I have open?
  - id: getApiRoomsByRoomCode
    intent: Open a Verified Closing Room
    question: How do I open a Verified Closing Room by its code?
  - id: postApiRoomsByRoomCodeOrders
    intent: Attach an order to a room
    question: How do I attach an order to a Verified Closing Room?
  - id: deleteApiRoomsByRoomCodeOrdersByOrderCode
    intent: Detach an order from a room
    question: How do I remove an order from a Verified Closing Room?
  - id: postApiRoomsByRoomCodeRotate
    intent: Rotate a room's bearer code
    question: How do I rotate a Verified Closing Room's bearer code?
  - id: getApiRoomsByRoomCodeParticipants
    intent: List the people on a closing
    question: Who is on the roster of a Verified Closing Room?
  - id: postApiRoomsByRoomCodeParticipants
    intent: Add a person to a closing
    question: How do I add a buyer or lender to a Verified Closing Room?
  phrasing_ops: 10
  slug: signsealship-closing-rooms-api
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: Your workspace's go-live checklist and tenant-scoped analytics.
  name: SignSealShip Partner API Launchpad & Analytics API
  phrasing_intents:
  - id: getApiPartnerLaunchpad
    intent: Check go-live readiness
    question: Is my partner account ready to go live?
  - id: getApiPartnerAnalytics
    intent: Get workspace analytics
    question: How many orders has my workspace completed this month?
  phrasing_ops: 2
  slug: signsealship-launchpad-analytics-api
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: Request partner API access.
  name: SignSealShip Partner API Onboarding API
  phrasing_intents:
  - id: postApiPartnerRequest
    intent: Request a partner API key
    question: How do I get a partner API key for SignSealShip?
  phrasing_ops: 1
  slug: signsealship-onboarding-api
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: B2B order intake — create sign / notarize / ship orders, track them, and mint Stripe hosted checkout.
  name: SignSealShip Partner API Orders API
  phrasing_intents:
  - id: postApiPartnerOrders
    intent: Create a sign, notarize and ship order
    question: How do I send a client's own completed document out for e-signature and shipping?
  - id: getApiPartnerOrders
    intent: List orders created with my partner key
    question: Which sign, notarize and ship orders have I created with my partner key?
  - id: getApiPartnerOrdersByCode
    intent: Fetch one of my orders by code
    question: How do I look up a sign, notarize and ship order by its public code?
  - id: postApiPartnerOrdersByCodeCheckout
    intent: Mint a checkout session for an order
    question: How do I get a hosted Stripe checkout URL for an order?
  - id: getApiPartnerMe
    intent: Identify my partner account
    question: Which firm name and subscription tier does my partner key belong to?
  phrasing_ops: 5
  slug: signsealship-orders-api
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: Seal and verify a single executed PDF.
  name: SignSealShip Partner API Proof Passport API
  phrasing_intents:
  - id: postApiPassportSeal
    intent: Seal a signed document
    question: How do I seal a signed PDF so it can't be tampered with?
  - id: getApiPassportById
    intent: Fetch a Proof Passport
    question: Can I fetch a Proof Passport I created by its ID?
  - id: getApiPassportVerifyByCode
    intent: Verify a Proof Passport
    question: Can anyone verify a Proof Passport with its code?
  - id: getApiPassportVerifyByCodeDocument
    intent: Download a sealed document
    question: Can anyone download the sealed PDF from a Proof Passport code?
  phrasing_ops: 4
  slug: signsealship-proof-passport-api
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: Deterministic lifecycle simulation for TEST orders (sss_pk_test_ keys) — real state machine, real signed webhooks, no live money.
  name: SignSealShip Partner API Sandbox API
  slug: signsealship-sandbox-api
- baseURL: https://signsealship.com
  baseurl_source: spec
  description: Signed event delivery and subscription management.
  name: SignSealShip Partner API Webhooks API
  phrasing_intents:
  - id: postApiPassportWebhooks
    intent: Register a webhook for sealed passports
    question: How do I get notified when a passport is sealed?
  - id: deleteApiPassportWebhooksById
    intent: Unregister a passport webhook
    question: How do I stop sealed-passport notifications?
  - id: getApiPartnerWebhooks
    intent: List partner webhook subscriptions
    question: Which webhook subscriptions do I have?
  - id: postApiPartnerWebhooks
    intent: Create a topic-aware webhook subscription
    question: How do I get notified about order events I created?
  - id: deleteApiPartnerWebhooksById
    intent: Delete a partner subscription
    question: How do I remove a partner subscription?
  - id: postApiPartnerWebhooksByIdRotate
    intent: Rotate a subscription's signing secret
    question: How do I rotate the signing secret on a subscription?
  - id: getApiPartnerWebhooksByIdDeliveries
    intent: List a subscription's delivery attempts
    question: Did my endpoint receive a subscription's deliveries?
  - id: getApiPartnerWebhooksDeliveries
    intent: Inspect deliveries across subscriptions
    question: Which deliveries across my subscriptions failed?
  phrasing_ops: 12
  slug: signsealship-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Signsealship Webhooks
  slug: signsealship-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/signsealship/rate-limits/signsealship-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signsealship-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/signsealship/capabilities/signsealship-capability-edges.yml
  title: SignSealShip Partner API Business Capability Map
  type: CapabilityMap
  url: capabilities/signsealship-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://sign-seal-ship.main-kill-isr.mintlify.me/mcp
- group: other
  href: https://artifacts.apis.io/signsealship/overlays/signsealship-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signsealship-partner-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/signsealship/mcp/signsealship-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signsealship-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.signsealship.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://signsealship.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signsealship.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.signsealship.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.signsealship.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://signsealship.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://signsealship.com/faq
- group: start
  title: ''
  type: Login
  url: https://signsealship.com/login
- group: start
  title: ''
  type: SignUp
  url: https://signsealship.com/partner
- group: commercial
  title: ''
  type: Pricing
  url: https://signsealship.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signsealship.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signsealship.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://signsealship.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.signsealship.com/changelog/overview
- group: operate
  href: https://artifacts.apis.io/signsealship/changelog/signsealship-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signsealship-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/signsealship/plans/signsealship-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signsealship-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/signsealship/packages/signsealship-packages.yml
  title: ''
  type: Packages
  url: packages/signsealship-packages.yml
- group: agent
  href: https://artifacts.apis.io/signsealship/well-known/signsealship-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signsealship-well-known.yml
- group: other
  href: https://artifacts.apis.io/signsealship/well-known/signsealship-apis.json
  title: ''
  type: APIsJSON
  url: well-known/signsealship-apis.json
- group: agent
  href: https://artifacts.apis.io/signsealship/llms/signsealship-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signsealship-llms.txt
- group: other
  href: https://artifacts.apis.io/signsealship/a2a/signsealship-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/signsealship-a2a.yml
- group: agent
  href: https://artifacts.apis.io/signsealship/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signsealship/conformance/signsealship-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signsealship-conformance.yml
- group: auth
  href: https://artifacts.apis.io/signsealship/security/signsealship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signsealship-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signsealship/security/signsealship-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signsealship-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signsealship/security/signsealship-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/signsealship-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signsealship/security/signsealship-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signsealship-trust-center.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://signsealship.com/security
created: '2026-08-31'
description: E-signature, remote online notarization coordination, document verification and physical delivery in one workflow. The API covers onboarding, orders, closing rooms, closing passports, proof passports, webhooks and a sandbox. Also indexes a free CC BY 4.0 dataset of remote online notarization requirements for all 51 U.S. jurisdictions.
finops:
- has_sources: true
  method: derived
  name: SignSealShip Partner API Finops
  primary_unit: ''
  service_category: ''
  slug: signsealship-finops
  template: true
image: https://signsealship.com/brand/icon-512.png
layout: provider
mcp_servers:
- description: ''
  name: SignSealShip Partner API MCP Server
  slug: mcp
modified: '2026-09-01'
name: SignSealShip Partner API
nav: Providers
network: true
overview: 'SignSealShip Partner API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Closing Passports API, Closing Rooms API, Launchpad & Analytics API, and 6 more. Tagged areas include Notarization, Remote Online Notarization, E-Signature, Document Verification, and Legal Tech.


  The SignSealShip Partner API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SignSealShip Partner API''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, pricing, changelog, and 26 more developer resources.'
plans:
- name: SignSealShip Partner API Plans Pricing
  plan_count: 4
  slug: signsealship-plans-pricing
- name: SignSealShip Partner API Price Estimates
  plan_count: 0
  slug: signsealship-price-estimates
random_paper: 10
rate_limits:
- limit_count: 5
  name: SignSealShip Partner API Rate Limits
  slug: signsealship-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: SignSealShip Partner API API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 11
  slug: signsealship-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.96
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.5
    catalog_earned_first_party: 24.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 69.6
    developer_ergonomics: 52.8
    discoverability: 68.3
    operational_transparency: 64.3
  previous_composite: 53.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signsealship/signsealship-2026-09-02T155438.png
security:
- kind: authentication
  name: SignSealShip Partner API Authentication
  slug: signsealship-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SignSealShip Partner API Domain Security
  slug: signsealship-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SignSealShip Partner API Vulnerability Disclosure
  slug: signsealship-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: SignSealShip Partner API Trust Center
  slug: signsealship-trust-center
  summary_line: count, named, note
skill_count: 4
skills:
- name: place-and-track-an-order
  slug: signsealship-place-and-track-an-order
  url: https://artifacts.apis.io/signsealship/skills/signsealship-place-and-track-an-order.md
- name: run-a-verified-closing
  slug: signsealship-run-a-verified-closing
  url: https://artifacts.apis.io/signsealship/skills/signsealship-run-a-verified-closing.md
- name: seal-and-verify-a-document
  slug: signsealship-seal-and-verify-a-document
  url: https://artifacts.apis.io/signsealship/skills/signsealship-seal-and-verify-a-document.md
- name: Sign
  slug: signsealship-sign-skill
  url: https://artifacts.apis.io/signsealship/skills/signsealship-sign-skill.md
slug: signsealship
tags:
- Notarization
- Remote Online Notarization
- E-Signature
- Document Verification
- Legal Tech
- Real Estate
- Title and Escrow
- Shipping
- A2A
website: https://www.signsealship.com/
---
