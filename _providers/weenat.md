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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Weenat Agentic Access
  operation_count: 20
  slug: weenat-agentic-access
  summary_line: 20 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api-prod.weenat.com/api
  baseurl_source: declared
  description: Manage authentication resources for data access
  name: Weenat Authentication API
  slug: weenat-authentication-api
- baseURL: https://api-prod.weenat.com
  baseurl_source: declared
  description: Retrieve measured or calculated data from your plots and sensors
  name: Weenat Data API
  slug: weenat-data-api
- baseURL: https://api-prod.weenat.com
  baseurl_source: declared
  description: Retrieve information on sensors
  name: Weenat Device API
  slug: weenat-device-api
- baseURL: https://api-prod.weenat.com
  baseurl_source: declared
  description: Retrieve information on farms
  name: Weenat Farm API
  slug: weenat-farm-api
- baseURL: https://api-prod.weenat.com/api
  baseurl_source: declared
  description: Retrieve information on plots and devices
  name: Weenat Metadata API
  slug: weenat-metadata-api
- baseURL: https://api-prod.weenat.com
  baseurl_source: declared
  description: Retrieve information on networks and affiliates
  name: Weenat Network API
  slug: weenat-network-api
- baseURL: https://api-prod.weenat.com
  baseurl_source: declared
  description: Retrieve information on plots
  name: Weenat Plot API
  slug: weenat-plot-api
- baseURL: https://api-prod.weenat.com/api
  baseurl_source: declared
  description: Retrieve weather device data & spatialized data observed on your plots
  name: Weenat Weather Data API
  slug: weenat-weather-data-api
artifact_total: 32
common:
- group: build
  href: https://artifacts.apis.io/weenat/integrations/weenat-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/weenat-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/weenat/agentic-access/weenat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weenat-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/weenat/rate-limits/weenat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weenat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weenat/plans/weenat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weenat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/weenat/rules/weenat-rules.yml
  title: ''
  type: Spectral
  url: rules/weenat-rules.yml
- group: design
  href: https://artifacts.apis.io/weenat/json-ld/weenat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weenat-context.jsonld
- group: design
  href: https://artifacts.apis.io/weenat/vocabulary/weenat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weenat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/weenat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/weenat/data-model/weenat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weenat-data-model.yml
- group: design
  href: https://artifacts.apis.io/weenat/conventions/weenat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weenat-conventions.yml
- group: design
  href: https://artifacts.apis.io/weenat/lifecycle/weenat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/weenat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/weenat/errors/weenat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weenat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weenat/conformance/weenat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weenat-conformance.yml
- group: other
  href: https://artifacts.apis.io/weenat/overlays/weenat-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/weenat-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/weenat/llms/weenat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weenat-llms.txt
- group: agent
  href: https://artifacts.apis.io/weenat/well-known/weenat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weenat-well-known.yml
- group: other
  href: https://artifacts.apis.io/weenat/hosts/weenat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weenat-hosts.yml
- group: other
  href: https://artifacts.apis.io/weenat/vendors/weenat-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/weenat-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://weenat.com/en/category/news/
- group: auth
  href: https://artifacts.apis.io/weenat/authentication/weenat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weenat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weenat/security/weenat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weenat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weenat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.weenat.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.weenat.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://weenat.com/nos-abonnements-a-lapplication-temp/
- group: operate
  title: ''
  type: Support
  url: https://support.weenat.com/hc/fr
- group: company
  title: ''
  type: Blog
  url: https://weenat.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.weenat.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weenat.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weenat.com/politique-de-confidentialite/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weenat-solutions
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@weenat_solutions
created: '2026-12-24'
description: Weenat (WEENAT S.A.S., RCS Nantes, France) is an agricultural technology company founded in 2014 by Jérôme Le Roy that helps farmers measure the water available in their soils so they can irrigate precisely. It sells connected field sensors (capacitive, tensiometric and fertigation soil moisture probes, weather stations) and an agro-weather application with irrigation scheduling, frost anticipation, virtual weather stations and usable soil water reserve modelling, and publishes a developer API (API V3) documented at dev.weenat.com for accessing its agronomic and weather data.
image: https://weenat.com/wp-content/uploads/2026/11/Logo_Bleu_Weenat.webp
json_schemas:
- name: ApiUserAccessPlot
  property_count: 7
  slug: weenat-api-user-access-plot
- name: CustomTokenRefreshSliding
  property_count: 1
  slug: weenat-custom-token-refresh-sliding
- name: DevelopersAPIDataPlotIrrigationPlanningResponse
  property_count: 0
  slug: weenat-developers-apidata-plot-irrigation-planning-response
- name: DevelopersAPIDevice
  property_count: 15
  slug: weenat-developers-apidevice
- name: DevelopersAPIOrganization
  property_count: 9
  slug: weenat-developers-apiorganization
- name: DevelopersAPIPlot
  property_count: 22
  slug: weenat-developers-apiplot
- name: get_last_measures_response
  property_count: 1
  slug: weenat-get-last-measures-response
- name: get_measures_etp_response
  property_count: 1
  slug: weenat-get-measures-etp-response
- name: get_measures_response
  property_count: 1
  slug: weenat-get-measures-response
- name: PaginatedDevelopersAPIDeviceList
  property_count: 4
  slug: weenat-paginated-developers-apidevice-list
- name: PaginatedDevelopersAPIPlotList
  property_count: 4
  slug: weenat-paginated-developers-apiplot-list
- name: TokenObtainSliding
  property_count: 3
  slug: weenat-token-obtain-sliding
jsonld:
- class_count: 34
  name: Weenat Context
  property_count: 219
  slug: weenat-context
layout: provider
modified: '2026-12-24'
name: Weenat
nav: Providers
network: true
overview: 'Weenat publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Data API, Device API, and 5 more. Tagged areas include Company, Agriculture, AgTech, Weather, and Irrigation.


  The Weenat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weenat''s developer surface includes authentication, API reference, pricing, support, engineering blog, YouTube channel, and 26 more developer resources.'
plans:
- name: Weenat Plans Pricing
  plan_count: 3
  slug: weenat-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: Weenat Rate Limits
  slug: weenat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Weenat API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 5
  slug: weenat-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.28
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 62.5
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Weenat Authentication
  slug: weenat-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Weenat Domain Security
  slug: weenat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: weenat-authentication-token-flow
  slug: weenat-authentication-token-flow
  url: https://artifacts.apis.io/weenat/skills/weenat-authentication-token-flow.md
- name: weenat-device-data
  slug: weenat-device-data
  url: https://artifacts.apis.io/weenat/skills/weenat-device-data.md
- name: weenat-irrigation-planning
  slug: weenat-irrigation-planning
  url: https://artifacts.apis.io/weenat/skills/weenat-irrigation-planning.md
- name: weenat-organization-structure
  slug: weenat-organization-structure
  url: https://artifacts.apis.io/weenat/skills/weenat-organization-structure.md
- name: weenat-plot-weather-history
  slug: weenat-plot-weather-history
  url: https://artifacts.apis.io/weenat/skills/weenat-plot-weather-history.md
slug: weenat
tags:
- Company
- Agriculture
- AgTech
- Weather
- Irrigation
- IoT
- Sensors
- Soil Moisture
website: https://weenat.com/
---
