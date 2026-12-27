---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: REVIEWS.io Agentic Access
  operation_count: 16
  slug: reviews-io-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.reviews.io
  baseurl_source: declared
  description: Retrieve company (merchant) reviews.
  name: REVIEWS.io Company Reviews API
  phrasing_intents:
  - id: retrieveCompanyReviews
    intent: List a store's company reviews
    question: What ratings and reviews have customers left for my store?
  phrasing_ops: 1
  slug: reviews-io-company-reviews-api
- baseURL: https://api.reviews.io
  baseurl_source: declared
  description: Queue, list, and edit product and company review invitations.
  name: REVIEWS.io Invitations API
  phrasing_intents:
  - id: queueProductInvitation
    intent: Queue product and company review invitations
    question: How do I invite a customer to review both the products they bought and my company?
  - id: queueProductInvitationOnly
    intent: Queue a product review invitation (legacy)
    question: Is there an older endpoint that queues only product reviews?
  - id: listProductInvitations
    intent: List queued product review invitations
    question: Which product review invitations have I queued?
  - id: queueCompanyInvitation
    intent: Queue a company review invitation (legacy)
    question: Is there an older endpoint that queues only company reviews?
  - id: listCompanyInvitations
    intent: List queued company review invitations
    question: Which company review invitations have I queued?
  phrasing_ops: 5
  slug: reviews-io-invitations-api
- baseURL: https://api.reviews.io
  baseurl_source: declared
  description: Retrieve, create, and vote on product reviews.
  name: REVIEWS.io Product Reviews API
  phrasing_intents:
  - id: retrieveProductReviews
    intent: List product reviews for a SKU
    question: How do I pull product reviews for a specific SKU?
  - id: createProductReview
    intent: Submit a product review
    question: How do I add a customer's review of a product to REVIEWS.io?
  - id: voteProductReview
    intent: Vote a product review up as helpful
    question: How do I record that a product review was helpful?
  phrasing_ops: 3
  slug: reviews-io-product-reviews-api
- baseURL: https://api.reviews.io
  baseurl_source: declared
  description: Create and retrieve customer questions.
  name: REVIEWS.io Questions API
  phrasing_intents:
  - id: createQuestion
    intent: Ask a customer a question
    question: How do I ask a customer a question about a product?
  - id: retrieveReviewsAndQuestions
    intent: List reviews and questions together
    question: Can I see questions mixed in with reviews?
  phrasing_ops: 2
  slug: reviews-io-questions-api
- baseURL: https://api.reviews.io
  baseurl_source: declared
  description: Aggregate product ratings and review statistics.
  name: REVIEWS.io Ratings API
  phrasing_intents:
  - id: retrieveProductRatings
    intent: Get aggregate ratings for products
    question: What is the average rating and review count for a batch of products?
  - id: retrieveReviewStatistics
    intent: Get overall review statistics
    question: What is my store's overall average rating and total review count?
  - id: retrieveUserGeneratedContent
    intent: Get user photos and videos
    question: Where do I get the photos and videos customers submitted?
  phrasing_ops: 3
  slug: reviews-io-ratings-api
- baseURL: https://api.reviews.io
  baseurl_source: declared
  description: Manage review-submitted webhook subscriptions.
  name: REVIEWS.io Webhooks API
  phrasing_intents:
  - id: addWebhook
    intent: Subscribe a URL to review-submitted webhooks
    question: How do I get notified at my own URL when a customer submits a company review?
  - id: listWebhooks
    intent: List all review webhook subscriptions
    question: Which URLs am I currently receiving review-submitted webhooks at?
  phrasing_ops: 2
  slug: reviews-io-webhooks-api
artifact_total: 14
collections:
- collection_type: open
  name: REVIEWS.io API
  slug: open-reviews-io
common:
- group: other
  href: https://artifacts.apis.io/reviews-io/capabilities/reviews-io-capability-edges.yml
  title: REVIEWS.io Business Capability Map
  type: CapabilityMap
  url: capabilities/reviews-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reviews-io/agentic-access/reviews-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reviews-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reviews-io/security/reviews-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reviews-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reviews-io/authentication/reviews-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reviews-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reviewscouk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reviews-io
- group: company
  title: ''
  type: Website
  url: https://www.reviews.io
- group: docs
  title: ''
  type: Documentation
  url: https://developer.reviews.io/reference
- group: commercial
  href: https://artifacts.apis.io/reviews-io/plans/reviews-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reviews-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reviews-io/rate-limits/reviews-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reviews-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reviews-io/finops/reviews-io-finops.yml
  title: ''
  type: FinOps
  url: finops/reviews-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.reviews.io/
created: '2026-06-25'
description: REVIEWS.io is a product and company reviews and user-generated content (UGC) platform that helps brands collect, manage, and display verified customer reviews. Its REST API (https://api.reviews.io) lets developers queue review invitations, retrieve product and company reviews, fetch ratings and widget data, manage questions, and subscribe to webhooks using store + apikey authentication.
finops:
- has_sources: true
  method: generated
  name: REVIEWS.io Finops
  primary_unit: ''
  service_category: Marketing and Customer Experience
  slug: reviews-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reviews-io.png
layout: provider
modified: '2026-06-25'
name: REVIEWS.io
nav: Providers
network: true
overview: 'REVIEWS.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Company Reviews API, Invitations API, Product Reviews API, and 3 more. Tagged areas include Reviews, UGC, Ratings, Reputation, and E-Commerce.


  The REVIEWS.io catalog on APIs.io includes 1 Spectral governance ruleset.


  REVIEWS.io''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: REVIEWS.io Plans Pricing
  plan_count: 5
  slug: reviews-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: REVIEWS.io Rate Limits
  slug: reviews-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: REVIEWS.io API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: reviews-io-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reviews-io/reviews-io-2026-09-02T153719.png
security:
- kind: authentication
  name: REVIEWS.io Authentication
  slug: reviews-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: REVIEWS.io Domain Security
  slug: reviews-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reviews-io
tags:
- Reviews
- UGC
- Ratings
- Reputation
- E-Commerce
website: https://www.reviews.io
---
