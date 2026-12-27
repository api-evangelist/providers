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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SwiftPrism API provides access to market news, plans, features, languages, and trial/start links.
  name: SwiftPrism API
  slug: swiftprism-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/swiftprism-app/llms/swiftprism-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftprism-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/swiftprism-app/mcp/swiftprism-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swiftprism-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swiftprism-app/well-known/swiftprism-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swiftprism-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/swiftprism-app/hosts/swiftprism-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swiftprism-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/swiftprism-app/vendors/swiftprism-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swiftprism-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swiftprism.app/terms
- group: operate
  title: ''
  type: Support
  url: https://swiftprism.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swiftprism.app/privacy
- group: company
  title: ''
  type: Blog
  url: https://swiftprism.app/blog
- group: auth
  href: https://artifacts.apis.io/swiftprism-app/security/swiftprism-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftprism-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swiftprism.app/
created: '2026-11-25'
description: SwiftPrism provides institutional‑grade, near‑real‑time market news for US stocks and global economic events. The service delivers concise headlines in multiple languages within seconds of SEC filings, covering Nasdaq‑100 and S&P 500 stocks. It offers a subscription model starting at $9.95/month, targeting investors who need fast, language‑specific insights without financial advice.
image: https://swiftprism.app/brand/swiftprism-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at swiftprism.app.
  name: SwiftPrism MCP Server
  slug: swiftprism-app-mcp-yml
modified: '2026-11-25'
name: SwiftPrism
nav: Providers
network: true
overview: 'SwiftPrism is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, News, Multilingual, and Subscription.


  SwiftPrism''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 12.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SwiftPrism Domain Security
  slug: swiftprism-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftprism-app
tags:
- Finance
- Market Data
- News
- Multilingual
- Subscription
website: https://swiftprism.app/
---
