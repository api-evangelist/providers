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
  href: https://artifacts.apis.io/nuum-robotics/hosts/nuum-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nuum-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuum-robotics/vendors/nuum-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nuum-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nuum-robotics/security/nuum-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuum-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuumrobotics.com/
created: '2026-12-23'
description: Nuum Robotics builds snake-like robots that can navigate deep inside complex machinery, reaching areas that humans and rigid robots cannot, to support inspection and maintenance work inside machines. The Y Combinator-backed startup was founded in 2026 and is based in Waterloo, Canada, and lists robotics, energy, aerospace and automation as its focus areas. Its website is a single landing page with a founders contact address and publishes no developer portal, documentation or public API.
image: https://nuumrobotics.com/nuum-mark.png
layout: provider
modified: '2026-12-23'
name: Nuum Robotics
nav: Providers
network: true
overview: Nuum Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Snake Robots, Industrial Inspection, and Maintenance.
plans:
- name: Nuum Robotics Plans Pricing
  plan_count: 0
  slug: nuum-robotics-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Nuum Robotics Rate Limits
  slug: nuum-robotics-rate-limits
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nuum Robotics Domain Security
  slug: nuum-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nuum-robotics
tags:
- Company
- Robotics
- Snake Robots
- Industrial Inspection
- Maintenance
- Energy
- Aerospace
- Automation
website: https://nuumrobotics.com/
---
