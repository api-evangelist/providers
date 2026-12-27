---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Visteon Agentic Access
  operation_count: 18
  slug: visteon-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- description: The Phoenix Software Development Kit provides development tools for building automotive infotainment applications targeting Visteon hardware. Phoenix Studio 2.0 is a PC-based IDE that enables app deve
  name: Visteon Phoenix SDK
  slug: phoenix-sdk
- baseURL: https://developer.visteon.com/phoenix
  baseurl_source: declared
  description: Audio playback, volume, and source management
  name: Visteon Audio API
  slug: visteon-audio-api
- baseURL: https://developer.visteon.com/phoenix
  baseurl_source: declared
  description: Media library browsing, playback, and device management
  name: Visteon Media API
  slug: visteon-media-api
- baseURL: https://developer.visteon.com/phoenix
  baseurl_source: declared
  description: Route planning, turn-by-turn guidance, and POI search
  name: Visteon Navigation API
  slug: visteon-navigation-api
- baseURL: https://developer.visteon.com/phoenix
  baseurl_source: declared
  description: Phone call management, contacts, and call history
  name: Visteon Phone API
  slug: visteon-phone-api
- baseURL: https://developer.visteon.com/phoenix
  baseurl_source: declared
  description: Display and screen configuration for multi-screen cockpit
  name: Visteon Screen Management API
  slug: visteon-screen-management-api
- baseURL: https://developer.visteon.com/phoenix
  baseurl_source: declared
  description: Vehicle data including speed, fuel, HVAC, and door status
  name: Visteon Vehicle API
  slug: visteon-vehicle-api
artifact_total: 28
collections:
- collection_type: open
  name: Visteon Phoenix Audio API
  slug: open-visteon-audio-api
- collection_type: open
  name: Visteon Phoenix Audio Media API
  slug: open-visteon-media-api
- collection_type: open
  name: Visteon Phoenix Audio Navigation API
  slug: open-visteon-navigation-api
- collection_type: open
  name: Visteon Phoenix API
  slug: open-visteon-phoenix
- collection_type: open
  name: Visteon Phoenix Audio Phone API
  slug: open-visteon-phone-api
- collection_type: open
  name: Visteon Phoenix Audio Screen Management API
  slug: open-visteon-screen-management-api
- collection_type: open
  name: Visteon Phoenix Audio Vehicle API
  slug: open-visteon-vehicle-api
common:
- group: other
  href: https://artifacts.apis.io/visteon/capabilities/visteon-capability-edges.yml
  title: Visteon Business Capability Map
  type: CapabilityMap
  url: capabilities/visteon-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/visteon/plans/visteon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visteon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/visteon/rate-limits/visteon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/visteon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/visteon/finops/visteon-finops.yml
  title: ''
  type: FinOps
  url: finops/visteon-finops.yml
- group: agent
  href: https://artifacts.apis.io/visteon/agentic-access/visteon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/visteon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/visteon/security/visteon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visteon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/visteon/authentication/visteon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visteon-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/visteon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/visteon
- group: company
  title: ''
  type: Website
  url: https://www.visteon.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.visteon.com/phoenix/
- group: docs
  href: https://artifacts.apis.io/visteon/openapi/_original/visteon-phoenix-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/visteon-phoenix-openapi.yml
- group: docs
  href: https://artifacts.apis.io/visteon/json-schema/visteon-vehicle-data-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/visteon-vehicle-data-schema.json
- group: docs
  href: https://artifacts.apis.io/visteon/json-schema/visteon-audio-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/visteon-audio-schema.json
- group: design
  href: https://artifacts.apis.io/visteon/json-ld/visteon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/visteon-context.jsonld
- group: design
  href: https://artifacts.apis.io/visteon/vocabulary/visteon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/visteon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/visteon/rules/visteon-rules.yml
  title: ''
  type: SpectralRules
  url: rules/visteon-rules.yml
created: '2026-03-24'
description: Visteon Corporation is a global automotive electronics supplier providing innovative cockpit electronics products and connected car solutions to vehicle manufacturers worldwide. The Visteon Phoenix platform offers a JavaScript API for building HTML5-based automotive infotainment applications covering audio control, phone integration, media playback, navigation, screen management, remote UI, and vehicle data access. Phoenix Studio enables third-party app development targeting Visteon's SmartCore and display audio infotainment systems.
examples:
- key_count: 2
  name: Visteon Phoenix Getvehicledata Example
  slug: visteon-phoenix-getVehicleData-example
- key_count: 2
  name: Visteon Phoenix Startnavigation Example
  slug: visteon-phoenix-startNavigation-example
finops:
- has_sources: true
  method: generated
  name: Visteon Finops
  primary_unit: ''
  service_category: Automotive Tier-1
  slug: visteon-finops
  template: false
image: https://www.visteon.com/wp-content/themes/visteon/images/visteon-logo.png
json_schemas:
- name: Visteon Audio Status
  property_count: 5
  slug: visteon-audio
- name: Visteon Vehicle Data
  property_count: 6
  slug: visteon-vehicle-data
json_structures:
- name: Visteon Vehicle Data Structure
  property_count: 0
  slug: visteon-vehicle-data-structure
jsonld:
- class_count: 39
  name: Visteon Context
  property_count: 2
  slug: visteon-context
layout: provider
modified: '2026-05-19'
name: Visteon
nav: Providers
network: true
overview: 'Visteon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Audio API, Media API, Navigation API, and 4 more. Tagged areas include Automotive, Connected Vehicles, Infotainment, IoT, and Fortune 500.


  The Visteon catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Visteon''s developer surface includes authentication and 16 more developer resources.'
plans:
- name: Visteon Plans Pricing
  plan_count: 1
  slug: visteon-plans-pricing
press:
- date: ''
  title: Visteon Launches Flexible Compute Solution with NVIDIA ...
  url: https://www.prnewswire.com/news-releases/visteon-launches-flexible-compute-solution-with-nvidia-ai-to-accelerate-smart-cockpit-and-adas-development-302652616.html
- date: ''
  title: Flexibility meets innovation. Visteon's new AI-ADAS ...
  url: https://www.facebook.com/VisteonCorporation/posts/flexibility-meets-innovation-visteons-new-ai-adas-compute-module-powered-by-nvid/1488985699901215/
- date: ''
  title: Visteon Presents Its Most Comprehensive CES Showcase ...
  url: https://www.prnewswire.com/news-releases/visteon-presents-its-most-comprehensive-ces-showcase-yet-bringing-software-defined-mobility-to-life-302652609.html
- date: ''
  title: How To Scale AI Across Global Manufacturing Operations
  url: https://www.visteon.com/resources-insights/automotive-intellect-blog/automotive-intellect-blog-details/2025/How-To-Scale-AI-Across-Global-Manufacturing-Operations/default.aspx
- date: ''
  title: Technology
  url: https://www.visteon.com/products-technology/technology/default.aspx
random_paper: 16
rate_limits:
- limit_count: 1
  name: Visteon Rate Limits
  slug: visteon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Visteon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: visteon-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Visteon API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 2
    info: 0
    warn: 5
  slug: visteon-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 63.0
    developer_ergonomics: 33.7
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Visteon Authentication
  slug: visteon-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Visteon Domain Security
  slug: visteon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: visteon
tags:
- Automotive
- Connected Vehicles
- Infotainment
- IoT
- Fortune 500
website: https://www.visteon.com
---
