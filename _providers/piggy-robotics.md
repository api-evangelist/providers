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
  href: https://artifacts.apis.io/piggy-robotics/hosts/piggy-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/piggy-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/piggy-robotics/vendors/piggy-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/piggy-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/piggy-robotics/security/piggy-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piggy-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piggyrobotics.com
coverage:
  checked: '2026-12-23'
  detail: piggyrobotics.com renders only a one-line "humanoid robots for the home" page with a founders@ email, /docs, /robots.txt and /llms.txt all 404, and app.piggyrobotics.com is a Google/email sign-in page for an internal LeRobot dataset viewer rather than a public API.
  evidence:
  - status: 200
    url: https://piggyrobotics.com
  - status: 404
    url: https://piggyrobotics.com/docs
  - status: 404
    url: https://piggyrobotics.com/llms.txt
  - status: 200
    url: https://app.piggyrobotics.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Piggy Robotics is a London-based Y Combinator (Fall 2025) startup building low-cost humanoid robots for household chores. Instead of electric motors its robots use artificial muscles - braided-fibre tubes driven by a single pump - a design intended for mass production at consumer prices. The company publishes no public API or developer program; its web presence is a one-page site and a sign-in-gated internal dataset viewer.
layout: provider
modified: '2026-12-23'
name: Piggy Robotics
nav: Providers
network: true
overview: Piggy Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Home Automation, and Smart Home Assistants.
plans:
- name: Piggy Robotics Plans Pricing
  plan_count: 0
  slug: piggy-robotics-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Piggy Robotics Rate Limits
  slug: piggy-robotics-rate-limits
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.66
  coverage:
    artifact_dirs: 8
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
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Piggy Robotics Domain Security
  slug: piggy-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: piggy-robotics
tags:
- Company
- Robotics
- Humanoid Robots
- Home Automation
- Smart Home Assistants
- Artificial Intelligence
website: https://piggyrobotics.com
---
