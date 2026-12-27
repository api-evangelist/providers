---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
- description: 'Hosted remote MCP server (streamable HTTP) that exposes Brandlio''s tool catalog over connected advertising, analytics, commerce and Google Workspace accounts: performance reporting, anomaly and wasted'
  name: Brandlio MCP Server
  slug: brandlio-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/brandlio-io/rate-limits/brandlio-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandlio-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandlio-io/plans/brandlio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandlio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brandlio-io/conventions/brandlio-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandlio-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/brandlio-io/authentication/brandlio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandlio-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandlio-io/scopes/brandlio-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandlio-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/brandlio-io/llms/brandlio-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandlio-io-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/brandlio-io/llms/brandlio-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandlio-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/brandlio-io/mcp/brandlio-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brandlio-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandlio-io/well-known/brandlio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandlio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/brandlio-io/hosts/brandlio-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brandlio-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brandlio-io/integrations/brandlio-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brandlio-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brandlio-io/vendors/brandlio-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brandlio-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brandlio-io/security/brandlio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandlio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brandlio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.brandlio.io/docs
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.brandlio.io/docs
- group: operate
  title: ''
  type: Support
  url: https://support.brandlio.io/
- group: company
  title: ''
  type: Blog
  url: https://www.brandlio.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brandlio.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.brandlio.io/login?tab=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brandlio.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brandlio.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brandlio-io
- group: company
  title: ''
  type: About
  url: https://www.brandlio.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.brandlio.io/data-deletion
created: '2026-12-24'
description: Brandlio, built by Metrics Masters (Metrics Masters Solutions LLC), is an AI operations platform for performance marketers and ecommerce teams. Its hosted remote Model Context Protocol server, Brandlio MCP, connects Google Ads, Meta, Amazon Ads and Seller Central, Microsoft Advertising, TikTok, LinkedIn, Shopify, WooCommerce, Stripe, GA4, Search Console, Merchant Center and Google Workspace data to Claude, ChatGPT, Cursor, Windsurf or any MCP-compatible client through one OAuth 2.1 endpoint, exposing read, reporting, diagnosis and approval-gated write tools plus packaged diagnosis skills. Brandlio publishes no REST API of its own; the MCP server is the developer surface.
image: https://www.brandlio.io/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.brandlio.io over streamable HTTP requiring OAuth; 298 tools listed.
  name: Brandlio MCP
  slug: io-brandlio-brandlio-mcp
modified: '2026-12-24'
name: Brandlio
nav: Providers
network: true
overview: 'Brandlio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Marketing, Advertising, and E-Commerce.


  Brandlio''s developer surface includes authentication, documentation, support, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Brandlio Plans Pricing
  plan_count: 4
  slug: brandlio-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 8
  name: Brandlio Rate Limits
  slug: brandlio-io-rate-limits
scopes:
- name: Brandlio Scopes
  scope_count: 2
  slug: brandlio-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 29.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Brandlio Authentication
  slug: brandlio-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Brandlio Domain Security
  slug: brandlio-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brandlio-io
tags:
- Company
- MCP
- Marketing
- Advertising
- E-Commerce
- Analytics
- AI Agents
- PPC
website: https://www.brandlio.io/
---
