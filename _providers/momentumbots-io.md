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
- group: agent
  href: https://artifacts.apis.io/momentumbots-io/llms/momentumbots-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momentumbots-io-llms.txt
- group: other
  href: https://artifacts.apis.io/momentumbots-io/hosts/momentumbots-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/momentumbots-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/momentumbots-io/vendors/momentumbots-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/momentumbots-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/momentumbots-io/security/momentumbots-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momentumbots-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://momentumbots.io
coverage:
  checked: '2026-12-22'
  detail: The homepage returns a JavaScript shell with no machine-readable documentation.
  evidence:
  - status: 200
    url: https://momentumbots.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: Momentum provides a data flywheel for robotics, enabling teams to curate, train, evaluate, deploy, and monitor robot AI models. Their platform builds on a learned world model to accelerate testing and shipping of robots, offering tools for data management, model evaluation, and continuous deployment, aimed at improving robotics development efficiency and safety.
layout: provider
modified: '2026-12-22'
name: Momentum
nav: Providers
network: true
overview: Momentum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 23
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  provenance:
    mcp: derived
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
  name: Momentum Domain Security
  slug: momentumbots-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: momentumbots-io
tags:
- Company
website: https://momentumbots.io
---
