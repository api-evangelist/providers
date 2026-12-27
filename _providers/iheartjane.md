---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Jane''s documented HTTP API (published as a Swagger UI at api.iheartjane.com/jane-api-docs) for retrieving live store menu products and for generating the access tokens used to authenticate downstream '
  name: Jane Menu Products API
  provenance: modeled
  slug: iheartjane-menu-products-api
- description: 'The Jane DM SDK is a TypeScript/JavaScript library (usable in client-side React/Angular/Vue and server-side Node.js/Express apps) that embeds MyHigh-powered personalization and publisher monetization '
  name: Jane Digital Merchandising SDK (Jane DM SDK)
  provenance: modeled
  slug: iheartjane-digital-merchandising-sdk
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.iheartjane.com/blog/
- group: auth
  href: https://artifacts.apis.io/iheartjane/security/iheartjane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iheartjane-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jane-technologies-inc
- group: company
  title: ''
  type: Website
  url: https://www.iheartjane.com
- group: docs
  title: ''
  type: Documentation
  url: https://dm-sdk-docs.iheartjane.com
- group: build
  title: ''
  type: Integrations
  url: https://www.iheartjane.com/business/integrations
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.iheartjane.com/jane-api-docs/index.html
created: '2026-07-03'
description: Jane Technologies (iHeartJane) is a cannabis ecommerce and marketplace platform that powers real-time online menus, point-of-sale and kiosk checkout, order and reservation flows, and the Jane Universal Product Catalog for 2,500+ dispensaries and brands across the United States and Canada. Jane exposes a documented HTTP API (the Jane API, published as Swagger at api.iheartjane.com/jane-api-docs) for retrieving live store menu products and generating access tokens, and a partner Digital Merchandising SDK (Jane DM SDK) for embedding MyHigh-powered personalization and sponsored-product widgets into a retailer's own menu. Both surfaces are partner-gated - access requires approval and credentials from a Jane account representative - so the endpoints listed here are modeled from Jane's public documentation rather than exercised against a live, open, unauthenticated API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iheartjane.png
layout: provider
modified: '2026-10-06'
name: Jane (iHeartJane)
nav: Providers
network: true
overview: 'Jane (iHeartJane) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, E-Commerce, Marketplace, Dispensary, and Menus.


  Jane (iHeartJane)''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iheartjane/iheartjane-2026-07-25T222053.png
security:
- kind: domain-security
  name: Jane (iHeartJane) Domain Security
  slug: iheartjane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iheartjane
tags:
- Cannabis
- E-Commerce
- Marketplace
- Dispensary
- Menus
- Product
- Retail
- Point-of-Sale
- Personalization
website: https://www.iheartjane.com
---
