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
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://recipe-api.com
  baseurl_source: spec
  description: Requires API key. No credit cost. Browse categories, cuisines, and dietary options.
  name: Recipe API Discovery API
  slug: recipe-api-discovery-api
- baseURL: https://recipe-api.com
  baseurl_source: spec
  description: The Image Generation API from Recipe API — 1 operation(s) for image generation.
  name: Recipe API Image Generation API
  slug: recipe-api-image-generation-api
- baseURL: https://recipe-api.com
  baseurl_source: spec
  description: Search ingredients free. Per-100g USDA nutrition by ID costs 1 credit.
  name: Recipe API Ingredients API
  slug: recipe-api-ingredients-api
- baseURL: https://recipe-api.com
  baseurl_source: spec
  conformant_ops: 2
  description: No authentication required. Try `/api/v1/dinner` for a complete recipe example.
  name: Recipe API Public API
  slug: recipe-api-public-api
- baseURL: https://recipe-api.com
  baseurl_source: spec
  description: Browse recipes free. Full recipe detail costs 1 credit. Sample data shown inline.
  name: Recipe API Recipes API
  slug: recipe-api-recipes-api
artifact_total: 18
collections:
- collection_type: open
  name: Recipe Discovery API
  slug: open-recipe-api-discovery-api
- collection_type: open
  name: Recipe Image Generation API
  slug: open-recipe-api-image-generation-api
- collection_type: open
  name: Recipe Ingredients API
  slug: open-recipe-api-ingredients-api
- collection_type: open
  name: Recipe Public API
  slug: open-recipe-api-public-api
- collection_type: open
  name: Recipe Recipes API
  slug: open-recipe-api-recipes-api
common:
- group: other
  href: https://artifacts.apis.io/recipe-api/capabilities/recipe-api-capability-edges.yml
  title: Recipe API Business Capability Map
  type: CapabilityMap
  url: capabilities/recipe-api-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://recipe-api.com/blog
- group: auth
  href: https://artifacts.apis.io/recipe-api/security/recipe-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recipe-api-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Website
  url: https://recipe-api.com
- group: docs
  title: ''
  type: Documentation
  url: https://recipe-api.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://recipe-api.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://recipe-api.com/signup
- group: start
  title: ''
  type: Login
  url: https://recipe-api.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recipe-api.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recipe-api.com/privacy
- group: agent
  title: ''
  type: LlmsText
  url: https://recipe-api.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/recipe-api/mcp/recipe-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recipe-api-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/recipe-api/plans/recipe-api-plans.yml
  title: ''
  type: Plans
  url: plans/recipe-api-plans.yml
- group: operate
  href: https://artifacts.apis.io/recipe-api/rate-limits/recipe-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recipe-api-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/recipe-api/authentication/recipe-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recipe-api-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/recipe-api/terms/recipe-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recipe-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recipe-api/privacy/recipe-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recipe-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recipe-api/eligibility/recipe-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recipe-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/recipe-api/ai-preferences/recipe-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/recipe-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/recipe-api/data-license/recipe-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/recipe-api-data-license.yml
created: '2026-08-03'
description: Recipe API is a B2B recipe and nutrition API providing structured recipes with comprehensive, USDA-backed nutrition data — 32 nutrients per recipe, structured preparation steps, and per-100g nutrition on individual ingredients. Beyond browsing and filtering an existing catalog by category, cuisine, dietary flag and macro, it will generate a new recipe with nutrition on demand, and generate food photography from a recipe. It positions itself as a lighter-weight alternative for developers who want clean recipe data without much setup, and publishes both an llms.txt and an official MCP server so that AI clients can use it directly. Self-serve from a free evaluation tier through to a paid scale tier, with a documented keyless quick-start call so a developer can try the API before signing up.
finops:
- has_sources: true
  method: derived
  name: Recipe API Finops
  primary_unit: 500 image credits
  service_category: ''
  slug: recipe-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recipe-api.png
layout: provider
mcp_servers:
- description: An official Recipe API MCP server, documented for Claude and any MCP client. The JSON-RPC endpoint answers 401 rather than 404, so it exists and is auth-gated — the tool list could not be enumerated a
  name: Recipe API MCP Server
  slug: recipe-api
modified: '2026-10-06'
name: Recipe API
nav: Providers
network: true
overview: 'Recipe API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Discovery API, Image Generation API, Ingredients API, and 2 more. Tagged areas include Recipes, Food, Nutrition, Ingredients, and Data.


  The Recipe API catalog on APIs.io includes 1 Spectral governance ruleset.


  Recipe API''s developer surface includes engineering blog, documentation, pricing, signup flow, authentication, and 16 more developer resources.'
plans:
- name: Recipe API Plans
  plan_count: 6
  slug: recipe-api-plans
- name: Recipe API Price Estimates
  plan_count: 0
  slug: recipe-api-price-estimates
random_paper: 31
rate_limits:
- limit_count: 4
  name: Recipe API Rate Limits
  slug: recipe-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Recipe API API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 7
    warn: 3
  slug: recipe-api-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 13.6
    contract_quality: 62.7
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 28.6
  previous_composite: 47.7
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/recipe-api/recipe-api-2026-08-17T081456.png
security:
- kind: authentication
  name: Recipe API Authentication
  slug: recipe-api-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Recipe API Domain Security
  slug: recipe-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recipe-api
tags:
- Recipes
- Food
- Nutrition
- Ingredients
- Data
- Generative AI
- MCP
- Agents
website: https://recipe-api.com
---
