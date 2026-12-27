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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/openoak-org/llms/openoak-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openoak-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/openoak-org/well-known/openoak-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openoak-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/openoak-org/hosts/openoak-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openoak-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/openoak-org/vendors/openoak-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openoak-org-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://account.openoak.org/login
- group: auth
  href: https://artifacts.apis.io/openoak-org/security/openoak-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openoak-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openoak.org/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.openoak.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OpenOak provides a suite of open‑source productivity tools, including a simple task manager (OpenTodo), a structured notes app (OpenOutline), and a board‑based planner (OpenKanban). The company focuses on thoughtful, easy‑to‑use software that feels coherent and calm, aiming to improve the fragmented open‑source tooling landscape.
image: https://www.openoak.org/assets/openoak_bg.webp
layout: provider
modified: '2026-11-19'
name: OpenOak
nav: Providers
network: true
overview: OpenOak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Open Source, Productivity, Task Management, Note Taking, and Project Planning.
random_paper: 2
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenOak Domain Security
  slug: openoak-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openoak-org
tags:
- Open Source
- Productivity
- Task Management
- Note Taking
- Project Planning
website: https://www.openoak.org/
---
