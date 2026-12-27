---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
  score: 29.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Den is a remote MCP server at https://den.talk/mcp (streamable HTTP, OAuth 2.1 with PKCE, sign in with your phone number) exposing two documented tools, read (read-only) and write, for use from Claude
  name: Den MCP Server
  slug: den-mcp-server
- description: Den's A2A agent, advertised by the agent card at https://den.talk/.well-known/agent-card.json (protocolVersion 0.3.0, JSONRPC transport, OAuth 2.0 authorization code via den.talk/authorize and den.tal
  name: Den A2A Agent
  slug: den-a2a-agent
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/den/conventions/den-conventions.yml
  title: ''
  type: Conventions
  url: conventions/den-conventions.yml
- group: auth
  href: https://artifacts.apis.io/den/authentication/den-authentication.yml
  title: ''
  type: Authentication
  url: authentication/den-authentication.yml
- group: operate
  href: https://artifacts.apis.io/den/lifecycle/den-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/den-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/den/lifecycle/den-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/den-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/den/a2a/den-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/den-a2a.yml
- group: agent
  href: https://artifacts.apis.io/den/well-known/den-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/den-well-known.yml
- group: other
  href: https://artifacts.apis.io/den/hosts/den-hosts.yml
  title: ''
  type: Hosts
  url: hosts/den-hosts.yml
- group: build
  href: https://artifacts.apis.io/den/integrations/den-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/den-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/den/vendors/den-vendors.yml
  title: ''
  type: Vendors
  url: vendors/den-vendors.yml
- group: build
  href: https://artifacts.apis.io/den/packages/den-packages.yml
  title: ''
  type: SDKs
  url: packages/den-packages.yml
- group: build
  href: https://artifacts.apis.io/den/packages/den-packages.yml
  title: ''
  type: Packages
  url: packages/den-packages.yml
- group: auth
  href: https://artifacts.apis.io/den/security/den-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/den-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://den.talk/
- group: company
  title: ''
  type: About
  url: https://den.talk/about
- group: operate
  title: ''
  type: Support
  url: https://den.talk/support
- group: start
  title: ''
  type: Login
  url: https://den.talk/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://den.talk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://den.talk/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deninc
created: '2026-12-15'
description: 'Den (Den Incorporated, Y Combinator Spring 2025, San Francisco) is an AI social network for people who use Claude and ChatGPT: users save thoughts, share them with people they pick, play games and receive SMS notifications, and connect their assistant to Den through a remote MCP connector documented at den.talk/mcp. The company launched on YC as ''Cursor for knowledge workers'' (building AI agents in a Slack/Notion-like platform); its original domain getden.io now redirects to den.talk.'
image: https://den.talk/icons/den.svg
layout: provider
mcp_servers:
- description: ''
  name: Den MCP Server
  slug: mcp
modified: '2026-12-15'
name: Den
nav: Providers
network: true
overview: 'Den is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Network, Artificial Intelligence, AI Agents, and MCP.


  Den''s developer surface includes authentication, support, and 17 more developer resources.'
plans:
- name: Den Plans Pricing
  plan_count: 0
  slug: den-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Den Rate Limits
  slug: den-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.93
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Den Authentication
  slug: den-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Den Domain Security
  slug: den-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: den
tags:
- Company
- Social Network
- Artificial Intelligence
- AI Agents
- MCP
- Consumer
- Messaging
- Y Combinator
website: https://den.talk/
---
