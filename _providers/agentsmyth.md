---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth-protected remote Model Context Protocol endpoint served from the AgentSmyth Kong Enterprise gateway. An unauthenticated POST of an MCP tools/list request returns HTTP 401 with an RFC 9728 WWW-Au
  name: AgentSmyth MCP Server
  slug: agentsmyth-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://agentsmyth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.agentsmyth.com/
- group: start
  title: ''
  type: SignUp
  url: https://9dlk6s8r2pl.typeform.com/to/zLCApa1Y
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentsmyth.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentsmyth.com/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://agentsmyth.com/institutional-trust
- group: auth
  href: https://artifacts.apis.io/agentsmyth/conformance/agentsmyth-conformance.yml
  title: ''
  type: Compliance
  url: conformance/agentsmyth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentsmyth/llms/agentsmyth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsmyth-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentsmyth/well-known/agentsmyth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentsmyth-well-known.yml
- group: agent
  href: https://artifacts.apis.io/agentsmyth/mcp/agentsmyth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentsmyth-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentsmyth/authentication/agentsmyth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsmyth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentsmyth/scopes/agentsmyth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentsmyth-scopes.yml
- group: design
  href: https://artifacts.apis.io/agentsmyth/conformance/agentsmyth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsmyth-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentsmyth/conventions/agentsmyth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentsmyth-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentsmyth/lifecycle/agentsmyth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentsmyth-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/agentsmyth/security/agentsmyth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsmyth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/agentsmyth/plans/agentsmyth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentsmyth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentsmyth/rate-limits/agentsmyth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentsmyth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentsmyth/terms/agentsmyth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentsmyth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentsmyth/privacy/agentsmyth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentsmyth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentsmyth/compliance/agentsmyth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agentsmyth-compliance.yml
- group: other
  href: https://artifacts.apis.io/agentsmyth/eligibility/agentsmyth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentsmyth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentsmyth/ai-preferences/agentsmyth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentsmyth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentsmyth/data-license/agentsmyth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentsmyth-data-license.yml
created: '2026-09-12'
description: AgentSmyth is a New York based financial-technology company building autonomous AI agents for institutional trading and investment research. The platform orchestrates a set of specialized agents - Macro, Sentiment, Quant, Options and Earnings, plus an Agent Wealth beta - that compress the research-to-trade workflow from hours to seconds and return cited, auditable market intelligence to traders, hedge funds, banks and asset managers. Delivery is an enterprise SaaS desk with per-tenant isolation, SSO/SAML with SCIM, model allow/deny governance and optional VPC/on-prem inference. The company runs a Kong Enterprise API gateway at api.agentsmyth.com, a private Kong Konnect developer portal, and an OAuth-protected remote MCP server that exposes the agent desk to MCP clients. Founded in 2024 by Pulkit Jaiswal, Daniel McCooey and Robert DiFazio, it has raised 11.2M dollars including an 8.7M dollar seed co-led by FinTech Collective and Thomson Reuters, with BNY participating through
  its Ascent program.
image: https://cdn.sanity.io/images/rpz1t3s7/production/92d6674aeab06f9dfd19cbe31b81923ac1c1a9f7-128x128.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.agentsmyth.com over HTTP requiring OAuth.
  name: AgentSmyth MCP Server
  slug: agentsmyth
modified: '2026-09-12'
name: AgentSmyth
nav: Providers
network: true
overview: 'AgentSmyth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Capital Markets, Artificial Intelligence, AI Agents, and Trading.


  AgentSmyth''s developer surface includes signup flow, authentication, and 22 more developer resources.'
plans:
- name: AgentSmyth Plans Pricing
  plan_count: 0
  slug: agentsmyth-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: AgentSmyth Rate Limits
  slug: agentsmyth-rate-limits
scopes:
- name: AgentSmyth Scopes
  scope_count: 4
  slug: agentsmyth-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.75
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentsmyth/agentsmyth-2026-10-11T093237.png
security:
- kind: authentication
  name: AgentSmyth Authentication
  slug: agentsmyth-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AgentSmyth Domain Security
  slug: agentsmyth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentsmyth
tags:
- Financial Services
- Capital Markets
- Artificial Intelligence
- AI Agents
- Trading
- Investment Research
- Market Intelligence
- MCP
- Agent-Native
- Fintech
website: https://agentsmyth.com/
---
