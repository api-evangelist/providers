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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: Hosted Model Context Protocol server that lets Claude, ChatGPT and Cursor act on a user's own PlantPredict account — creating and running predictions, importing weather and shade scenes, browsing proj
  name: PlantPredict MCP Connector
  slug: plantpredict-mcp-connector
- description: Terabase Energy's terrain analysis and solar site-planning API, used by the Terrain Pro application for elevation data extraction, layout generation, grading/earthwork solutions, pile binning and reve
  name: Terrain Pro API
  slug: terrain-pro-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: ASHRAE climate station lookup
  name: Terabase Energy ASHRAE API
  slug: terabase-energy-ashrae-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Company settings and user management
  name: Terabase Energy Company API
  slug: terabase-energy-company-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  conformant_ops: 1
  description: Reference country data
  name: Terabase Energy Country API
  slug: terabase-energy-country-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Definition API from Terabase Energy — 1 operation(s) for definition.
  name: Terabase Energy Definition API
  slug: terabase-energy-definition-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Enum and model type definitions
  name: Terabase Energy Definitions API
  slug: terabase-energy-definitions-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Financial model parameters and cashflow results
  name: Terabase Energy Financial Model API
  slug: terabase-energy-financialmodel-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Home API from Terabase Energy — 1 operation(s) for home.
  name: Terabase Energy Home API
  slug: terabase-energy-home-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Inverter API from Terabase Energy — 8 operation(s) for inverter.
  name: Terabase Energy Inverter API
  slug: terabase-energy-inverter-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Inverter library management
  name: Terabase Energy Inverters API
  slug: terabase-energy-inverters-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Module API from Terabase Energy — 9 operation(s) for module.
  name: Terabase Energy Module API
  slug: terabase-energy-module-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: PV module library and single-diode parameter generation
  name: Terabase Energy Modules API
  slug: terabase-energy-modules-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Power plant design (blocks, arrays, inverters, transformers)
  name: Terabase Energy Power Plant API
  slug: terabase-energy-powerplant-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Energy prediction configuration and execution
  name: Terabase Energy Predictions API
  slug: terabase-energy-predictions-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Project API from Terabase Energy — 47 operation(s) for project.
  name: Terabase Energy Project API
  slug: terabase-energy-project-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Solar project management
  name: Terabase Energy Projects API
  slug: terabase-energy-projects-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Report generation and export
  name: Terabase Energy Reports API
  slug: terabase-energy-reports-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Prediction results — summary, details, nodal, average energy
  name: Terabase Energy Results API
  slug: terabase-energy-results-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The ShadeEngine API from Terabase Energy — 14 operation(s) for shadeengine.
  name: Terabase Energy Shade Engine API
  slug: terabase-energy-shadeengine-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: 3D shade scene management and calculations
  name: Terabase Energy Shade Scene API
  slug: terabase-energy-shadescene-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  conformant_ops: 2
  description: System version and maintenance status
  name: Terabase Energy System API
  slug: terabase-energy-system-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The TABTEngine API from Terabase Energy — 7 operation(s) for tabtengine.
  name: Terabase Energy TABT Engine API
  slug: terabase-energy-tabtengine-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: The Version API from Terabase Energy — 1 operation(s) for version.
  name: Terabase Energy Version API
  slug: terabase-energy-version-api
- baseURL: https://api.plantpredict.terabase.energy
  baseurl_source: declared
  description: Weather file import, download, and management
  name: Terabase Energy Weather API
  slug: terabase-energy-weather-api
- baseURL: https://mcp.plantpredict.terabase.energy
  baseurl_source: declared
  description: Custom time series data inputs
  name: Terabase Energy Time Series API
  slug: terabase-energy-time-series-api
artifact_total: 64
collections:
- collection_type: open
  name: Terabase Energy ASHRAE API
  slug: open-terabase-energy-ashrae-api
- collection_type: open
  name: PlantPredict Company API
  slug: open-terabase-energy-company-api
- collection_type: open
  name: Terabase Energy Country API
  slug: open-terabase-energy-country-api
