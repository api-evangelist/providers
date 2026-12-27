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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: World Meteorological Organization Agentic Access
  operation_count: 21
  slug: wmo-agentic-access
  summary_line: 21 operations · 3 acting
api_count: 1
apis:
- description: The WMO World Weather Information Service (WWIS) provides public JSON endpoints delivering official city weather forecasts and climatological data contributed by WMO member national meteorological and
  name: World Weather Information Service API
  slug: world-weather-information-service-api
- description: The OSCAR/Surface REST API provides programmatic access to the WMO Observing Systems Capability Analysis and Review tool for surface-based stations. The public GET endpoints enable search and retrieva
  name: OSCAR/Surface REST API
  slug: oscar-surface-api
- description: The WIS2 Global Broker provides an MQTT(S) publish-subscribe service that re-publishes real-time weather notification messages from all WIS2 Nodes worldwide. Subscribers connect using MQTTS on port 88
  name: WIS2 Global Broker (MQTT)
  slug: wis2-global-broker-mqtt-api
- description: The WMO Hydrological Observing System (WHOS) provides multiple API interfaces for accessing global hydrological station data and time series. Available services include a REST/JSON DAB Observation and
  name: WHOS Hydrological Observing System API
  slug: whos-hydrological-api
- baseURL: https://worldweather.wmo.int/en/json/
  baseurl_source: declared
  conformant_ops: 0
  description: The jobs API from World Meteorological Organization — 3 operation(s) for jobs.
  name: World Meteorological Organization Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List discovery catalogue jobs
    question: Which discovery catalogue jobs have been submitted?
  - id: deleteJob
    intent: Cancel a discovery catalogue job
    question: How do I cancel a discovery catalogue job?
  - id: getJob
    intent: Get a discovery catalogue job
    question: What are the details of one discovery catalogue job?
  - id: getJobResults
    intent: Get a discovery catalogue job's results
    question: Where do I get the results of a discovery catalogue job?
  phrasing_ops: 4
  slug: wmo-jobs-api
- baseURL: https://worldweather.wmo.int/en/json/
  baseurl_source: declared
  conformant_ops: 0
  description: The pywcmp-wis2-wcmp2-ets API from World Meteorological Organization — 2 operation(s) for pywcmp-wis2-wcmp2-ets.
  name: World Meteorological Organization Pywcmp Wis2 Wcmp2 Ets API
  phrasing_intents:
  - id: describePywcmp-wis2-wcmp2-etsProcess
    intent: Validate a WCMP2 document against the ETS
    question: How do I check whether a WCMP2 document passes the ETS validator?
  - id: executePywcmp-wis2-wcmp2-etsJob
    intent: Validate a WCMP2 document against the ETS
    question: How do I run a WCMP2 document through the ETS validator?
  phrasing_ops: 2
  slug: wmo-pywcmp-wis2-wcmp2-ets-api
- baseURL: https://worldweather.wmo.int/en/json/
  baseurl_source: declared
  conformant_ops: 0
  description: The pywcmp-wis2-wcmp2-kpi API from World Meteorological Organization — 2 operation(s) for pywcmp-wis2-wcmp2-kpi.
  name: World Meteorological Organization Pywcmp Wis2 Wcmp2 Kpi API
  phrasing_intents:
  - id: describePywcmp-wis2-wcmp2-kpiProcess
    intent: Validate a WCMP2 document against KPIs
    question: How do I validate a WCMP2 document against the KPI suite?
  - id: executePywcmp-wis2-wcmp2-kpiJob
    intent: Validate a WCMP2 document against KPIs
    question: How do I run a KPI evaluation on a WCMP2 document?
  phrasing_ops: 2
  slug: wmo-pywcmp-wis2-wcmp2-kpi-api
- baseURL: https://worldweather.wmo.int/en/json/
  baseurl_source: declared
  conformant_ops: 0
  description: Meteorological Service of Canada Global Discovery Catalogue (GDC)
  name: World Meteorological Organization Server API
  phrasing_intents:
  - id: getLandingPage
    intent: Get the landing page
    question: What does the WMO Global Discovery Catalogue homepage say?
  - id: getCollections
    intent: List discovery collections
    question: Which discovery collections are available for meteorological data?
  - id: getConformanceDeclaration
    intent: Get the API conformance declaration
    question: Which standards does the discovery catalogue conform to?
  - id: getOpenapi
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for the discovery catalogue?
  - id: getProcesses
    intent: List data discovery processes
    question: Which processes are available for discovering meteorological data?
  phrasing_ops: 5
  slug: wmo-server-api
