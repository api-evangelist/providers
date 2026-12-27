---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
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
api_count: 2
apis:
- description: Public remote Model Context Protocol server (Streamable HTTP) exposing read-only CS2 reference data, including skin search and per-wear prices, collections, cases with drop odds and ROI, Armory rotati
  name: SkinGrind MCP Server
  slug: skingrind-mcp-server
- description: Account-gated MCP server that adds the full trade-up scanner (list_tradeups, get_tradeup_detail, list_knife_tradeups, get_knife_tradeup_detail, get_top_rotating_tradeups, get_account_info) according t
  name: SkinGrind MCP Server (Account)
  slug: skingrind-mcp-pro-server
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/skingrind-com/plans/skingrind-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skingrind-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skingrind-com/conventions/skingrind-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skingrind-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skingrind-com/authentication/skingrind-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skingrind-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skingrind-com/scopes/skingrind-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skingrind-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/skingrind-com/llms/skingrind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skingrind-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/skingrind-com/mcp/skingrind-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skingrind-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skingrind-com/well-known/skingrind-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skingrind-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skingrind-com/hosts/skingrind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skingrind-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/skingrind-com/integrations/skingrind-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skingrind-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skingrind-com/vendors/skingrind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skingrind-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skingrind-com/security/skingrind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skingrind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skingrind.com/
- group: docs
  title: MCP Server
  type: Documentation
  url: https://www.skingrind.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skingrind.com/premium
- group: operate
  title: Discord
  type: Support
  url: https://discord.gg/u5Zkzz8EVB
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skingrind.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skingrind.com/privacy
- group: other
  title: ''
  type: Imprint
  url: https://www.skingrind.com/imprint
- group: other
  title: ''
  type: Disclaimer
  url: https://www.skingrind.com/disclaimer
- group: other
  title: SkinGrind iOS app
  type: MobileApp
  url: https://apps.apple.com/app/id6782622547
created: '2026-11-30'
description: SkinGrind is a Counter-Strike 2 (CS2) skin data and trading site operated by t-0 UG (haftungsbeschränkt) of Freiburg, Germany. It scans hourly market prices for profitable trade-up contracts, offers a trade-up calculator, a database of every CS2 skin, case, sticker, agent and charm with live prices, market indices and reports, case and Armory ROI rankings, and peer-to-peer skin trade listings. It publishes a remote Model Context Protocol (MCP) server at cloud.skingrind.com/mcp so AI assistants can look up prices, case odds, Armory value and trade-ups, plus iOS and Android apps.
examples:
- key_count: 3
  name: SkinGrind Mcp Initialize Response
  slug: skingrind-com-mcp-initialize-response
image: https://www.skingrind.com/opengraph-image?58473299d173355e
json_schemas:
- name: Skingrind Com Mcp Tools List
  property_count: 0
  slug: skingrind-com-mcp-tools-list
layout: provider
mcp_servers:
- description: 'Official remote MCP server (Streamable HTTP) from SkinGrind exposing read-only Counter-Strike 2 reference data: skins and per-wear prices, collections, cases with drop odds and ROI, Armory rotation va'
  name: SkinGrind MCP Server
  slug: skingrind-mcp-server
modified: '2026-11-30'
name: SkinGrind
nav: Providers
network: true
overview: 'SkinGrind is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Counter-Strike 2, Skins, and Marketplace.


  SkinGrind''s developer surface includes authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: SkinGrind Plans Pricing
  plan_count: 3
  slug: skingrind-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: SkinGrind Rate Limits
  slug: skingrind-com-rate-limits
scopes:
- name: SkinGrind Scopes
  scope_count: 1
  slug: skingrind-com-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 20.6
      score: 27.4
      weight: 0.15
    base: 24.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.4
    catalog_earned_first_party: 12.0
    catalog_gap: 60.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 26.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SkinGrind Authentication
  slug: skingrind-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SkinGrind Domain Security
  slug: skingrind-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skingrind-com
tags:
- Company
- Gaming
- Counter-Strike 2
- Skins
- Marketplace
- Trading
- Market Data
- MCP
website: https://www.skingrind.com/
---
