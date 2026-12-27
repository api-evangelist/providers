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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP and SSE) that connects AI assistants and agents to a merchant's Shopify Admin, translating natural-language requests into Shopify Admin operations for product
  name: Gossiper Shopify Admin MCP Server
  slug: gossiper-shopify-admin-mcp-server
artifact_total: 7
common:
- group: docs
  title: ''
  type: Documentation
  url: https://gossiper.ai/en/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gossiper.ai/en/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://gossiper.ai/en/docs/getting-started/overview
- group: commercial
  href: https://artifacts.apis.io/gossiper-io/plans/gossiper-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gossiper-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/gossiper-io/authentication/gossiper-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gossiper-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gossiper-io/scopes/gossiper-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gossiper-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/gossiper-io/mcp/gossiper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gossiper-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gossiper-io/well-known/gossiper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gossiper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gossiper-io/hosts/gossiper-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gossiper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gossiper-io/integrations/gossiper-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gossiper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gossiper-io/vendors/gossiper-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gossiper-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gossiper-io/security/gossiper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gossiper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gossiper.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://gossiper.ai/en#pricing
- group: company
  title: ''
  type: Blog
  url: https://gossiper.ai/en/blog
- group: operate
  title: ''
  type: Support
  url: https://gossiper.ai/en/contact
- group: start
  title: ''
  type: Login
  url: https://gossiper.ai/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gossiper.ai/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gossiper.ai/en/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gossiper.ai/en/legal/privacy-policy
created: '2026-12-25'
description: Gossiper (gossiper.ai, Opfikon, Switzerland) builds slim AI-to-enterprise-software connectors, led by its hosted Shopify Admin MCP Server, which lets MCP-capable assistants such as Claude, ChatGPT and Mistral manage a Shopify store's products, orders, customers, inventory, collections and discounts in natural language behind built-in guardrails and permissions. The server is listed in the official MCP registry as ai.gossiper/shopify-admin-mcp and is secured with OAuth 2.0 or an API key; Gossiper also publishes the AI Hero assistant app on the Shopify App Store.
layout: provider
mcp_servers:
- description: Gossiper's hosted remote MCP server connects an MCP-capable AI assistant (Claude, ChatGPT, Mistral, agents) to a merchant's Shopify Admin, translating natural-language requests into Shopify Admin oper
  name: Gossiper Shopify Admin MCP Server
  slug: gossiper-mcp
modified: '2026-12-25'
name: Gossiper
nav: Providers
network: true
overview: 'Gossiper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Shopify, E-Commerce, and AI Agents.


  Gossiper''s developer surface includes documentation, changelog, getting-started guide, authentication, pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: Gossiper Plans Pricing
  plan_count: 4
  slug: gossiper-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Gossiper Rate Limits
  slug: gossiper-io-rate-limits
scopes:
- name: Gossiper Scopes
  scope_count: 1
  slug: gossiper-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 28.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 65.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gossiper Authentication
  slug: gossiper-io-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Gossiper Domain Security
  slug: gossiper-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gossiper-io
tags:
- Company
- MCP
- Shopify
- E-Commerce
- AI Agents
- Artificial Intelligence
- Store Management
website: https://gossiper.io/
---