- baseURL: https://worldweather.wmo.int/en/json/
  baseurl_source: declared
  conformant_ops: 0
  description: WIS2 discovery metadata
  name: World Meteorological Organization Wis2 Discovery Metadata API
  phrasing_intents:
  - id: describeWis2-discovery-metadataCollection
    intent: Describe the WIS2 discovery metadata collection
    question: What does the WIS2 discovery metadata collection contain?
  - id: getWis2-discovery-metadataFeatures
    intent: List WIS2 discovery metadata items
    question: Which WIS2 discovery metadata items are available for a given centre?
  - id: optionsWis2-discovery-metadataFeatures
    intent: Get allowed methods for discovery metadata items
    question: What HTTP methods are allowed on the discovery metadata items collection?
  - id: getCQL2Wis2-discovery-metadataFeatures
    intent: Query WIS2 discovery metadata with CQL2
    question: Can I query discovery metadata items with a CQL2 expression?
  - id: getWis2-discovery-metadataFeature
    intent: Get one WIS2 discovery metadata item
    question: How do I fetch a single discovery metadata item by ID?
  - id: optionsWis2-discovery-metadataFeature
    intent: Get allowed methods for one discovery metadata item
    question: What methods are allowed on a single discovery metadata item?
  - id: getWis2-discovery-metadataQueryables
    intent: List queryable fields for discovery metadata
    question: Which fields can I query on discovery metadata items?
  - id: getWis2-discovery-metadataSchema
    intent: Get the discovery metadata schema
    question: What is the JSON schema for discovery metadata items?
  phrasing_ops: 8
  slug: wmo-wis2-discovery-metadata-api
artifact_total: 21
collections:
- collection_type: open
  name: Meteorological Service of Canada Global Discovery Catalogue (GDC) jobs API
  slug: open-wmo-jobs-api
- collection_type: open
  name: Meteorological Service of Canada Global Discovery Catalogue (GDC) jobs pywcmp-wis2-wcmp2-ets API
  slug: open-wmo-pywcmp-wis2-wcmp2-ets-api
- collection_type: open
  name: Meteorological Service of Canada Global Discovery Catalogue (GDC) jobs pywcmp-wis2-wcmp2-kpi API
  slug: open-wmo-pywcmp-wis2-wcmp2-kpi-api
- collection_type: open
  name: Meteorological Service of Canada Global Discovery Catalogue (GDC) jobs server API
  slug: open-wmo-server-api
- collection_type: open
  name: Meteorological Service of Canada Global Discovery Catalogue (GDC) jobs wis2-discovery-metadata API
  slug: open-wmo-wis2-discovery-metadata-api
common:
- group: commercial
  href: https://artifacts.apis.io/wmo/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/wmo/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wmo/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://wmo.int/news
- group: agent
  href: https://artifacts.apis.io/wmo/agentic-access/wmo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wmo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wmo/security/wmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wmo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wmo.int/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/World-Meteorological-Organization
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wmo-im
- group: operate
  title: ''
  type: Community
  url: https://community.wmo.int/
- group: start
  title: ''
  type: Portal
  url: https://wmo.int/activities/type-of-activity/exchange-data
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wis2box.wis.wmo.int/en/latest/
- group: other
  title: ''
  type: SevereWeatherAlerts
  url: https://severeweather.wmo.int/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WMO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/world-meteorological-organization-wmo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worldweather.wmo.int/en/dataguide.html
- group: commercial
  href: https://artifacts.apis.io/wmo/terms/wmo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wmo-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/wmo/data-license/wmo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wmo-data-license.yml
created: '2024-01-01'
description: The World Meteorological Organization (WMO) is a specialized agency of the United Nations that coordinates global meteorological, climatological, hydrological, and related geophysical sciences. WMO provides public REST APIs for weather data, climate observation metadata, hydrological monitoring, severe weather alerts, and the WIS2 global meteorological information exchange system enabling real-time access to earth system data from member nations worldwide.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wmo.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-10-06'
name: World Meteorological Organization
nav: Providers
network: true
overview: 'World Meteorological Organization publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Jobs API, Pywcmp Wis2 Wcmp2 Ets API, Pywcmp Wis2 Wcmp2 Kpi API, and 6 more. Tagged areas include Weather, Climate, Hydrology, Meteorology, and International Organization.


  The World Meteorological Organization catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World Meteorological Organization''s developer surface includes engineering blog, developer portal, documentation, and 15 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 19
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: World Meteorological Organization API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 2
  slug: wmo-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wmo/wmo-2026-06-20T201531.png
security:
- kind: domain-security
  name: World Meteorological Organization Domain Security
  slug: wmo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wmo
tags:
- Weather
- Climate
- Hydrology
- Meteorology
- International Organization
- United Nations
- Open Data
website: https://wmo.int/
---
