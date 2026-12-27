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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Siftly's hosted remote Model Context Protocol server. AI assistants such as Claude, ChatGPT, Cursor and VS Code connect over Streamable HTTP, sign in with a Siftly account through OAuth, and read work
  name: Siftly MCP Server
  slug: siftly-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/siftly/rate-limits/siftly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/siftly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/siftly/plans/siftly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siftly-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/siftly/authentication/siftly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/siftly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/siftly/scopes/siftly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/siftly-scopes.yml
- group: design
  href: https://artifacts.apis.io/siftly/lifecycle/siftly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/siftly-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/siftly/llms/siftly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siftly-llms.txt
- group: other
  href: https://artifacts.apis.io/siftly/a2a/siftly-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/siftly-a2a.yml
- group: agent
  href: https://artifacts.apis.io/siftly/mcp/siftly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/siftly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/siftly/well-known/siftly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siftly-well-known.yml
- group: other
  href: https://artifacts.apis.io/siftly/hosts/siftly-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/siftly-hosts.yml
- group: build
  href: https://artifacts.apis.io/siftly/integrations/siftly-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/siftly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/siftly/vendors/siftly-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/siftly-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.siftly.ai/
- group: auth
  href: https://artifacts.apis.io/siftly/security/siftly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siftly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siftly.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.siftly.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.siftly.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://siftly.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://siftly.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siftly.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://siftly.ai/help
- group: start
  title: ''
  type: Login
  url: https://app.siftly.ai/
- group: other
  title: ''
  type: Leadership
  url: https://siftly.ai/team
- group: company
  title: ''
  type: About
  url: https://siftly.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/siftly-ai
- group: other
  title: ''
  type: X
  url: https://x.com/siftlyai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Siftly-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://siftly.ai/privacy
created: '2026-12-23'
description: Siftly (Tingo Tech, Inc., backed by Y Combinator) is a Generative Engine Optimization (GEO) platform that helps businesses measure and grow their visibility in AI search — ChatGPT, Gemini, Claude, Copilot and Google AI Overviews. It tracks brand mentions, share of voice and the pages AI engines cite, generates GEO-optimized content that publishes to WordPress, Webflow, Ghost, Sanity and other CMSs, tracks AI crawler traffic, and offers a Shopping edition for Shopify and Google Merchant Center catalogs. Its programmatic surface is a hosted, OAuth-secured remote MCP server.
image: https://siftly.ai/og-image.png
layout: provider
mcp_servers:
- description: Siftly's hosted remote MCP server. AI assistants (Claude, ChatGPT, Cursor, Claude Code, VS Code, Grok, Windsurf, Zed, Cline) connect with one URL and sign in with a Siftly account to read GEO data (vi
  name: Siftly MCP Server
  slug: siftly-mcp-server
modified: '2026-12-23'
name: Siftly
nav: Providers
network: true
overview: 'Siftly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Generative Engine Optimization, AI Search, Marketing, and SEO.


  Siftly''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, YouTube channel, and 21 more developer resources.'
plans:
- name: Siftly Plans Pricing
  plan_count: 5
  slug: siftly-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Siftly Rate Limits
  slug: siftly-rate-limits
scopes:
- name: Siftly Scopes
  scope_count: 1
  slug: siftly-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Siftly Authentication
  slug: siftly-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Siftly Domain Security
  slug: siftly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: siftly
tags:
- Company
- Generative Engine Optimization
- AI Search
- Marketing
- SEO
- Brand Monitoring
- Content Generation
- MCP
website: https://siftly.ai/
---
