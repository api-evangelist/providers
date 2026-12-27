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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://foliofact.com
  baseurl_source: declared
  description: Read-only API for the tracked investor funds, their quarterly filings, holdings, and the companies they own, plus insider transactions, financial series, and implied volatility.
  name: FolioFact API
  slug: foliofact-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/foliofact-com/plans/foliofact-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foliofact-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foliofact-com/conformance/foliofact-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foliofact-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foliofact-com/llms/foliofact-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foliofact-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/foliofact-com/mcp/foliofact-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foliofact-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/foliofact-com/well-known/foliofact-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foliofact-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/foliofact-com/hosts/foliofact-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foliofact-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foliofact.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foliofact.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://foliofact.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://foliofact.com/funds/deepwater-asset-management/holdings/TEAM
- group: docs
  title: ''
  type: Documentation
  url: https://foliofact.com/funds/fundsmith/holdings/DOCS
- group: company
  title: ''
  type: Blog
  url: https://foliofact.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://foliofact.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/foliofact-com/security/foliofact-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foliofact-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foliofact.com/
created: '2026-11-08'
description: FolioFact provides evidence‑led stock research by turning public SEC 13F filings into a focused research surface. Users can see what notable investors hold, buy, sell, and concentrate in, with tools to track funds, check source filings, and follow stocks for new evidence. The platform aims to democratize institutional investment insights for all.
image: https://foliofact.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at foliofact.com.
  name: FolioFact MCP Server
  slug: foliofact-com-mcp-yml
modified: '2026-11-08'
name: FolioFact
nav: Providers
network: true
overview: 'FolioFact is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Research, SEC Filings, and Fund Holdings.


  FolioFact''s developer surface includes pricing, documentation, engineering blog, API reference, and 11 more developer resources.'
plans:
- name: FolioFact Plans Pricing
  plan_count: 2
  slug: foliofact-com-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 30.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 41.1
    developer_ergonomics: 18.6
    discoverability: 78.3
    operational_transparency: 0.0
  previous_composite: 31.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/foliofact-com/foliofact-com-2026-12-08T210327.png
security:
- kind: domain-security
  name: FolioFact Domain Security
  slug: foliofact-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: foliofact-com
tags:
- Stock Research
- SEC Filings
- Fund Holdings
website: https://foliofact.com/
---
