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
  band: agent-ready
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
    mcp_registry_listing: hosted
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets an AI assistant work in a Loreon workspace as the signed-in user, managing projects, folders and tags, reading and writing scripts and documents and expo
  name: Loreon MCP Server
  slug: loreon-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/loreon-io/mcp/loreon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loreon-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/loreon-io/rate-limits/loreon-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loreon-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loreon-io/plans/loreon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loreon-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/loreon-io/conventions/loreon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loreon-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/loreon-io/authentication/loreon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loreon-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/loreon-io/scopes/loreon-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/loreon-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/loreon-io/conformance/loreon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loreon-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loreon-io/llms/loreon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loreon-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/loreon-io/well-known/loreon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loreon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/loreon-io/hosts/loreon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loreon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/loreon-io/integrations/loreon-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/loreon-io-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://loreon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://loreon.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://loreon.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://loreon.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://loreon.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loreon.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loreon.io/terms
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@loreonapp
- group: other
  title: ''
  type: X
  url: https://x.com/loreonapp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://loreon.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://loreon.io/privacy
- group: auth
  href: https://artifacts.apis.io/loreon-io/security/loreon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loreon-io-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://loreon.io/mcp
  - status: 200
    url: https://loreon.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Loreon is a web app for producing YouTube episodes and other videos, built for game developers and content makers who publish tutorials and devlogs. One project per episode holds the notes, the timed script, the footage and a public episode page with downloads and analytics. Loreon runs a remote MCP server at https://loreon.io/mcp, secured with OAuth sign-in, so Claude, Cursor, VS Code or any MCP client can create projects, write scripts, upload and search footage, score clips and publish pages with the user's permissions.
image: https://loreon.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at loreon.io over streamable HTTP requiring OAuth.
  name: Loreon MCP Server
  slug: loreon
modified: '2026-12-25'
name: Loreon
nav: Providers
network: true
overview: 'Loreon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Production, Content Creation, Media Management, and MCP.


  Loreon''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, YouTube channel, and 17 more developer resources.'
plans:
- name: Loreon Plans Pricing
  plan_count: 10
  slug: loreon-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Loreon Rate Limits
  slug: loreon-io-rate-limits
scopes:
- name: Loreon Scopes
  scope_count: 4
  slug: loreon-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    base: 29.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Loreon Authentication
  slug: loreon-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Loreon Domain Security
  slug: loreon-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loreon-io
tags:
- Company
- Video Production
- Content Creation
- Media Management
- MCP
- Game Development
- YouTube
website: https://loreon.io/
---
