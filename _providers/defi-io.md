---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, keyless MCP server (Streamable HTTP, MCP Registry io.defi/mcp) that lets AI assistants check whether a DeFi URL is an official site (check_url), look up verified projects (search_projects, get
  name: defi.io MCP Server
  slug: defi-io-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/defi-io/plans/defi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/defi-io/conventions/defi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/defi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/defi-io/authentication/defi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/defi-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/defi-io/mcp/defi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/defi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/defi-io/hosts/defi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/defi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/defi-io/integrations/defi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/defi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/defi-io/vendors/defi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/defi-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/defi-io/security/defi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://defi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://defi.io/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://defi.io/pricing
- group: start
  title: ''
  type: Login
  url: https://defi.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://defi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://defi.io/privacy
created: '2026-12-24'
description: defi.io is a non-custodial DeFi site that lets people swap tokens on Ethereum, Base and Arbitrum (including cross-chain between them) with quotes sourced from Uniswap Labs and transactions signed by the user's own wallet, so defi.io never holds funds. It also verifies whether a DeFi URL is the official site of a protocol, exchange or wallet, detecting look-alike and typosquatted domains, and hosts public personal DeFi bookmark pages with verified and user-added links. A public, keyless MCP server (Streamable HTTP, listed in the MCP Registry as io.defi/mcp) exposes URL checking, project lookup, public page reading and swap quoting and building to AI assistants. The site is published primarily in Chinese with an English locale.
image: https://defi.io/og.png
layout: provider
mcp_servers:
- description: Official public, keyless MCP server operated by defi.io (MCP Registry name io.defi/mcp), documented on https://defi.io/connect. Tool list below is the verbatim tools/list response returned by the live
  name: defi.io MCP Server
  slug: defi-io-mcp-server
modified: '2026-12-24'
name: defi.io
nav: Providers
network: true
overview: 'defi.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Cryptocurrency, Token Swap, and Ethereum.


  defi.io''s developer surface includes authentication, documentation, pricing, and 11 more developer resources.'
plans:
- name: defi.io Plans Pricing
  plan_count: 7
  slug: defi-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: defi.io Rate Limits
  slug: defi-io-rate-limits
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: defi.io Authentication
  slug: defi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: defi.io Domain Security
  slug: defi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: defi-io
tags:
- Company
- DeFi
- Cryptocurrency
- Token Swap
- Ethereum
- Phishing Protection
- MCP
website: https://defi.io/
---
