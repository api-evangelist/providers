---
access_model:
  confidence: high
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
  - rate-limits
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Printful Agentic Access
  operation_count: 31
  slug: printful-agentic-access
  summary_line: 31 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Browse the Printful product catalog, variants, prices, sizes, images, and availability.
  name: Printful Catalog API
  slug: printful-catalog-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Upload and retrieve print files in the file library.
  name: Printful Files API
  slug: printful-files-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Generate product mockup images via asynchronous tasks.
  name: Printful Mockup Generator API
  slug: printful-mockup-generator-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Create, confirm, and manage on-demand fulfillment orders and order items.
  name: Printful Orders API
  slug: printful-orders-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Calculate shipping rates for a set of items and destination.
  name: Printful Shipping Rates API
  slug: printful-shipping-rates-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Manage products synced into a connected store.
  name: Printful Store Products API
  slug: printful-store-products-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: List and retrieve merchant-owned warehouse products.
  name: Printful Warehouse API
  slug: printful-warehouse-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Configure webhook endpoints and per-event subscriptions.
  name: Printful Webhooks API
  slug: printful-webhooks-api
artifact_total: 26
collections:
- collection_type: open
  name: Printful Catalog API
  slug: open-printful-catalog-api
- collection_type: open
  name: Printful Catalog Files API
  slug: open-printful-files-api
- collection_type: open
  name: Printful Catalog Mockup Generator API
  slug: open-printful-mockup-generator-api
- collection_type: open
  name: Printful Catalog Orders API
  slug: open-printful-orders-api
- collection_type: open
  name: Printful Catalog Shipping Rates API
  slug: open-printful-shipping-rates-api
- collection_type: open
  name: Printful Catalog Store Products API
  slug: open-printful-store-products-api
- collection_type: open
  name: Printful Catalog Warehouse API
  slug: open-printful-warehouse-api
- collection_type: open
  name: Printful Catalog Webhooks API
  slug: open-printful-webhooks-api
- collection_type: open
  name: Printful API
  slug: open-printful
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.printful.com/pricing
- group: other
  href: https://artifacts.apis.io/printful/capabilities/printful-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/printful-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/printful/agentic-access/printful-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/printful-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/printful/security/printful-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printful-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printful/security/printful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printful-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/printful/authentication/printful-authentication.yml
  title: ''
  type: Authentication
  url: authentication/printful-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.printful.com/blog/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/printful
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/printful
- group: company
  title: ''
  type: Website
  url: https://www.printful.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.printful.com/docs/
- group: commercial
  href: https://artifacts.apis.io/printful/plans/printful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printful-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/printful/rate-limits/printful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/printful-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/printful/finops/printful-finops.yml
  title: ''
  type: FinOps
  url: finops/printful-finops.yml
created: '2026-06-25'
description: Printful is a print-on-demand and order-fulfillment platform that lets merchants design custom products and have them produced and shipped on demand. The Printful API (v2 and v1) exposes the product catalog, store products, order management, file library, mockup generator, shipping rates, warehouse products, and webhooks over a REST interface authenticated with OAuth 2.0 / Bearer tokens.
finops:
- has_sources: true
  method: derived
  name: Printful Finops
  primary_unit: subscription
  service_category: ''
  slug: printful-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/printful.png
layout: provider
modified: '2026-06-25'
name: Printful
nav: Providers
network: true
overview: 'Printful publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalog API, Files API, Mockup Generator API, and 5 more. Tagged areas include Print on Demand, Fulfillment, E-Commerce, Dropshipping, and Merchandise.


  The Printful catalog on APIs.io includes 1 Spectral governance ruleset.


  Printful''s developer surface includes pricing, authentication, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Printful Plans Pricing
  plan_count: 3
  slug: printful-plans-pricing
- name: Printful Price Estimates
  plan_count: 0
  slug: printful-price-estimates
random_paper: 0
rate_limits:
- limit_count: 3
  name: Printful Rate Limits
  slug: printful-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Printful API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 3
  slug: printful-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 41.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 50.1
    developer_ergonomics: 32.1
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/printful/printful-2026-09-02T152031.png
security:
- kind: authentication
  name: Printful Authentication
  slug: printful-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Printful Domain Security
  slug: printful-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Printful Vulnerability Disclosure
  slug: printful-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: printful
tags:
- Print on Demand
- Fulfillment
- E-Commerce
- Dropshipping
- Merchandise
website: https://www.printful.com
---
