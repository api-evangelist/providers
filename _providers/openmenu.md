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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenMenu Agentic Access
  operation_count: 7
  slug: openmenu-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: The OpenMenu Enhanced API is an enterprise tier powered by DishDNA machine learning, offering analysis_search, analysis, trends, heatmap, menu and menu_items taxonomy searches, and gap_analysis for co
  name: OpenMenu Enhanced API
  slug: enhanced-api
- baseURL: https://www.openmenu.com/api/v2/
  baseurl_source: declared
  description: DishDNA machine-learning trends, heatmaps, and gap analysis (Enhanced tier).
  name: OpenMenu Analytics API
  slug: openmenu-analytics-api
- baseURL: https://www.openmenu.com/api/v2/
  baseurl_source: declared
  description: Coupons, specials, and daily deals for a restaurant.
  name: OpenMenu Deals API
  slug: openmenu-deals-api
- baseURL: https://www.openmenu.com/api/v2/
  baseurl_source: declared
  description: Ingredient database with nutrition labels, claims, and food groups.
  name: OpenMenu Ingredients API
  slug: openmenu-ingredients-api
- baseURL: https://www.openmenu.com/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: Full restaurant profiles and geographic listings.
  name: OpenMenu Restaurants API
  slug: openmenu-restaurants-api
- baseURL: https://www.openmenu.com/api/v2/
  baseurl_source: declared
  description: Find restaurants, menu items, and sample menus by location and term.
  name: OpenMenu Search API
  slug: openmenu-search-api
artifact_total: 28
collections:
- collection_type: open
  name: OpenMenu Analytics API
  slug: open-openmenu-analytics-api
- collection_type: open
  name: OpenMenu Analytics Deals API
  slug: open-openmenu-deals-api
- collection_type: open
  name: OpenMenu Analytics Ingredients API
  slug: open-openmenu-ingredients-api
- collection_type: open
  name: OpenMenu Analytics Restaurants API
  slug: open-openmenu-restaurants-api
- collection_type: open
  name: OpenMenu Analytics Search API
  slug: open-openmenu-search-api
- collection_type: open
  name: OpenMenu API
  slug: open-openmenu
common:
- group: commercial
  href: https://artifacts.apis.io/openmenu/plans/openmenu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openmenu-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/openmenu/finops/openmenu-finops.yml
  title: ''
  type: FinOps
  url: finops/openmenu-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.openmenu.com/insights
- group: agent
  href: https://artifacts.apis.io/openmenu/agentic-access/openmenu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openmenu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openmenu/security/openmenu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmenu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openmenu/authentication/openmenu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openmenu-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://openmenu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openmenu.com/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://openmenu.com/api/
- group: start
  title: ''
  type: Signup
  url: https://www.openmenu.com/signup.php?at=developer
- group: auth
  title: ''
  type: Authentication
  url: https://www.openmenu.com/api/docs/authentication.php
- group: operate
  title: ''
  type: RateLimits
  url: https://www.openmenu.com/api/docs/rate-limiting.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openmenu.com/tos-api.php
- group: commercial
  href: https://artifacts.apis.io/openmenu/terms/openmenu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openmenu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openmenu/eligibility/openmenu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openmenu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/openmenu/data-license/openmenu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openmenu-data-license.yml
created: '2026-06-02'
description: OpenMenu provides structured menu data and menu publishing for restaurants, built on the open OpenMenu Format specification. Its public REST API helps developers locate restaurants, menus, and menu items, returning structured data including names, descriptions, prices, locations, and dietary attributes such as vegan, vegetarian, halal, kosher, and gluten-free. The standard API covers search, restaurant, location, deals, and ingredients endpoints, while an Enhanced enterprise tier adds DishDNA machine-learning analysis, trends, heatmaps, and gap analysis. The API offers a sandbox mode (s=sample / id=sample), API key authentication via the key query parameter, and tiered pricing from a free plan up to enterprise on a daily/monthly credit model.
examples:
- key_count: 2
  name: OpenMenu Restaurant Example
  slug: openmenu-restaurant-example
- key_count: 2
  name: OpenMenu Search Example
  slug: openmenu-search-example
finops:
- has_sources: true
  method: derived
  name: OpenMenu Finops
  primary_unit: api calls
  service_category: ''
  slug: openmenu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openmenu.png
json_schemas:
- name: OpenMenu Menu Item
  property_count: 15
  slug: openmenu-menu-item
- name: OpenMenu Menu
  property_count: 9
  slug: openmenu-menu
- name: OpenMenu Restaurant
  property_count: 7
  slug: openmenu-restaurant
json_structures:
- name: OpenMenu Menu Item Structure
  property_count: 12
  slug: openmenu-menu-item-structure
jsonld:
- class_count: 30
  name: Openmenu Context
  property_count: 7
  slug: openmenu-context
layout: provider
modified: '2026-10-06'
name: OpenMenu
nav: Providers
network: true
overview: 'OpenMenu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Deals API, Ingredients API, and 3 more. Tagged areas include Restaurant, Menus, Menu Data, Search, and Nutrition.


  The OpenMenu catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenMenu''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, and 11 more developer resources.'
plans:
- name: OpenMenu Plans Pricing
  plan_count: 11
  slug: openmenu-plans-pricing
- name: OpenMenu Price Estimates
  plan_count: 0
  slug: openmenu-price-estimates
random_paper: 31
rate_limits:
- limit_count: 0
  name: OpenMenu Rate Limits
  slug: openmenu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenMenu — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openmenu-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: OpenMenu API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: openmenu-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 47.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 27.3
    contract_quality: 69.8
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/openmenu/openmenu-2026-06-20T191015.png
security:
- kind: authentication
  name: OpenMenu Authentication
  slug: openmenu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenMenu Domain Security
  slug: openmenu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openmenu
tags:
- Restaurant
- Menus
- Menu Data
- Search
- Nutrition
- Structured Data
website: https://openmenu.com/
---
