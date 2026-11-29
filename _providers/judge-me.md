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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Judge.me Agentic Access
  operation_count: 6
  slug: judge-me-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://judge.me/api/v1
  baseurl_source: declared
  description: Resolve external product handles or ids to internal Judge.me product ids.
  name: Judge.me Products API
  phrasing_intents:
  - id: lookupProduct
    intent: Look up a product's internal ID
    question: How do I find the internal product ID for a product handle?
  phrasing_ops: 1
  slug: judge-me-products-api
- baseURL: https://judge.me/api/v1
  baseurl_source: declared
  description: Trigger review request emails to customers.
  name: Judge.me Review Requests API
  phrasing_intents:
  - id: sendManualReviewRequest
    intent: Send a manual review request email
    question: How do I ask a customer to leave a review for an order?
  phrasing_ops: 1
  slug: judge-me-review-requests-api
- baseURL: https://judge.me/api/v1
  baseurl_source: declared
  description: List and create product and store reviews.
  name: Judge.me Reviews API
  phrasing_intents:
  - id: listReviews
    intent: List published reviews
    question: What reviews have customers left for my products?
  - id: createReview
    intent: Import or create a review
    question: How do I import a customer's review into Judge.me?
  phrasing_ops: 2
  slug: judge-me-reviews-api
- baseURL: https://judge.me/api/v1
  baseurl_source: declared
  description: Ready-to-render review widget HTML.
  name: Judge.me Widgets API
  phrasing_intents:
  - id: getProductReviewWidget
    intent: Get a product review widget
    question: How do I render the full product review widget on a page?
  - id: getPreviewBadgeWidget
    intent: Get a product rating preview badge
    question: How do I show a product's average rating and review count as a badge?
  phrasing_ops: 2
  slug: judge-me-widgets-api
artifact_total: 14
collections:
- collection_type: open
  name: Judge.me Products API
  slug: open-judge-me-products-api
- collection_type: open
  name: Judge.me Products Widgets API
  slug: open-judge-me-widgets-api
- collection_type: open
  name: Judge.me API
  slug: open-judge-me
common:
- group: company
  title: ''
  type: Blog
  url: https://judge.me/blog
- group: other
  href: https://artifacts.apis.io/judge-me/capabilities/judge-me-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/judge-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/judge-me/agentic-access/judge-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/judge-me-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/judge-me/security/judge-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/judge-me-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/judge-me/authentication/judge-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/judge-me-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/judge-me
- group: company
  title: ''
  type: Website
  url: https://judge.me/
- group: docs
  title: ''
  type: Documentation
  url: https://judge.me/api/docs
- group: commercial
  href: https://artifacts.apis.io/judge-me/plans/judge-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/judge-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/judge-me/rate-limits/judge-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/judge-me-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/judge-me/finops/judge-me-finops.yml
  title: ''
  type: FinOps
  url: finops/judge-me-finops.yml
created: '2026-06-25'
description: Judge.me is a product reviews platform for Shopify and other e-commerce storefronts, collecting photo and video reviews, star ratings, site reviews, and Q&A. The Judge.me REST API at https://judge.me/api/v1 lets developers list and import reviews, fetch ready-to-render widget HTML, resolve products, send review requests, and build OAuth apps authenticated with a shop_domain plus public or private api_token.
finops:
- has_sources: true
  method: generated
  name: Judge.me Finops
  primary_unit: ''
  service_category: Marketing and Commerce
  slug: judge-me-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/judge-me.png
layout: provider
modified: '2026-10-06'
name: Judge.me
nav: Providers
network: true
overview: 'Judge.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Products API, Review Requests API, Reviews API, and 1 more. Tagged areas include Reviews, E-Commerce, Shopify, Ratings, and Social Proof.


  The Judge.me catalog on APIs.io includes 1 Spectral governance ruleset.


  Judge.me''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Judge.me Plans Pricing
  plan_count: 2
  slug: judge-me-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Judge.me Rate Limits
  slug: judge-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Judge.me API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: judge-me-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 32.1
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.1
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
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/judge-me/judge-me-2026-10-11T190805.png
security:
- kind: authentication
  name: Judge.me Authentication
  slug: judge-me-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Judge.me Domain Security
  slug: judge-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: judge-me
tags:
- Reviews
- E-Commerce
- Shopify
- Ratings
- Social Proof
website: https://judge.me/
---
