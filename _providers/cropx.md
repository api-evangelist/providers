---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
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
    mcp_server: verified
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
  score: 9.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Cloud Farm Management Software for growers and agronomists. Modules cover farm / field / crop data, device management, irrigation scheduling, disease monitoring, nutrition tracking, effluent managemen
  name: CropX Farm Management Software
  slug: fms
- description: In-field IoT hardware - SV soil sensors, ET evapotranspiration sensors, WS weather stations, RG rain gauges, Apex root-zone sensor, and an in-development nitrate sensor - that stream readings to the C
  name: CropX Sensor Hardware
  slug: sensors
- description: TD-series cellular telemetry gateways that connect CropX and third-party sensors to the CropX cloud.
  name: CropX Telemetry Gateways
  slug: telemetry
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cropx/plans/cropx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cropx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cropx/rate-limits/cropx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cropx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cropx/finops/cropx-finops.yml
  title: ''
  type: FinOps
  url: finops/cropx-finops.yml
- group: auth
  href: https://artifacts.apis.io/cropx/security/cropx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cropx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cropx.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.cropx.com
- group: company
  title: ''
  type: News
  url: https://cropx.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://cropx.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://cropx.com/blog/
created: '2026-05-23'
description: CropX is an Israeli ag-IoT company that combines in-field soil and weather hardware with a cloud Farm Management Software (FMS) platform. The hardware portfolio includes SV-series soil sensors (moisture, temperature, conductivity, salinity at depth), ET-series evapotranspiration sensors, WS-series weather stations, RG rain gauges, the Apex root-zone sensor, an in-development nitrate sensor, and TD-series cellular telemetry gateways. The FMS covers farm / field / crop data, device management, irrigation scheduling, disease monitoring, nutrition, effluent, and reporting. CropX does not publish a public developer portal; integrations with third-party sensors and machinery are arranged through their team.
finops:
- has_sources: false
  method: generated
  name: CropX Finops
  primary_unit: ''
  service_category: API
  slug: cropx-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cropx.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cropx.com over HTTP.
  name: CropX MCP Server
  slug: cropx
modified: '2026-05-23'
name: CropX
nav: Providers
network: true
overview: 'CropX is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, IoT, Soil Sensors, and Irrigation.


  CropX''s developer surface includes product news, engineering blog, and 7 more developer resources.'
plans:
- name: CropX Plans Pricing
  plan_count: 1
  slug: cropx-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: CropX Rate Limits
  slug: cropx-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cropx/cropx-2026-06-20T175242.png
security:
- kind: domain-security
  name: CropX Domain Security
  slug: cropx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cropx
tags:
- Agriculture
- AgTech
- IoT
- Soil Sensors
- Irrigation
- Farm Management
website: https://cropx.com/
---
