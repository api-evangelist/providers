---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/red-barn-robotics/well-known/red-barn-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-barn-robotics-well-known.yml
- group: other
  href: https://artifacts.apis.io/red-barn-robotics/hosts/red-barn-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/red-barn-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/red-barn-robotics/vendors/red-barn-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/red-barn-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/red-barn-robotics/security/red-barn-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-barn-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redbarnrobotics.com
- group: operate
  title: ''
  type: Contact
  url: https://www.redbarnrobotics.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/red-barn-robotics
- group: other
  title: ''
  type: X
  url: https://x.com/RedBarnRobotics
coverage:
  checked: '2026-12-23'
  detail: Red Barn Robotics sells an autonomous intra-row weeding service run by its Field Hand robot, and www.redbarnrobotics.com offers only a Contact Sales form with no docs, API host, llms.txt, sitemap or developer program (api.redbarnrobotics.com does not resolve).
  evidence:
  - status: 200
    url: https://www.redbarnrobotics.com
  - status: 200
    url: https://www.redbarnrobotics.com/contact-us
  - status: 404
    url: https://www.redbarnrobotics.com/llms.txt
  - status: 404
    url: https://www.redbarnrobotics.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Red Barn Robotics is a Seattle-based Y Combinator (Winter 2025) agricultural robotics company that builds the Field Hand, an autonomous intra-row weeding robot, and sells it as a weeding service: it maps a farm''s fields, builds a custom weeding plan by crop type, bed configuration and growth cycle, and runs the robots through the season so farmers can cut hand-weeding labor costs. It publishes no public API, SDK or developer program.'
layout: provider
modified: '2026-12-23'
name: Red Barn Robotics
nav: Providers
network: true
overview: Red Barn Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Robotics, AgTech, and Autonomous Vehicles.
plans:
- name: Red Barn Robotics Plans Pricing
  plan_count: 0
  slug: red-barn-robotics-plans-pricing
random_paper: 13
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Red Barn Robotics Domain Security
  slug: red-barn-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: red-barn-robotics
tags:
- Company
- Agriculture
- Robotics
- AgTech
- Autonomous Vehicles
- Weed Control
website: https://www.redbarnrobotics.com
---
