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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SnackMagic Agentic Access
  operation_count: 15
  slug: snackmagic-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.bystadium.com/api/v2
  baseurl_source: declared
  description: 'Stadium uses JWT (as Bearer token) for authentication. API provides 4 different methods to generate the token: 1. Client Credentials 2. Authorization Code (OAuth2) 3. Authorization Code using PKCE 4. '
  name: SnackMagic Authentication API
  phrasing_intents:
  - id: getToken
    intent: Get an access token
    question: How do I get a bearer token for the Stadium API?
  - id: authorize
    intent: Start the authorization flow
    question: How do I begin the OAuth login flow for my client?
  - id: getTokenByCode
    intent: Exchange an authorization code for tokens
    question: How do I turn the authorization code from login into an access token?
  - id: getTokenByRefreshToken
    intent: Refresh an expired access token
    question: How do I get a new access token when the old one expired?
  - id: validateToken
    intent: Check if an access token is valid
    question: Is my current access token still valid?
  phrasing_ops: 5
  slug: snackmagic-authentication-api
- baseURL: https://api.bystadium.com/api/v2
  baseurl_source: declared
  description: Automation related API endpoints
  name: SnackMagic Automation management API
  phrasing_intents:
  - id: createAutomationOrder
    intent: Place an order for webhook automation
    question: How do I send a webhook automation to a list of email addresses?
  - id: checkOrderStatus
    intent: Check an automation order's status
    question: Has my webhook automation order been processed yet?
  phrasing_ops: 2
  slug: snackmagic-automation-management-api
- baseURL: https://api.bystadium.com/api/v2
  baseurl_source: declared
  description: Order related API endpoints
  name: SnackMagic Order management API
  phrasing_intents:
  - id: sendPoints
    intent: Gift store points to fans
    question: How do I gift store points to a fan?
  - id: createOrder
    intent: Place an order
    question: How do I place an order for a fan at a store?
  - id: orderCheckout
    intent: Pay for a placed order
    question: How do I pay for an order I already placed?
  - id: orderDetails
    intent: Get a placed order's details
    question: What products and status does a placed order have?
  - id: orderShipmentDetails
    intent: Get an order's shipment status
    question: Has my order shipped yet?
  phrasing_ops: 5
  slug: snackmagic-order-management-api
- baseURL: https://api.bystadium.com/api/v2
  baseurl_source: declared
  description: Store related API endpoints
  name: SnackMagic Store management API
  phrasing_intents:
  - id: getStores
    intent: List stores
    question: Which stores does the current user have access to?
  - id: getStoreProducts
    intent: List a store's products
    question: What products are sold in a stadium store?
  phrasing_ops: 2
  slug: snackmagic-store-management-api
- baseURL: https://api.bystadium.com/api/v2
  baseurl_source: declared
  description: User related API endpoints
  name: SnackMagic User management API
  phrasing_intents:
  - id: getUserProfile
    intent: Get my user profile and wallet balance
    question: What is my wallet balance?
  phrasing_ops: 1
  slug: snackmagic-user-management-api
artifact_total: 20
collections:
- collection_type: open
  name: Stadium Authentication API
  slug: open-snackmagic-authentication-api
- collection_type: open
  name: Stadium Authentication Automation management API
  slug: open-snackmagic-automation-management-api
- collection_type: open
  name: Stadium Authentication Order management API
  slug: open-snackmagic-order-management-api
- collection_type: open
  name: Stadium Authentication Store management API
  slug: open-snackmagic-store-management-api
- collection_type: open
  name: Stadium Authentication User management API
  slug: open-snackmagic-user-management-api
common:
- group: commercial
  href: https://artifacts.apis.io/snackmagic/plans/snackmagic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snackmagic-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.snackmagic.com:443/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.snackmagic.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/snackmagic/capabilities/snackmagic-capability-edges.yml
  title: SnackMagic Business Capability Map
  type: CapabilityMap
  url: capabilities/snackmagic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snackmagic/mcp/snackmagic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/snackmagic-mcp.yml
- group: other
  href: https://artifacts.apis.io/snackmagic/overlays/snackmagic-stadium-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/snackmagic-stadium-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://snackmagic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bystadium.com/api-integrations
- group: docs
  title: ''
  type: Documentation
  url: https://api.bystadium.com/api/v2/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.bystadium.com/api/v2/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bystadium.com/api-integrations
- group: auth
  href: https://artifacts.apis.io/snackmagic/authentication/snackmagic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snackmagic-authentication.yml
- group: agent
  href: https://artifacts.apis.io/snackmagic/agentic-access/snackmagic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snackmagic-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/snackmagic/llms/snackmagic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snackmagic-llms.txt
- group: auth
  href: https://artifacts.apis.io/snackmagic/security/snackmagic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snackmagic-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bystadium.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bystadium.com
- group: agent
  href: https://artifacts.apis.io/snackmagic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bystadium.com/go/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.bystadium.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bystadium.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bystadium.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.bystadium.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.bystadium.com/hc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snackmagic
- group: other
  title: ''
  type: Wallet
  url: https://www.bystadium.com/wallet
created: '2026-07-17'
description: SnackMagic is a 100% customizable snack-box gifting service, now part of Stadium, that lets recipients build their own box from 500+ snacks and beverages or receive curated gifts, delivered worldwide. Companies use it for employee, client, prospect, and event gifting. SnackMagic is exposed to developers through the Stadium API (api.bystadium.com), a JSON REST API for embedding a global gift, rewards, and branded-swag catalog, placing orders funded by a pre-purchased Wallet balance, sending Stadium Shop points via treat links, and triggering webhook-automation gift orders. This profile was enriched from the provider's public OpenAPI and developer surface.
finops:
- has_sources: true
  method: derived
  name: SnackMagic Finops
  primary_unit: ''
  service_category: ''
  slug: snackmagic-finops
  template: true
image: https://fecdn.snackmagic.com/static/media/snackmagic-logo.b9e03ebf.svg
layout: provider
modified: '2026-10-06'
name: SnackMagic
nav: Providers
network: true
overview: 'SnackMagic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Automation management API, Order management API, and 2 more. Tagged areas include Company, Consumer, Gifting, Rewards, and Swag.


  The SnackMagic catalog on APIs.io includes 1 Spectral governance ruleset.


  SnackMagic''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, pricing, signup flow, and 19 more developer resources.'
plans:
- name: SnackMagic Plans Pricing
  plan_count: 5
  slug: snackmagic-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: SnackMagic API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: snackmagic-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.38
  coverage:
    artifact_dirs: 33
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 67.7
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snackmagic/snackmagic-2026-08-17T081940.png
security:
- kind: authentication
  name: SnackMagic Authentication
  slug: snackmagic-authentication
  summary_line: http/apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: SnackMagic Domain Security
  slug: snackmagic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SnackMagic Trust Center
  slug: snackmagic-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Trigger a webhook-automation gift order
  slug: snackmagic-automation-gifting
  url: https://artifacts.apis.io/snackmagic/skills/snackmagic-automation-gifting.md
- name: Browse a store catalog and place an order
  slug: snackmagic-place-order
  url: https://artifacts.apis.io/snackmagic/skills/snackmagic-place-order.md
- name: Send Stadium Shop points to a recipient
  slug: snackmagic-send-points
  url: https://artifacts.apis.io/snackmagic/skills/snackmagic-send-points.md
slug: snackmagic
tags:
- Company
- Consumer
- Gifting
- Rewards
- Swag
- Snacks
- E-Commerce
- Fulfillment
website: https://snackmagic.com
---
