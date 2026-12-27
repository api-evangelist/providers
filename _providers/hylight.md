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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hylight/well-known/hylight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hylight-well-known.yml
- group: other
  href: https://artifacts.apis.io/hylight/hosts/hylight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hylight-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.hylight.aero/
- group: auth
  href: https://artifacts.apis.io/hylight/security/hylight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hylight-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://hylight.aero/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://hylight.aero/news
- group: operate
  title: ''
  type: Contact
  url: https://hylight.aero/contact
- group: company
  title: ''
  type: Careers
  url: https://hylight.aero/careers
created: '2026-12-16'
description: HyLight is an aerial-inspection company, backed by Y Combinator, that develops next-generation hydrogen-powered airship drones for large-scale, zero-emission infrastructure inspection. Its drones monitor power lines, pipelines and railways with long autonomy and precision. HyLight does not publish a public developer API, documentation portal or developer program on its website.
image: https://framerusercontent.com/assets/XDutBYcFHjFOQVRC5eqdsbn8Ls.png
layout: provider
modified: '2026-12-16'
name: HyLight
nav: Providers
network: true
overview: HyLight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Aerial Inspection, Infrastructure Inspection, and Hydrogen.
plans:
- name: HyLight Plans Pricing
  plan_count: 0
  slug: hylight-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: HyLight Rate Limits
  slug: hylight-rate-limits
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 13.2
      score: 7.0
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HyLight Domain Security
  slug: hylight-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hylight
tags:
- Company
- Drones
- Aerial Inspection
- Infrastructure Inspection
- Hydrogen
- Energy
- Aerospace
website: https://www.hylight.aero/
---
