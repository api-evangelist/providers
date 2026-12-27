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
    openapi_examples: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Universal remote MCP connector at https://mations.ai/mcp (Streamable HTTP, JSON-RPC over HTTPS) that lets AI clients check home status, switch between paired PCs and phones, find and run tools from si
  name: Mations MCP Connector
  slug: mations-mcp-connector
- description: 'Small HTTPS API documented on https://mations.ai/docs for release and MCP schema-change notifications. It has a public, unauthenticated, CORS-enabled feed GET /api/mcp/schema-version (a deterministic '
  name: Mations Release and Schema-Change Updates API
  slug: mations-updates-api
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/mations-ai/integrations/mations-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mations-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/mations-ai/rate-limits/mations-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mations-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mations-ai/plans/mations-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mations-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mations-ai/changelog/mations-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mations-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/mations-ai/conventions/mations-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mations-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mations-ai/authentication/mations-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mations-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mations-ai/scopes/mations-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mations-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/mations-ai/lifecycle/mations-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mations-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mations-ai/conformance/mations-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mations-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mations-ai/llms/mations-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mations-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mations-ai/mcp/mations-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mations-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mations-ai/well-known/mations-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mations-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mations-ai/hosts/mations-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mations-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mations-ai/vendors/mations-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mations-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mations-ai/packages/mations-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/mations-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/mations-ai/packages/mations-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mations-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/mations-ai/security/mations-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mations-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mations.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mations.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://mations.ai/start
- group: auth
  title: ''
  type: TrustCenter
  url: https://mations.ai/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mations.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mations.ai/terms
created: '2026-12-24'
description: Mations, published by STARDAR (Adar Anaki), is local-first software that gives a Windows or Linux PC, a signed-in Chrome browser and an Android phone a private "home" that AI clients such as Claude, ChatGPT, Cursor and VS Code can reach through one universal remote MCP connector at https://mations.ai/mcp (Streamable HTTP, OAuth 2.1 with PKCE and Dynamic Client Registration). API keys and sessions stay encrypted on the user's own hardware, and users can run tools from signed install cards, share skills, MCP connectors, scripts and routines through a community library, and connect to other Mations homes through scoped "doors".
examples:
- key_count: 12
  name: Mations Mcp Schema Version Response
  slug: mations-ai-mcp-schema-version-response
image: https://mations.ai/og.png
layout: provider
mcp_servers:
- description: Official hosted Mations universal MCP connector. AI clients (Claude, ChatGPT, Cursor, VS Code, Claude Code) connect to https://mations.ai/mcp to check home status, switch between paired PCs and phones
  name: Mations MCP Server
  slug: mations-mcp-server
modified: '2026-12-24'
name: Mations
nav: Providers
network: true
overview: 'Mations is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, AI Agents, and Browser Automation.


  Mations'' developer surface includes changelog, authentication, documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: Mations Plans Pricing
  plan_count: 3
  slug: mations-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Mations Rate Limits
  slug: mations-ai-rate-limits
scopes:
- name: Mations Scopes
  scope_count: 2
  slug: mations-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 15.1
      score: 30.3
      weight: 0.15
    base: 33.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 33.3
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
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mations Authentication
  slug: mations-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Mations Domain Security
  slug: mations-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mations-ai
tags:
- Company
- Artificial Intelligence
- MCP
- AI Agents
- Browser Automation
- Desktop Automation
- Local-First
- Privacy
website: https://mations.ai/
---
