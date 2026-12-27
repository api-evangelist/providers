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
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) at https://travel.augworlds.ai/mcp. Clients authenticate with OAuth 2.1 — the client registers itself and runs authorization_code + PKCE with a b
  name: Travel World MCP Server
  slug: travel-world-mcp-server
- description: 'Agent-to-Agent surface declared by the A2A 1.0 agent card at https://travel.augworlds.ai/.well-known/agent-card.json: a JSONRPC binding at https://travel.augworlds.ai/a2a secured by a Travel World-iss'
  name: Travel World A2A Agent
  slug: travel-world-a2a-agent
artifact_total: 8
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://augworlds.ai/
- group: company
  title: ''
  type: Website
  url: https://augworlds.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://augworlds.ai/mcp
- group: start
  title: ''
  type: SignUp
  url: https://augworlds.ai/
- group: start
  title: ''
  type: Login
  url: https://travel.augworlds.ai/api/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travel.augworlds.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travel.augworlds.ai/terms
- group: agent
  href: https://artifacts.apis.io/augworlds-ai/mcp/augworlds-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/augworlds-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/augworlds-ai/a2a/augworlds-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/augworlds-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/augworlds-ai/well-known/augworlds-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/augworlds-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/augworlds-ai/scopes/augworlds-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/augworlds-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/augworlds-ai/authentication/augworlds-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/augworlds-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/augworlds-ai/conformance/augworlds-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/augworlds-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/augworlds-ai/conventions/augworlds-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/augworlds-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/augworlds-ai/errors/augworlds-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/augworlds-ai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/augworlds-ai/rate-limits/augworlds-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/augworlds-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/augworlds-ai/plans/augworlds-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/augworlds-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/augworlds-ai/llms/augworlds-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/augworlds-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/augworlds-ai/security/augworlds-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augworlds-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/augworlds-ai/terms/augworlds-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/augworlds-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/augworlds-ai/privacy/augworlds-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/augworlds-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/augworlds-ai/eligibility/augworlds-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/augworlds-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/augworlds-ai/ai-preferences/augworlds-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/augworlds-ai-ai-preferences.yml
created: '2026-09-19'
description: Travel World is the agent-native travel product of Augmented Worlds (augworlds.ai), an invite-only private beta in which members get a personal travel agent that searches and compares real flights and hotels, checks airline flight status by number, pulls city guides, and shapes results with saved loyalty programs and preferences, then hands checkout to the member as a Stripe Link so nothing is charged without a human present. It is exposed to agents as a remote MCP server gated by OAuth 2.1 (dynamic client registration + PKCE) or a tvl_ personal access token, and as an A2A 1.0 agent card with a bearer-gated JSON-RPC endpoint, both on travel.augworlds.ai. No REST contract, SDK or CLI is published; membership is free but by invitation.
image: https://travel.augworlds.ai/favicon.ico
layout: provider
mcp_servers:
- description: 'Travel World operates ONE remote MCP server at https://travel.augworlds.ai/mcp (Streamable HTTP, hosted on Vercel). It is gated: an anonymous POST tools/list or initialize returns HTTP 401 {"error":"U'
  name: Travel World MCP Server
  slug: augworlds-ai-mcp-yml
modified: '2026-09-19'
name: Travel World
nav: Providers
network: true
overview: 'Travel World is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Hotels, and Travel Agent.


  Travel World''s developer surface includes pricing, documentation, signup flow, authentication, and 19 more developer resources.'
plans:
- name: Travel World Plans Pricing
  plan_count: 1
  slug: augworlds-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Travel World Rate Limits
  slug: augworlds-ai-rate-limits
scopes:
- name: Travel World Scopes
  scope_count: 6
  slug: augworlds-ai-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 28.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augworlds-ai/augworlds-ai-2026-10-11T100829.png
security:
- kind: authentication
  name: Travel World Authentication
  slug: augworlds-ai-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Travel World Domain Security
  slug: augworlds-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: augworlds-ai
tags:
- Company
- Travel
- Flights
- Hotels
- Travel Agent
- MCP
- A2A
- AI Agents
- OAuth
- Marketplace
- Authentication
website: https://augworlds.ai/
---
