---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets an AI assistant such as ChatGPT create, edit and list a signed-in user's Sagaland worlds, pictures included. It is an OAuth 2.0 protected resource (RFC 9
  name: Sagaland MCP Server
  slug: sagaland-mcp-server
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/sagaland/mcp/sagaland-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sagaland-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/sagaland/plans/sagaland-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sagaland-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sagaland/authentication/sagaland-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sagaland-authentication.yml
- group: design
  href: https://artifacts.apis.io/sagaland/conformance/sagaland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sagaland-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sagaland/well-known/sagaland-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sagaland-well-known.yml
- group: other
  href: https://artifacts.apis.io/sagaland/hosts/sagaland-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sagaland-hosts.yml
- group: build
  href: https://artifacts.apis.io/sagaland/integrations/sagaland-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sagaland-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/sagaland/security/sagaland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sagaland-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sagaland.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sagaland.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sagaland.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://console.sagaland.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://sagaland.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://apps.apple.com/us/app/sagaland-interactive-fiction/id6748543926
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sagaland.ai/account-deletion
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://sagaland.ai/mcp
  - status: 200
    url: https://sagaland.ai/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Sagaland is an AI interactive-fiction app from SevnAI Inc. (d.b.a. Sagaland), a Y Combinator-backed company, where people write and play stories, step into characters and build "worlds" across Author, Roleplay and Read modes on the web, iOS and Android. Its developer-facing surface is a remote Model Context Protocol server at sagaland.ai/mcp, protected by OAuth 2.0 through a Supabase authorization server, which the app tells users to add to ChatGPT as a custom plugin so ChatGPT can create and edit their worlds; a separate Sagaland Console serves teams that bring Sagaland to their users.
image: https://sagaland.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at sagaland.ai over streamable HTTP requiring OAuth.
  name: Sagaland MCP server
  slug: sagaland
modified: '2026-12-23'
name: Sagaland
nav: Providers
network: true
overview: 'Sagaland is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Interactive Fiction, Artificial Intelligence, Storytelling, and MCP.


  Sagaland''s developer surface includes authentication, signup flow, pricing, and 12 more developer resources.'
plans:
- name: Sagaland Plans Pricing
  plan_count: 10
  slug: sagaland-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Sagaland Rate Limits
  slug: sagaland-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sagaland Authentication
  slug: sagaland-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sagaland Domain Security
  slug: sagaland-domain-security
  summary_line: TLSv1.3
slug: sagaland
tags:
- Company
- Interactive Fiction
- Artificial Intelligence
- Storytelling
- MCP
- Consumer
- Games
website: https://sagaland.ai/
---
