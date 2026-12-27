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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/asylon/security/asylon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asylon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asylonrobotics.com/
- group: company
  title: ''
  type: Blog
  url: https://asylonrobotics.com/resources/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asylonrobotics.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AsylonRobotics
- group: other
  href: https://artifacts.apis.io/asylon/privacy/asylon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asylon-privacy-policy.yml
created: '2026-07-17'
description: Asylon Robotics is an American-made robotic security company founded in 2015 and headquartered in Norristown, Pennsylvania, that automates physical perimeter security with autonomous drones, ground robots, software, and AI. Its flagship products include the Guardian automated security drone (the most widely used automated security drone system, with tens of thousands of patrol and alarm-response missions completed), the DroneDog quadruped ground robot built on Boston Dynamics Spot with the Asylon DogHouse charging enclosure and PupPack cellular PTZ payload, and DroneIQ, the Robotic Security Operations Center (RSOC) and software platform that coordinates robotic assets, fixed surveillance, and human operators. DroneIQ exposes an open-architecture integration layer for third-party alarms and sensors (radar, smart fences, Bosch alarm panels, gun-detection computer vision, Genetec), but the company publishes no public developer portal, OpenAPI specification, or SDKs; API and integration
  access is arranged directly with Asylon. Asylon raised a $26M Series B in July 2025 led by Insight Partners.
image: https://asylonrobotics.com/wp-content/uploads/2026/01/DSC04472-Large.jpeg
layout: provider
modified: '2026-07-18'
name: Asylon
nav: Providers
network: true
overview: 'Asylon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Physical Security, Drones, and Autonomous Systems.


  Asylon''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asylon/asylon-2026-07-25T201521.png
security:
- kind: domain-security
  name: Asylon Domain Security
  slug: asylon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: asylon
tags:
- Company
- Robotics
- Physical Security
- Drones
- Autonomous Systems
- Surveillance
- Artificial Intelligence
- Critical Infrastructure
website: https://asylonrobotics.com/
---
