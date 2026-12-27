---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NutraPlanner Agentic Access
  operation_count: 12
  slug: nutraplanner-com-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://nutraplanner.com/api/public/v1
  baseurl_source: declared
  description: 'Free, keyless, read-only API: stateless nutrition calculators (BMI, BMR, TDEE, calorie target, macros, protein, body fat, water, ideal weight) and Health Canada''s Canadian Nutrient File 2026 food sear'
  name: NutraPlanner Public API
  slug: public-api
- description: 'Public MCP server with no sign-in over Health Canada''s Canadian Nutrient File: search foods, get a food, compare CNF 2015 and 2026 editions, total a recipe from CNF codes, and analyze a pasted recipe'''
  name: NutraPlanner Recipe Analyzer MCP
  slug: recipe-analyzer-mcp
- description: MCP server for a practitioner's own AI assistant (Claude, ChatGPT or another MCP client), connected with sign-in and second-factor approval or a personal access token; drafts recipes, meal-plan templa
  name: NutraPlanner Practitioner MCP
  slug: practitioner-mcp
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/nutraplanner-com/mcp/nutraplanner-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nutraplanner-com-tool-crosswalk.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://nutraplanner.com/trust
- group: agent
  href: https://artifacts.apis.io/nutraplanner-com/agentic-access/nutraplanner-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nutraplanner-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nutraplanner-com/rate-limits/nutraplanner-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nutraplanner-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nutraplanner-com/plans/nutraplanner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nutraplanner-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nutraplanner-com/rules/nutraplanner-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nutraplanner-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nutraplanner-com/json-ld/nutraplanner-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nutraplanner-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nutraplanner-com/vocabulary/nutraplanner-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nutraplanner-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nutraplanner-com/data-model/nutraplanner-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nutraplanner-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nutraplanner-com/conventions/nutraplanner-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nutraplanner-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nutraplanner-com/errors/nutraplanner-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nutraplanner-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nutraplanner-com/conformance/nutraplanner-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nutraplanner-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nutraplanner-com/llms/nutraplanner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nutraplanner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nutraplanner-com/well-known/nutraplanner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nutraplanner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nutraplanner-com/hosts/nutraplanner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutraplanner-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nutraplanner-com/security/nutraplanner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutraplanner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nutraplanner.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nutraplanner.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://nutraplanner.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://nutraplanner.com/help/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://nutraplanner.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://nutraplanner.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://nutraplanner.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://nutraplanner.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nutraplanner.com/policies/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nutraplanner.com/policies/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://nutraplanner.com/roadmap
- group: build
  title: ''
  type: Integrations
  url: https://nutraplanner.com/integrations
- group: operate
  title: ''
  type: Contact
  url: https://nutraplanner.com/contact
- group: company
  title: ''
  type: Blog
  url: https://nutraplanner.com/resources
created: '2026-12-16'
description: 'NutraPlanner is a Canadian nutrition planning and practice-management platform for dietitians and nutritionists: meal-plan generation to calorie and macro targets, a dietary-filter engine, client management, scheduling, invoicing and programs. It publishes a free, keyless, read-only public API of nutrition calculators (BMI, BMR, TDEE, macros, protein, body fat, water, ideal weight) and a search API over Health Canada''s Canadian Nutrient File, described in OpenAPI 3.1, plus a free public MCP server (Recipe Analyzer) over the same CNF data and a sign-in-gated MCP server for a practitioner''s own AI assistant.'
image: https://nutraplanner.com/screenshots/dashboard.png
json_schemas:
- name: CalorieTargetResult
  property_count: 3
  slug: nutraplanner-com-calorie-target-result
- name: CnfFood
  property_count: 17
  slug: nutraplanner-com-cnf-food
- name: CnfFoodSearchResult
  property_count: 4
  slug: nutraplanner-com-cnf-food-search-result
- name: CnfNutrientList
  property_count: 2
  slug: nutraplanner-com-cnf-nutrient-list
- name: MacrosResult
  property_count: 4
  slug: nutraplanner-com-macros-result
- name: TdeeResult
  property_count: 4
  slug: nutraplanner-com-tdee-result
jsonld:
- class_count: 17
  name: Nutraplanner Com Context
  property_count: 59
  slug: nutraplanner-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at nutraplanner.com.
  name: NutraPlanner MCP servers
  slug: nutraplanner-mcp-servers
modified: '2026-12-16'
name: NutraPlanner
nav: Providers
network: true
overview: 'NutraPlanner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Public API, and 2 more. Tagged areas include Nutrition, Health, Dietitians, Meal Planning, and Calculators.


  The NutraPlanner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NutraPlanner''s developer surface includes documentation, getting-started guide, pricing, signup flow, engineering blog, and 25 more developer resources.'
plans:
- name: NutraPlanner Plans Pricing
  plan_count: 3
  slug: nutraplanner-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: NutraPlanner Rate Limits
  slug: nutraplanner-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: NutraPlanner API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: nutraplanner-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 56.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: NutraPlanner Domain Security
  slug: nutraplanner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nutraplanner-com
tags:
- Nutrition
- Health
- Dietitians
- Meal Planning
- Calculators
- Food Data
- MCP
- Canada
website: https://nutraplanner.com
---
