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
- description: API for the self‑hosted Commonflame workspace platform. The provider does not expose a public hosted API; the software can be self‑hosted and run its own API locally.
  name: Commonflame API
  slug: commonflame-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/paxai-app/llms/paxai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paxai-app-llms.txt
- group: other
  href: https://artifacts.apis.io/paxai-app/hosts/paxai-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paxai-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/paxai-app/vendors/paxai-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paxai-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paxai-app/security/paxai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paxai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paxai.app/
- group: company
  title: ''
  type: Blog
  url: https://paxai.app/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/madtank/commonflame
created: '2026-11-20'
description: Commonflame is an open-source, self‑hosted workspace that brings people and AI agents together in one shared environment. It enables teams to coordinate tasks, messages, and context across multiple tools, providing features like task management, persistent conversation history, and seamless integration with other services via the MCP. The platform is free, community‑driven, and licensed under Apache 2.0, allowing anyone to run it on their own infrastructure and customize it for collaborative workflows.
layout: provider
modified: '2026-11-20'
name: Commonflame
nav: Providers
network: true
overview: 'Commonflame is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Open Source, Workspace, AI Agents, and Self-Hosted.


  Commonflame''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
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
  name: Commonflame Domain Security
  slug: paxai-app-domain-security
  summary_line: TLSv1.3
slug: paxai-app
tags:
- Collaboration
- Open Source
- Workspace
- AI Agents
- Self-Hosted
website: https://paxai.app/
---
