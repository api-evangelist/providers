---
access_model:
  confidence: medium
  label: Customer-only
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://www.bluefishai.com/contact/sales
  - https://platform.bluefishai.com/connected-apps/authorize
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, first-party remote Model Context Protocol server that makes the Bluefish AI platform callable by agents over Streamable HTTP. It is protected by OAuth 2.1 and requires the mcp:connect scope; a
  name: Bluefish AI MCP Server
  slug: bluefish-ai-mcp
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.bluefishai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bluefishai.com/blog
- group: start
  title: ''
  type: Login
  url: https://platform.bluefishai.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.bluefishai.com/contact/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluefishai.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluefishai.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bluefish-ai/security/bluefish-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluefish-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bluefish-ai/llms/bluefish-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluefish-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/bluefish-ai/mcp/bluefish-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bluefish-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bluefish-ai/authentication/bluefish-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluefish-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bluefish-ai/scopes/bluefish-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bluefish-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/bluefish-ai/well-known/bluefish-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluefish-ai-well-known.yml
- group: design
  href: https://artifacts.apis.io/bluefish-ai/conformance/bluefish-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluefish-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bluefish-ai/plans/bluefish-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluefish-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bluefish-ai/rate-limits/bluefish-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bluefish-ai-rate-limits.yml
created: '2026-07-17'
description: Bluefish AI is an enterprise AI marketing platform built for Fortune 500 brands to gain visibility and control over how they are represented across AI channels. The platform spans AI monitoring of brand reputation in AI-native experiences, generative engine optimization (GEO) to improve performance across AI search, GEO measurement frameworks, AI brand safety and accuracy verification, and agentic commerce tooling for AI-driven buying journeys. It serves search, content, brand, and PR teams. Founded by martech veterans whose prior advertising technologies are now owned by Microsoft and Meta, and backed by enterprise and AI investors including Bloomberg Beta and Threshold Ventures, with a $43M Series B in 2026. Bluefish publishes no developer documentation, OpenAPI definition, or SDKs, but it does operate a live first-party remote MCP server at platform.bluefishai.com/mcp, protected by OAuth 2.1 with full RFC 9728 and RFC 8414 discovery and offered to customers as a connected
  app.
image: https://framerusercontent.com/images/HAib9zYaCuHpzLWP2A6EcUxHGM.png
layout: provider
mcp_servers:
- description: Remote MCP server at platform.bluefishai.com over HTTP requiring OAuth; 1 tool listed.
  name: Bluefish AI MCP Server
  slug: bluefish-ai
modified: '2026-08-13'
name: Bluefish AI
nav: Providers
network: true
overview: 'Bluefish AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Generative Engine Optimization, and Brand Safety.


  Bluefish AI''s developer surface includes engineering blog, support, authentication, and 12 more developer resources.'
plans:
- name: Bluefish AI Plans Pricing
  plan_count: 0
  slug: bluefish-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Bluefish AI Rate Limits
  slug: bluefish-ai-rate-limits
scopes:
- name: Bluefish AI Scopes
  scope_count: 7
  slug: bluefish-ai-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 16.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluefish-ai/bluefish-ai-2026-07-25T203448.png
security:
- kind: authentication
  name: Bluefish AI Authentication
  slug: bluefish-ai-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Bluefish AI Domain Security
  slug: bluefish-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluefish-ai
tags:
- Company
- Marketing
- Artificial Intelligence
- Generative Engine Optimization
- Brand Safety
- Agentic Commerce
- Analytics
- MCP
- Agents
website: https://www.bluefishai.com/
---
