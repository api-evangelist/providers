---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server that lets Claude and ChatGPT read and update a connected Follow Up Boss account (contacts, notes, tasks, deals), authenticated with OAuth (authorization code + PKCE, '
  name: Relaydesk MCP Server
  slug: relaydesk-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/getrelaydesk-io/plans/getrelaydesk-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getrelaydesk-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/getrelaydesk-io/authentication/getrelaydesk-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getrelaydesk-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getrelaydesk-io/scopes/getrelaydesk-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getrelaydesk-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/getrelaydesk-io/llms/getrelaydesk-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getrelaydesk-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/getrelaydesk-io/mcp/getrelaydesk-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getrelaydesk-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getrelaydesk-io/well-known/getrelaydesk-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getrelaydesk-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getrelaydesk-io/hosts/getrelaydesk-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getrelaydesk-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getrelaydesk-io/integrations/getrelaydesk-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getrelaydesk-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getrelaydesk-io/vendors/getrelaydesk-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getrelaydesk-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getrelaydesk-io/security/getrelaydesk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrelaydesk-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrelaydesk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://getrelaydesk.io/guides
- group: operate
  title: ''
  type: FAQ
  url: https://getrelaydesk.io/faq
- group: operate
  title: ''
  type: Support
  url: https://getrelaydesk.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://getrelaydesk.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.getrelaydesk.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.getrelaydesk.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrelaydesk.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrelaydesk.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getrelaydesk.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.getrelaydesk.io/mcp
  - status: 200
    url: https://getrelaydesk.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Relaydesk (listed in the MCP Registry as "Follow Up Boss Connector by Relaydesk") is an independent hosted MCP connector, based in Ontario, Canada, that plugs a real estate team's Follow Up Boss CRM into Claude and ChatGPT. Customers create a workspace, paste their own Follow Up Boss API key, and add the remote MCP endpoint https://app.getrelaydesk.io/mcp to their assistant, which signs in over OAuth and can then read and update contacts, notes, tasks and deals. Deletes are turned off and the connector does not send SMS. It is not affiliated with Follow Up Boss, Zillow Group, Anthropic or OpenAI.
image: https://app.getrelaydesk.io/logo/relaydesk-1024.png
layout: provider
mcp_servers:
- description: 'Run Follow Up Boss from AI chat: ask about leads, get summaries, write notes and tasks back.'
  name: Relaydesk MCP server (Follow Up Boss connector)
  slug: io-getrelaydesk-relaydesk
modified: '2026-12-25'
name: Relaydesk
nav: Providers
network: true
overview: 'Relaydesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, CRM, Real Estate, and Follow Up Boss.


  Relaydesk''s developer surface includes authentication, documentation, FAQ, support, pricing, signup flow, and 14 more developer resources.'
plans:
- name: Relaydesk Plans Pricing
  plan_count: 1
  slug: getrelaydesk-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Relaydesk Rate Limits
  slug: getrelaydesk-io-rate-limits
scopes:
- name: Relaydesk Scopes
  scope_count: 1
  slug: getrelaydesk-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 25.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Relaydesk Authentication
  slug: getrelaydesk-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Relaydesk Domain Security
  slug: getrelaydesk-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getrelaydesk-io
tags:
- Company
- MCP
- CRM
- Real Estate
- Follow Up Boss
- AI Connectors
website: https://getrelaydesk.io/
---
