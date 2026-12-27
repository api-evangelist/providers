---
access_model:
  confidence: low
  label: Free · Requires approval
  onboarding: approval
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://developer-mission.saildrone.com
  baseurl_source: spec
  description: Key/secret exchange for bearer tokens and drone access discovery
  name: Saildrone Authentication API
  slug: saildrone-authentication-api
- baseURL: https://developer-mission.saildrone.com
  baseurl_source: spec
  description: Service health check
  name: Saildrone Health API
  slug: saildrone-health-api
- baseURL: https://developer-mission.saildrone.com
  baseurl_source: spec
  description: Mission time-series data across vehicle, atmospheric, oceanographic, and biogeochemical datasets
  name: Saildrone Time Series API
  slug: saildrone-time-series-api
artifact_total: 18
collections:
- collection_type: open
  name: Saildrone Mission Authentication API
  slug: open-saildrone-authentication-api
- collection_type: open
  name: Saildrone Mission Health API
  slug: open-saildrone-health-api
- collection_type: open
  name: Saildrone Mission Time Series API
  slug: open-saildrone-time-series-api
common:
- group: auth
  href: https://artifacts.apis.io/saildrone/security/saildrone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saildrone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saildrone.com
- group: company
  title: ''
  type: About
  url: https://www.saildrone.com/about
- group: other
  title: ''
  type: API
  url: https://www.saildrone.com/data-delivery/api
- group: docs
  title: ''
  type: SwaggerUI
  url: https://developer-mission.saildrone.com/api-docs
- group: start
  title: ''
  type: MissionPortal
  url: https://www.saildrone.com/data-delivery/mission-portal
- group: other
  title: ''
  type: DataProducts
  url: https://www.saildrone.com/technology/data
- group: other
  title: ''
  type: Platform
  url: https://www.saildrone.com/platform/spectre
- group: other
  title: ''
  type: Platform
  url: https://www.saildrone.com/platform/surveyor
- group: other
  title: ''
  type: Platform
  url: https://www.saildrone.com/platform/voyager
- group: other
  title: ''
  type: Platform
  url: https://www.saildrone.com/platform/explorer
- group: other
  title: ''
  type: Services
  url: https://www.saildrone.com/service-model/fully-managed
- group: other
  title: ''
  type: Capability
  url: https://www.saildrone.com/capabilities/metocean-survey
- group: company
  title: ''
  type: News
  url: https://www.saildrone.com/news
- group: company
  title: ''
  type: Press
  url: https://www.saildrone.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.saildrone.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.saildrone.com/contact
- group: company
  title: ''
  type: PartnerOpenData
  url: https://www.pmel.noaa.gov/ocs/saildrone/data-access
- group: company
  title: ''
  type: PartnerOpenData
  url: https://data.pmel.noaa.gov/generic/erddap/tabledap/saildrone_gts.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Saildrone
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saildrone
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/saildrone
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@saildrone
- group: commercial
  href: https://artifacts.apis.io/saildrone/plans/saildrone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saildrone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saildrone/rate-limits/saildrone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saildrone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saildrone/finops/saildrone-finops.yml
  title: ''
  type: FinOps
  url: finops/saildrone-finops.yml
- group: design
  href: https://artifacts.apis.io/saildrone/vocabulary/saildrone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saildrone-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.saildrone.com/news
created: '2026-05-24'
description: Saildrone is an Alameda, California maritime autonomy company that designs, manufactures, and operates a global fleet of wind/solar-powered autonomous surface vehicles (USVs) for ocean science, maritime domain awareness, and defense applications. Founded in 2012 by Richard Jenkins, the company runs four USV classes — Explorer (23ft, environmental sensing), Voyager (33ft, MDA and counter-narcotics), Surveyor (65ft, deep-ocean bathymetric mapping), and the newer Spectre (ISR / anti-submarine warfare / kinetic payloads). Saildrone has logged over 2.5M nautical miles and 65,000 days at sea across customers including NOAA PMEL, NOAA SWFSC, the US Navy (Task Force 59), NASA, EUMETSAT, BOEM, and Lockheed Martin (which invested $50M in October 2025). Saildrone delivers data through two product surfaces — the Saildrone Mission Portal (secure web app for tasking and live multi-INT visualization) and the Saildrone Public Mission API (BETA) at developer-mission.saildrone.com, which exposes
  key/secret authenticated endpoints for health, drone access discovery, and time-series retrieval across vehicle, atmospheric, oceanographic, and biogeochemical datasets. Open ocean data from past missions is published via NOAA PMEL ERDDAP and NCEI under open-data terms.
examples:
- key_count: 2
  name: Saildrone Authenticate Example
  slug: saildrone-authenticate-example
- key_count: 2
  name: Saildrone Get Time Series Example
  slug: saildrone-get-time-series-example
- key_count: 2
  name: Saildrone List Access Example
  slug: saildrone-list-access-example
finops:
- has_sources: true
  method: generated
  name: Saildrone Finops
  primary_unit: ''
  service_category: ''
  slug: saildrone-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saildrone.png
json_schemas:
- name: Saildrone Mission Access
  property_count: 4
  slug: saildrone-mission-access
- name: Saildrone Mission Time Series Record
  property_count: 22
  slug: saildrone-mission-time-series-record
jsonld:
- class_count: 24
  name: Saildrone Context
  property_count: 8
  slug: saildrone-context
layout: provider
modified: '2026-05-24'
name: Saildrone
nav: Providers
network: true
overview: 'Saildrone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Health API, and Time Series API. Tagged areas include Maritime, Ocean Data, USV, Unmanned Surface Vehicle, and Autonomous Systems.


  The Saildrone catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Saildrone''s developer surface includes product news, GitHub presence, YouTube channel, engineering blog, and 24 more developer resources.'
plans:
- name: Saildrone Plans Pricing
  plan_count: 4
  slug: saildrone-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Saildrone Rate Limits
  slug: saildrone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Saildrone — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: saildrone-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Saildrone API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 2
  slug: saildrone-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 70.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 30.0
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saildrone/saildrone-2026-06-20T193333.png
security:
- kind: domain-security
  name: Saildrone Domain Security
  slug: saildrone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saildrone
tags:
- Maritime
- Ocean Data
- USV
- Unmanned Surface Vehicle
- Autonomous Systems
- METOC
- Maritime Domain Awareness
- Anti-Submarine Warfare
- Defense
- Climate
- Oceanography
- Bathymetry
- Biogeochemical
website: https://www.saildrone.com
---
