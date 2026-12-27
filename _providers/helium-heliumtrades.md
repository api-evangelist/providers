---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing Helium's news search, source and article bias analysis, balanced news, meme search, ticker data, ML option pricing, historical options chains and top short/l
  name: Helium MCP Server
  slug: helium
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/helium-heliumtrades/plans/helium-heliumtrades-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helium-heliumtrades-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/helium-heliumtrades/llms/helium-heliumtrades-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helium-heliumtrades-llms.txt
- group: agent
  href: https://artifacts.apis.io/helium-heliumtrades/mcp/helium-heliumtrades-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helium-heliumtrades-mcp.yml
- group: other
  href: https://artifacts.apis.io/helium-heliumtrades/hosts/helium-heliumtrades-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helium-heliumtrades-hosts.yml
- group: build
  href: https://artifacts.apis.io/helium-heliumtrades/integrations/helium-heliumtrades-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/helium-heliumtrades-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/helium-heliumtrades/vendors/helium-heliumtrades-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helium-heliumtrades-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://heliumtrades.com/news/
- group: start
  title: ''
  type: Login
  url: https://heliumtrades.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://heliumtrades.com/forecast/TEAM/
- group: docs
  title: ''
  type: Documentation
  url: https://heliumtrades.com/forecast/DOCS/
- group: company
  title: ''
  type: Blog
  url: https://heliumtrades.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://heliumtrades.com/feed/
- group: auth
  href: https://artifacts.apis.io/helium-heliumtrades/security/helium-heliumtrades-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helium-heliumtrades-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heliumtrades.com/mcp-page/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  title: ''
  type: Pricing
  url: https://heliumtrades.com/mcp-page/
created: '2026-05-28'
description: Helium (heliumtrades.com) provides news with media bias scoring, AI-synthesized balanced news, live market data for stocks, ETFs and crypto, and machine-learning options pricing and volatility strategy rankings. It is delivered to agents through a remote Streamable HTTP MCP server at https://heliumtrades.com/mcp, listed in the official MCP registry as io.github.connerlambden/helium-mcp, free without sign-up for a limited number of queries and then billed per query with an API key.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/helium-heliumtrades.png
layout: provider
mcp_servers:
- description: Remote MCP server at heliumtrades.com over streamable HTTP; 10 tools listed.
  name: Helium MCP Server
  slug: helium-mcp-server
modified: '2026-12-07'
name: Helium
nav: Providers
network: true
overview: 'Helium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Public APIs, MCP, Options Pricing, and Market Data.


  Helium''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Helium Plans Pricing
  plan_count: 2
  slug: helium-heliumtrades-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 17.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 78.3
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helium-heliumtrades/helium-heliumtrades-2026-06-20T182624.png
security:
- kind: domain-security
  name: Helium Domain Security
  slug: helium-heliumtrades-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helium-heliumtrades
tags:
- Finance
- Public APIs
- MCP
- Options Pricing
- Market Data
- News
- Media Bias
website: https://heliumtrades.com/mcp-page/
---
