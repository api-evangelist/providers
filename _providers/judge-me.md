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
    error_semantics: derived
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
  score: 25.1
  scored_at: '2026-12-26'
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
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: In this section, you can find main [Judge.me widgets](https://help.judge.me/en/articles/8415708-overview-of-the-judge-me-widgets) used to display Judge.me published reviews on the storefront. Response
  name: Judge.me Main Widgets API
  slug: judge-me-main-widgets-api
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: In this section, you can find other widget information that is not commonly used alone but can be combined in different ways to make a more meaningful widget.
  name: Judge.me Other Widgets API
  slug: judge-me-other-widgets-api
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: The Private Replies API from Judge.me, for private replies.
  name: Judge.me Private Replies API
  slug: judge-me-private-replies-api
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: The Replies API from Judge.me, for replies.
  name: Judge.me Replies API
  slug: judge-me-replies-api
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: The Reviewers API from Judge.me, for reviewers.
  name: Judge.me Reviewers API
  slug: judge-me-reviewers-api
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: The Settings API from Judge.me, for settings.
  name: Judge.me Settings API
  slug: judge-me-settings-api
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: The Shops API from Judge.me, for shops.
  name: Judge.me Shops API
  slug: judge-me-shops-api
- baseURL: https://api.judge.me/api/v1
  baseurl_source: declared
  description: 'Subscribe to an event happens in Judge.me. Judge.me will send a POST request to the registered URL containing relevant information for each event. Common webhook keys: 1. **review/created** or **revie'
  name: Judge.me Webhooks API
  slug: judge-me-webhooks-api
artifact_total: 30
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
- group: operate
  title: ''
  type: Support
  url: https://help.judge.me/en/
- group: design
  href: https://artifacts.apis.io/judge-me/rules/judge-me-rules.yml
  title: ''
  type: Spectral
  url: rules/judge-me-rules.yml
- group: design
  href: https://artifacts.apis.io/judge-me/json-ld/judge-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/judge-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/judge-me/vocabulary/judge-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/judge-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/judge-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/judge-me/data-model/judge-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/judge-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/judge-me/errors/judge-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/judge-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/judge-me/conformance/judge-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/judge-me-conformance.yml
- group: other
  href: https://artifacts.apis.io/judge-me/overlays/judge-me-products-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/judge-me-products-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/judge-me/hosts/judge-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/judge-me-hosts.yml
- group: build
  href: https://artifacts.apis.io/judge-me/integrations/judge-me-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/judge-me-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/judge-me/vendors/judge-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/judge-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://judge.me/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.judge.me/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://judge.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://judge.me/pricing
- group: other
  title: ''
  type: Leadership
  url: https://judge.me/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://judge.me/app/changelog
- group: company
  title: ''
  type: Blog
  url: https://judge.me/blog
- group: other
  href: https://artifacts.apis.io/judge-me/capabilities/judge-me-capability-edges.yml
  title: Judge.me Business Capability Map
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
coverage:
  checked: '2026-12-09'
  detail: Provider's API documentation is only HTML with no machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 404
    url: https://api.judge.me/openapi.json
  - status: 200
    url: https://judge.me/api/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-25'
description: Judge.me is a leading product reviews platform designed for Shopify and other e-commerce storefronts. It enables merchants to collect photo and video reviews, star ratings, site reviews, and Q&A from customers, helping build trust and increase conversion rates. The Judge.me REST API at https://judge.me/api/v1 provides endpoints for developers to list and import reviews, fetch ready‑to‑render widget HTML, resolve product identifiers, and trigger review request emails. It supports OAuth authentication using a shop domain and API token, allowing seamless integration with custom applications and third‑party services.
finops:
- has_sources: true
  method: generated
  name: Judge.me Finops
  primary_unit: ''
  service_category: Marketing and Commerce
  slug: judge-me-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/judge-me.png
json_schemas:
- name: CreateReviewRequest
  property_count: 9
  slug: judge-me-create-review-request
- name: ProductLookup
  property_count: 1
  slug: judge-me-product-lookup
- name: ReviewList
  property_count: 3
  slug: judge-me-review-list
- name: ReviewRequest
  property_count: 4
  slug: judge-me-review-request
- name: Review
  property_count: 14
  slug: judge-me-review
- name: WidgetResponse
  property_count: 1
  slug: judge-me-widget-response
jsonld:
- class_count: 7
  name: Judge Me Context
  property_count: 29
  slug: judge-me-context
layout: provider
modified: '2026-10-06'
name: Judge.me
nav: Providers
network: true
overview: 'Judge.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Products API, Review Requests API, Reviews API, and 9 more. Tagged areas include Reviews, E-Commerce, Shopify, Ratings, and Social Proof.


  The Judge.me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Judge.me''s developer surface includes support, pricing, changelog, engineering blog, authentication, documentation, and 22 more developer resources.'
plans:
- name: Judge.me Plans Pricing
  plan_count: 2
  slug: judge-me-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Judge.me Rate Limits
  slug: judge-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Judge.me API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: judge-me-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 43.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 37.8
    discoverability: 67.9
    operational_transparency: 33.3
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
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
    score: 27.8
screenshot: https://apis.io/screenshots/judge-me/judge-me-2026-10-11T190805.png
security:
- kind: authentication
  name: Judge.me Authentication
  slug: judge-me-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Judge.me Domain Security
  slug: judge-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: judge-me-reviews-workflow
  slug: judge-me-reviews-workflow
  url: https://artifacts.apis.io/judge-me/skills/judge-me-reviews-workflow.md
slug: judge-me
tags:
- Reviews
- E-Commerce
- Shopify
- Ratings
- Social Proof
website: https://judge.me/
---
