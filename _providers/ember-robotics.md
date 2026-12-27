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
  href: https://artifacts.apis.io/ember-robotics/hosts/ember-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ember-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/ember-robotics/vendors/ember-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ember-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ember-robotics/security/ember-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ember-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emberrobotics.com
- group: company
  title: ''
  type: Blog
  url: https://www.emberrobotics.com/blog
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.emberrobotics.com
- group: start
  title: ''
  type: SignUp
  url: https://www.emberrobotics.com/trial
created: '2026-12-15'
description: Ember Robotics builds fleet observability and operations software for engineering teams running complex hardware systems such as robots. An on-device Ember agent captures logs and telemetry locally, even offline, and replays them after reconnect, so teams can monitor fleet and system status, track software releases and deployment history, coordinate shared hardware, and trace failures across systems, releases and deployments. It targets robotics and autonomy, aerospace and defense, automotive and ADAS, industrial and energy, and semiconductor equipment teams, with SSO, audit logs, role-based access and per-device authentication. Backed by Y Combinator and a member of the NVIDIA Inception Program.
image: https://www.emberrobotics.com/logo_assets/EmberRoboticsTextAndLogoOrangeOnTransparent.png
layout: provider
modified: '2026-12-15'
name: Ember Robotics
nav: Providers
network: true
overview: 'Ember Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Observability, Fleet Management, and Telemetry.


  Ember Robotics'' developer surface includes engineering blog, sandbox, signup flow, and 4 more developer resources.'
plans:
- name: Ember Robotics Plans Pricing
  plan_count: 0
  slug: ember-robotics-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Ember Robotics Rate Limits
  slug: ember-robotics-rate-limits
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ember Robotics Domain Security
  slug: ember-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ember-robotics
tags:
- Company
- Robotics
- Observability
- Fleet Management
- Telemetry
- Hardware
- Debugging
- DevOps
website: https://www.emberrobotics.com
---
