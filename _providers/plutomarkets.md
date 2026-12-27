---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
- description: Hosted remote Model Context Protocol server that connects a Pluto customer's own AI agent to their investment account. With OAuth consent (scopes mcp:read and mcp:trade) the agent can read holdings, v
  name: Pluto MCP Server
  slug: pluto-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/plutomarkets/plans/plutomarkets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plutomarkets-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/plutomarkets/authentication/plutomarkets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plutomarkets-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plutomarkets/scopes/plutomarkets-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plutomarkets-scopes.yml
- group: design
  href: https://artifacts.apis.io/plutomarkets/conformance/plutomarkets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plutomarkets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plutomarkets/llms/plutomarkets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plutomarkets-llms.txt
- group: agent
  href: https://artifacts.apis.io/plutomarkets/well-known/plutomarkets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plutomarkets-well-known.yml
- group: other
  href: https://artifacts.apis.io/plutomarkets/hosts/plutomarkets-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plutomarkets-hosts.yml
- group: build
  href: https://artifacts.apis.io/plutomarkets/integrations/plutomarkets-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plutomarkets-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plutomarkets/vendors/plutomarkets-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plutomarkets-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://pluto.markets/
- group: auth
  href: https://artifacts.apis.io/plutomarkets/security/plutomarkets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plutomarkets-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pluto.markets/produkter/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://pluto.markets/priser
- group: company
  title: ''
  type: Blog
  url: https://pluto.markets/blog
- group: start
  title: ''
  type: Login
  url: https://pluto.markets/login
- group: company
  title: ''
  type: Newsroom
  url: https://pluto.markets/presse
- group: company
  title: ''
  type: About
  url: https://pluto.markets/om-os
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.pluto.markets/terms/privacy_policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.pluto.markets/terms/terms_and_conditions.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pluto-markets/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@pluto.markets
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/pluto.markets/
- group: operate
  title: ''
  type: Support
  url: mailto:support@pluto.markets
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cdn.prod.pluto.markets/terms/privacy_policy.pdf
created: '2026-12-23'
description: Pluto.markets (Pluto.markets Fondsmæglerselskab A/S, CVR 42995851) is a Copenhagen-based, Y Combinator-backed investment platform regulated by the Danish FSA (Finanstilsynet) and registered under MiCA for crypto. Retail and company customers in Denmark, Norway and Sweden trade stocks, ETFs, funds and crypto with no minimum commission, plus themed Collections and the FairRente fund. Its developer-facing surface is a hosted remote MCP server that lets a customer's own AI assistant (Claude, ChatGPT, Grok) read their portfolio and prepare trades that the customer approves in the Pluto app.
image: https://framerusercontent.com/images/I2xN9g69lxSvNZO4gzQoq8YLM.png
layout: provider
mcp_servers:
- description: Pluto's hosted remote MCP server connects a customer's own AI assistant (Claude, Claude Code, ChatGPT, Grok or any MCP-capable client) to their Pluto investment account. The agent can read holdings, a
  name: Pluto
  slug: pluto
modified: '2026-12-23'
name: Pluto.markets
nav: Providers
network: true
overview: 'Pluto.markets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Brokerage, Stocks, and ETFs.


  Pluto.markets'' developer surface includes authentication, documentation, pricing, engineering blog, YouTube channel, support, and 18 more developer resources.'
plans:
- name: Pluto.markets Plans Pricing
  plan_count: 3
  slug: plutomarkets-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Pluto.markets Rate Limits
  slug: plutomarkets-rate-limits
scopes:
- name: Pluto.markets Scopes
  scope_count: 2
  slug: plutomarkets-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 20.6
      score: 37.4
      weight: 0.15
    base: 27.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pluto.markets Authentication
  slug: plutomarkets-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pluto.markets Domain Security
  slug: plutomarkets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plutomarkets
tags:
- Company
- Investing
- Brokerage
- Stocks
- ETFs
- Cryptocurrency
- Fintech
- MCP
- Denmark
- Agentic Investing
website: https://pluto.markets/
---
