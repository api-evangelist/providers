---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.unirateapi.com
  baseurl_source: declared
  description: Precious metals prices (Gold, Silver, Platinum, Palladium) - Pro subscription required
  name: UniRate API Commodity API
  phrasing_intents:
  - id: getApiCommoditiesSymbols
    intent: List commodity symbols and units
    question: What commodity symbols and units does the API support?
  - id: getApiCommoditiesRates
    intent: Get live commodity prices
    question: What is the live price of gold or Brent crude?
  - id: getApiCommoditiesConvert
    intent: Convert commodities to currencies and vice versa
    question: How many US dollars is a ton of copper worth today?
  - id: getApiCommoditiesHistoricalRates
    intent: Get commodity prices for one day
    question: What did gold cost on a specific past date?
  - id: getApiCommoditiesHistoricalTimeseries
    intent: Get commodity prices over a date range
    question: Can I get a time series of oil prices between two dates?
  phrasing_ops: 5
  slug: unirateapi-commodity-api
- baseURL: https://api.unirateapi.com
  baseurl_source: declared
  description: Current exchange rates and conversion operations
  name: UniRate API Currency API
  phrasing_intents:
  - id: getApiRates
    intent: Get exchange rates between currencies
    question: What is the exchange rate from USD to EUR?
  - id: getApiConvert
    intent: Convert an amount between currencies
    question: How many euros is 100 US dollars?
  - id: getApiCurrencies
    intent: List all supported currencies
    question: Which currencies does the currency API support?
  phrasing_ops: 3
  slug: unirateapi-currency-api
- baseURL: https://api.unirateapi.com
  baseurl_source: declared
  description: Historical exchange rates data (1999-2026)
  name: UniRate API Historical Currency API
  phrasing_intents:
  - id: getApiHistoricalRates
    intent: Get historical exchange rates for a date
    question: What were the exchange rates on a specific past date?
  - id: getApiHistoricalTimeseries
    intent: Get a historical rate time series
    question: How has a currency's value changed over a date range?
  - id: getApiHistoricalLimits
    intent: Check historical data limits per currency
    question: Which currencies have the most historical data available?
  phrasing_ops: 3
  slug: unirateapi-historical-currency-api
- baseURL: https://api.unirateapi.com
  baseurl_source: declared
  description: The VAT Rates API from UniRate API — 1 operation(s) for vat rates.
  name: UniRate API VAT Rates API
  phrasing_intents:
  - id: getApiVatRates
    intent: Get VAT rates for countries
    question: What VAT rates apply in a given country?
  phrasing_ops: 1
  slug: unirateapi-vat-rates-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/unirateapi/plans/unirateapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unirateapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unirateapi/rate-limits/unirateapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unirateapi-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/unirateapi/capabilities/unirateapi-capability-edges.yml
  title: UniRate API Business Capability Map
  type: CapabilityMap
  url: capabilities/unirateapi-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/unirateapi/overlays/unirateapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unirateapi-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unirateapi/mcp/unirateapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unirateapi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/unirateapi/security/unirateapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unirateapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unirateapi/authentication/unirateapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unirateapi-authentication.yml
- group: build
  href: https://artifacts.apis.io/unirateapi/packages/unirateapi-packages.yml
  title: ''
  type: Packages
  url: packages/unirateapi-packages.yml
- group: build
  href: https://artifacts.apis.io/unirateapi/packages/unirateapi-packages.yml
  title: ''
  type: SDKs
  url: packages/unirateapi-packages.yml
- group: build
  href: https://artifacts.apis.io/unirateapi/cli/unirateapi-cli.yml
  title: ''
  type: CLI
  url: cli/unirateapi-cli.yml
- group: agent
  href: https://artifacts.apis.io/unirateapi/llms/unirateapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unirateapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/unirateapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://unirateapi.com
- group: start
  title: ''
  type: Portal
  url: https://unirateapi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://unirateapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://unirateapi.com/register
- group: start
  title: ''
  type: Login
  url: https://unirateapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unirateapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unirateapi.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://unirateapi.com/articles/
- group: other
  title: ''
  type: APIsJSON
  url: https://raw.githubusercontent.com/UniRate-API/openapi/main/apis.json
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/UniRate-API
- group: commercial
  href: https://artifacts.apis.io/unirateapi/terms/unirateapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unirateapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unirateapi/privacy/unirateapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unirateapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unirateapi/eligibility/unirateapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unirateapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unirateapi/data-license/unirateapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unirateapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unirate-api/unirate-api-python
created: '2026-09-16'
description: The UniRate API provides current foreign-exchange rates, currency conversion, a list of supported currencies, and country VAT rates over a simple REST interface. Current-rate endpoints are available on a free, self-serve tier (get a key at https://unirateapi.com); historical, precious-metals and commodities endpoints require a Pro subscription. Open-source client libraries are published for Python, Node/TypeScript, Go, Rust, Ruby, PHP, Java, Swift, .NET and more, plus an official MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: UniRate API Finops
  primary_unit: subscription
  service_category: ''
  slug: unirateapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for the UniRate API. Gives MCP-compatible AI assistants (Claude Desktop, Cursor, Continue, Cline) a typed, currency-aware tool surface over UniRate's currency co
  name: UniRate MCP Server
  slug: unirate-mcp-server
modified: '2026-09-16'
name: UniRate API
nav: Providers
network: true
overview: 'UniRate API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Commodity API, Currency API, Historical Currency API, and 1 more. Tagged areas include Currency, Exchange Rates, Foreign Exchange, Currency Conversion, and VAT.


  The UniRate API catalog on APIs.io includes 1 Spectral governance ruleset.


  UniRate API''s developer surface includes authentication, CLI, developer portal, pricing, signup flow, engineering blog, and 21 more developer resources.'
plans:
- name: UniRate API Plans Pricing
  plan_count: 2
  slug: unirateapi-plans-pricing
- name: UniRate API Price Estimates
  plan_count: 0
  slug: unirateapi-price-estimates
random_paper: 34
rate_limits:
- limit_count: 3
  name: UniRate API Rate Limits
  slug: unirateapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: UniRate API API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: unirateapi-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 52.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.86
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 57.6
    discoverability: 65.0
    operational_transparency: 33.3
  previous_composite: 52.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/unirateapi/unirateapi-2026-10-11T131429.png
security:
- kind: authentication
  name: UniRate API Authentication
  slug: unirateapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UniRate API Domain Security
  slug: unirateapi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: unirateapi-convert-currency
  slug: unirateapi-convert-currency
  url: https://artifacts.apis.io/unirateapi/skills/unirateapi-convert-currency.md
- name: unirateapi-historical-timeseries
  slug: unirateapi-historical-timeseries
  url: https://artifacts.apis.io/unirateapi/skills/unirateapi-historical-timeseries.md
slug: unirateapi
tags:
- Currency
- Exchange Rates
- Foreign Exchange
- Currency Conversion
- VAT
- Finance
- Financial Data
website: https://unirateapi.com
---
