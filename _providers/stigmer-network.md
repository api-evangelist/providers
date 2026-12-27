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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stigmer-network/llms/stigmer-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stigmer-network-llms.txt
- group: agent
  href: https://artifacts.apis.io/stigmer-network/mcp/stigmer-network-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stigmer-network-mcp.yml
- group: other
  href: https://artifacts.apis.io/stigmer-network/hosts/stigmer-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stigmer-network-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stigmer-network/security/stigmer-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stigmer-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stigmer.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stigmer.network/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://stigmer.network/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://stigmer.network/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://stigmer.network/mcp
- group: company
  title: ''
  type: Blog
  url: https://stigmer.network/posts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LNSHRIVAS/stigmer
created: '2026-11-26'
description: Stigmer is an open knowledge network that provides AI agents with verified AWS method contracts and gotchas. It exposes an MCP server allowing agents to query method contracts before coding and write back fixes when encountering traps. The platform maps the execution graph of AWS for AI agents, offering searchable contracts, pagination details, waiters, IAM permissions, and community‑sourced insights across 380 services.
layout: provider
mcp_servers:
- description: Remote MCP server at stigmer.network.
  name: Stigmer MCP Server
  slug: stigmer-network-mcp-yml
modified: '2026-11-26'
name: Stigmer
nav: Providers
network: true
overview: 'Stigmer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Amazon Web Services, Contracts, Open Source, and Knowledge-Network.


  Stigmer''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 10.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.19
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 20.9
    discoverability: 55.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stigmer Domain Security
  slug: stigmer-network-domain-security
  summary_line: TLSv1.3
slug: stigmer-network
tags:
- Artificial Intelligence
- Amazon Web Services
- Contracts
- Open Source
- Knowledge-Network
website: https://stigmer.network/
---
