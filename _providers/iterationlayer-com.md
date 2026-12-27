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
    agent_skills: partial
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/iterationlayer-com/hosts/iterationlayer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iterationlayer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iterationlayer-com/vendors/iterationlayer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iterationlayer-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/iterationlayer-com/packages/iterationlayer-com-packages.yml
  title: ''
  type: SDKs
  url: packages/iterationlayer-com-packages.yml
- group: build
  href: https://artifacts.apis.io/iterationlayer-com/packages/iterationlayer-com-packages.yml
  title: ''
  type: Packages
  url: packages/iterationlayer-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iterationlayer
- group: auth
  href: https://artifacts.apis.io/iterationlayer-com/security/iterationlayer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iterationlayer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iterationlayer.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/iterationlayer/skills
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://iterationlayer.com/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: Iteration Layer was a European AI worker infrastructure that has been wound down and rebranded into Task Machine. The company now offers Task Machine, an AI‑powered platform for automating recurring work, managing tasks, and generating reports. It provides guides, pricing, documentation, and a developer portal for building AI‑driven workflows.
layout: provider
modified: '2026-11-12'
name: Iteration Layer
nav: Providers
network: true
overview: Iteration Layer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Task Management, Platform, and Software-as-a-Service.
random_paper: 0
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 13.3
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iterationlayer-com/iterationlayer-com-2026-12-08T221419.png
security:
- kind: domain-security
  name: Iteration Layer Domain Security
  slug: iterationlayer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iterationlayer-com
tags:
- Artificial Intelligence
- Automation
- Task Management
- Platform
- Software-as-a-Service
website: https://iterationlayer.com/
---
