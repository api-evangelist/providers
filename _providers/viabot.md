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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/viabot/hosts/viabot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viabot-hosts.yml
- group: auth
  href: https://artifacts.apis.io/viabot/security/viabot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viabot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viabot.com/
- group: start
  title: ''
  type: Login
  url: https://www.myviabot.com/
created: '2026-12-24'
description: Viabot is a California robotics company that builds Viabot One, an autonomous outdoor sweeping robot for facilities such as parking lots and commercial properties. The robot self-launches on a schedule, sweeps fine dust, gravel, leaves, litter and other debris, self-empties, recharges and reports back with no operator required, and customers manage their properties through the Viabot client portal. The company has raised a Series A led by Walden International with participation from Baseline Ventures. No public developer API or API documentation is published on its site.
image: https://framerusercontent.com/images/EykanZIKZaDD3Ep3qMwyyZzl8eM.jpg
layout: provider
modified: '2026-12-24'
name: ViaBot
nav: Providers
network: true
overview: ViaBot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous Robots, Facility Maintenance, and Outdoor Cleaning.
plans:
- name: ViaBot Plans Pricing
  plan_count: 0
  slug: viabot-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ViaBot Domain Security
  slug: viabot-domain-security
  summary_line: TLSv1.3 · HSTS
slug: viabot
tags:
- Company
- Robotics
- Autonomous Robots
- Facility Maintenance
- Outdoor Cleaning
- Street Sweeping
- Hardware
website: https://viabot.com/
---
