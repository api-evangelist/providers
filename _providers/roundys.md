---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: As a Kroger subsidiary, Roundy's stores (Pick 'n Save, Metro Market, Mariano's) are accessible through the Kroger Developer Platform product catalog API. The API enables searching and browsing product
  name: Kroger Product Catalog API
  slug: kroger-product-catalog-api
- description: The Kroger Store Locator API allows developers to find Pick 'n Save, Metro Market, and Mariano's store locations by geographic coordinates, ZIP code, or radius. Returns store details including address
  name: Kroger Store Locator API
  slug: kroger-stores-api
- description: The Kroger Cart API allows authenticated customers to add items directly to their Pick 'n Save, Metro Market, or Mariano's shopping cart for in-store pickup or delivery. Supports product quantity mana
  name: Kroger Cart and Checkout API
  slug: kroger-cart-api
- description: 'The Kroger Identity API provides OAuth 2.0-based authentication for Kroger customers including Roundy''s banner shoppers, enabling access to customer profiles, Plus Card loyalty data, digital coupons, '
  name: Kroger Identity and Loyalty API
  slug: kroger-identity-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/roundys/plans/roundys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roundys-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roundys/rate-limits/roundys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roundys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roundys/finops/roundys-finops.yml
  title: ''
  type: FinOps
  url: finops/roundys-finops.yml
- group: auth
  href: https://artifacts.apis.io/roundys/security/roundys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roundys-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roundys-inc
- group: company
  title: ''
  type: Website
  url: https://www.roundys.com
- group: other
  title: ''
  type: Pick n Save
  url: https://www.picknsave.com
- group: other
  title: ''
  type: Metro Market
  url: https://www.metromarket.net
- group: other
  title: ''
  type: Marianos
  url: https://www.marianos.com
- group: other
  title: ''
  type: Kroger Developer Platform
  url: https://developer.kroger.com/
- group: design
  href: https://artifacts.apis.io/roundys/vocabulary/roundys-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roundys-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roundys/json-ld/roundys-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roundys-context.jsonld
- group: docs
  href: https://artifacts.apis.io/roundys/json-schema/roundys-store-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/roundys-store-schema.json
- group: design
  href: https://artifacts.apis.io/roundys/json-structure/roundys-store-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/roundys-store-structure.json
created: '2025-01-01'
description: 'Roundy''s, Inc. is a Midwest grocery retailer and wholly-owned subsidiary of The Kroger Co., founded in Milwaukee, Wisconsin in 1872. Roundy''s operates approximately 150 grocery stores under three retail banners: Pick ''n Save (106 locations throughout Wisconsin), Metro Market (premium Wisconsin grocery stores), and Mariano''s (44 Fresh Market locations throughout the Chicago area). As a Kroger subsidiary, Roundy''s leverages the Kroger developer platform and technology infrastructure including the Kroger API for product catalog, digital coupons, store locations, and loyalty program integrations.'
finops:
- has_sources: false
  method: generated
  name: Roundy's Finops
  primary_unit: request
  service_category: API
  slug: roundys-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roundys.png
json_schemas:
- name: Roundy's Store Data Schema
  property_count: 2
  slug: roundys-store
json_structures:
- name: Roundy's Store Structure
  property_count: 0
  slug: roundys-store-structure
jsonld:
- class_count: 0
  name: Roundys Context
  property_count: 5
  slug: roundys-context
layout: provider
modified: '2026-05-02'
name: Roundy's
nav: Providers
network: true
overview: 'Roundy''s is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Kroger Product Catalog API, and 3 more. Tagged areas include Grocery, Kroger, Midwest, Retail, and Supermarket.


  The Roundy''s catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Roundy's Plans Pricing
  plan_count: 3
  slug: roundys-plans-pricing
press:
- date: ''
  title: 'Research Update: Roundy''s Supermarkets Inc. Ratin'
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/sourceId/8325447
- date: ''
  title: Roundy's Supermarkets (RNDY) CEO Bob Mariano on Q4 ...
  url: https://seekingalpha.com/article/2974396-roundys-supermarkets-rndy-ceo-bob-mariano-on-q4-2014-results-earnings-call-transcript
- date: ''
  title: What's the secret sauce behind Mariano's store experience?
  url: https://www.grocerydive.com/news/whats-the-secret-sauce-behind-marianos-store-experience/541328/
- date: ''
  title: The 375000 square-foot customer fulfillment center uses artificial ...
  url: https://www.facebook.com/dayton247now/posts/the-375000-square-foot-customer-fulfillment-center-uses-artificial-intelligence-/5973614559375807/
- date: ''
  title: Kroger Outlines Plan to Redefine the Way America Eats ...
  url: https://www.prnewswire.com/news-releases/kroger-outlines-plan-to-redefine-the-way-america-eats-and-to-deliver-value-for-customers--shareholders-300534819.html
random_paper: 28
rate_limits:
- limit_count: 5
  name: Roundy's Rate Limits
  slug: roundys-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Roundy's — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: roundys-jsonschema-spectral-rules
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 21.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 36.5
    developer_ergonomics: 4.7
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roundys/roundys-2026-06-20T193225.png
security:
- kind: domain-security
  name: Roundy's Domain Security
  slug: roundys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roundys
tags:
- Grocery
- Kroger
- Midwest
- Retail
- Supermarket
- Wisconsin
website: https://www.roundys.com
---
