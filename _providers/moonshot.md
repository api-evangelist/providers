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
- description: API reference for Moonshot wearable device platform.
  name: Moonshot API
  slug: moonshot-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/moonshot/hosts/moonshot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moonshot-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonshot/vendors/moonshot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moonshot-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonshot.computer/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.moonshot.computer/
- group: auth
  href: https://artifacts.apis.io/moonshot/security/moonshot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonshot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonshot.computer/
created: '2026-12-22'
description: Moonshot develops Luna, a wearable steel moon computer that taps the wearer’s chest to deliver notifications. The device, shaped like a 27 mm moon, combines jewelry aesthetics with haptic alerts, targeting tech‑savvy consumers seeking discreet, stylish wearables. It is sold for $399 for the first 300 units, with engraving options.
image: https://luna.moonshot.computer/assets/ks/hero.jpg
layout: provider
modified: '2026-12-22'
name: Moonshot
nav: Providers
network: true
overview: 'Moonshot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wearables, Hardware, Notification, IoT, and Consumer.


  Moonshot''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moonshot Domain Security
  slug: moonshot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moonshot
tags:
- Wearables
- Hardware
- Notification
- IoT
- Consumer
website: https://moonshot.computer/
---
