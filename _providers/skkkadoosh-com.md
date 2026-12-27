---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, OAuth-approved MCP server that lets an owner's coding agent (Claude Code, Cursor, Codex) link a Google Cloud project and Neon database, deploy an app privately behind Cloud's sign-in gate (pre
  name: Cloud MCP Server
  slug: cloud-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/skkkadoosh-com/integrations/skkkadoosh-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skkkadoosh-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/skkkadoosh-com/rate-limits/skkkadoosh-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skkkadoosh-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skkkadoosh-com/plans/skkkadoosh-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skkkadoosh-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skkkadoosh-com/conventions/skkkadoosh-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skkkadoosh-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skkkadoosh-com/authentication/skkkadoosh-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skkkadoosh-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skkkadoosh-com/lifecycle/skkkadoosh-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skkkadoosh-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skkkadoosh-com/errors/skkkadoosh-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skkkadoosh-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/skkkadoosh-com/llms/skkkadoosh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skkkadoosh-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/skkkadoosh-com/mcp/skkkadoosh-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skkkadoosh-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skkkadoosh-com/well-known/skkkadoosh-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skkkadoosh-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skkkadoosh-com/hosts/skkkadoosh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skkkadoosh-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skkkadoosh-com/vendors/skkkadoosh-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skkkadoosh-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skkkadoosh-com/security/skkkadoosh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skkkadoosh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skkkadoosh.com/
- group: docs
  title: ''
  type: Documentation
  url: https://skkkadoosh.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://skkkadoosh.com/docs/agents/connect.md
- group: start
  title: ''
  type: SignUp
  url: https://skkkadoosh.com/signup
- group: start
  title: ''
  type: Login
  url: https://skkkadoosh.com/login
created: '2026-11-30'
description: 'Cloud (skkkadoosh.com) is a private-sharing service for apps built with AI coding agents such as Claude Code, Cursor and Codex. It puts a sign-in gate in front of an app running in the owner''s own Google Cloud project and Neon database: invited teammates open one private link, confirm their email with a one-time link, and can be removed at any time, while per-person data grants limit which rows they see. Owners drive it from their coding agent through a remote, OAuth-approved MCP server at https://skkkadoosh.com/mcp.'
layout: provider
mcp_servers:
- description: Remote MCP server at skkkadoosh.com over streamable HTTP requiring OAuth; 22 tools listed.
  name: Cloud MCP Server
  slug: cloud
modified: '2026-11-30'
name: Cloud
nav: Providers
network: true
overview: 'Cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Access Control, and Authentication.


  Cloud''s developer surface includes authentication, documentation, getting-started guide, signup flow, and 14 more developer resources.'
plans:
- name: Cloud Plans Pricing
  plan_count: 1
  slug: skkkadoosh-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Cloud Rate Limits
  slug: skkkadoosh-com-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 21.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.0
    catalog_earned_first_party: 16.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 20.4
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cloud Authentication
  slug: skkkadoosh-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloud Domain Security
  slug: skkkadoosh-com-domain-security
  summary_line: TLSv1.3
slug: skkkadoosh-com
tags:
- Company
- MCP
- AI Agents
- Access Control
- Authentication
- App Sharing
- Google Cloud
- Developer Tools
website: https://skkkadoosh.com/
---
