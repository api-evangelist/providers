---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/rodeo-robotics/hosts/rodeo-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rodeo-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/rodeo-robotics/vendors/rodeo-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rodeo-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rodeo-robotics/security/rodeo-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rodeo-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rodeorobotics.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rodeo-robotics/
- group: start
  title: ''
  type: SignUp
  url: https://www.rodeorobotics.com/waitlist
coverage:
  checked: '2026-12-23'
  detail: Rodeo Robotics is a pre-launch YC F26 vehicle-maintenance robotics startup whose site is a homepage and a "Reserve a robot" waitlist form; it links no docs, API reference or GitHub org, /docs and /llms.txt return 404, and api./docs.rodeorobotics.com do not resolve.
  evidence:
  - status: 200
    url: https://www.rodeorobotics.com/
  - status: 200
    url: https://www.rodeorobotics.com/waitlist
  - status: 404
    url: https://www.rodeorobotics.com/docs
  - status: 404
    url: https://www.rodeorobotics.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rodeo Robotics (Rodeo) is a San Francisco robotics company, Y Combinator Fall 2026, building a robotic maintenance system for vehicle fleets and auto shops. Its robots perform routine inspections, diagnostics and service such as oil and tire changes on rental cars, delivery vans, trucks, buses and municipal vehicles, with a maintenance-intelligence layer that escalates to human technicians and shop software integrations that receive and report on work orders. It is pre-launch, taking robot reservations through a waitlist, and publishes no public API or developer program.
image: https://www.rodeorobotics.com/opengraph-image?758af79baaa05362
layout: provider
modified: '2026-12-23'
name: Rodeo Robotics
nav: Providers
network: true
overview: 'Rodeo Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automotive, Fleet Maintenance, and Artificial Intelligence.


  Rodeo Robotics'' developer surface includes signup flow and 5 more developer resources.'
plans:
- name: Rodeo Robotics Plans Pricing
  plan_count: 0
  slug: rodeo-robotics-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Rodeo Robotics Rate Limits
  slug: rodeo-robotics-rate-limits
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 8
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rodeo Robotics Domain Security
  slug: rodeo-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rodeo-robotics
tags:
- Company
- Robotics
- Automotive
- Fleet Maintenance
- Artificial Intelligence
- Hardtech
website: https://www.rodeorobotics.com/
---
