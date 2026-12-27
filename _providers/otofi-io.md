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
    error_semantics: documented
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that connects Claude, ChatGPT and other MCP clients to an Otofi organization to work with leads, playbooks, knowledge documents, contacts and queues. Access is per user via OAuth 2.1
  name: Otofi MCP Server
  slug: otofi-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/otofi-io/integrations/otofi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/otofi-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/otofi-io/rate-limits/otofi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/otofi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/otofi-io/plans/otofi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otofi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/otofi-io/conventions/otofi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/otofi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/otofi-io/authentication/otofi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/otofi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/otofi-io/scopes/otofi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/otofi-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/otofi-io/errors/otofi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/otofi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/otofi-io/conformance/otofi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/otofi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/otofi-io/llms/otofi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otofi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/otofi-io/mcp/otofi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/otofi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/otofi-io/well-known/otofi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/otofi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/otofi-io/hosts/otofi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/otofi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/otofi-io/vendors/otofi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/otofi-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/otofi-io/security/otofi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otofi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otofi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.otofi.io/manual/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.otofi.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.otofi.io/register/
- group: start
  title: ''
  type: Login
  url: https://www.otofi.io/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.otofi.io/privacy-policy/
created: '2026-12-25'
description: Otofi is an AI phone system and contact center for small and midsize businesses. Callers say what they need and Otofi's AI voice agents book appointments, answer questions, route callers and follow up around the clock on the number the business already has, replacing traditional IVR phone trees. The platform combines inbound and outbound AI voice agents, a visual playbook builder for scripting agent behavior, a built-in CRM (contacts, companies, pipeline, tasks), call intelligence and real-time analytics, and offers an MCP server at api.otofi.io that lets Claude and ChatGPT work with an Otofi organization's leads, playbooks, knowledge, contacts and queues.
image: https://www.otofi.io/otofi-icon.png
layout: provider
mcp_servers:
- description: Official remote MCP server that connects Claude, ChatGPT and other MCP clients to one Otofi organization to work with leads, playbooks, knowledge documents, contacts and queues. Each user connects wit
  name: Otofi MCP Server
  slug: otofi-mcp-server
modified: '2026-12-25'
name: Otofi
nav: Providers
network: true
overview: 'Otofi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Voice Agents, Phone System, Contact Center, and CRM.


  Otofi''s developer surface includes authentication, documentation, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Otofi Plans Pricing
  plan_count: 3
  slug: otofi-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Otofi Rate Limits
  slug: otofi-io-rate-limits
scopes:
- name: Otofi Scopes
  scope_count: 1
  slug: otofi-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 26.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.35
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Otofi Authentication
  slug: otofi-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Otofi Domain Security
  slug: otofi-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: otofi-io
tags:
- Company
- AI Voice Agents
- Phone System
- Contact Center
- CRM
- Call Intelligence
- MCP
- Small Business
website: https://otofi.io/
---
