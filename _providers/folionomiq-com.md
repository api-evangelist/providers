---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/folionomiq-com/llms/folionomiq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/folionomiq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/folionomiq-com/mcp/folionomiq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/folionomiq-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/folionomiq-com/hosts/folionomiq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/folionomiq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/folionomiq-com/vendors/folionomiq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/folionomiq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://folionomiq.com/terms
- group: auth
  href: https://artifacts.apis.io/folionomiq-com/security/folionomiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/folionomiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://folionomiq.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://folionomiq.com/mcp
  - status: 200
    url: https://folionomiq.com/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: Folionomiq provides a portfolio analytics platform that measures exposure across funds, purchases, sales, and swaps using real daily price data since 1990. It offers no account, advice, or forecasts, focusing on transparent historical performance for investors.
layout: provider
mcp_servers:
- description: Remote MCP server at folionomiq.com.
  name: Folionomiq MCP Server
  slug: folionomiq-com-mcp-yml
modified: '2026-11-08'
name: Folionomiq
nav: Providers
network: true
overview: Folionomiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Portfolio, Analytics, Investment, and Data.
random_paper: 9
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/folionomiq-com/folionomiq-com-2026-12-08T210327.png
security:
- kind: domain-security
  name: Folionomiq Domain Security
  slug: folionomiq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: folionomiq-com
tags:
- Finance
- Portfolio
- Analytics
- Investment
- Data
website: https://folionomiq.com/
---
