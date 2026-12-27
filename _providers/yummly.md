---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'DEPRECATED / HISTORICAL. The Search Recipes endpoint (GET http://api.yummly.com/v1/api/recipes) returned recipe matches as JSON with optional filters combined via AND - free-text query (q), maxResult '
  name: Yummly Recipe Search API (Historical)
  slug: yummly-recipe-search-api
- description: DEPRECATED / HISTORICAL. The Get Recipe endpoint (GET http://api.yummly.com/v1/api/recipe/{recipe-id}) returned the full detail for a single recipe by its Yummly recipe id - ingredient lines, nutritio
  name: Yummly Recipe Details API (Historical)
  slug: yummly-recipe-details-api
- description: DEPRECATED / HISTORICAL. The Metadata endpoints (GET http://api.yummly.com/v1/api/metadata/{key}) returned the controlled vocabularies used to build search filters - keys included ingredient, allergy,
  name: Yummly Metadata API (Historical)
  slug: yummly-metadata-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/yummly/security/yummly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yummly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yummly.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yummly
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yummly.com/documentation.html
- group: commercial
  href: https://artifacts.apis.io/yummly/plans/yummly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yummly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yummly/rate-limits/yummly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yummly-rate-limits.yml
created: '2026-07-03'
description: Yummly is a recipe and food discovery platform (yummly.com) offering semantic and visual recipe search, personalized recommendations, shopping lists, and guided cooking. Founded in 2009 (Redwood City, CA), Yummly was acquired by Whirlpool Corporation in May 2017 and operated as a wholly owned subsidiary tied to Whirlpool's smart-kitchen strategy. Yummly historically ran a well-known public Recipe API (developer.yummly.com) exposing recipe search, recipe details, and metadata endpoints. That developer program was DEPRECATED - it stopped accepting new signups and was wound down (commonly cited end date of September 30, 2019), and the developer.yummly.com developer portal and api.yummly.com endpoints are no longer available. There is no public Yummly developer API accepting new registrations as of this cataloging (2026-07-03); the APIs below are documented as historical / modeled for archival and migration reference only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yummly.png
layout: provider
modified: '2026-07-03'
name: Yummly
nav: Providers
network: true
overview: 'Yummly is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Recipes, Food, Cooking, Recipe Search, and Food Discovery.


  Yummly''s developer surface includes documentation and 5 more developer resources.'
plans:
- name: Yummly Plans Pricing
  plan_count: 4
  slug: yummly-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Yummly Rate Limits
  slug: yummly-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 9.6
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
screenshot: https://apis.io/screenshots/yummly/yummly-2026-09-02T171405.png
security:
- kind: domain-security
  name: Yummly Domain Security
  slug: yummly-domain-security
  summary_line: TLSv1.2
slug: yummly
tags:
- Recipes
- Food
- Cooking
- Recipe Search
- Food Discovery
- Deprecated
- Historical
website: https://www.yummly.com
---
