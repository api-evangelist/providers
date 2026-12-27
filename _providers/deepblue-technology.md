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
  href: https://artifacts.apis.io/deepblue-technology/hosts/deepblue-technology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepblue-technology-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeepBlueAI
- group: auth
  href: https://artifacts.apis.io/deepblue-technology/security/deepblue-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepblue-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepblueai.com
coverage:
  checked: '2026-11-30'
  detail: The provider's website returns only a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: null
    url: https://deepblueai.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Deepblue Technology (深兰科技) is an artificial intelligence company focused on foundational research and application development. It offers large model AI agents, intelligent robotics, autonomous vehicles, and AI-powered medical models. The firm provides platforms such as Woworker intelligent mobile assistants, DeepBlue-MR-v1 medical large model, and various industry-specific AI agents. Its services span AI research, product development, and enterprise solutions across multiple sectors.
layout: provider
modified: '2026-11-30'
name: Deepblue Technology
nav: Providers
network: true
overview: Deepblue Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Robotics, Healthcare, and Autonomous Vehicles.
random_paper: 7
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deepblue Technology Domain Security
  slug: deepblue-technology-domain-security
  summary_line: TLSv1.3 · HSTS
slug: deepblue-technology
tags:
- Artificial Intelligence
- Machine Learning
- Robotics
- Healthcare
- Autonomous Vehicles
website: https://deepblueai.com
---
