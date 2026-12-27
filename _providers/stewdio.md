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
    agent_skills: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, OAuth) that lets an AI assistant list, create and edit Stewdio Files, compositions, Graphic scripts, Comments and Blocks, and read authoring docu
  name: Stewdio MCP Server
  slug: stewdio-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/stewdio/rate-limits/stewdio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stewdio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stewdio/plans/stewdio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stewdio-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/stewdio/authentication/stewdio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stewdio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stewdio/scopes/stewdio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stewdio-scopes.yml
- group: agent
  href: https://artifacts.apis.io/stewdio/llms/stewdio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stewdio-llms.txt
- group: other
  href: https://artifacts.apis.io/stewdio/a2a/stewdio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stewdio-a2a.yml
- group: build
  href: https://artifacts.apis.io/stewdio/mcp/stewdio-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/stewdio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stewdio/mcp/stewdio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stewdio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stewdio/well-known/stewdio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stewdio-well-known.yml
- group: other
  href: https://artifacts.apis.io/stewdio/hosts/stewdio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stewdio-hosts.yml
- group: build
  href: https://artifacts.apis.io/stewdio/integrations/stewdio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stewdio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stewdio/vendors/stewdio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stewdio-vendors.yml
- group: build
  href: https://artifacts.apis.io/stewdio/packages/stewdio-packages.yml
  title: ''
  type: SDKs
  url: packages/stewdio-packages.yml
- group: build
  href: https://artifacts.apis.io/stewdio/packages/stewdio-packages.yml
  title: ''
  type: Packages
  url: packages/stewdio-packages.yml
- group: auth
  href: https://artifacts.apis.io/stewdio/security/stewdio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stewdio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stewdio.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stewdio.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stewdio.ai/quickstart
- group: start
  title: ''
  type: Login
  url: https://api.stewdio.ai/auth/login?returnTo=%2Fhome
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stewdio.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stewdio.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.stewdio.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stewdio.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.stewdio.ai/support
created: '2026-12-23'
description: Stewdio is a motion-graphics tool, operated by Cekura, Inc. and backed by Y Combinator, in which an AI assistant such as Claude, ChatGPT or Cursor writes and edits animations over MCP and a person refines them visually with keyframes, easing and compositing controls in the Stewdio web and desktop applications before exporting video or still images. Its agent surface is a remote, OAuth-protected MCP server at mcp.stewdio.ai, listed in the Claude connector and ChatGPT plugin directories, with authoring guidance served through a read_documentation tool.
image: https://www.stewdio.ai/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.stewdio.ai over streamable HTTP requiring OAuth; 1 tool listed.
  name: Stewdio MCP Server
  slug: stewdio
modified: '2026-12-23'
name: Stewdio
nav: Providers
network: true
overview: 'Stewdio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Motion Graphics, MCP, AI Assistant, and Video.


  Stewdio''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 19 more developer resources.'
plans:
- name: Stewdio Plans Pricing
  plan_count: 3
  slug: stewdio-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Stewdio Rate Limits
  slug: stewdio-rate-limits
scopes:
- name: Stewdio Scopes
  scope_count: 4
  slug: stewdio-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 17.9
      score: 28.1
      weight: 0.15
    base: 31.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stewdio Authentication
  slug: stewdio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stewdio Domain Security
  slug: stewdio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: stewdio
  slug: stewdio-stewdio
  url: https://artifacts.apis.io/stewdio/skills/stewdio-stewdio.md
slug: stewdio
tags:
- Company
- Motion Graphics
- MCP
- AI Assistant
- Video
- Design Tools
- Animation
website: https://www.stewdio.ai
---
