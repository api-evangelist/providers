---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Yotpo Agentic Access
  operation_count: 14
  slug: yotpo-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.yotpo.com
  baseurl_source: declared
  description: OAuth token exchange for app key + secret.
  name: Yotpo Authentication API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an OAuth utoken for the Reviews/UGC, SMS and Email APIs
    question: How do I get a short-lived utoken to call the Reviews, SMS and Email APIs?
  phrasing_ops: 1
  slug: yotpo-authentication-api
- baseURL: https://api.yotpo.com
  baseurl_source: declared
  description: Loyalty and referrals customers, orders, and redemptions.
  name: Yotpo Loyalty API
  phrasing_intents:
  - id: getLoyaltyCustomer
    intent: Get a loyalty customer's points balance
    question: How many loyalty points does a customer have?
  - id: createLoyaltyOrder
    intent: Record a customer's order and award points
    question: How do I award loyalty points for a customer's order?
  - id: createRedemption
    intent: Redeem a customer's points for a reward
    question: How do I redeem a customer's loyalty points for a reward?
  - id: listRedemptionOptions
    intent: List loyalty redemption options
    question: What rewards can customers redeem their points for?
  phrasing_ops: 4
  slug: yotpo-loyalty-api
- baseURL: https://api.yotpo.com
  baseurl_source: declared
  description: Reviews and user-generated content.
  name: Yotpo Reviews API
  phrasing_intents:
  - id: retrieveAllReviews
    intent: List all reviews for a store
    question: How do I pull every review from my store's app key?
  - id: createReview
    intent: Submit a customer review asynchronously
    question: How do I submit a customer review for a product without waiting for a response?
  - id: getProductBottomLine
    intent: Get a product's average score and review count
    question: What is the average review score and total number of reviews for a product?
  phrasing_ops: 3
  slug: yotpo-reviews-api
- baseURL: https://api.yotpo.com
  baseurl_source: declared
  description: Core API store sync and webhook subscriptions.
  name: Yotpo Subscriptions API
  phrasing_intents:
  - id: retrieveProducts
    intent: List a store's products
    question: Which products are set up in my store?
  - id: createProduct
    intent: Add a product to a store
    question: How do I add a new product to my store?
  - id: createOrder
    intent: Record an order
    question: How do I record a customer's order in my store?
  - id: createOrUpdateCustomer
    intent: Create or update a customer
    question: How do I add a new customer to my store?
  - id: retrieveWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhooks are subscribed in my store?
  - id: createWebhookSubscription
    intent: Subscribe a webhook to an event
    question: How do I send a webhook when a product is updated?
  phrasing_ops: 6
  slug: yotpo-subscriptions-api
artifact_total: 16
collections:
- collection_type: open
  name: Yotpo Authentication API
  slug: open-yotpo-authentication-api
- collection_type: open
  name: Yotpo Authentication Loyalty API
  slug: open-yotpo-loyalty-api
- collection_type: open
  name: Yotpo Authentication Subscriptions API
  slug: open-yotpo-subscriptions-api
- collection_type: open
  name: Yotpo API
  slug: open-yotpo
common:
- group: other
  href: https://artifacts.apis.io/yotpo/capabilities/yotpo-capability-edges.yml
  title: Yotpo Business Capability Map
  type: CapabilityMap
  url: capabilities/yotpo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yotpo/agentic-access/yotpo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yotpo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yotpo/security/yotpo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yotpo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/yotpo/security/yotpo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yotpo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yotpo/authentication/yotpo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yotpo-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.yotpo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YotpoLtd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yotpo
- group: company
  title: ''
  type: Website
  url: https://www.yotpo.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.yotpo.com/reference
- group: commercial
  href: https://artifacts.apis.io/yotpo/plans/yotpo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yotpo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yotpo/rate-limits/yotpo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yotpo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yotpo/finops/yotpo-finops.yml
  title: ''
  type: FinOps
  url: finops/yotpo-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/yotpoltd/cADR
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.yotpo.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://yotpo.com/.well-known/agent-skills/index.json
created: '2026-06-25'
description: Yotpo is an eCommerce retention marketing platform offering Reviews & Ratings, Loyalty & Referrals, Subscriptions, and visual UGC. Each product exposes a documented REST API - the UGC/Reviews and Core APIs under api.yotpo.com (app key plus OAuth utoken) and the Loyalty & Referrals API under loyalty.yotpo.com (program GUID plus API key) - so merchants can sync orders, products, and customers and drive reviews, points, and redemptions programmatically. Yotpo's SMS & Email (SMSBump) products were discontinued on December 31, 2025.
finops:
- has_sources: true
  method: generated
  name: Yotpo Finops
  primary_unit: ''
  service_category: Marketing and Commerce
  slug: yotpo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yotpo.png
layout: provider
modified: '2026-06-25'
name: Yotpo
nav: Providers
network: true
overview: 'Yotpo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Loyalty API, Reviews API, and 1 more. Tagged areas include E-Commerce, Reviews, Loyalty, Retention Marketing, and UGC.


  The Yotpo catalog on APIs.io includes 1 Spectral governance ruleset.


  Yotpo''s developer surface includes authentication, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Yotpo Plans Pricing
  plan_count: 4
  slug: yotpo-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Yotpo Rate Limits
  slug: yotpo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Yotpo API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: yotpo-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 32.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/yotpo/yotpo-2026-09-02T171324.png
security:
- kind: authentication
  name: Yotpo Authentication
  slug: yotpo-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Yotpo Domain Security
  slug: yotpo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yotpo Trust Center
  slug: yotpo-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR, CSA STAR
slug: yotpo
tags:
- E-Commerce
- Reviews
- Loyalty
- Retention Marketing
- UGC
- Loyalty & Incentives
website: https://www.yotpo.com
---
