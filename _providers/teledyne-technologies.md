---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  name: Teledyne Technologies Agentic Access
  operation_count: 7
  slug: teledyne-technologies-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: The Spinnaker SDK provides programmatic control of Teledyne FLIR and DALSA machine vision cameras over USB3, GigE, 5GigE, and 10GigE interfaces. Supports C++, C#, Python, and Java with a cross-platfor
  name: Teledyne FLIR Spinnaker SDK
  slug: flir-spinnaker-sdk
- description: The FLIR Mobile SDK enables iOS and Android developers to build mobile applications that integrate thermal imaging capabilities from Teledyne FLIR professional thermal cameras. Supports data collectio
  name: Teledyne FLIR Mobile SDK
  slug: flir-mobile-sdk
- description: ActiveDSO is Teledyne LeCroy's ActiveX/COM control enabling remote automation of MAUI-based oscilloscopes from Windows applications via SCPI commands, VISA drivers, Ethernet (ENET), GPIB, and USBTMC i
  name: Teledyne LeCroy ActiveDSO API
  slug: lecroy-activedso-api
- baseURL: http://{camera_ip}/api
  baseurl_source: declared
  description: The Alarms API from Teledyne Technologies — 2 operation(s) for alarms.
  name: Teledyne Technologies Alarms API
  slug: teledyne-technologies-alarms-api
- baseURL: http://{camera_ip}/api
  baseurl_source: declared
  description: The Images API from Teledyne Technologies — 1 operation(s) for images.
  name: Teledyne Technologies Images API
  slug: teledyne-technologies-images-api
- baseURL: http://{camera_ip}/api
  baseurl_source: declared
  description: The Measurements API from Teledyne Technologies — 4 operation(s) for measurements.
  name: Teledyne Technologies Measurements API
  slug: teledyne-technologies-measurements-api
artifact_total: 24
collections:
- collection_type: open
  name: Teledyne FLIR Camera REST API
  slug: open-teledyne-flir-camera-rest
- collection_type: open
  name: Teledyne FLIR Camera REST Alarms API
  slug: open-teledyne-technologies-alarms-api
- collection_type: open
  name: Teledyne FLIR Camera REST Alarms Images API
  slug: open-teledyne-technologies-images-api
- collection_type: open
  name: Teledyne FLIR Camera REST Alarms Measurements API
  slug: open-teledyne-technologies-measurements-api
common:
- group: commercial
  href: https://artifacts.apis.io/teledyne-technologies/plans/teledyne-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teledyne-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teledyne-technologies/rate-limits/teledyne-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teledyne-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teledyne-technologies/finops/teledyne-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/teledyne-technologies-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.teledyne.com/news/
- group: agent
  href: https://artifacts.apis.io/teledyne-technologies/agentic-access/teledyne-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teledyne-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teledyne-technologies/security/teledyne-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teledyne-technologies-domain-security.yml
- group: company
  title: Teledyne Technologies
  type: Website
  url: https://www.teledyne.com/en-us
- group: start
  title: Teledyne FLIR Developer Program
  type: DeveloperPortal
  url: https://www.flir.com/developer/mobile-sdk/
- group: build
  title: Teledyne FLIR GitHub
  type: GitHub
  url: https://github.com/FLIR
- group: build
  title: Teledyne Machine Vision GitHub
  type: GitHub
  url: https://github.com/Teledyne-MV
- group: company
  title: Teledyne LeCroy
  type: Website
  url: https://www.teledynelecroy.com/
- group: company
  title: Teledyne Imaging
  type: Website
  url: https://www.teledyneimaging.com/
- group: company
  title: Teledyne API
  type: Website
  url: https://www.teledyne-api.com/en-us
- group: company
  title: Teledyne Technologies on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/teledyne-technologies
