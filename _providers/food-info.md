---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Food Info Agentic Access
  operation_count: 8
  slug: food-info-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.food-info.org
  baseurl_source: declared
  description: The RecipesApi API from Food Info — 2 operation(s) for recipesapi.
  name: Food Info Recipes API
  slug: food-info-recipesapi-api
- baseURL: https://api.food-info.org
  baseurl_source: declared
  description: The api v1 API from Food Info — 6 operation(s) for api v1.
  name: Food Info api v1 API
  slug: food-info-api-v1-api
artifact_total: 15
collections:
- collection_type: open
  name: Food Info API V1 API
  slug: open-food-info-apiv1-api
- collection_type: open
  name: Food Info Recipes API API
  slug: open-food-info-recipesapi-api
common:
- group: agent
  href: https://artifacts.apis.io/food-info/agentic-access/food-info-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/food-info-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/food-info/security/food-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/food-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://food-info.org
- group: docs
  title: ''
  type: Documentation
  url: https://food-info.org/developer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://food-info.org/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://food-info.org/privacy-policy
- group: agent
  title: ''
  type: LlmsText
  url: https://food-info.org/llms.txt
- group: auth
  href: https://artifacts.apis.io/food-info/authentication/food-info-authentication.yml
  title: ''
  type: Authentication
  url: authentication/food-info-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/food-info/plans/food-info-plans.yml
  title: ''
  type: Plans
  url: plans/food-info-plans.yml
- group: design
  href: https://artifacts.apis.io/food-info/conformance/food-info-data-provenance.yml
  title: ''
  type: Conformance
  url: conformance/food-info-data-provenance.yml
- group: design
  href: https://artifacts.apis.io/food-info/conformance/food-info-conformance.yml
  title: ''
  type: Conformance
  url: conformance/food-info-conformance.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://food-info.org/developer
- group: operate
  title: ''
  type: Support
  url: https://food-info.org/contact
- group: agent
  href: https://artifacts.apis.io/food-info/well-known/food-info-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/food-info-well-known.yml
- group: auth
  href: https://artifacts.apis.io/food-info/well-known/food-info-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/food-info-security.txt
- group: auth
  href: https://artifacts.apis.io/food-info/security/food-info-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/food-info-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://food-info.org/.well-known/security.txt
- group: operate
  href: https://artifacts.apis.io/food-info/rate-limits/food-info-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/food-info-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/food-info/errors/food-info-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/food-info-problem-types.yml
- group: design
  href: https://artifacts.apis.io/food-info/conventions/food-info-conventions.yml
  title: ''
  type: Conventions
  url: conventions/food-info-conventions.yml
- group: design
  href: https://artifacts.apis.io/food-info/lifecycle/food-info-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/food-info-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/food-info/data-model/food-info-data-model.yml
  title: ''
  type: DataModel
  url: data-model/food-info-data-model.yml
- group: agent
  href: https://artifacts.apis.io/food-info/mcp/food-info-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/food-info-mcp.yml
- group: build
  href: https://artifacts.apis.io/food-info/mcp/food-info-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/food-info-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/food-info/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/food-info/overlays/food-info-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/food-info-overlay.yaml
- group: build
  href: https://artifacts.apis.io/food-info/examples/food-info-examples.yml
  title: ''
  type: Examples
  url: examples/food-info-examples.yml
- group: agent
  href: https://artifacts.apis.io/food-info/llms/food-info-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/food-info-llms.txt
- group: commercial
  href: https://artifacts.apis.io/food-info/terms/food-info-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/food-info-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/food-info/privacy/food-info-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/food-info-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/food-info/eligibility/food-info-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/food-info-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/food-info/ai-preferences/food-info-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/food-info-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/food-info/data-license/food-info-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/food-info-data-license.yml
created: '2026-08-04'
description: Food Info serves harmonised nutrient data for reference foods over a versioned REST API. It merges six food-composition datasets — USDA FoodData Central, McCance & Widdowson's CoFID, ANSES Ciqual, DTU Frida, AUSNUT and Open Food Facts — into a single schema, so a caller can query nutrients across sources without reconciling each publisher's format. Endpoints cover food search, a full nutrient panel per food, a nutrient catalogue, reverse nutrient search for the richest and poorest reference foods, and recipe parsing and analysis that resolves raw ingredient lines into per-line nutrition. Authentication is an X-Api-Key header, with a free tier of 10 requests a minute and 100 a day. HTTPS only and CORS disabled, so it is built for server-to-server use. The underlying dataset carries a citable Zenodo DOI, which is unusual provenance for a commercial data API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/food-info.png
layout: provider
mcp_servers:
- description: CANDIDATE MCP tool surface derived from the eight operations in the published OpenAPI. Food Info does NOT operate an MCP server — this is an API Evangelist proposal showing what one would look like, n
  name: Food Info MCP Server
  slug: food-info
modified: '2026-09-16'
name: Food Info
nav: Providers
network: true
overview: 'Food Info publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Recipes API and api v1 API. Tagged areas include Nutrition, Food, Food Composition, Nutrients, and Data.


  The Food Info catalog on APIs.io includes 1 Spectral governance ruleset.


  Food Info''s developer surface includes documentation, authentication, support, code examples, and 29 more developer resources.'
plans:
- name: Food Info Plans
  plan_count: 0
  slug: food-info-plans
random_paper: 17
rate_limits:
- limit_count: 2
  name: Food Info Rate Limits
  slug: food-info-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Food Info API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: food-info-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/food-info/food-info-2026-10-11T185627.png
security:
- kind: authentication
  name: Food Info Authentication
  slug: food-info-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Food Info Domain Security
  slug: food-info-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Food Info Vulnerability Disclosure
  slug: food-info-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Look up the nutrient panel for a food
  slug: food-info-food-nutrient-lookup
  url: https://artifacts.apis.io/food-info/skills/food-info-food-nutrient-lookup.md
- name: Analyse the nutrition of a recipe
  slug: food-info-recipe-nutrition-analysis
  url: https://artifacts.apis.io/food-info/skills/food-info-recipe-nutrition-analysis.md
- name: Find the foods highest or lowest in a nutrient
  slug: food-info-reverse-nutrient-search
  url: https://artifacts.apis.io/food-info/skills/food-info-reverse-nutrient-search.md
slug: food-info
tags:
- Nutrition
- Food
- Food Composition
- Nutrients
- Data
- Open Data
- Dietetics
- Recipes
- Health
- Research
website: https://food-info.org
---
