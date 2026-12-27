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
  href: https://artifacts.apis.io/antropi-robotics/hosts/antropi-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antropi-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/antropi-robotics/vendors/antropi-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/antropi-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/antropi-robotics/security/antropi-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antropi-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.antropi.world/
- group: other
  title: ''
  type: Manifesto
  url: https://www.antropi.world/manifesto
- group: other
  title: ''
  type: Quote
  url: https://www.antropi.world/quote
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/antropi-robotics
- group: company
  title: ''
  type: Twitter
  url: https://x.com/antropirobotics
created: '2026-12-09'
description: 'Antropi Robotics is a Y Combinator-backed autonomous manufacturing company that aims to let teams build hardware at software speed: a customer sends a CAD file (e.g. a STEP part) and an autonomous, lights-off factory machines and sends back the part, from first prototype to full production. It is starting with factories in America, targeting parts for satellites, drones, phones and jet engines, and takes requests through an online quote flow (details, CAD upload, part configuration).'
image: https://www.antropi.world/favicon.ico
layout: provider
modified: '2026-12-09'
name: Antropi Robotics
nav: Providers
network: true
overview: Antropi Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Manufacturing, Autonomous Manufacturing, and Hardware.
plans:
- name: Antropi Robotics Plans Pricing
  plan_count: 0
  slug: antropi-robotics-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Antropi Robotics Rate Limits
  slug: antropi-robotics-rate-limits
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Antropi Robotics Domain Security
  slug: antropi-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: antropi-robotics
tags:
- Company
- Robotics
- Manufacturing
- Autonomous Manufacturing
- Hardware
- CNC Machining
- Prototyping
- Y Combinator
website: https://www.antropi.world/
---
