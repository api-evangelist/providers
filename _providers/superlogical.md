---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The control API every Rex server exposes and documents itself: methods for blocks, clients, sessions, windows, hosts, pairing and server status, each with a JSON Schema input and output, request and r'
  name: Rex Server API
  slug: rex-server-api
- description: A read-only remote MCP server that lets agents search the Rex documentation, the changelog and current and past Rex Discord discussions, including the Superlogical team's commentary. It uses MCP autho
  name: Rex Community MCP
  slug: rex-community-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/superlogical/plans/superlogical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superlogical-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/superlogical/cli/superlogical-cli.yml
  title: ''
  type: CLI
  url: cli/superlogical-cli.yml
- group: operate
  href: https://artifacts.apis.io/superlogical/changelog/superlogical-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/superlogical-changelog.yml
- group: design
  href: https://artifacts.apis.io/superlogical/conventions/superlogical-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superlogical-conventions.yml
- group: auth
  href: https://artifacts.apis.io/superlogical/authentication/superlogical-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superlogical-authentication.yml
- group: design
  href: https://artifacts.apis.io/superlogical/lifecycle/superlogical-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superlogical-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/superlogical/llms/superlogical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superlogical-llms.txt
- group: agent
  href: https://artifacts.apis.io/superlogical/mcp/superlogical-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superlogical-mcp.yml
- group: agent
  href: https://artifacts.apis.io/superlogical/well-known/superlogical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superlogical-well-known.yml
- group: other
  href: https://artifacts.apis.io/superlogical/hosts/superlogical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superlogical-hosts.yml
- group: build
  href: https://artifacts.apis.io/superlogical/integrations/superlogical-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/superlogical-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/superlogical/vendors/superlogical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/superlogical-vendors.yml
- group: build
  href: https://artifacts.apis.io/superlogical/packages/superlogical-packages.yml
  title: ''
  type: SDKs
  url: packages/superlogical-packages.yml
- group: build
  href: https://artifacts.apis.io/superlogical/packages/superlogical-packages.yml
  title: ''
  type: Packages
  url: packages/superlogical-packages.yml
- group: auth
  href: https://artifacts.apis.io/superlogical/security/superlogical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superlogical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superlogical.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.superlogical.com/rex/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.superlogical.com/rex/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.superlogical.com/rex/docs/installation
- group: company
  title: ''
  type: Blog
  url: https://www.superlogical.com/updates
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.superlogical.com/rex/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superlogical
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superlogical.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superlogical.com/privacy
- group: company
  title: ''
  type: BlogRSS
  url: https://www.superlogical.com/updates/rss.xml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.superlogical.com/privacy
created: '2026-12-23'
description: 'Superlogical, Inc. builds Rex, "the multiplexer for all work": a terminal that combines a native app built around the libghostty core with a multiplexer server. Rex for macOS, iPhone and iPad connect to Rex Server on Linux, FreeBSD, Windows or the Mac, over SSH or Tailscale, so sessions keep running when you disconnect. Every server documents and serves its own JSON control API (block, client, session, server and hosts methods with JSON Schema inputs and outputs), driven by the rex CLI, Lua scripts, a built-in agent skill for coding agents, and open program status and resume protocols. Rex is free, needs no account and can be self-hosted; a read-only Community MCP server for the docs and Rex Discord sits behind Discord OAuth.'
image: https://www.superlogical.com/og.webp
layout: provider
mcp_servers:
- description: Read-only MCP server exposing the Rex documentation, the changelog, and current and past discussions from the Rex Discord. Open only to members of the Rex Discord; sign-in goes through Discord OAuth.
  name: Superlogical Community MCP
  slug: superlogical-community-mcp
modified: '2026-12-24'
name: Superlogical
nav: Providers
network: true
overview: 'Superlogical is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Terminal, Multiplexer, Developer Tools, and Command Line.


  Superlogical''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: Superlogical Plans Pricing
  plan_count: 1
  slug: superlogical-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Superlogical Rate Limits
  slug: superlogical-rate-limits
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Superlogical Authentication
  slug: superlogical-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Superlogical Domain Security
  slug: superlogical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superlogical
tags:
- Company
- Terminal
- Multiplexer
- Developer Tools
- Command Line
- Agents
- Self-Hosted
- MCP
website: https://superlogical.com/
---
