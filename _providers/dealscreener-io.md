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
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, read-only Model Context Protocol server over DealScreener's screened Spanish property auctions and bank-owned property. search_auctions filters by province, municipality, asset type, origin, m
  name: DealScreener MCP Server
  slug: dealscreener-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/dealscreener-io/plans/dealscreener-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealscreener-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dealscreener-io/conventions/dealscreener-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealscreener-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/dealscreener-io/llms/dealscreener-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dealscreener-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/dealscreener-io/mcp/dealscreener-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dealscreener-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/dealscreener-io/hosts/dealscreener-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dealscreener-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dealscreener-io/integrations/dealscreener-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dealscreener-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dealscreener-io/vendors/dealscreener-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dealscreener-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://dealscreener.io/
- group: auth
  href: https://artifacts.apis.io/dealscreener-io/security/dealscreener-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealscreener-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dealscreener.io/claude
- group: start
  title: ''
  type: GettingStarted
  url: https://dealscreener.io/claude
- group: commercial
  title: ''
  type: Pricing
  url: https://dealscreener.io/precios
- group: start
  title: ''
  type: Login
  url: https://dealscreener.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dealscreener.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dealscreener.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dealscreener.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DealScreenerES
created: '2026-12-24'
description: DealScreener is a deal screener for Spanish property run by Moraleja Ltd (London, UK). Every day it reads Spanish public auctions from the BOE Portal de Subastas, bank-owned stock and listings, values each asset the way a small developer would (residual land value, refurbishment margin) and gives a GO / WATCH / PASS verdict with a score, confidence and the list of what is still missing, each figure carrying its source and read date. Its public machine surface is a free, read-only remote MCP server (io.dealscreener/auctions) for searching screened auctions and reading a deal sheet; the REST paths are member-only. Screening only, not investment advice.
image: https://dealscreener.io/logo.png
layout: provider
mcp_servers:
- description: Remote, read-only MCP server over DealScreener's screened Spanish property auctions (BOE and others) and bank-owned stock. Published in the official MCP registry as io.dealscreener/auctions and docume
  name: DealScreener MCP server
  slug: dealscreener
modified: '2026-12-24'
name: DealScreener
nav: Providers
network: true
overview: 'DealScreener is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Auctions, Spain, and MCP.


  DealScreener''s developer surface includes documentation, getting-started guide, pricing, and 14 more developer resources.'
plans:
- name: DealScreener Plans Pricing
  plan_count: 4
  slug: dealscreener-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: DealScreener Rate Limits
  slug: dealscreener-io-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.59
  coverage:
    artifact_dirs: 11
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
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DealScreener Domain Security
  slug: dealscreener-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dealscreener-io
tags:
- Company
- Real Estate
- Property Auctions
- Spain
- MCP
- Investment Screening
- PropTech
website: https://dealscreener.io/
---
