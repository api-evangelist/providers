---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/marketeyeslive-com/llms/marketeyeslive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketeyeslive-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketeyeslive-com/mcp/marketeyeslive-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marketeyeslive-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/marketeyeslive-com/hosts/marketeyeslive-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketeyeslive-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketeyeslive-com/vendors/marketeyeslive-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketeyeslive-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketeyeslive.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://marketeyeslive.com/Support
- group: auth
  href: https://artifacts.apis.io/marketeyeslive-com/security/marketeyeslive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketeyeslive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketeyeslive.com/
coverage:
  checked: '2026-11-18'
  detail: Documentation at https://marketeyeslive.com/api returns a JavaScript‑rendered HTML page with no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec.
  evidence:
  - status: 200
    url: https://marketeyeslive.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Market Eyes Live provides research, scoring, and educational tools for U.S. stocks, ETFs, and mortgage rates. It offers plain‑English ratings on over 11,000 tickers, daily updates, and a free trial, without giving personalized investment or mortgage advice. The platform is built by MEL Technologies LLC and aims to help users understand market signals and rate confidence.
image: https://marketeyeslive.com/og-image.png?v=20261103
layout: provider
mcp_servers:
- description: Remote MCP server at marketeyeslive.com.
  name: Market Eyes Live MCP Server
  slug: marketeyeslive-com-mcp-yml
modified: '2026-11-17'
name: Market Eyes Live
nav: Providers
network: true
overview: 'Market Eyes Live is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Stock Market, Research, Ratings, and Mortgage.


  Market Eyes Live''s developer surface includes support and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marketeyeslive-com/marketeyeslive-com-2026-12-08T230204.png
security:
- kind: domain-security
  name: Market Eyes Live Domain Security
  slug: marketeyeslive-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marketeyeslive-com
tags:
- Finance
- Stock Market
- Research
- Ratings
- Mortgage
website: https://marketeyeslive.com/
---
