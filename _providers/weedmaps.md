---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Keep a retailer's Weedmaps menu in sync with their point-of-sale. Retrieve menus and menu items, and create, retrieve, update, delete, and upsert-by-external-ID menu items to publish real-time product
  name: Weedmaps Menu API
  slug: weedmaps-menu-api
- description: Sync or map the Weedmaps catalog of Brands and Brand Products to an internal catalog to improve menu-item search relevance and discoverability. Retrieve all brands, a single brand, the brand product c
  name: Weedmaps Brand Catalog API
  slug: weedmaps-brand-catalog-api
- description: Read-only reference taxonomy used to enrich menu items - retrieve cannabinoids, categories (flat and tree), strains, terpenes, and discovery tags. Linking menu items to these taxonomy entries increase
  name: Weedmaps Taxonomy API
  slug: weedmaps-taxonomy-api
- description: Receive and manage online Weedmaps orders directly in a partner POS. Update order status, retrieve applicable discounts, retrieve order schedule time windows, and retrieve document URLs (e.g. complian
  name: Weedmaps Orders API
  slug: weedmaps-orders-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/weedmaps/security/weedmaps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weedmaps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weedmaps.com
- group: other
  title: ''
  type: Business
  url: https://weedmaps.com/business
- group: docs
  title: ''
  type: Documentation
  url: https://developer.weedmaps.com/docs
- group: auth
  title: ''
  type: Authentication
  url: https://developer.weedmaps.com/docs/oauth
- group: start
  title: ''
  type: Onboarding
  url: https://developer.weedmaps.com/docs/onboarding-process
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weedmaps
- group: commercial
  href: https://artifacts.apis.io/weedmaps/plans/weedmaps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weedmaps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weedmaps/rate-limits/weedmaps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weedmaps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weedmaps/finops/weedmaps-finops.yml
  title: ''
  type: FinOps
  url: finops/weedmaps-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://news.weedmaps.com/feed/
created: '2026-07-03'
description: Weedmaps is a cannabis discovery and ordering marketplace connecting consumers with dispensaries, delivery services, and brands. For its business customers it publishes a partner integration API suite - a Menu API for keeping a retailer's product menu, pricing, and availability in sync with their point-of-sale, a Brand Catalog API for mapping and enriching menu items against the Weedmaps brand and product taxonomy, a Taxonomy API for categories, cannabinoids, strains, terpenes, and discovery tags, and an Orders API for receiving and updating online orders in a partner POS. The developer documentation is public, but production access is partner-gated - integrators apply by email, receive OAuth2 client-credentials credentials and a test listing, and a Listing Owner must grant access. New integrations are noted as not currently being onboarded, so the endpoints below are documented but modeled from the public reference rather than exercised against a live account.
finops:
- has_sources: true
  method: generated
  name: Weedmaps Finops
  primary_unit: ''
  service_category: Marketplace and Listings
  slug: weedmaps-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weedmaps.png
layout: provider
modified: '2026-07-03'
name: Weedmaps
nav: Providers
network: true
overview: 'Weedmaps is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Dispensary, Marketplace, Menu Sync, and Point-of-Sale.


  Weedmaps'' developer surface includes documentation, authentication, engineering blog, and 8 more developer resources.'
plans:
- name: Weedmaps Plans Pricing
  plan_count: 4
  slug: weedmaps-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Weedmaps Rate Limits
  slug: weedmaps-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/weedmaps/weedmaps-2026-09-02T170553.png
security:
- kind: domain-security
  name: Weedmaps Domain Security
  slug: weedmaps-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: weedmaps
tags:
- Cannabis
- Dispensary
- Marketplace
- Menu Sync
- Point-of-Sale
- Order
- Brands
- Partner API
website: https://weedmaps.com
---
