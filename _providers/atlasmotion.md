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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/atlasmotion/security/atlasmotion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlasmotion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlasmotion.com
- group: operate
  title: ''
  type: Support
  url: https://atlasmotion.com/contact
- group: other
  title: ''
  type: X
  url: https://x.com/atlasmotion
created: '2026-07-17'
description: Atlas Motion Systems (atlasmotion.com) designs and builds brushless DC (BLDC) motors and actuators for defense and robotics applications, engineered around a customer's specific program and manufactured at scale. The public web presence is a single-page marketing site (hero plus a contact page); it is a hardware company that does not publish a developer portal, public API, SDKs, documentation, or well-known discovery surface. This profile was seeded as a Homebrew-portfolio lead and enriched with verifiable identity and live domain-security probe data only. Enrichment found no API surface to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atlasmotion.png
layout: provider
modified: '2026-07-18'
name: Atlas Motion Systems
nav: Providers
network: true
overview: 'Atlas Motion Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Hardware, Motors, and Actuators.


  Atlas Motion Systems'' developer surface includes support and 3 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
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
screenshot: https://apis.io/screenshots/atlasmotion/atlasmotion-2026-07-25T201545.png
security:
- kind: domain-security
  name: Atlas Motion Systems Domain Security
  slug: atlasmotion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atlasmotion
tags:
- Company
- Robotics
- Hardware
- Motors
- Actuators
- BLDC
- Defense
- Manufacturing
website: https://atlasmotion.com
---
