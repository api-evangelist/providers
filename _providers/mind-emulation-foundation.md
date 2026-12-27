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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/mind-emulation-foundation/hosts/mind-emulation-foundation-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mind-emulation-foundation-hosts.yml
- group: other
  href: https://artifacts.apis.io/mind-emulation-foundation/vendors/mind-emulation-foundation-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mind-emulation-foundation-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mind-emulation-foundation/security/mind-emulation-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mind-emulation-foundation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindemulation.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mindemulation.org/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Mind Emulation Foundation is a nonprofit organization dedicated to accelerating scientific research toward human mind emulation. It funds and conducts studies on connectomics, brain scanning, and digital replication of mental processes, aiming to preserve individual consciousness beyond biological death. The foundation promotes open collaboration, public education, and ethical considerations in the emerging field of mind emulation.
image: http://static1.squarespace.com/static/58be00c33e00be1c14ac7299/t/5a9f5cdfc830252adbbbdb0a/1520393439678/Mind-Emulation-Foundation-logo.png?format=1500w
layout: provider
modified: '2026-12-21'
name: Mind Emulation Foundation
nav: Providers
network: true
overview: Mind Emulation Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Neuroscience, Connectomics, Brain, and Research.
random_paper: 7
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 7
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
    mcp: unknown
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
  name: Mind Emulation Foundation Domain Security
  slug: mind-emulation-foundation-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mind-emulation-foundation
tags:
- Non-Profit
- Neuroscience
- Connectomics
- Brain
- Research
website: https://mindemulation.org/
---
