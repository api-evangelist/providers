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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Shopper Approved Agentic Access
  operation_count: 6
  slug: shopper-approved-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.shopperapproved.com
  baseurl_source: declared
  description: The Orders API from Shopper Approved — 1 operation(s) for orders.
  name: Shopper Approved Orders API
  slug: shopper-approved-orders-api
- baseURL: https://api.shopperapproved.com
  baseurl_source: declared
  description: The Product Reviews API from Shopper Approved — 1 operation(s) for product reviews.
  name: Shopper Approved Product Reviews API
  slug: shopper-approved-product-reviews-api
- baseURL: https://api.shopperapproved.com
  baseurl_source: declared
  description: The Reviews API from Shopper Approved — 3 operation(s) for reviews.
  name: Shopper Approved Reviews API
  slug: shopper-approved-reviews-api
- baseURL: https://api.shopperapproved.com
  baseurl_source: declared
  description: The Statistics API from Shopper Approved — 1 operation(s) for statistics.
  name: Shopper Approved Statistics API
  slug: shopper-approved-statistics-api
artifact_total: 22
collections:
- collection_type: open
  name: Shopper Approved Orders API
  slug: open-shopper-approved-orders-api
- collection_type: open
  name: Shopper Approved Orders Statistics API
  slug: open-shopper-approved-statistics-api
- collection_type: open
  name: Shopper Approved API
  slug: open-shopper-approved
common:
- group: commercial
  href: https://artifacts.apis.io/shopper-approved/plans/shopper-approved-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopper-approved-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shopper-approved/rate-limits/shopper-approved-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopper-approved-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopper-approved/finops/shopper-approved-finops.yml
  title: ''
  type: FinOps
  url: finops/shopper-approved-finops.yml
- group: other
  href: https://artifacts.apis.io/shopper-approved/capabilities/shopper-approved-capability-edges.yml
  title: Shopper Approved Business Capability Map
  type: CapabilityMap
  url: capabilities/shopper-approved-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://shopperapproved.com
- group: agent
  href: https://artifacts.apis.io/shopper-approved/agentic-access/shopper-approved-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopper-approved-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shopper-approved/security/shopper-approved-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shopper-approved-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shopper-approved/security/shopper-approved-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopper-approved-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shopper-approved/authentication/shopper-approved-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopper-approved-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shopperapproved
created: '2026-05-02'
description: Shopper Approved is an e-commerce ratings and reviews platform that helps merchants collect, manage, and display verified customer reviews to improve conversion rates and build trust. The platform powers Google Seller Ratings, enabling reviews to appear in Google Shopping ads and organic search results. Shopper Approved offers a REST API for programmatic access to review data, order submission for review collection, product review management, and site statistics.
examples:
- key_count: 4
  name: Shopper Approved List Reviews Example
  slug: shopper-approved-list-reviews-example
- key_count: 4
  name: Shopper Approved Submit Order Example
  slug: shopper-approved-submit-order-example
finops:
- has_sources: false
  method: generated
  name: Shopper Approved Finops
  primary_unit: request
  service_category: API
  slug: shopper-approved-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopper-approved.png
json_schemas:
- name: Shopper Approved Product Review
  property_count: 9
  slug: shopper-approved-product-review
- name: Shopper Approved Review
  property_count: 10
  slug: shopper-approved-review
json_structures:
- name: Shopper Approved Review Structure
  property_count: 0
  slug: shopper-approved-review-structure
jsonld:
- class_count: 23
  name: Shopper Approved Context
  property_count: 2
  slug: shopper-approved-context
layout: provider
modified: '2026-09-16'
name: Shopper Approved
nav: Providers
network: true
overview: 'Shopper Approved publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Orders API, Product Reviews API, Reviews API, and 1 more. Tagged areas include Reviews, Ratings, E-Commerce, Customer Feedback, and Social Proof.


  The Shopper Approved catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shopper Approved''s developer surface includes authentication and 9 more developer resources.'
plans:
- name: Shopper Approved Plans Pricing
  plan_count: 3
  slug: shopper-approved-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Shopper Approved Rate Limits
  slug: shopper-approved-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shopper Approved — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: shopper-approved-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Shopper Approved API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: shopper-approved-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 65.9
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 35.5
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shopper-approved/shopper-approved-2026-06-20T193837.png
security:
- kind: authentication
  name: Shopper Approved Authentication
  slug: shopper-approved-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shopper Approved Domain Security
  slug: shopper-approved-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Shopper Approved Vulnerability Disclosure
  slug: shopper-approved-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: shopper-approved
tags:
- Reviews
- Ratings
- E-Commerce
- Customer Feedback
- Social Proof
website: https://shopperapproved.com
---
