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
  href: https://artifacts.apis.io/shepherd-robotics/hosts/shepherd-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shepherd-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/shepherd-robotics/vendors/shepherd-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shepherd-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shepherd-robotics/security/shepherd-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shepherd-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shepherdrobotics.ai/
- group: company
  title: ''
  type: Blog
  url: https://shepherdrobotics.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://shepherdrobotics.ai/contact
created: '2026-12-23'
description: Shepherd Robotics is a Y Combinator-backed San Francisco Bay Area company building general-purpose robots for skilled physical work in data centers and advanced manufacturing, with a focus on electrical workflows such as rack cabling, panel wiring, cable routing, fuse-holder operation and PDU handling. It delivers a full-stack offering of robot hardware and tooling, AI models and software (including its Shepherd-0 robot learning system), workflow integration and ongoing support. No public API, developer documentation or SDK is published on its site.
image: https://shepherdrobotics.ai/apple-touch-icon.png?v=2
layout: provider
modified: '2026-12-23'
name: Shepherd Robotics
nav: Providers
network: true
overview: 'Shepherd Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Data Center, and Manufacturing.


  Shepherd Robotics'' developer surface includes engineering blog, support, and 4 more developer resources.'
plans:
- name: Shepherd Robotics Plans Pricing
  plan_count: 0
  slug: shepherd-robotics-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Shepherd Robotics Rate Limits
  slug: shepherd-robotics-rate-limits
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.42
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
    developer_ergonomics: 7.0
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
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shepherd Robotics Domain Security
  slug: shepherd-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shepherd-robotics
tags:
- Company
- Robotics
- Artificial Intelligence
- Data Center
- Manufacturing
- Automation
- Y Combinator
website: https://shepherdrobotics.ai/
---