- collection_type: open
  name: PlantPredict Definition API
  slug: open-terabase-energy-definition-api
- collection_type: open
  name: PlantPredict Definitions API
  slug: open-terabase-energy-definitions-api
- collection_type: open
  name: PlantPredict Financial Model API
  slug: open-terabase-energy-financialmodel-api
- collection_type: open
  name: PlantPredict Home API
  slug: open-terabase-energy-home-api
- collection_type: open
  name: PlantPredict Inverter API
  slug: open-terabase-energy-inverter-api
- collection_type: open
  name: PlantPredict Inverters API
  slug: open-terabase-energy-inverters-api
- collection_type: open
  name: PlantPredict Module API
  slug: open-terabase-energy-module-api
- collection_type: open
  name: PlantPredict Modules API
  slug: open-terabase-energy-modules-api
- collection_type: open
  name: PlantPredict API
  slug: open-terabase-energy-plantpredict-swagger-v1-original
- collection_type: open
  name: PlantPredict Power Plant API
  slug: open-terabase-energy-powerplant-api
- collection_type: open
  name: PlantPredict Predictions API
  slug: open-terabase-energy-predictions-api
- collection_type: open
  name: PlantPredict Project API
  slug: open-terabase-energy-project-api
- collection_type: open
  name: PlantPredict Projects API
  slug: open-terabase-energy-projects-api
- collection_type: open
  name: PlantPredict Reports API
  slug: open-terabase-energy-reports-api
- collection_type: open
  name: PlantPredict Results API
  slug: open-terabase-energy-results-api
- collection_type: open
  name: PlantPredict Shade Engine API
  slug: open-terabase-energy-shadeengine-api
- collection_type: open
  name: PlantPredict Shade Scene API
  slug: open-terabase-energy-shadescene-api
- collection_type: open
  name: Terabase Energy System API
  slug: open-terabase-energy-system-api
- collection_type: open
  name: PlantPredict TABT Engine API
  slug: open-terabase-energy-tabtengine-api
- collection_type: open
  name: PlantPredict Time Series API
  slug: open-terabase-energy-timeseries-api
- collection_type: open
  name: PlantPredict Version API
  slug: open-terabase-energy-version-api
- collection_type: open
  name: PlantPredict Weather API
  slug: open-terabase-energy-weather-api
common:
- group: commercial
  href: https://artifacts.apis.io/terabase-energy/plans/terabase-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terabase-energy-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.terabase.energy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.plantpredict.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plantpredict.com/api-docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://docs.plantpredict.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.plantpredict.com/api-docs/api_quick_start_guide
- group: operate
  title: ''
  type: Support
  url: https://www.plantpredict.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.terabase.energy/resources-library?cat=insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plantpredict
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plantpredict.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.plantpredict.com/signup
- group: start
  title: ''
  type: Login
  url: https://ui.plantpredict.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.terabase.energy/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terabase.energy/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/3855302/UVsHUoHa
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.plantpredict.com/release-notes/Current-Version
- group: operate
  href: https://artifacts.apis.io/terabase-energy/changelog/terabase-energy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terabase-energy-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.plantpredict.com/user-guide/resources/security-compliance
- group: agent
  href: https://artifacts.apis.io/terabase-energy/mcp/terabase-energy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/terabase-energy-mcp.yml
- group: build
  href: https://artifacts.apis.io/terabase-energy/mcp/terabase-energy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/terabase-energy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/terabase-energy/llms/terabase-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terabase-energy-llms.txt
- group: build
  href: https://artifacts.apis.io/terabase-energy/packages/terabase-energy-packages.yml
  title: ''
  type: Packages
  url: packages/terabase-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/terabase-energy/packages/terabase-energy-packages.yml
  title: ''
  type: SDKs
  url: packages/terabase-energy-packages.yml
