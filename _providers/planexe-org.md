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
api_count: 1
apis:
- description: PlanExe provides an open-source planning engine with AI assistance. Documentation is available at the developer portal.
  name: PlanExe API
  slug: planexe-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/planexe-org/hosts/planexe-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/planexe-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/planexe-org/vendors/planexe-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/planexe-org-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.planexe.org/getting_started/
- group: auth
  href: https://artifacts.apis.io/planexe-org/security/planexe-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planexe-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planexe.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.planexe.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlanExeOrg
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/RXQmnxsqAA
coverage:
  checked: '2026-11-21'
  detail: Documentation is publicly available but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://docs.planexe.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PlanExe is an open-source agentic planning engine that helps users generate detailed project plans using AI assistance. It provides tools to create, customize, and execute plans for various scenarios, from business initiatives to technical deployments. The platform integrates with Claude Code and offers example plans, documentation, and community support through Discord and GitHub. PlanExe aims to streamline complex planning processes with AI-driven insights and collaborative features.
layout: provider
modified: '2026-11-21'
name: PlanExe
nav: Providers
network: true
overview: 'PlanExe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Planning, Open Source, AI Agents, and Automation.


  PlanExe''s developer surface includes getting-started guide, documentation, and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlanExe Domain Security
  slug: planexe-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: planexe-org
tags:
- Artificial Intelligence
- Planning
- Open Source
- AI Agents
- Automation
- Company
website: https://planexe.org/
---
