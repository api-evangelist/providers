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
    markdown_negotiation: true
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, OAuth sign-in with an Upstream account) that lets AI apps such as ChatGPT, Claude, Cursor, VS Code, Claude Code, Codex and Gemini CLI read, searc
  name: Upstream MCP Server
  slug: upstream-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/upstream-do/plans/upstream-do-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upstream-do-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upstream-do/conventions/upstream-do-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upstream-do-conventions.yml
- group: auth
  href: https://artifacts.apis.io/upstream-do/authentication/upstream-do-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upstream-do-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upstream-do/scopes/upstream-do-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/upstream-do-scopes.yml
- group: design
  href: https://artifacts.apis.io/upstream-do/conformance/upstream-do-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upstream-do-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upstream-do/mcp/upstream-do-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/upstream-do-mcp.yml
- group: agent
  href: https://artifacts.apis.io/upstream-do/well-known/upstream-do-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upstream-do-well-known.yml
- group: other
  href: https://artifacts.apis.io/upstream-do/hosts/upstream-do-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upstream-do-hosts.yml
- group: build
  href: https://artifacts.apis.io/upstream-do/integrations/upstream-do-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upstream-do-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upstream-do/vendors/upstream-do-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upstream-do-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.upstream.do/
- group: auth
  href: https://artifacts.apis.io/upstream-do/security/upstream-do-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upstream-do-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upstream.do/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.upstream.do/quick-start/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upstream.do/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upstream.do/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.upstream.do/
created: '2026-12-24'
description: Upstream (Upstream Labs, Inc., Neuilly-sur-Seine, France; backed by Y Combinator) is an AI email assistant that works on top of Gmail. Its agents organize the inbox, cut noise, surface follow-ups and draft replies in the user's own voice, with nothing sent without approval. Upstream also offers team features, an inbox cleanup tool, an iOS app, and a remote MCP server that lets AI assistants such as Claude, ChatGPT, Cursor, Codex and Gemini CLI work with an Upstream inbox.
image: https://framerusercontent.com/assets/Ndt4vewB5dIgqWTdAbeV4efMj4.png
layout: provider
mcp_servers:
- description: Official remote Model Context Protocol server operated by Upstream (Upstream Labs, Inc.) for AI apps (ChatGPT, Claude, Cursor, VS Code, Claude Code, Codex, Gemini CLI and others) to read, search, orga
  name: Upstream MCP Server
  slug: upstream-mcp-server
modified: '2026-12-24'
name: Upstream
nav: Providers
network: true
overview: 'Upstream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Gmail, Artificial Intelligence, and AI Agents.


  Upstream''s developer surface includes authentication, documentation, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: Upstream Plans Pricing
  plan_count: 3
  slug: upstream-do-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Upstream Rate Limits
  slug: upstream-do-rate-limits
scopes:
- name: Upstream Scopes
  scope_count: 3
  slug: upstream-do-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 27.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.99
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
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Upstream Authentication
  slug: upstream-do-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Upstream Domain Security
  slug: upstream-do-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upstream-do
tags:
- Company
- Email
- Gmail
- Artificial Intelligence
- AI Agents
- Productivity
- MCP
- Y Combinator
website: https://www.upstream.do/
---
