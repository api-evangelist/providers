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
  href: https://artifacts.apis.io/godela/hosts/godela-hosts.yml
  title: ''
  type: Hosts
  url: hosts/godela-hosts.yml
- group: other
  href: https://artifacts.apis.io/godela/vendors/godela-vendors.yml
  title: ''
  type: Vendors
  url: vendors/godela-vendors.yml
- group: auth
  href: https://artifacts.apis.io/godela/security/godela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godela-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trygodela.ai/
- group: company
  title: ''
  type: Careers
  url: https://www.trygodela.ai/careers
- group: company
  title: ''
  type: Partners
  url: https://www.trygodela.ai/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/godela-ai/
created: '2026-12-16'
description: 'Godela builds what it calls multimodal AGI for the physical world: physics-aware AI foundation models for engineering. Its first model, Godel-1, is an engineering foundation model for designing, simulating and manufacturing hardware (CAD, exploded assemblies, renders), currently open to beta testers; Pretzel-1, a model for robotics, is announced as next. Godela also offers enterprise deployments that integrate its physics models, solvers and data into customer systems, with customization and post-training on customer data. The company is backed by Y Combinator and does not publish a public API or developer documentation.'
image: https://godela.ai/social-preview.png
layout: provider
modified: '2026-12-16'
name: Godela
nav: Providers
network: true
overview: Godela is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Foundation Models, Engineering, and CAD.
plans:
- name: Godela Plans Pricing
  plan_count: 0
  slug: godela-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Godela Rate Limits
  slug: godela-rate-limits
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 17.9
      score: 1.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.33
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
  previous_composite: 2.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Godela Domain Security
  slug: godela-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: godela
tags:
- Company
- Artificial Intelligence
- Foundation Models
- Engineering
- CAD
- Simulation
- Manufacturing
- Robotics
- Physics
website: https://www.trygodela.ai/
---
