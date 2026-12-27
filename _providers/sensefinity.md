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
- group: company
  title: ''
  type: Blog
  url: https://www.sensefinity.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sensefinity.com/blog?format=rss
- group: company
  title: ''
  type: Website
  url: https://sensefinity.com/
- group: company
  title: ''
  type: Blog
  url: https://sensefinity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://sensefinity.com/support-request
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sensefinity.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://uiadmin.sensefinity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sensefinity
- group: auth
  href: https://artifacts.apis.io/sensefinity/security/sensefinity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensefinity-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sensefinity/privacy/sensefinity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensefinity-privacy-policy.yml
created: '2026-07-17'
description: Sensefinity is a supply-chain IoT company ("The IoT Transformation Company") delivering real-time tracking, monitoring, and analytics for global cargo and logistics operations. Its platform combines GPS/NB-IoT tracking devices for maritime containers, pallets, and vehicles with temperature and condition (cold-chain) sensors, indoor location tracking, a cloud analytics and machine learning layer, and digital product passport / blockchain integrations. The operational platform is delivered as a hosted web application (uiadmin.sensefinity.com) and mobile asset-management apps, serving enterprise customers across food, pharma, automotive, and manufacturing supply chains. No public developer portal, OpenAPI specification, or SDK surface is published as of this profile; a private API host (api.sensefinity.com) backs the platform.
image: https://sensefinity.com/media/logos/sensefinity_iot-small.png
layout: provider
modified: '2026-10-06'
name: Sensefinity
nav: Providers
network: true
overview: 'Sensefinity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Supply Chain, Logistics, and Cold Chain.


  Sensefinity''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensefinity/sensefinity-2026-09-02T154853.png
security:
- kind: domain-security
  name: Sensefinity Domain Security
  slug: sensefinity-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sensefinity
tags:
- Company
- IoT
- Supply Chain
- Logistics
- Cold Chain
- Asset Tracking
- Sensors
- Cargo
website: https://sensefinity.com/
---
