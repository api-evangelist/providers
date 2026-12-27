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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Free Cocktail API Agentic Access
  operation_count: 8
  slug: free-cocktail-api-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://www.thecocktaildb.com/api/json/v1
  baseurl_source: declared
  description: Filter cocktails by ingredient, alcohol, category, or glass.
  name: Free Cocktail API Filter API
  slug: free-cocktail-api-filter-api
- baseURL: https://www.thecocktaildb.com/api/json/v1
  baseurl_source: declared
  description: Look up full details by ID.
  name: Free Cocktail API Lookup API
  slug: free-cocktail-api-lookup-api
- baseURL: https://www.thecocktaildb.com/api/json/v1
  baseurl_source: declared
  description: Search cocktails and ingredients.
  name: Free Cocktail API Search API
  slug: free-cocktail-api-search-api
- baseURL: https://www.thecocktaildb.com/api/json/v1
  baseurl_source: declared
  description: The Discovery API from Free Cocktail API — 4 operation(s) for discovery.
  name: Free Cocktail API Discovery API
  slug: free-cocktail-api-discovery-api
- baseURL: https://www.thecocktaildb.com/api/json/v1
  baseurl_source: declared
  description: The Lists API from Free Cocktail API — 1 operation(s) for lists.
  name: Free Cocktail API Lists API
  slug: free-cocktail-api-lists-api
artifact_total: 17
collections:
- collection_type: open
  name: Free Cocktail Filter API
  slug: open-free-cocktail-api-filter-api
- collection_type: open
  name: Free Cocktail Filter List API
  slug: open-free-cocktail-api-list-api
- collection_type: open
  name: Free Cocktail Filter Lookup API
  slug: open-free-cocktail-api-lookup-api
- collection_type: open
  name: Free Cocktail Filter Random API
  slug: open-free-cocktail-api-random-api
- collection_type: open
  name: Free Cocktail Filter Search API
  slug: open-free-cocktail-api-search-api
- collection_type: open
  name: Free Cocktail API
  slug: open-free-cocktail-api
common:
- group: commercial
  href: https://artifacts.apis.io/free-cocktail-api/plans/free-cocktail-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/free-cocktail-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/free-cocktail-api/rate-limits/free-cocktail-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/free-cocktail-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/free-cocktail-api/finops/free-cocktail-api-finops.yml
  title: ''
  type: FinOps
  url: finops/free-cocktail-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/free-cocktail-api/agentic-access/free-cocktail-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/free-cocktail-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/free-cocktail-api/security/free-cocktail-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/free-cocktail-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecocktaildb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thecocktaildb.com/api.php
created: '2025-01-07'
description: The Free Cocktail API is a resource that provides access to a vast database of cocktail recipes, ingredients, and images.
finops:
- has_sources: false
  method: generated
  name: Free Cocktail API Finops
  primary_unit: request
  service_category: API
  slug: free-cocktail-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/free-cocktail-api.png
layout: provider
modified: '2026-05-19'
name: Free Cocktail API
nav: Providers
network: true
overview: 'Free Cocktail API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Filter API, Lookup API, Search API, and 2 more. Tagged areas include Beverages, Cocktails, Drinks, Ingredients, and Recipes.


  The Free Cocktail API catalog on APIs.io includes 1 Spectral governance ruleset.


  Free Cocktail API''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Free Cocktail API Plans Pricing
  plan_count: 3
  slug: free-cocktail-api-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Free Cocktail API Rate Limits
  slug: free-cocktail-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Free Cocktail API API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: free-cocktail-api-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.22
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.3
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 23.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/free-cocktail-api/free-cocktail-api-2026-06-20T181517.png
security:
- kind: domain-security
  name: Free Cocktail API Domain Security
  slug: free-cocktail-api-domain-security
  summary_line: TLSv1.3
slug: free-cocktail-api
tags:
- Beverages
- Cocktails
- Drinks
- Ingredients
- Recipes
website: https://www.thecocktaildb.com/
---
