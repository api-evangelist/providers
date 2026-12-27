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
- description: Bwsensing provides sensor data integration APIs, but no machine‑readable contract was discovered.
  name: Bwsensing API
  slug: bwsensing-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bwsensing/hosts/bwsensing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bwsensing-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bwsensing/security/bwsensing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bwsensing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bwsensing.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bwsensing.com/download.html
- group: operate
  title: ''
  type: Support
  url: https://www.bwsensing.com/faq.html
- group: company
  title: ''
  type: About
  url: https://www.bwsensing.com/aboutus.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bwsensing.com/privacy-policy.html
- group: other
  href: https://artifacts.apis.io/bwsensing/privacy/bwsensing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bwsensing-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec was found on any host.
  evidence:
  - status: 200
    url: https://www.bwsensing.com/download.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Bwsensing designs and manufactures high‑precision inertial measurement sensors, inclinometers, IMUs, and related solutions for industries such as construction, energy, transportation, and medical devices. Their products enable accurate orientation, motion tracking, and structural health monitoring, supporting smart infrastructure and autonomous systems. The company emphasizes advanced sensor technology, robust data analytics, and integration with IoT platforms to deliver reliable, real‑time insights for critical applications.
layout: provider
modified: '2026-10-06'
name: Bwsensing
nav: Providers
network: true
overview: 'Bwsensing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sensor, Inertial Measurement, IoT, Industrial, and Construction.


  Bwsensing''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/bwsensing/bwsensing-2026-11-03T122851.png
security:
- kind: domain-security
  name: Bwsensing Domain Security
  slug: bwsensing-domain-security
  summary_line: TLSv1.2 · DMARC
slug: bwsensing
tags:
- Sensor
- Inertial Measurement
- IoT
- Industrial
- Construction
website: https://www.bwsensing.com
---
