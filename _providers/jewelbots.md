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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/jewelbots/security/jewelbots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jewelbots-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jewelbots/well-known/jewelbots-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jewelbots-well-known.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Jewelbots
- group: company
  title: ''
  type: Website
  url: https://jewelbots.com
created: '2026-07-17'
description: 'Jewelbots makes smart, codable friendship bracelets designed to teach kids (primarily tween girls) to code. The wearable is an Arduino-compatible, Bluetooth Low Energy device built on a Nordic nRF chipset that friends can program with an Arduino IDE library and firmware, with a companion iOS/Android app for pairing and messaging. The project is largely open source: the Jewelbots GitHub organization publishes the Arduino library, firmware, companion app, and hardware/toolchain repositories. Jewelbots was a 500 Global (500 Startups) portfolio company; jewelbots.com now runs as a Shopify storefront. It is a hardware/firmware and education company rather than a web API provider, and exposes no first-party public HTTP/OpenAPI API.'
image: https://avatars.githubusercontent.com/u/6186553?v=4
layout: provider
modified: '2026-07-19'
name: Jewelbots
nav: Providers
network: true
overview: Jewelbots is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, Hardware, IoT, and Bluetooth.
random_paper: 15
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 18.4
      score: 6.7
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jewelbots/jewelbots-2026-08-07T171003.png
security:
- kind: domain-security
  name: Jewelbots Domain Security
  slug: jewelbots-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jewelbots
tags:
- Company
- Wearables
- Hardware
- IoT
- Bluetooth
- Arduino
- Firmware
- Education
- Open Source
website: https://jewelbots.com
---
