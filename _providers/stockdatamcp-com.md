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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Stock Data MCP Agentic Access
  operation_count: 106
  slug: stockdatamcp-com-agentic-access
  summary_line: 106 operations · 52 acting
api_count: 1
apis:
- baseURL: https://stockdatamcp.com
  baseurl_source: declared
  description: 'Earnings: Earnings dates, reported results and call transcripts for public companies.'
  name: Stock Data MCP Earnings API
  slug: stockdatamcp-com-earnings-api
- baseURL: https://stockdatamcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Stock Data MCP Feedback API
  slug: stockdatamcp-com-feedback-api
- baseURL: https://stockdatamcp.com
  baseurl_source: declared
  description: 'Filings: Official company filings, including annual and quarterly reports, current reports and prospectuses.'
  name: Stock Data MCP Filings API
  slug: stockdatamcp-com-filings-api
- baseURL: https://stockdatamcp.com
  baseurl_source: declared
  description: 'Funds: Exchange-traded funds and mutual funds, their profiles, what they hold, and which funds hold a stock.'
  name: Stock Data MCP Funds API
  slug: stockdatamcp-com-funds-api
- baseURL: https://stockdatamcp.com
  baseurl_source: declared
  description: 'Insider trades: Buys and sells by a company''s officers and directors, and trades disclosed by members of Congress.'
  name: Stock Data MCP Insider API
  slug: stockdatamcp-com-insider-api
- baseURL: https://stockdatamcp.com
  baseurl_source: declared
  description: 'Stocks: Share prices and history, dividends and splits, company profiles, financial statements, valuation ratios, analyst estimates and options for listed companies.'
  name: Stock Data MCP Stocks API
  slug: stockdatamcp-com-stocks-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/stockdatamcp-com/capabilities/stockdatamcp-com-capability-edges.yml
  title: Stock Data MCP Business Capability Map
  type: CapabilityMap
  url: capabilities/stockdatamcp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stockdatamcp-com/agentic-access/stockdatamcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stockdatamcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stockdatamcp-com/plans/stockdatamcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stockdatamcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stockdatamcp-com/rules/stockdatamcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stockdatamcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stockdatamcp-com/json-ld/stockdatamcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stockdatamcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stockdatamcp-com/vocabulary/stockdatamcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stockdatamcp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stockdatamcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stockdatamcp-com/data-model/stockdatamcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stockdatamcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/stockdatamcp-com/security/stockdatamcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stockdatamcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stockdatamcp-com/authentication/stockdatamcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stockdatamcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/stockdatamcp-com/errors/stockdatamcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stockdatamcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stockdatamcp-com/conformance/stockdatamcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stockdatamcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stockdatamcp-com/llms/stockdatamcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stockdatamcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/stockdatamcp-com/well-known/stockdatamcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stockdatamcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/stockdatamcp-com/well-known/stockdatamcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stockdatamcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/stockdatamcp-com/well-known/stockdatamcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stockdatamcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stockdatamcp-com/hosts/stockdatamcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stockdatamcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stockdatamcp-com/vendors/stockdatamcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stockdatamcp-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stockdatamcp.com/status
- group: start
  title: ''
  type: GettingStarted
  url: https://stockdatamcp.com/connect
- group: auth
  href: https://artifacts.apis.io/stockdatamcp-com/security/stockdatamcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stockdatamcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stockdatamcp-com/security/stockdatamcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockdatamcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockdatamcp.com
- group: docs
  title: ''
  type: Documentation
  url: https://stockdatamcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://stockdatamcp.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://stockdatamcp.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://stockdatamcp.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stockdatamcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stockdatamcp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://stockdatamcp.com/login
created: '2026-12-08'
description: Stock Data MCP provides a research API that delivers real‑time and historical stock data, including price quotes, financial statements, analyst estimates, earnings, dividends, splits, and company filings. The service is designed for integration with AI agents such as Claude, Cursor, and ChatGPT, offering a free API key and tools to connect via custom MCP servers. It supports a wide range of endpoints for stocks, funds, insider trades, and earnings, enabling developers to build financial applications and data‑driven insights.
image: https://stockdatamcp.com/icon.png
jsonld:
- class_count: 1
  name: Stockdatamcp Com Context
  property_count: 6
  slug: stockdatamcp-com-context
layout: provider
modified: '2026-12-08'
name: Stock Data MCP
nav: Providers
network: true
overview: 'Stock Data MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Earnings API, Feedback API, Filings API, and 3 more. Tagged areas include Company, Finance, Stock Data, and AI Integration.


  The Stock Data MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stock Data MCP''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Stock Data MCP Plans Pricing
  plan_count: 5
  slug: stockdatamcp-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Stock Data MCP API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: stockdatamcp-com-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stock Data MCP Authentication
  slug: stockdatamcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stock Data MCP Domain Security
  slug: stockdatamcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stock Data MCP Vulnerability Disclosure
  slug: stockdatamcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: stockdatamcp-com-earnings-info
  slug: stockdatamcp-com-earnings-info
  url: https://artifacts.apis.io/stockdatamcp-com/skills/stockdatamcp-com-earnings-info.md
- name: stockdatamcp-com-fetch-and-submit-insider-trades
  slug: stockdatamcp-com-fetch-and-submit-insider-trades
  url: https://artifacts.apis.io/stockdatamcp-com/skills/stockdatamcp-com-fetch-and-submit-insider-trades.md
- name: stockdatamcp-com-fetch-filing-document
  slug: stockdatamcp-com-fetch-filing-document
  url: https://artifacts.apis.io/stockdatamcp-com/skills/stockdatamcp-com-fetch-filing-document.md
- name: stockdatamcp-com-fund-profile-create-and-retrieve
  slug: stockdatamcp-com-fund-profile-create-and-retrieve
  url: https://artifacts.apis.io/stockdatamcp-com/skills/stockdatamcp-com-fund-profile-create-and-retrieve.md
slug: stockdatamcp-com
tags:
- Company
- Finance
- Stock Data
- AI Integration
website: https://stockdatamcp.com
---
