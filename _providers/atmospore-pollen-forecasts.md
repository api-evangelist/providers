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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Atmospore Pollen Forecasts Agentic Access
  operation_count: 4
  slug: atmospore-pollen-forecasts-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Hosted Model Context Protocol server exposing the Atmospore pollen forecast capability as four agent tools (get_pollen, get_top_species, get_area_average, list_supported_species) plus an atmospore://h
  name: Atmospore MCP Server
  slug: atmospore-mcp-server
- baseURL: https://pollenapi.com
  baseurl_source: declared
  description: The Pollen API from Atmospore Pollen Forecasts — 1 operation(s) for pollen.
  name: Atmospore Pollen Forecasts Pollen API
  phrasing_intents:
  - id: getPollenForecast
    intent: Get a pollen forecast for a location
    question: What is the pollen forecast for a city today?
  phrasing_ops: 1
  slug: atmospore-pollen-forecasts-pollen-api
- baseURL: https://pollenapi.com
  baseurl_source: declared
  description: The Pollen Area API from Atmospore Pollen Forecasts — 1 operation(s) for pollen area.
  name: Atmospore Pollen Forecasts Pollen Area API
  phrasing_intents:
  - id: getPollenArea
    intent: Get area pollen averages
    question: What is the average, minimum and maximum pollen level over a radius around a location?
  phrasing_ops: 1
  slug: atmospore-pollen-forecasts-pollen-area-api
- baseURL: https://pollenapi.com
  baseurl_source: declared
  description: The Pollen Top API from Atmospore Pollen Forecasts — 1 operation(s) for pollen top.
  name: Atmospore Pollen Forecasts Pollen Top API
  phrasing_intents:
  - id: getPollenTop
    intent: Rank the top pollen species for a location
    question: Which pollen species are most severe in a city over the next week?
  phrasing_ops: 1
  slug: atmospore-pollen-forecasts-pollen-top-api
- baseURL: https://pollenapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Species API from Atmospore Pollen Forecasts — 1 operation(s) for species.
  name: Atmospore Pollen Forecasts Species API
  phrasing_intents:
  - id: getSpecies
    intent: List pollen species with risk thresholds
    question: Which pollen species are forecasted and what are their risk thresholds?
  phrasing_ops: 1
  slug: atmospore-pollen-forecasts-species-api
arazzos:
- description: 'Resolve the Atmospore species catalogue, rank the worst allergens for the coming week at a coordinate, then pull the day-by-day forecast for the species the user actually reacts to. Every operationId '
  name: Plan an allergy week for a location
  slug: atmospore-pollen-forecasts-allergy-week-plan
- description: Resolve the species catalogue, then read tree/grass/weed aggregates across a radius for a regional dashboard or a smart-home ventilation rule. Every operationId exists verbatim in the referenced OpenA
  name: Build a regional pollen risk board
  slug: atmospore-pollen-forecasts-regional-risk-board
artifact_total: 26
collections:
- collection_type: open
  name: Atmospore Forecast Pollen API
  slug: open-atmospore-pollen-forecasts-pollen-api
- collection_type: open
  name: Atmospore Pollen Forecast Pollen Area API
  slug: open-atmospore-pollen-forecasts-pollen-area-api
- collection_type: open
  name: Atmospore Pollen Forecast Pollen Top API
  slug: open-atmospore-pollen-forecasts-pollen-top-api
- collection_type: open
  name: Atmospore Pollen Forecast Species API
  slug: open-atmospore-pollen-forecasts-species-api
common:
- group: company
  title: ''
  type: Blog
  url: https://atmospore.com/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/atmospore/atmospore-mcp/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/atmospore/atmospore-mcp/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://atmospore.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atmospore.com/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://atmospore.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://atmospore.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://atmospore.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atmospore
- group: commercial
  title: ''
  type: Pricing
  url: https://atmospore.com/plans
- group: start
  title: ''
  type: Signup
  url: https://atmospore.com/register
- group: start
  title: ''
  type: Login
  url: https://atmospore.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atmospore.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atmospore.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/authentication/atmospore-pollen-forecasts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atmospore-pollen-forecasts-authentication.yml
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/conventions/atmospore-pollen-forecasts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atmospore-pollen-forecasts-conventions.yml
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/errors/atmospore-pollen-forecasts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atmospore-pollen-forecasts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/lifecycle/atmospore-pollen-forecasts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atmospore-pollen-forecasts-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/rate-limits/atmospore-pollen-forecasts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atmospore-pollen-forecasts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/plans/atmospore-pollen-forecasts-plans.yml
  title: ''
  type: Plans
  url: plans/atmospore-pollen-forecasts-plans.yml
- group: build
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/packages/atmospore-pollen-forecasts-packages.yml
  title: ''
  type: Packages
  url: packages/atmospore-pollen-forecasts-packages.yml
- group: build
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/packages/atmospore-pollen-forecasts-packages.yml
  title: ''
  type: SDKs
  url: packages/atmospore-pollen-forecasts-packages.yml
- group: start
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/sandbox/atmospore-pollen-forecasts-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/atmospore-pollen-forecasts-sandbox.yml
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/components/atmospore-pollen-forecasts-components.yml
  title: ''
  type: Components
  url: components/atmospore-pollen-forecasts-components.yml
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/conformance/atmospore-pollen-forecasts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atmospore-pollen-forecasts-conformance.yml
- group: auth
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/security/atmospore-pollen-forecasts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atmospore-pollen-forecasts-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/mcp/atmospore-pollen-forecasts-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atmospore-pollen-forecasts-mcp.yml
- group: other
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/overlays/atmospore-pollen-forecasts-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atmospore-pollen-forecasts-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/data-model/atmospore-pollen-forecasts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atmospore-pollen-forecasts-data-model.yml
- group: agent
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/agentic-access/atmospore-pollen-forecasts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atmospore-pollen-forecasts-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/llms/atmospore-pollen-forecasts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atmospore-pollen-forecasts-llms.txt
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/arazzo/atmospore-pollen-forecasts-allergy-week-plan.yml
  title: Plan an allergy week for a location
  type: Arazzo
  url: arazzo/atmospore-pollen-forecasts-allergy-week-plan.yml