- group: agent
  href: https://artifacts.apis.io/terabase-energy/well-known/terabase-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terabase-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/terabase-energy/authentication/terabase-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terabase-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/terabase-energy/scopes/terabase-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/terabase-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/conventions/terabase-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terabase-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/errors/terabase-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terabase-energy-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/terabase-energy/rate-limits/terabase-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terabase-energy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/lifecycle/terabase-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terabase-energy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/conformance/terabase-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terabase-energy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/terabase-energy/security/terabase-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terabase-energy-domain-security.yml
- group: design
  href: https://artifacts.apis.io/terabase-energy/data-model/terabase-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terabase-energy-data-model.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/overlays/terabase-energy-plantpredict-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/terabase-energy-plantpredict-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/terabase-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/a2a/terabase-energy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/terabase-energy-a2a.yml
- group: commercial
  href: https://artifacts.apis.io/terabase-energy/terms/terabase-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terabase-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/privacy/terabase-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terabase-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terabase-energy/eligibility/terabase-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terabase-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terabase-energy/ai-preferences/terabase-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terabase-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terabase-energy/data-license/terabase-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terabase-energy-data-license.yml
created: '2026-08-05'
description: Terabase Energy builds digital and automation technology for the full lifecycle of utility-scale solar power plants — engineering and energy modeling, robotic field construction, and plant operations. Its software portfolio includes PlantPredict, an industry-standard bankable performance-modeling platform for utility-scale PV that predicts energy yield from early-stage prospecting through operational monitoring; Terrain Pro, a terrain analysis, grading and pile-layout engine for site design; Construct, a construction management platform; and Terafab, an automated field-factory system for solar module installation. PlantPredict exposes its entire modeling engine as a documented REST API (OpenAPI 3.1, OAuth 2.0 client-credentials via AWS Cognito), an official Python SDK, a Postman collection, and a hosted, OAuth-protected Model Context Protocol (MCP) connector for Claude, ChatGPT and Cursor.
finops:
- has_sources: true
  method: derived
  name: Terabase Energy Finops
  primary_unit: account
  service_category: ''
  slug: terabase-energy-finops
  template: false
image: https://www.terabase.energy/wp-content/uploads/cropped-favicon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.plantpredict.terabase.energy over HTTP.
  name: PlantPredict MCP Connector
  slug: plantpredict-mcp-connector
modified: '2026-08-05'
name: Terabase Energy
nav: Providers
network: true
overview: 'Terabase Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including ASHRAE API, Company API, Country API, and 23 more. Tagged areas include Solar, Renewable Energy, Energy Modeling, Utility-Scale Solar, and Simulation.


  The Terabase Energy catalog on APIs.io includes 1 Spectral governance ruleset.


  Terabase Energy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Terabase Energy Plans Pricing
  plan_count: 9
  slug: terabase-energy-plans-pricing
- name: Terabase Energy Price Estimates
  plan_count: 0
  slug: terabase-energy-price-estimates
random_paper: 0
rate_limits:
- limit_count: 0
  name: Terabase Energy Rate Limits
  slug: terabase-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Terabase Energy API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 9
  slug: terabase-energy-rules
scopes:
- name: Terabase Energy Scopes
  scope_count: 2
  slug: terabase-energy-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 13.2
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.69
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 64.7
  provenance:
    conformance: first-party
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 33.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/terabase-energy/terabase-energy-2026-08-17T082317.png
security:
- kind: authentication
  name: Terabase Energy Authentication
  slug: terabase-energy-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: domain-security
  name: Terabase Energy Domain Security
  slug: terabase-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Import a PVsyst project into PlantPredict
  slug: terabase-energy-import-pvsyst-project
- name: Import a weather file into the PlantPredict library
  slug: terabase-energy-import-weather
- name: Terabaseenergy
  slug: terabase-energy-plantpredict-agent-skill
- name: Run a PlantPredict energy prediction
  slug: terabase-energy-run-energy-prediction
slug: terabase-energy
tags:
- Solar
- Renewable Energy
- Energy Modeling
- Utility-Scale Solar
- Simulation
- Photovoltaics
- Construction Technology
- Geospatial
- Terrain Analysis
- Climate Tech
- MCP
- Energy Storage
- A2A
website: https://www.terabase.energy/
---
