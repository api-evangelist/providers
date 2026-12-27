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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The Wine Vybe Wine API provides access to thousands of wines with data including wine regions, grape varieties, tasting notes, food pairing recommendations, awards, producer details, and custom taste '
  name: Wine Vybe Wine API
  slug: wine-vybe-api
- description: The Wine Vybe Beer API provides access to brewery details, ABV data, beer descriptions, food pairing recommendations, awards, packaging specifications, and tasting profiles for thousands of popular be
  name: Wine Vybe Beer API
  slug: wine-vybe-beer-api
- description: The Wine Vybe Liquor API provides access to spirits and liquor data including distillery information, tasting notes, food pairing, and product details for whisky, cognac, tequila, vodka, rum, gin, bra
  name: Wine Vybe Liquor API
  slug: wine-vybe-liquor-api
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/wine-vybe/plans/wine-vybe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wine-vybe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wine-vybe/rate-limits/wine-vybe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wine-vybe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wine-vybe/finops/wine-vybe-finops.yml
  title: ''
  type: FinOps
  url: finops/wine-vybe-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://winevybe.com/blog/
- group: auth
  href: https://artifacts.apis.io/wine-vybe/security/wine-vybe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wine-vybe-domain-security.yml
- group: company
  title: Wine Vybe
  type: Website
  url: https://winevybe.com/
- group: docs
  title: Wine API Documentation
  type: Documentation
  url: https://winevybe.com/wine-api/
- group: docs
  title: Beer API Documentation
  type: Documentation
  url: https://winevybe.com/beer-api/
- group: start
  title: Wine Vybe APIs Portal
  type: Portal
  url: https://winevybe.com/apis/
- group: other
  title: Wine Vybe on RapidAPI
  type: RapidAPI
  url: https://rapidapi.com/user/winevybe
- group: design
  title: Wine Vybe JSON-LD Context
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/wine-vybe/refs/heads/main/json-ld/wine-vybe-context.jsonld
- group: design
  title: Wine Vybe Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/wine-vybe/refs/heads/main/vocabulary/wine-vybe-vocabulary.yml
created: '2026-03-16'
description: Wine Vybe is a wine, beer, and liquor database API platform that provides access to comprehensive beverage data including wine regions, grape varieties, tasting notes, food pairing recommendations, awards, producer information, brewery and distillery details, and custom taste profiles. The platform serves app developers and businesses through RESTful APIs hosted on RapidAPI.
examples:
- key_count: 13
  name: Wine Vybe Beer Example
  slug: wine-vybe-beer-example
- key_count: 15
  name: Wine Vybe Wine Example
  slug: wine-vybe-wine-example
finops:
- has_sources: false
  method: generated
  name: Wine Vybe Finops
  primary_unit: request
  service_category: API
  slug: wine-vybe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wine-vybe.png
json_schemas:
- name: Beer
  property_count: 13
  slug: wine-vybe-beer
- name: Wine
  property_count: 15
  slug: wine-vybe-wine
json_structures:
- name: Wine Vybe Beer Structure
  property_count: 0
  slug: wine-vybe-beer-structure
- name: Wine Vybe Wine Structure
  property_count: 0
  slug: wine-vybe-wine-structure
jsonld:
- class_count: 24
  name: Wine Vybe Context
  property_count: 0
  slug: wine-vybe-context
layout: provider
modified: '2026-10-06'
name: Wine Vybe
nav: Providers
network: true
overview: 'Wine Vybe is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Beverages, Beer, Database, Food Pairing, and Liquor.


  The Wine Vybe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wine Vybe''s developer surface includes engineering blog, documentation, developer portal, and 9 more developer resources.'
plans:
- name: Wine Vybe Plans Pricing
  plan_count: 3
  slug: wine-vybe-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Wine Vybe Rate Limits
  slug: wine-vybe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wine Vybe — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wine-vybe-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 22.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 29.0
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wine-vybe/wine-vybe-2026-06-20T201513.png
security:
- kind: domain-security
  name: Wine Vybe Domain Security
  slug: wine-vybe-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wine-vybe
tags:
- Beverages
- Beer
- Database
- Food Pairing
- Liquor
- Recommendations
- Wine
website: https://winevybe.com/
---