created: '2026-03-24'
description: Teledyne Technologies Incorporated is a leading provider of sophisticated digital imaging products and software, instrumentation, aerospace and defense electronics, and engineered systems. Headquartered in Thousand Oaks, California, Teledyne serves the defense, commercial, and industrial markets. Key subsidiaries include Teledyne FLIR (thermal imaging cameras and systems), Teledyne LeCroy (oscilloscopes and protocol analyzers), Teledyne Imaging (scientific and industrial cameras), and Teledyne API (air quality monitoring instruments). Teledyne FLIR provides REST APIs and SDKs for thermal camera integration, while Teledyne LeCroy provides ActiveDSO and VISA-based automation APIs for test and measurement instruments.
examples:
- key_count: 2
  name: Teledyne Get All Alarms Example
  slug: teledyne-get-all-alarms-example
- key_count: 2
  name: Teledyne Get Box Measurement Example
  slug: teledyne-get-box-measurement-example
- key_count: 2
  name: Teledyne Get Spot Measurement Example
  slug: teledyne-get-spot-measurement-example
finops:
- has_sources: true
  method: generated
  name: Teledyne Technologies Finops
  primary_unit: ''
  service_category: Instrumentation / Defense Electronics
  slug: teledyne-technologies-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teledyne-technologies.png
json_schemas:
- name: Teledyne FLIR Camera Alarm
  property_count: 7
  slug: teledyne-flir-alarm
- name: Teledyne FLIR Temperature Measurement
  property_count: 0
  slug: teledyne-flir-measurement
json_structures:
- name: Teledyne Flir Measurement Structure
  property_count: 0
  slug: teledyne-flir-measurement-structure
jsonld:
- class_count: 26
  name: Teledyne Technologies Context
  property_count: 0
  slug: teledyne-technologies-context
layout: provider
modified: '2026-10-06'
name: Teledyne Technologies
nav: Providers
network: true
overview: 'Teledyne Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alarms API, Images API, Measurements API, and 3 more. Tagged areas include Aerospace, Defense, Digital Imaging, Instrumentation, and Thermal Imaging.


  The Teledyne Technologies catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Teledyne Technologies'' developer surface includes engineering blog, GitHub presence, and 12 more developer resources.'
plans:
- name: Teledyne Technologies Plans Pricing
  plan_count: 1
  slug: teledyne-technologies-plans-pricing
press:
- date: ''
  title: Teledyne FLIR OEM Advances State of the Art in Infrared ...
  url: https://www.teledyne.com/en-us/news/Pages/teledyne-flir-oem-advances-state-of-the-art-in-infrared-imaging.aspx
- date: ''
  title: News - Teledyne FLIR OEM
  url: https://oem.flir.com/about/news/
- date: ''
  title: Innovation at every layer. Teledyne FLIR OEM delivers ...
  url: https://www.facebook.com/FLIR/posts/innovation-at-every-layerteledyne-flir-oem-delivers-industry-leading-ndaa-compli/1252638966900095/
- date: ''
  title: Test Solutions for Enhanced AI Performance
  url: https://www.teledynelecroy.com/serialdata/artificial_intelligence
- date: ''
  title: Teledyne to Hold Investor Meetings
  url: https://www.teledyne.com/en-us/news/Pages/teledyne-to-hold-investor-meetings-20250902.aspx
random_paper: 27
rate_limits:
- limit_count: 1
  name: Teledyne Technologies Rate Limits
  slug: teledyne-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Teledyne Technologies — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: teledyne-technologies-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Teledyne Technologies API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 6
  slug: teledyne-technologies-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 30.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.5
    catalog_earned_first_party: 0.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 57.5
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.1
  provenance:
    agentic_access: derived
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/teledyne-technologies/teledyne-technologies-2026-06-20T195024.png
security:
- kind: domain-security
  name: Teledyne Technologies Domain Security
  slug: teledyne-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: teledyne-technologies
tags:
- Aerospace
- Defense
- Digital Imaging
- Instrumentation
- Thermal Imaging
- Test and Measurement
- Fortune 500
website: https://www.teledyne.com/en-us
---
