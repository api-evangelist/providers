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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
  score: 33.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Public, read-only MCP server (JSON-RPC 2.0 over HTTP, protocol 2025-03-26) returning the Never86 operator system, rulebooks and marketplace audit logic, and analyzing operator-supplied labor, beverage
  name: Action Shift Operator MCP
  slug: action-shift-operator-mcp
- description: 'Public, read-only Streamable HTTP MCP server with kitchen checks: draft or resize a recipe prep card, compare case prices, cost one portion and compare shift wages with net sales. No authentication.'
  name: Action Shift Kitchen MCP
  slug: action-shift-kitchen-mcp
- description: A2A agent accepting a recipe as text or a JSON tool call over JSON-RPC 2.0 (A2A 1.0 SendMessage or 0.3 message/send) and HTTP+JSON 1.0, with a published Agent Card and public input schemas. Only calle
  name: Action Shift A2A Agent
  slug: action-shift-a2a-agent
- description: MCP server for an owner's own Action Shift restaurant records, protected by OAuth (authorization code with PKCE, dynamic client registration, scope restaurant:read) as advertised by its RFC 9728 prote
  name: Action Shift Restaurant Records MCP
  slug: action-shift-restaurant-records-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/never86-ai/rate-limits/never86-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/never86-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/never86-ai/plans/never86-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/never86-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/never86-ai/conventions/never86-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/never86-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/never86-ai/authentication/never86-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/never86-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/never86-ai/scopes/never86-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/never86-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/never86-ai/errors/never86-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/never86-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/never86-ai/llms/never86-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/never86-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/never86-ai/mcp/never86-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/never86-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/never86-ai/mcp/never86-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/never86-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/never86-ai/well-known/never86-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/never86-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/never86-ai/hosts/never86-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/never86-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/never86-ai/integrations/never86-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/never86-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/never86-ai/vendors/never86-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/never86-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/never86-ai/security/never86-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/never86-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://never86.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.never86.ai/agents/connect/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.never86.ai/ai/guide/
- group: operate
  title: ''
  type: Support
  url: https://never86.ai/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.never86.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.never86.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.never86.app/signup
- group: start
  title: ''
  type: Portal
  url: https://app.never86.app/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://app.never86.app/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.never86.app/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://never86.ai/api/mcp
  - status: null
    url: https://www.never86.ai/api/mcp
  - status: 401
    url: https://app.never86.app/mcp
  - status: 200
    url: https://never86.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Never86’d, based in Fort Dodge, Iowa, makes Action Shift, a restaurant operations tool for independent owners and managers that finds leaks in payroll, prices and process: prep cards and batch resizing, invoice and case-price comparisons, cost per portion, labor-to-sales checks and third-party delivery payout audits. Beyond the owner workspace it publishes an agent surface: public, read-only, unauthenticated MCP servers (operator knowledge and analysis tools, plus a four-tool kitchen server), an A2A agent (JSON-RPC 2.0 and HTTP+JSON) with a published Agent Card, an OAuth-protected MCP server for a restaurant''s own records, an app in ChatGPT and agent profiles on Fetch.ai Agentverse.'
image: https://app.never86.app/og-card.png?v=b317c5b0
layout: provider
mcp_servers:
- description: Remote MCP server at www.never86.ai; 20 tools listed.
  name: Action Shift by Never86’d MCP Server
  slug: never86
modified: '2026-12-24'
name: Action Shift by Never86’d
nav: Providers
network: true
overview: 'Action Shift by Never86’d is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Food Service, and Restaurant Operations.


  Action Shift by Never86’d''s developer surface includes authentication, documentation, getting-started guide, support, signup flow, developer portal, and 18 more developer resources.'
plans:
- name: Action Shift by Never86’d Plans Pricing
  plan_count: 1
  slug: never86-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Action Shift by Never86’d Rate Limits
  slug: never86-ai-rate-limits
scopes:
- name: Action Shift by Never86’d Scopes
  scope_count: 1
  slug: never86-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 30.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.4
    catalog_earned_first_party: 16.0
    catalog_gap: 53.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 46.5
    discoverability: 80.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Action Shift by Never86’d Authentication
  slug: never86-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Action Shift by Never86’d Domain Security
  slug: never86-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: never86-ai
tags:
- Company
- Restaurant
- Hospitality
- Food Service
- Restaurant Operations
- Labor Cost
- Invoices
- Recipe Costing
- MCP
- A2A
- AI Agents
website: https://never86.ai/
---
