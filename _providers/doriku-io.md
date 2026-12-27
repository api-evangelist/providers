---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server (io.doriku/task-manager) exposing verb-shaped tools for tasks, agents, memory, context, decisions, projects, workspaces, workflows, automation, governance (locks, cos
  name: Doriku MCP Server
  slug: doriku-mcp-server
- description: 'REST API behind the Doriku console and CLI for workflows and workflow runs, file-lock policies and workspace cost caps, served under /api/v1 with Bearer drk_live_ API keys. The provider states a core '
  name: Doriku REST API
  slug: doriku-rest-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/doriku-io/rate-limits/doriku-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doriku-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doriku-io/plans/doriku-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doriku-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doriku-io/changelog/doriku-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/doriku-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/doriku-io/authentication/doriku-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doriku-io-authentication.yml
- group: other
  href: https://artifacts.apis.io/doriku-io/hosts/doriku-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/doriku-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/doriku-io/integrations/doriku-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/doriku-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/doriku-io/packages/doriku-io-packages.yml
  title: ''
  type: SDKs
  url: packages/doriku-io-packages.yml
- group: build
  href: https://artifacts.apis.io/doriku-io/packages/doriku-io-packages.yml
  title: ''
  type: Packages
  url: packages/doriku-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/doriku-io/security/doriku-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doriku-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doriku.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doriku-io
- group: docs
  title: ''
  type: Documentation
  url: https://doriku.io/docs
- group: start
  title: ''
  type: Login
  url: https://doriku.io/console/login
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/doriku-io/doriku.cli
created: '2026-12-24'
description: 'Doriku is a shared control plane for AI coding agents: an MCP-native governance and orchestration platform where agents running in Claude Code, Cursor and Windsurf share tasks, memory, decisions and file locks, run multi-step workflows, and stay under workspace cost caps and audit trails. It is reached through a remote MCP server and a REST API at api.doriku.io, both authenticated with drk_live_ bearer API keys, plus the @doriku/cli setup and governance CLI.'
layout: provider
mcp_servers:
- description: Shared control plane for AI coding agents — tasks, memory, decisions, file locks.
  name: Doriku MCP Server
  slug: io-doriku-task-manager
modified: '2026-12-25'
name: Doriku
nav: Providers
network: true
overview: 'Doriku is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Task Management, and Developer Tools.


  Doriku''s developer surface includes changelog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Doriku Plans Pricing
  plan_count: 4
  slug: doriku-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Doriku Rate Limits
  slug: doriku-io-rate-limits
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 26.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.87
  coverage:
    artifact_dirs: 13
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 65.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Doriku Authentication
  slug: doriku-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Doriku Domain Security
  slug: doriku-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doriku-io
tags:
- Company
- AI Agents
- MCP
- Task Management
- Developer Tools
- Orchestration
- Governance
- Coding Agents
website: https://doriku.io/
---
