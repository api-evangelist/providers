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
  - scopes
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets an agent list and create projects, read and edit graph documents as TOML, render graph outputs and 3D material previews, inspect the built-in node regist
  name: Aqueduct MCP Server
  slug: aqueduct-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aqueduct-sh/rate-limits/aqueduct-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aqueduct-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aqueduct-sh/plans/aqueduct-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aqueduct-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aqueduct-sh/conventions/aqueduct-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aqueduct-sh-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aqueduct-sh/authentication/aqueduct-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aqueduct-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aqueduct-sh/scopes/aqueduct-sh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aqueduct-sh-scopes.yml
- group: design
  href: https://artifacts.apis.io/aqueduct-sh/conformance/aqueduct-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aqueduct-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aqueduct-sh/mcp/aqueduct-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aqueduct-sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aqueduct-sh/well-known/aqueduct-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aqueduct-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/aqueduct-sh/hosts/aqueduct-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aqueduct-sh-hosts.yml
- group: build
  href: https://artifacts.apis.io/aqueduct-sh/integrations/aqueduct-sh-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aqueduct-sh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aqueduct-sh/vendors/aqueduct-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aqueduct-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/aqueduct-sh/packages/aqueduct-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/aqueduct-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/aqueduct-sh/packages/aqueduct-sh-packages.yml
  title: ''
  type: Packages
  url: packages/aqueduct-sh-packages.yml
- group: auth
  href: https://artifacts.apis.io/aqueduct-sh/security/aqueduct-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aqueduct-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aqueduct.sh
- group: docs
  title: ''
  type: Documentation
  url: https://aqueduct.sh/docs
- group: start
  title: ''
  type: Login
  url: https://aqueduct.sh/login
- group: commercial
  title: ''
  type: Pricing
  url: https://aqueduct.sh/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aqueduct.sh/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aqueduct.sh/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aqueduct.sh/docs/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aqueduct-sh
created: '2026-12-09'
description: Aqueduct (operated by Aqueduct Systems) is a browser-based procedural material editor for creating, editing and sharing PBR materials and VFX textures from composable GPU shader nodes, with time-expression animation, shareable graph snapshots, custom Slang shader nodes and an Unreal Engine live-sync plugin. Its hosted MCP server lets agents such as Claude Code and Codex read, edit, render, inspect and export graph projects, signing in through OAuth. Backed by Y Combinator.
image: https://aqueduct.sh/aqueduct/node-visuals/og/site/aqueduct.bbe73d1ac1a0.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aqueduct.sh over streamable HTTP requiring OAuth; 17 tools listed.
  name: Aqueduct MCP Server
  slug: aqueduct
modified: '2026-12-09'
name: Aqueduct
nav: Providers
network: true
overview: 'Aqueduct is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procedural Textures, Materials, 3D Graphics, and Game Development.


  Aqueduct''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: Aqueduct Plans Pricing
  plan_count: 2
  slug: aqueduct-sh-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Aqueduct Rate Limits
  slug: aqueduct-sh-rate-limits
scopes:
- name: Aqueduct Scopes
  scope_count: 1
  slug: aqueduct-sh-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 29.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.2
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 31.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aqueduct Authentication
  slug: aqueduct-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aqueduct Domain Security
  slug: aqueduct-sh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aqueduct-sh
tags:
- Company
- Procedural Textures
- Materials
- 3D Graphics
- Game Development
- MCP
- Shaders
- Unreal Engine
website: https://aqueduct.sh
---
