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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Silicon Floor Agentic Access
  operation_count: 45
  slug: siliconfloor-com-agentic-access
  summary_line: 45 operations
api_count: 1
apis:
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: 'Company identities, listed or not: names, SEC CIK, LEI, listing state.'
  name: Silicon Floor Companies API
  slug: siliconfloor-com-companies-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: SEC filings, events, and what changed.
  name: Silicon Floor Filings API
  slug: siliconfloor-com-filings-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: 'Filed figures: statements, one figure''s history, dividends.'
  name: Silicon Floor Fundamentals API
  slug: siliconfloor-com-fundamentals-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: 'Directors and officers: holdings and trades, from Forms 3, 4 and 5.'
  name: Silicon Floor Insiders API
  slug: siliconfloor-com-insiders-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: 'The whole universe: desk, sectors, weights, short interest.'
  name: Silicon Floor Market API
  slug: siliconfloor-com-market-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: Service availability, data sources, and this API's own description.
  name: Silicon Floor Meta API
  slug: siliconfloor-com-meta-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: AI and semiconductor news, tagged by company.
  name: Silicon Floor News API
  slug: siliconfloor-com-news-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: 'Who owns what: 13F, 13D/G, funds, holders, quarterly flows.'
  name: Silicon Floor Ownership API
  slug: siliconfloor-com-ownership-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: Daily and 5-minute bars, indicators.
  name: Silicon Floor Prices API
  slug: siliconfloor-com-prices-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: Ready-made lists and head-to-head comparisons.
  name: Silicon Floor Screens API
  slug: siliconfloor-com-screens-api
- baseURL: https://siliconfloor.com
  baseurl_source: declared
  description: The signal log, and what each signal type has been worth.
  name: Silicon Floor Signals API
  slug: siliconfloor-com-signals-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/siliconfloor-com/capabilities/siliconfloor-com-capability-edges.yml
  title: Silicon Floor Business Capability Map
  type: CapabilityMap
  url: capabilities/siliconfloor-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/siliconfloor-com/agentic-access/siliconfloor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/siliconfloor-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/siliconfloor-com/rules/siliconfloor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/siliconfloor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/siliconfloor-com/vocabulary/siliconfloor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siliconfloor-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/siliconfloor-com/security/siliconfloor-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/siliconfloor-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/siliconfloor-com/errors/siliconfloor-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/siliconfloor-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/siliconfloor-com/conformance/siliconfloor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siliconfloor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siliconfloor-com/llms/siliconfloor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siliconfloor-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/siliconfloor-com/mcp/siliconfloor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/siliconfloor-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/siliconfloor-com/well-known/siliconfloor-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/siliconfloor-com-security.txt
- group: agent
  href: https://artifacts.apis.io/siliconfloor-com/well-known/siliconfloor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siliconfloor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/siliconfloor-com/hosts/siliconfloor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siliconfloor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/siliconfloor-com/vendors/siliconfloor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siliconfloor-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://siliconfloor.com/news
- group: auth
  href: https://artifacts.apis.io/siliconfloor-com/security/siliconfloor-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/siliconfloor-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/siliconfloor-com/security/siliconfloor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siliconfloor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siliconfloor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://siliconfloor.com/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://siliconfloor.com/docs/mcp
- group: operate
  title: ''
  type: StatusPage
  url: https://siliconfloor.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siliconfloor.com/terms
- group: agent
  title: ''
  type: llms.txt
  url: https://siliconfloor.com/llms.txt
created: '2026-11-24'
description: Silicon Floor provides an AI‑driven terminal for exploring chip and AI‑related stock data. The platform aggregates market data, ownership information, financial signals, and news for semiconductor companies, offering tools such as a screener, fast‑growing stock lists, and free MCP (Machine‑Readable API) endpoints for agents. It aims to help humans and AI agents quickly access pricing, owners, and other key metrics across the AI hardware ecosystem.
image: https://siliconfloor.com/og.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at siliconfloor.com.
  name: Silicon Floor MCP Server
  slug: siliconfloor-com-mcp-yml
modified: '2026-11-24'
name: Silicon Floor
nav: Providers
network: true
overview: 'Silicon Floor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Companies API, Filings API, Fundamentals API, and 8 more. Tagged areas include Artificial Intelligence, Finance, Stock Data, Semiconductors, and Data Platform.


  The Silicon Floor catalog on APIs.io includes 1 Spectral governance ruleset.


  Silicon Floor''s developer surface includes documentation and 21 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Silicon Floor API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 4
  slug: siliconfloor-com-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 33.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 54.4
    developer_ergonomics: 9.3
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Silicon Floor Domain Security
  slug: siliconfloor-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Silicon Floor Vulnerability Disclosure
  slug: siliconfloor-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: siliconfloor-com
tags:
- Artificial Intelligence
- Finance
- Stock Data
- Semiconductors
- Data Platform
website: https://siliconfloor.com/
---
