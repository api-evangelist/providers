---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/open-actuation/plans/open-actuation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-actuation-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/open-actuation/llms/open-actuation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-actuation-llms.txt
- group: other
  href: https://artifacts.apis.io/open-actuation/hosts/open-actuation-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/open-actuation-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-actuation/vendors/open-actuation-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/open-actuation-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://openactuation.com
- group: auth
  href: https://artifacts.apis.io/open-actuation/security/open-actuation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-actuation-domain-security.yml
- group: operate
  title: ''
  type: Contact
  url: https://openactuation.com/contact
- group: company
  title: ''
  type: Careers
  url: https://openactuation.com/careers
- group: commercial
  title: ''
  type: Pricing
  url: https://openactuation.com/robot-dyno
coverage:
  checked: '2026-12-23'
  detail: Open Actuation is a Los Angeles motor and actuator manufacturer whose five-page site (home, Robot Dyno, configurator, careers, contact, all listed in its llms.txt and sitemap) carries no developer docs, API host or SDK; api.openactuation.com does not resolve and its forms post to Formspree.
  evidence:
  - status: 200
    url: https://openactuation.com
  - status: 200
    url: https://openactuation.com/llms.txt
  - status: 200
    url: https://openactuation.com/sitemap.xml
  - status: 200
    url: https://openactuation.com/robot-dyno
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Open Actuation designs and manufactures custom electric motors and actuators for robotics and drone companies at its factory in Gardena (Los Angeles), California, including custom drone motors, frameless motors and in-development rotary actuators specified through an online actuator configurator. It also builds Robot Dyno, a dynamometer for robotic actuators with modular hardware and open-source software, and runs the USA Drone Motors and Pendulum Robotics brands. It is backed by Y Combinator and publishes no public API.
image: https://www.openactuation.com/assets/og-image.jpg
layout: provider
modified: '2026-12-23'
name: Open Actuation
nav: Providers
network: true
overview: 'Open Actuation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Drones, Electric Motors, and Actuators.


  Open Actuation''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Open Actuation Plans Pricing
  plan_count: 1
  slug: open-actuation-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Open Actuation Rate Limits
  slug: open-actuation-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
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
  name: Open Actuation Domain Security
  slug: open-actuation-domain-security
  summary_line: TLSv1.3 · HSTS
slug: open-actuation
tags:
- Company
- Robotics
- Drones
- Electric Motors
- Actuators
- Manufacturing
- Hardware
website: https://openactuation.com
---
