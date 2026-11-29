---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: MADDOG Agentic Access
  operation_count: 9
  slug: maddog-finance-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.maddog.finance
  baseurl_source: declared
  description: The Access API from MADDOG — 1 operation(s) for access.
  name: MADDOG Access API
  slug: maddog-finance-access-api
- baseURL: https://api.maddog.finance
  baseurl_source: declared
  description: The Backtesting API from MADDOG — 1 operation(s) for backtesting.
  name: MADDOG Backtesting API
  slug: maddog-finance-backtesting-api
- baseURL: https://api.maddog.finance
  baseurl_source: declared
  description: The Market data API from MADDOG — 1 operation(s) for market data.
  name: MADDOG Market data API
  slug: maddog-finance-market-data-api
- baseURL: https://api.maddog.finance
  baseurl_source: declared
  description: The Market statistics API from MADDOG — 3 operation(s) for market statistics.
  name: MADDOG Market statistics API
  slug: maddog-finance-market-statistics-api
- baseURL: https://api.maddog.finance
  baseurl_source: declared
  description: The Service API from MADDOG — 3 operation(s) for service.
  name: MADDOG Service API
  slug: maddog-finance-service-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/maddog-finance/agentic-access/maddog-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maddog-finance-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/maddog-finance/rules/maddog-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/maddog-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/maddog-finance/json-ld/maddog-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maddog-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/maddog-finance/vocabulary/maddog-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maddog-finance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/maddog-finance/data-model/maddog-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maddog-finance-data-model.yml
- group: design
  href: https://artifacts.apis.io/maddog-finance/errors/maddog-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maddog-finance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maddog-finance/conformance/maddog-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maddog-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maddog-finance/llms/maddog-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maddog-finance-llms.txt
- group: build
  href: https://artifacts.apis.io/maddog-finance/mcp/maddog-finance-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/maddog-finance-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/maddog-finance/mcp/maddog-finance-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maddog-finance-mcp.yml
- group: other
  href: https://artifacts.apis.io/maddog-finance/hosts/maddog-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maddog-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/maddog-finance/vendors/maddog-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maddog-finance-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://maddog.finance/docs
- group: company
  title: ''
  type: Blog
  url: https://maddog.finance/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.maddog.finance<!--
- group: docs
  title: ''
  type: APIReference
  url: https://api.maddog.finance/docs
- group: auth
  href: https://artifacts.apis.io/maddog-finance/authentication/maddog-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maddog-finance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maddog-finance/security/maddog-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maddog-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maddog.finance/
created: '2026-11-17'
description: MADDOG is an AI‑powered price‑action trading assistant that provides day‑traders and swing‑traders with probabilistic forecasts of market direction. Users receive five probability outcomes for a trading session, along with confidence grades and historical outcome rates. The service operates via an API key, offering a free trial of 10 calls per day and paid plans starting at $99.90 per month. MADDOG emphasizes educational analytics and does not give direct trade recommendations.
image: https://maddog.finance/og-m2-white.png
json_schemas:
- name: FreeKeyRequest
  property_count: 3
  slug: maddog-finance-free-key-request
jsonld:
- class_count: 3
  name: Maddog Finance Context
  property_count: 9
  slug: maddog-finance-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.maddog.finance.
  name: MADDOG MCP Server
  slug: maddog-finance-mcp-yml
modified: '2026-11-17'
name: MADDOG
nav: Providers
network: true
overview: 'MADDOG publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Access API, Backtesting API, Market data API, and 2 more. Tagged areas include Artificial Intelligence, Trading, Finance, Analytics, and Price-Action.


  The MADDOG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MADDOG''s developer surface includes documentation, engineering blog, API reference, authentication, and 15 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: MADDOG API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: maddog-finance-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 20.6
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 40.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MADDOG Authentication
  slug: maddog-finance-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MADDOG Domain Security
  slug: maddog-finance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maddog-finance
tags:
- Artificial Intelligence
- Trading
- Finance
- Analytics
- Price-Action
website: https://maddog.finance/
---