- group: design
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/arazzo/atmospore-pollen-forecasts-regional-risk-board.yml
  title: Build a regional pollen risk board
  type: Arazzo
  url: arazzo/atmospore-pollen-forecasts-regional-risk-board.yml
- group: commercial
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/terms/atmospore-pollen-forecasts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atmospore-pollen-forecasts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/privacy/atmospore-pollen-forecasts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atmospore-pollen-forecasts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/eligibility/atmospore-pollen-forecasts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atmospore-pollen-forecasts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/ai-preferences/atmospore-pollen-forecasts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atmospore-pollen-forecasts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atmospore-pollen-forecasts/data-license/atmospore-pollen-forecasts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atmospore-pollen-forecasts-data-license.yml
created: '2026-08-03'
description: 'Atmospore is an Oslo-based provider of AI-driven global pollen and allergy forecasting. Its model combines GFS weather data with ground-truth observations from professional aerobiology networks to produce species-level forecasts on a ~28 km global grid, covering 25 individual tree, grass and weed species with multilingual metadata (English, Norwegian, Swedish) and published concentration thresholds for low/moderate/high/very-high risk. The surface is delivered three ways: a four-operation REST API at pollenapi.com with a live OpenAPI 3.0.3 contract, a hosted Model Context Protocol server at mcp.atmospore.com exposing the same capability as four agent tools, and a keyless embeddable iframe widget that consumes no API quota. Point forecasts, area averages with min/max across a radius, and severity-ranked top species are all available up to 14 days ahead; species metadata is served unauthenticated.'
examples:
- key_count: 1
  name: Atmospore Pollen Forecasts Pollen 401
  slug: atmospore-pollen-forecasts-pollen-401
- key_count: 1
  name: Atmospore Pollen Forecasts Pollen 403
  slug: atmospore-pollen-forecasts-pollen-403
- key_count: 2
  name: Atmospore Pollen Forecasts Species 200
  slug: atmospore-pollen-forecasts-species-200
finops:
- has_sources: true
  method: derived
  name: Atmospore Pollen Forecasts Finops
  primary_unit: requests
  service_category: ''
  slug: atmospore-pollen-forecasts-finops
  template: false
image: https://atmospore.com/images/logo-bg.png
layout: provider
mcp_servers:
- description: Atmospore ships BOTH a hosted remote MCP server and an open-source local stdio server. The remote endpoint at https://mcp.atmospore.com/mcp is live and answers JSON-RPC, gated by the same Atmospore AP
  name: Atmospore Pollen Forecasts MCP Server
  slug: atmospore
modified: '2026-10-06'
name: Atmospore Pollen Forecasts
nav: Providers
network: true
overview: 'Atmospore Pollen Forecasts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Pollen API, Pollen Area API, Pollen Top API, and 2 more. Tagged areas include Weather, Pollen, Allergy, Environmental Data, and Health.


  The Atmospore Pollen Forecasts catalog on APIs.io includes 1 Spectral governance ruleset.


  Atmospore Pollen Forecasts'' developer surface includes engineering blog, documentation, API reference, support, pricing, signup flow, authentication, and 33 more developer resources.'
plans:
- name: Atmospore Pollen Forecasts Plans
  plan_count: 5
  slug: atmospore-pollen-forecasts-plans
- name: Atmospore Pollen Forecasts Price Estimates
  plan_count: 0
  slug: atmospore-pollen-forecasts-price-estimates
random_paper: 16
rate_limits:
- limit_count: 4
  name: Atmospore Pollen Forecasts Rate Limits
  slug: atmospore-pollen-forecasts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Atmospore Pollen Forecasts API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: atmospore-pollen-forecasts-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: base
      contribution: -5.78
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 57.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 59.9
    discoverability: 68.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  open_source:
    applies: true
    score: 0.0
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/atmospore-pollen-forecasts/atmospore-pollen-forecasts-2026-08-17T080606.png
security:
- kind: authentication
  name: Atmospore Pollen Forecasts Authentication
  slug: atmospore-pollen-forecasts-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Atmospore Pollen Forecasts Domain Security
  slug: atmospore-pollen-forecasts-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Assess area-wide pollen risk and trend
  slug: atmospore-pollen-forecasts-area-risk
  url: https://artifacts.apis.io/atmospore-pollen-forecasts/skills/atmospore-pollen-forecasts-area-risk.md
- name: Get a species-level pollen forecast for a place
  slug: atmospore-pollen-forecasts-point-forecast
  url: https://artifacts.apis.io/atmospore-pollen-forecasts/skills/atmospore-pollen-forecasts-point-forecast.md
- name: Rank the worst allergens for a place and week
  slug: atmospore-pollen-forecasts-worst-allergens
  url: https://artifacts.apis.io/atmospore-pollen-forecasts/skills/atmospore-pollen-forecasts-worst-allergens.md
slug: atmospore-pollen-forecasts
tags:
- Weather
- Pollen
- Allergy
- Environmental Data
- Health
- Geospatial
- Forecasting
- Smart Home
- MCP
- OpenAPI
- Norway
- Climate
website: https://atmospore.com/
---
