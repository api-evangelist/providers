---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The MCP server the Fulminate knowledge client runs on the user's own computer (streamable HTTP on loopback) to give every agent query, traversal, search, mutation, reasoning, planning and code-structu
  name: Fulminate Knowledge MCP Server
  slug: fulminate-knowledge-mcp-server
- description: 'The knowledge.v1 CollectorService gRPC contract served by the knowledge client on its loopback listener: a custom collector registers a graph, then sends a collection with BeginCollect, SendRows and F'
  name: Fulminate Knowledge Collector Service
  slug: fulminate-knowledge-collector-service
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/fulminate-io/plans/fulminate-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fulminate-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/fulminate-io/cli/fulminate-io-cli.yml
  title: ''
  type: CLI
  url: cli/fulminate-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/fulminate-io/authentication/fulminate-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fulminate-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fulminate-io/lifecycle/fulminate-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fulminate-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fulminate-io/conformance/fulminate-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fulminate-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fulminate-io/llms/fulminate-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fulminate-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fulminate-io/mcp/fulminate-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fulminate-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fulminate-io/well-known/fulminate-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fulminate-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fulminate-io/hosts/fulminate-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fulminate-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fulminate-io/integrations/fulminate-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fulminate-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fulminate-io/vendors/fulminate-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fulminate-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fulminate-io/packages/fulminate-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fulminate-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fulminate-io/packages/fulminate-io-packages.yml
  title: ''
  type: Packages
  url: packages/fulminate-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fulminate-io/security/fulminate-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fulminate-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fulminate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fulminate.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fulminate.io/docs/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://fulminate.io/docs/install
- group: company
  title: ''
  type: Blog
  url: https://fulminate.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fulminate.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fulminate.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fulminate.io/terms
- group: auth
  title: ''
  type: Security
  url: https://fulminate.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fulminate-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fulminate.io/privacy
created: '2026-12-25'
description: Fulminate makes Fulminate Desktop, an "Agent Development Environment" that coordinates coding agents (Claude Code, Codex, Antigravity, ACP agents and API models) across projects, machines and teammates, with approvals before tools run. Its knowledge client keeps a persistent memory graph of code, decisions and reasoning on the user's computer and serves it to agents as a local MCP server; a collector gRPC service lets custom collectors write graphs. The Desktop is free locally; Fulminate Cloud adds paid per-seat shared projects, sync and cloud machines.
image: https://fulminate.io/share-card.png
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 23 tools listed.
  name: Fulminate knowledge MCP server
  slug: io-github-fulminate-io-knowledge-mcp
modified: '2026-12-25'
name: Fulminate
nav: Providers
network: true
overview: 'Fulminate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Coding Agents, Developer Tools, MCP, and Knowledge Graph.


  Fulminate''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Fulminate Plans Pricing
  plan_count: 4
  slug: fulminate-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Fulminate Rate Limits
  slug: fulminate-io-rate-limits
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 40.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.47
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 58.1
    discoverability: 71.7
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fulminate Authentication
  slug: fulminate-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Fulminate Domain Security
  slug: fulminate-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fulminate-io
tags:
- AI Agents
- Coding Agents
- Developer Tools
- MCP
- Knowledge Graph
- Agent Orchestration
- gRPC
website: https://fulminate.io/
---
