---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, remotely hosted Model Context Protocol server operated by SellerX at mcp.sellerx.com. The endpoint requires an OAuth 2.1 bearer token, so the tool manifest is auth-gated, but the server publis
  name: SellerX MCP Server
  slug: mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.sellerx.com/blog/
- group: auth
  href: https://artifacts.apis.io/sellerx/security/sellerx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellerx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sellerx.com/
- group: company
  title: ''
  type: About
  url: https://www.sellerx.com/about/
- group: other
  title: ''
  type: Products
  url: https://www.sellerx.com/brands/
- group: company
  title: ''
  type: Careers
  url: https://www.sellerx.com/work-with-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sellerx.com/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.sellerx.com/imprint
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kwcommerce
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seller-x
- group: agent
  href: https://artifacts.apis.io/sellerx/mcp/sellerx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sellerx-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sellerx/authentication/sellerx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sellerx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sellerx/scopes/sellerx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sellerx-scopes.yml
- group: agent
  href: https://artifacts.apis.io/sellerx/well-known/sellerx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sellerx-well-known.yml
- group: design
  href: https://artifacts.apis.io/sellerx/conformance/sellerx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sellerx-conformance.yml
- group: other
  href: https://artifacts.apis.io/sellerx/privacy/sellerx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sellerx-privacy-policy.yml
created: '2026-08-05'
description: SellerX is a Berlin-based consumer-brand builder, founded in 2020, that acquires, operates and scales everyday consumer products into omnichannel global brands. Originally one of Europe's largest Amazon FBA aggregators, it merged with KW Commerce in 2021 and with the US aggregator Elevate Brands in 2023, and has since repositioned itself from an aggregator into a brand builder. The group operates 20+ brands and 25k+ products across 10+ countries from hubs in Berlin, London, Manila and Dongguan, and has raised more than $750M in equity and debt from Sofina, L Catterton, Cherry Ventures, Felix Capital, 83North, an ADIA subsidiary, BlackRock and Victory Park Capital. SellerX sells consumer goods to consumers through marketplaces and its own channels; it publishes no public API, developer portal, SDK or machine-readable specification of its own.
image: https://www.sellerx.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sellerx.com over HTTP.
  name: SellerX MCP Server
  slug: sellerx
modified: '2026-10-06'
name: SellerX
nav: Providers
network: true
overview: 'SellerX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Consumer Brand, Retail, and Amazon Aggregator.


  SellerX''s developer surface includes engineering blog, legal docs, authentication, and 13 more developer resources.'
random_paper: 7
scopes:
- name: SellerX Scopes
  scope_count: 1
  slug: sellerx-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 16.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sellerx/sellerx-2026-09-02T154822.png
security:
- kind: authentication
  name: SellerX Authentication
  slug: sellerx-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SellerX Domain Security
  slug: sellerx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sellerx
tags:
- Company
- E-Commerce
- Consumer Brand
- Retail
- Amazon Aggregator
- Marketplace-Seller
- Consumer Packaged Goods
- Germany
website: https://www.sellerx.com/
---
