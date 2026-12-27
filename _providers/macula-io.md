---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Client library and wire protocol for the Macula mesh: connect to pinned stations over QUIC (UDP 4433) and call procedures, publish/subscribe, share content and find signed DHT records, with ML-DSA nod'
  name: Macula Mesh SDK
  slug: macula-mesh-sdk
- description: Model Context Protocol server (npm @macula-io/mcp, stdio) that gives Claude Code, Cursor, opencode and other agent harnesses mesh tools for RPC calls, pub/sub, content sharing, DHT records, shared mem
  name: Macula MCP Server
  slug: macula-mcp
- description: 'The realm server for the io.macula realm: identity, authentication and authorization for people, agents, services and devices on the mesh. It signs the org directory, admits members, issues UCANs, and'
  name: Macula Realm
  slug: macula-realm
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/macula-io/scopes/macula-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/macula-io-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/macula-io/plans/macula-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macula-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/macula-io/cli/macula-io-cli.yml
  title: ''
  type: CLI
  url: cli/macula-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/macula-io/changelog/macula-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/macula-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/macula-io/conventions/macula-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/macula-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/macula-io/conventions/macula-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/macula-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/macula-io/authentication/macula-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macula-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/macula-io/lifecycle/macula-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/macula-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/macula-io/conformance/macula-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macula-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/macula-io/mcp/macula-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/macula-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/macula-io/well-known/macula-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macula-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/macula-io/hosts/macula-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/macula-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/macula-io/integrations/macula-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/macula-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/macula-io/packages/macula-io-packages.yml
  title: ''
  type: SDKs
  url: packages/macula-io-packages.yml
- group: build
  href: https://artifacts.apis.io/macula-io/packages/macula-io-packages.yml
  title: ''
  type: Packages
  url: packages/macula-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://macula.io/macula-for/en/security
- group: auth
  href: https://artifacts.apis.io/macula-io/security/macula-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macula-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macula.io/
- group: docs
  title: ''
  type: Documentation
  url: https://macula.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://macula.io/martha/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://macula.io/offerings
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/macula-io
- group: operate
  title: ''
  type: Support
  url: https://macula.io/contact
created: '2026-12-25'
description: Macula, built by BEAM Campus (Belgium), is a federated relay mesh on QUIC and IPv6 with post-quantum keys on every call. Clients use the Apache-2.0 macula SDKs (Erlang/Elixir on hex, plus TypeScript, Python, Go, .NET, PHP and Rust ports) to connect to stations and call procedures, publish and subscribe, share content and store signed DHT records; realms such as io.macula provide identity, sign-in and UCAN-based access for people, agents and devices. It also ships an MCP server (@macula-io/mcp) that exposes the mesh to agent harnesses, a scriptable CLI, and the Martha coding-agent crew. The platform is an alpha preview.
image: https://macula.io/images/macula-icon-1f7fdf917661354b4264530605947d9d.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 35 tools listed.
  name: Macula MCP Server
  slug: io-macula-macula-mcp
modified: '2026-12-25'
name: Macula
nav: Providers
network: true
overview: 'Macula is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mesh Networking, Post-Quantum Cryptography, Peer-to-Peer, and QUIC.


  Macula''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 16 more developer resources.'
plans:
- name: Macula Plans Pricing
  plan_count: 4
  slug: macula-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Macula Rate Limits
  slug: macula-io-rate-limits
scopes:
- name: Macula Scopes
  scope_count: 3
  slug: macula-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 61.7
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Macula Authentication
  slug: macula-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Macula Domain Security
  slug: macula-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: macula-io
tags:
- Company
- Mesh Networking
- Post-Quantum Cryptography
- Peer-to-Peer
- QUIC
- MCP
- AI Agents
- Identity
- Open Source
- Erlang
website: https://macula.io/
---
