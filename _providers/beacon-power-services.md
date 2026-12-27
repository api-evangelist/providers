---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/beacon-power-services/security/beacon-power-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beacon-power-services-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beaconpowerservices.com/
- group: company
  title: ''
  type: Blog
  url: https://beaconpowerservices.com/en/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beaconpowerservices.com/en/policy
- group: operate
  title: ''
  type: Support
  url: https://beaconpowerservices.com/en/contact
- group: other
  href: https://artifacts.apis.io/beacon-power-services/privacy/beacon-power-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beacon-power-services-privacy-policy.yml
created: '2026-07-17'
description: 'Beacon Power Services (BPS) is an African energy-technology company building software that helps electricity utilities and energy consumers manage the power grid more efficiently. Its platform spans three products: CAIMS, a customer and asset information management system for utility network, survey, installation, and new-service-connection management; Adora, a grid network management solution for commercial operations, network management, and field operations that helps utilities optimize operations and increase profitability; and Xepp, a consumer mobile app for energy consumption monitoring, instant electricity top-up, solar integration, and flexible payments. BPS serves utilities and distribution companies across Africa (clients include ECG and AEDC) and is backed by Partech. This profile currently has no public API or developer surface; it is tracked in the API Evangelist network as a company lead.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beacon-power-services.png
layout: provider
modified: '2026-07-18'
name: Beacon Power Services
nav: Providers
network: true
overview: 'Beacon Power Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Energy & Iot, Energy, Utilities, and Electricity.


  Beacon Power Services'' developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.7
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beacon-power-services/beacon-power-services-2026-07-25T202516.png
security:
- kind: domain-security
  name: Beacon Power Services Domain Security
  slug: beacon-power-services-domain-security
  summary_line: TLSv1.3
slug: beacon-power-services
tags:
- Company
- Industrial, Energy & Iot
- Energy
- Utilities
- Electricity
- Grid Management
- Africa
- Energy Management
- Smart Metering
website: https://beaconpowerservices.com/
---
