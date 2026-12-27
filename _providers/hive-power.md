---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FLEXO's REST API mid-layer provides programmatic access to energy usage data, economic insights, notifications, and flexibility signals for custom integrations with distributed energy assets. Develope
  name: FLEXO API
  slug: flexo-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.hivepower.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hivepower.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hivepower.tech/
- group: company
  title: ''
  type: Blog
  url: https://www.hivepower.tech/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hivepower.tech/contact
- group: start
  title: ''
  type: Login
  url: https://flexo.hivepower.tech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hivepower
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hivepower.tech/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hivepower.tech/privacy-policy
- group: agent
  href: https://artifacts.apis.io/hive-power/llms/hive-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hive-power-llms.txt
- group: auth
  href: https://artifacts.apis.io/hive-power/security/hive-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hive-power-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hive-power/terms/hive-power-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hive-power-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hive-power/privacy/hive-power-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hive-power-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hive-power/eligibility/hive-power-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hive-power-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hive-power/ai-preferences/hive-power-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hive-power-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hive-power/data-license/hive-power-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hive-power-data-license.yml
created: '2026-07-17'
description: Hive Power SA is a Swiss software company (Manno, Ticino) building FLEXO, a Flexibility Orchestrator that connects distributed energy assets — electric vehicles, stationary batteries, solar systems, and smart appliances — to electricity markets and grid services. FLEXO pairs an AI optimization engine (weather, price, and behavior forecasting) with a REST API mid-layer and end-user/admin interfaces to deliver smart charging (V1G/V2G/V2X), virtual power plant (VPP) aggregation, battery monetization, energy-community management, and local optimization. The platform is hardware-agnostic, integrating EVs, chargers, batteries, and solar/EMS via IoT platforms and manufacturer APIs (Enode, ABB, Huawei, LG, SMA, Easee, ChargePoint) and protocols such as MODBUS, MQTT, and OCPP. Backed by Techstars.
image: https://cdn.prod.website-files.com/61eac581df4db0c02c06da3f/62556e8f97cb954fc40efc05_HP-OGG.png
layout: provider
modified: '2026-07-19'
name: Hive Power
nav: Providers
network: true
overview: 'Hive Power is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Virtual Power Plant, Smart Charging, and Electric Vehicles.


  Hive Power''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 17.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hive-power/hive-power-2026-07-25T221308.png
security:
- kind: domain-security
  name: Hive Power Domain Security
  slug: hive-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hive-power
tags:
- Company
- Energy
- Virtual Power Plant
- Smart Charging
- Electric Vehicles
- Energy Flexibility
- Grid Services
- Battery Storage
- Demand Response
- IoT
website: https://www.hivepower.tech/
---
