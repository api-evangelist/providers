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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/kailash-labs/hosts/kailash-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kailash-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/kailash-labs/vendors/kailash-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kailash-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kailash-labs/security/kailash-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kailash-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kailashlabs.com/
created: '2026-12-17'
description: 'Kailash Labs is a Y Combinator-backed industrial robotics company that deploys robot workstations onto existing manufacturing lines for stations that are hard to staff: assembly, inspection, packing and kitting. Complete stations (arm, gripper, vision, safety) are rolled in beside existing belts, maintained around the clock and offered as a seven-day pilot with no capital expenditure. The company publishes a single marketing site and no public API, developer portal or documentation.'
image: https://www.kailashlabs.com/apple-icon.png
layout: provider
modified: '2026-12-17'
name: Kailash Labs
nav: Providers
network: true
overview: Kailash Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Industrial Automation, Manufacturing, and Robots-as-a-Service.
plans:
- name: Kailash Labs Plans Pricing
  plan_count: 0
  slug: kailash-labs-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Kailash Labs Rate Limits
  slug: kailash-labs-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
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
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kailash Labs Domain Security
  slug: kailash-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: kailash-labs
tags:
- Company
- Robotics
- Industrial Automation
- Manufacturing
- Robots-as-a-Service
- Y Combinator
website: https://www.kailashlabs.com/
---
