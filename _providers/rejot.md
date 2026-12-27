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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for Leyway, ReJot's agent workspace. It speaks MCP over HTTP and signs agents in with OAuth (authorization code with PKCE, Client ID Metadata Documents; no dynamic
  name: Leyway MCP Server
  slug: leyway-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/rejot/plans/rejot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rejot-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/rejot/cli/rejot-cli.yml
  title: ''
  type: CLI
  url: cli/rejot-cli.yml
- group: auth
  href: https://artifacts.apis.io/rejot/authentication/rejot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rejot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rejot/scopes/rejot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rejot-scopes.yml
- group: design
  href: https://artifacts.apis.io/rejot/conformance/rejot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rejot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rejot/well-known/rejot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rejot-well-known.yml
- group: other
  href: https://artifacts.apis.io/rejot/hosts/rejot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rejot-hosts.yml
- group: build
  href: https://artifacts.apis.io/rejot/integrations/rejot-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rejot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rejot/vendors/rejot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rejot-vendors.yml
- group: build
  href: https://artifacts.apis.io/rejot/packages/rejot-packages.yml
  title: ''
  type: SDKs
  url: packages/rejot-packages.yml
- group: build
  href: https://artifacts.apis.io/rejot/packages/rejot-packages.yml
  title: ''
  type: Packages
  url: packages/rejot-packages.yml
- group: auth
  href: https://artifacts.apis.io/rejot/security/rejot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rejot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rejot.dev
- group: docs
  title: ''
  type: Documentation
  url: https://leyway.com/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://leyway.com/en/docs/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://leyway.com/en
- group: company
  title: ''
  type: Blog
  url: https://rejot.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rejot-dev
- group: start
  title: ''
  type: SignUp
  url: https://app.leyway.com/backoffice/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.leyway.com/backoffice/login
- group: operate
  title: ''
  type: Support
  url: https://rejot.dev/contact
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/jdXZxyGCnC
- group: other
  title: ''
  type: X
  url: https://x.com/ReJotSync
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leyway.com/legal/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rejot.dev/privacy-policy/
- group: other
  title: ''
  type: Subprocessors
  url: https://leyway.com/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://leyway.com/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://leyway.com/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://leyway.com/legal/privacy
created: '2026-12-23'
description: 'ReJot (ReJot, Inc., with Leyway operated by ReJot Nederland B.V. in Amsterdam) is a Y Combinator-backed developer-tools company. Its current product is Leyway, an agent workspace that turns recurring business work into code: agents write workflows that run deterministically, connect to third-party services through integrations, and ask a human before acting. Leyway runs a remote MCP server (OAuth with PKCE and Client ID Metadata Documents) so Claude Code, VS Code or any HTTP MCP client can read a workspace, write workflows and pages, and inspect runs. ReJot earlier shipped ReJot Sync, an open-source database replication engine for microservices with a Node/Bun CLI, and maintains open-source projects such as Fragno and Thalo on GitHub.'
image: https://rejot.dev/favicon.svg
layout: provider
mcp_servers:
- description: ''
  name: ReJot MCP Server
  slug: mcp
modified: '2026-12-23'
name: ReJot
nav: Providers
network: true
overview: 'ReJot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Automation, Workflows, and MCP.


  ReJot''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, and 22 more developer resources.'
plans:
- name: ReJot Plans Pricing
  plan_count: 3
  slug: rejot-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: ReJot Rate Limits
  slug: rejot-rate-limits
scopes:
- name: ReJot Scopes
  scope_count: 5
  slug: rejot-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 31.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ReJot Authentication
  slug: rejot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ReJot Domain Security
  slug: rejot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rejot
tags:
- Company
- AI Agents
- Automation
- Workflows
- MCP
- Developer Tools
- Database Replication
website: https://rejot.dev
---
