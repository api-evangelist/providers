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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Reloadly Agentic Access
  operation_count: 17
  slug: reloadly-agentic-access
  summary_line: 17 operations · 4 acting
api_count: 2
apis:
- baseURL: https://topups.reloadly.com
  baseurl_source: contract
  description: Obtain OAuth 2.0 access tokens for API authorization.
  name: Reloadly Authentication API
  slug: reloadly-authentication-api
- baseURL: https://topups.reloadly.com
  baseurl_source: contract
  description: Check your Reloadly account balance.
  name: Reloadly Balance API
  slug: reloadly-balance-api
- baseURL: https://giftcards.reloadly.com
  baseurl_source: declared
  description: Retrieve discount rates available on gift card products.
  name: Reloadly Discounts API
  slug: reloadly-discounts-api
- baseURL: https://topups.reloadly.com
  baseurl_source: contract
  description: Browse mobile network operators and their coverage.
  name: Reloadly Operators API
  slug: reloadly-operators-api
- baseURL: https://giftcards.reloadly.com
  baseurl_source: declared
  description: Place and manage gift card orders.
  name: Reloadly Orders API
  slug: reloadly-orders-api
- baseURL: https://giftcards.reloadly.com
  baseurl_source: declared
  description: Browse and search the gift card product catalog.
  name: Reloadly Products API
  slug: reloadly-products-api
- baseURL: https://topups.reloadly.com
  baseurl_source: contract
  description: Send airtime top-ups to mobile phones worldwide.
  name: Reloadly Top-Ups API
  slug: reloadly-top-ups-api
- baseURL: https://topups.reloadly.com
  baseurl_source: contract
  description: List and retrieve top-up transaction history.
  name: Reloadly Transactions API
  slug: reloadly-transactions-api
artifact_total: 33
collections:
- collection_type: open
  name: Reloadly Airtime API
  slug: open-reloadly-airtime
- collection_type: open
  name: Reloadly Airtime Authentication API
  slug: open-reloadly-authentication-api
- collection_type: open
  name: Reloadly Airtime Authentication Balance API
  slug: open-reloadly-balance-api
- collection_type: open
  name: Reloadly Airtime Authentication Discounts API
  slug: open-reloadly-discounts-api
- collection_type: open
  name: Reloadly Gift Cards API
  slug: open-reloadly-gift-cards
- collection_type: open
  name: Reloadly Airtime Authentication Operators API
  slug: open-reloadly-operators-api
- collection_type: open
  name: Reloadly Airtime Authentication Orders API
  slug: open-reloadly-orders-api
- collection_type: open
  name: Reloadly Airtime Authentication Products API
  slug: open-reloadly-products-api
- collection_type: open
  name: Reloadly Airtime Authentication Top-Ups API
  slug: open-reloadly-top-ups-api
- collection_type: open
  name: Reloadly Airtime Authentication Transactions API
  slug: open-reloadly-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/reloadly/plans/reloadly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reloadly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reloadly/rate-limits/reloadly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reloadly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reloadly/finops/reloadly-finops.yml
  title: ''
  type: FinOps
  url: finops/reloadly-finops.yml
- group: agent
  href: https://artifacts.apis.io/reloadly/agentic-access/reloadly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reloadly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reloadly/security/reloadly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reloadly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reloadly/authentication/reloadly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reloadly-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.reloadly.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reloadly.com
- group: auth
  title: ''
  type: Authentication
  url: https://auth.reloadly.com/oauth/token
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.reloadly.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reloadly
- group: operate
  title: ''
  type: Support
  url: https://support.reloadly.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reloadly.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.reloadly.com/register
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reloadly
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/reloadly
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.reloadly.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.reloadly.com/blog/feed/
created: '2025-02-08'
description: Reloadly is a global digital rewards and payments platform providing APIs for sending digital gift cards, airtime top-ups, and data bundles worldwide. The platform connects businesses to 3,000+ gift card brands across 14,000+ products in 140+ countries and 800+ mobile operators in 170+ countries. Reloadly's REST APIs use OAuth 2.0 client credentials authentication with separate sandbox and production environments.
examples:
- key_count: 2
  name: Reloadly List Products Example
  slug: reloadly-list-products-example
- key_count: 2
  name: Reloadly Place Order Example
  slug: reloadly-place-order-example
- key_count: 2
  name: Reloadly Send Topup Example
  slug: reloadly-send-topup-example
finops:
- has_sources: false
  method: generated
  name: Reloadly Finops
  primary_unit: request
  service_category: API
  slug: reloadly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reloadly.png
json_schemas:
- name: Reloadly Gift Card Order
  property_count: 11
  slug: reloadly-order
- name: Reloadly Gift Card Product
  property_count: 18
  slug: reloadly-product
json_structures:
- name: Reloadly Product Structure
  property_count: 0
  slug: reloadly-product-structure
jsonld:
- class_count: 9
  name: Reloadly Context
  property_count: 17
  slug: reloadly-context
layout: provider
modified: '2026-05-19'
name: Reloadly
nav: Providers
network: true
overview: 'Reloadly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Balance API, Discounts API, and 5 more. Tagged areas include Gift Cards, Payments, Airtime, Mobile Top-Up, and Rewards.


  The Reloadly catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Reloadly''s developer surface includes authentication, documentation, support, pricing, signup flow, engineering blog, and 12 more developer resources.'
plans:
- name: Reloadly Plans Pricing
  plan_count: 3
  slug: reloadly-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Reloadly Rate Limits
  slug: reloadly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Reloadly — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: reloadly-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Reloadly API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 4
  slug: reloadly-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 68.1
    developer_ergonomics: 13.1
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reloadly/reloadly-2026-06-20T192834.png
security:
- kind: authentication
  name: Reloadly Authentication
  slug: reloadly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reloadly Domain Security
  slug: reloadly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reloadly
tags:
- Gift Cards
- Payments
- Airtime
- Mobile Top-Up
- Rewards
- Incentives
- Loyalty & Incentives
website: https://www.reloadly.com
---
