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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/machenta/llms/machenta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machenta-llms.txt
- group: other
  href: https://artifacts.apis.io/machenta/hosts/machenta-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/machenta-hosts.yml
- group: other
  href: https://artifacts.apis.io/machenta/vendors/machenta-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/machenta-vendors.yml
- group: auth
  href: https://artifacts.apis.io/machenta/security/machenta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machenta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://machenta.com/
- group: company
  title: ''
  type: Blog
  url: https://machenta.com/blog
- group: other
  title: ''
  type: Leadership
  url: https://machenta.com/team
- group: other
  title: ''
  type: Vision
  url: https://machenta.com/vision
- group: operate
  title: ''
  type: Contact
  url: https://machenta.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machenta.com/privacy
created: '2026-12-23'
description: 'Machenta (Machenta Ltd, registered in England and Wales, London) is a frontier AI company building a robot foundation model for "Instant Robot Learning": a robot learns a new physical task from one demonstration with no further training, using a model pre-trained entirely in simulation and scaled through compute. The founders came out of one-shot robot learning research at Imperial College. The company is backed by Union Square Ventures and Creandum, and offers an early-access registration for its model. It publishes no public API, developer portal or documentation.'
image: https://machenta.com/icon-512.png
layout: provider
modified: '2026-12-23'
name: Machenta
nav: Providers
network: true
overview: 'Machenta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Foundation Models, and Robot Learning.


  Machenta''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Machenta Plans Pricing
  plan_count: 0
  slug: machenta-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Machenta Rate Limits
  slug: machenta-rate-limits
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Machenta Domain Security
  slug: machenta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: machenta
tags:
- Company
- Artificial Intelligence
- Robotics
- Foundation Models
- Robot Learning
- Simulation
website: https://machenta.com/
---
