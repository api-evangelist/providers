---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Anodes API from Benchmark Minerals — 3 operation(s) for anodes.
  name: Benchmark Minerals Anodes API
  phrasing_intents:
  - id: anode-list-prices
    intent: List anode prices
    question: What are the anode prices for a given date range and purity?
  - id: anode-summary
    intent: Summarize anode prices
    question: Can I get a summary of anode prices for certain categories?
  - id: anode-index
    intent: Get anode price indexes
    question: What are the anode price indexes for a date range?
  phrasing_ops: 3
  slug: benchmark-minerals-anodes-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Black Mass API from Benchmark Minerals — 3 operation(s) for black mass.
  name: Benchmark Minerals Black Mass API
  phrasing_intents:
  - id: black-mass-list-prices
    intent: List black mass prices over a date range
    question: What are the black mass prices between two dates?
  - id: black-mass-summary
    intent: Summarize black mass prices
    question: Can I get a summary of black mass prices for certain products?
  - id: black-mass-index
    intent: Get a black mass price index
    question: Can I get a black mass index for a date range?
  phrasing_ops: 3
  slug: benchmark-minerals-black-mass-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Cathodes API from Benchmark Minerals — 3 operation(s) for cathodes.
  name: Benchmark Minerals Cathodes API
  phrasing_intents:
  - id: cathodes-list-prices
    intent: List cathode prices over a date range
    question: What are the latest prices for lithium iron phosphate cathodes?
  - id: cathodes-summary
    intent: Summarize cathode prices
    question: What is the average cathode price for a given category?
  - id: cathodes-index
    intent: Get a cathode price index
    question: What is the index value for cathode prices?
  phrasing_ops: 3
  slug: benchmark-minerals-cathodes-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Cobalt API from Benchmark Minerals — 3 operation(s) for cobalt.
  name: Benchmark Minerals Cobalt API
  phrasing_intents:
  - id: cobalt-list-prices
    intent: List cobalt prices over a date range
    question: What is the cobalt price for a given purity and shipping route?
  - id: cobalt-summary
    intent: Summarize cobalt prices by category and purity
    question: What is the average cobalt price for a category and purity?
  - id: cobalt-index
    intent: Get cobalt price indexes
    question: What cobalt price indexes are available?
  phrasing_ops: 3
  slug: benchmark-minerals-cobalt-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Electrolyte API from Benchmark Minerals — 2 operation(s) for electrolyte.
  name: Benchmark Minerals Electrolyte API
  phrasing_intents:
  - id: electrolyte-list-prices
    intent: List electrolyte prices over a date range
    question: What are the electrolyte prices between two dates?
  - id: electrolyte-summary
    intent: Summarize electrolyte prices by shipping route
    question: Can I get a summary of electrolyte prices by shipping route?
  phrasing_ops: 2
  slug: benchmark-minerals-electrolyte-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Lithium API from Benchmark Minerals — 3 operation(s) for lithium.
  name: Benchmark Minerals Lithium API
  phrasing_intents:
  - id: lithium-list-prices
    intent: List lithium prices for a date range
    question: What is the price of lithium for a given date range?
  - id: lithium-summary
    intent: Summarize lithium prices by shipping route
    question: Can I get a summary of lithium prices for a shipping route?
  - id: lithium-index
    intent: Get lithium price indexes
    question: What are the lithium price indexes for a date range?
  phrasing_ops: 3
  slug: benchmark-minerals-lithium-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Lithium ion Battery API from Benchmark Minerals — 3 operation(s) for lithium ion battery.
  name: Benchmark Minerals Lithium ion Battery API
  phrasing_intents:
  - id: lithium-ion-battery-list-prices
    intent: List lithium-ion battery prices
    question: What are lithium-ion battery prices for a given date range?
  - id: lithium-ion-battery-summary
    intent: Summarize lithium-ion battery prices
    question: What is the summary of lithium-ion battery prices by category?
  - id: lithium-ion-battery-index
    intent: Get lithium-ion battery price indexes
    question: What price indexes are available for lithium-ion batteries?
  phrasing_ops: 3
  slug: benchmark-minerals-lithium-ion-battery-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Lithium ion Battery Raw Material API from Benchmark Minerals — 1 operation(s) for lithium ion battery raw material.
  name: Benchmark Minerals Lithium ion Battery Raw Material API
  phrasing_intents:
  - id: lithium-ion-battery-raw-material-index
    intent: Get a lithium battery raw material index
    question: Can I get a benchmark index for lithium battery raw materials?
  phrasing_ops: 1
  slug: benchmark-minerals-lithium-ion-battery-raw-material-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Manganese API from Benchmark Minerals — 2 operation(s) for manganese.
  name: Benchmark Minerals Manganese API
  phrasing_intents:
  - id: manganese-list-prices
    intent: List manganese prices over a date range
    question: What were the manganese prices between two dates?
  - id: manganese-summary
    intent: Summarize manganese prices by category and purity
    question: What is the average manganese price for a category and purity?
  phrasing_ops: 2
  slug: benchmark-minerals-manganese-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Natural Graphite API from Benchmark Minerals — 3 operation(s) for natural graphite.
  name: Benchmark Minerals Natural Graphite API
  phrasing_intents:
  - id: natural-graphite-list-prices
    intent: List natural graphite prices
    question: What is the price of natural graphite for a given purity and mesh size?
  - id: natural-graphite-summary
    intent: Summarize natural graphite prices
    question: What is the average natural graphite price for a category?
  - id: natural-graphite-index
    intent: Get a natural graphite price index
    question: What is the natural graphite price index for a date range?
  phrasing_ops: 3
  slug: benchmark-minerals-natural-graphite-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Nickel API from Benchmark Minerals — 3 operation(s) for nickel.
  name: Benchmark Minerals Nickel API
  phrasing_intents:
  - id: nickel-list-prices
    intent: List nickel prices over a date range
    question: What was the price of nickel between two dates?
  - id: nickel-summary
    intent: Summarize nickel prices
    question: What is the nickel price summary for a given period?
  - id: nickel-index
    intent: Get nickel price indexes
    question: What nickel price indexes are available?
  phrasing_ops: 3
  slug: benchmark-minerals-nickel-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Rare Earths API from Benchmark Minerals — 3 operation(s) for rare earths.
  name: Benchmark Minerals Rare Earths API
  phrasing_intents:
  - id: rare-earths-list-prices
    intent: List rare earth prices for a date range
    question: What are the rare earth prices between two dates?
  - id: rare-earths-summary
    intent: Summarize rare earth prices
    question: Can I get a summary of rare earth prices by category?
  - id: rare-earths-index
    intent: Get rare earth price indexes
    question: What are the rare earth price indexes?
  phrasing_ops: 3
  slug: benchmark-minerals-rare-earths-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Spotlight API from Benchmark Minerals — 1 operation(s) for spotlight.
  name: Benchmark Minerals Spotlight API
  phrasing_intents:
  - id: spotlight-list-prices
    intent: List spotlight prices
    question: What are the spotlight prices for a given currency?
  phrasing_ops: 1
  slug: benchmark-minerals-spotlight-api
- baseURL: https://api.benchmarkminerals.com/v2
  baseurl_source: declared
  description: The Synthetic-Graphite API from Benchmark Minerals — 3 operation(s) for synthetic-graphite.
  name: Benchmark Minerals Synthetic Graphite API
  phrasing_intents:
  - id: synthetic-graphite-list-prices
    intent: List synthetic graphite prices
    question: What is the price of synthetic graphite for a given purity and shipping route?
  - id: synthetic-graphite-summary
    intent: Summarize synthetic graphite prices
    question: Can I get a summary of synthetic graphite prices for certain routes?
  - id: synthetic-graphite-index
    intent: Get synthetic graphite price indexes
    question: What price indexes are available for synthetic graphite?
  phrasing_ops: 3
  slug: benchmark-minerals-synthetic-graphite-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/benchmark-minerals/capabilities/benchmark-minerals-capability-edges.yml
  title: Benchmark Minerals Business Capability Map
  type: CapabilityMap
  url: capabilities/benchmark-minerals-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/benchmark-minerals/rate-limits/benchmark-minerals-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/benchmark-minerals-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/benchmark-minerals/finops/benchmark-minerals-finops.yml
  title: ''
  type: FinOps
  url: finops/benchmark-minerals-finops.yml
- group: other
  href: https://artifacts.apis.io/benchmark-minerals/overlays/benchmark-minerals-prices-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/benchmark-minerals-prices-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/benchmark-minerals/authentication/benchmark-minerals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/benchmark-minerals-authentication.yml
- group: auth
  href: https://artifacts.apis.io/benchmark-minerals/security/benchmark-minerals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchmark-minerals-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/benchmark-minerals/scopes/benchmark-minerals-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/benchmark-minerals-scopes.yml
- group: design
  href: https://artifacts.apis.io/benchmark-minerals/conventions/benchmark-minerals-conventions.yml
  title: ''
  type: Conventions
  url: conventions/benchmark-minerals-conventions.yml
- group: design
  href: https://artifacts.apis.io/benchmark-minerals/errors/benchmark-minerals-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/benchmark-minerals-problem-types.yml
- group: design
  href: https://artifacts.apis.io/benchmark-minerals/data-model/benchmark-minerals-data-model.yml
  title: ''
  type: DataModel
  url: data-model/benchmark-minerals-data-model.yml
- group: design
  href: https://artifacts.apis.io/benchmark-minerals/lifecycle/benchmark-minerals-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/benchmark-minerals-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/benchmark-minerals/conformance/benchmark-minerals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benchmark-minerals-conformance.yml
- group: auth
  href: https://artifacts.apis.io/benchmark-minerals/conformance/benchmark-minerals-conformance.yml
  title: IOSCO-assured price assessments
  type: Compliance
  url: conformance/benchmark-minerals-conformance.yml
- group: agent
  href: https://artifacts.apis.io/benchmark-minerals/well-known/benchmark-minerals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benchmark-minerals-well-known.yml
- group: agent
  href: https://artifacts.apis.io/benchmark-minerals/mcp/benchmark-minerals-mcp.yml
  title: Benchmark MCP Gateway (https://mcp.benchmarkminerals.com/mcp)
  type: MCPServer
  url: mcp/benchmark-minerals-mcp.yml
- group: agent
  href: https://artifacts.apis.io/benchmark-minerals/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/benchmark-minerals/llms/benchmark-minerals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benchmark-minerals-llms.txt
- group: build
  href: https://artifacts.apis.io/benchmark-minerals/packages/benchmark-minerals-packages.yml
  title: ''
  type: Packages
  url: packages/benchmark-minerals-packages.yml
- group: design
  href: https://artifacts.apis.io/benchmark-minerals/components/benchmark-minerals-components.yml
  title: ''
  type: Components
  url: components/benchmark-minerals-components.yml
- group: start
  href: https://artifacts.apis.io/benchmark-minerals/sandbox/benchmark-minerals-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/benchmark-minerals-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/benchmark-minerals/plans/benchmark-minerals-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benchmark-minerals-plans-pricing.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.benchmarkminerals.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.benchmarkminerals.com/api/docs
- group: operate
  title: ''
  type: Support
  url: https://www.benchmarkminerals.com/contact/a-technical-issue
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benchmarkminerals.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benchmarkminerals.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/benchmarkminerals
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/benchmark-mineral-intelligence
- group: company
  title: ''
  type: Website
  url: https://www.benchmarkminerals.com
- group: start
  title: Benchmark API
  type: DeveloperPortal
  url: https://www.benchmarkminerals.com/api
- group: company
  title: Benchmark Source
  type: Blog
  url: https://source.benchmarkminerals.com
- group: commercial
  title: Subscription Plans
  type: Pricing
  url: https://www.benchmarkminerals.com/plans
- group: commercial
  href: https://artifacts.apis.io/benchmark-minerals/terms/benchmark-minerals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benchmark-minerals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benchmark-minerals/privacy/benchmark-minerals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benchmark-minerals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benchmark-minerals/eligibility/benchmark-minerals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benchmark-minerals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/benchmark-minerals/ai-preferences/benchmark-minerals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/benchmark-minerals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/benchmark-minerals/data-license/benchmark-minerals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/benchmark-minerals-data-license.yml
created: '2025-03-01'
description: Benchmark Mineral Intelligence is the world's leading market intelligence and price reporting agency for the lithium-ion battery supply chain and energy transition materials. The company provides mine-to-grid supply chain data, price assessments, forecasts, and databases covering lithium, nickel, cobalt, graphite, batteries, electric vehicles, rare earths, and permanent magnets. Benchmark's proprietary price assessment methodologies are assured to Type 2 IOSCO standards. API access is available to subscribers for programmatic integration of price data, supply chain data, and market intelligence into business systems and analytics platforms.
features:
- description: IOSCO Type 2 assured benchmark price assessments for lithium, nickel, cobalt, graphite, rare earths, permanent magnets, and battery cells, used as reference prices in supply contracts and financial instruments.
  name: Price Assessments
- description: Comprehensive mine-to-grid supply chain databases covering raw material mining, processing, cell manufacturing, and gigafactory capacity across lithium ion and sodium ion battery chemistries.
  name: Supply Chain Data
- description: Long-term supply and demand forecasts for critical battery materials and electric vehicle adoption, tracking policy shifts, capacity expansions, and technology transitions.
  name: Market Forecasts
- description: Global tracking of battery gigafactory capacity, ownership, operating status, production volumes, and technology transitions for lithium ion and next-generation battery chemistries.
  name: Gigafactory Intelligence
- description: Enterprise API access enables subscribers to integrate Benchmark price data and supply chain databases directly into business intelligence platforms, ERP systems, and procurement workflows.
  name: API Data Integration
- description: Interactive price dashboard providing real-time access to benchmark prices, historical price charts, and data visualization for energy transition materials.
  name: Price Dashboard
finops:
- has_sources: true
  method: derived
  name: Benchmark Minerals Finops
  primary_unit: ''
  service_category: ''
  slug: benchmark-minerals-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/benchmark-minerals.png
integrations:
- description: Benchmark API integrates with BI tools and data analytics platforms to embed price data and supply chain metrics in custom dashboards and reporting workflows.
  name: Business Intelligence Platforms
- description: Enterprise API access enables integration of Benchmark benchmark prices into ERP and procurement systems for automated contract indexing and raw material cost tracking.
  name: ERP Systems
layout: provider
mcp_servers:
- description: A first-party remote MCP server operated by Benchmark Mineral Intelligence on their own subdomain, fronting an AWS Bedrock AgentCore Gateway. It is undocumented on the public website — it was found by
  name: Benchmark MCP Gateway (https://mcp.benchmarkminerals.com/mcp)
  slug: benchmark-mcp-gateway-https-mcp-benchmarkminerals-com-mcp
modified: '2026-09-04'
name: Benchmark Minerals
nav: Providers
network: true
overview: 'Benchmark Minerals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Anodes API, Black Mass API, Cathodes API, and 11 more. Tagged areas include Batteries, Cobalt, Critical Minerals, Electric Vehicles, and Energy Transition.


  The Benchmark Minerals catalog on APIs.io includes 1 Spectral governance ruleset.


  Benchmark Minerals'' developer surface includes authentication, sandbox, documentation, API reference, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Benchmark Minerals Plans Pricing
  plan_count: 3
  slug: benchmark-minerals-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Benchmark Minerals Rate Limits
  slug: benchmark-minerals-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Benchmark Minerals API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: benchmark-minerals-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 13.2
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.56
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 56.9
    developer_ergonomics: 52.9
    discoverability: 68.3
    operational_transparency: 4.8
  previous_composite: 50.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/benchmark-minerals/benchmark-minerals-2026-06-20T173138.png
security:
- kind: authentication
  name: Benchmark Minerals Authentication
  slug: benchmark-minerals-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Benchmark Minerals Domain Security
  slug: benchmark-minerals-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: benchmark-minerals-market-movement-summary
  slug: benchmark-minerals-market-movement-summary
  url: https://artifacts.apis.io/benchmark-minerals/skills/benchmark-minerals-market-movement-summary.md
- name: benchmark-minerals-pull-price-series
  slug: benchmark-minerals-pull-price-series
  url: https://artifacts.apis.io/benchmark-minerals/skills/benchmark-minerals-pull-price-series.md
- name: benchmark-minerals-track-composite-index
  slug: benchmark-minerals-track-composite-index
  url: https://artifacts.apis.io/benchmark-minerals/skills/benchmark-minerals-track-composite-index.md
slug: benchmark-minerals
tags:
- Batteries
- Cobalt
- Critical Minerals
- Electric Vehicles
- Energy Transition
- Graphite
- Lithium
- Lithium-Ion
- Market Intelligence
- Mining
- Nickel
- Price Reporting
- Rare Earths
- Supply Chain
use_cases:
- description: Battery manufacturers and EV OEMs use Benchmark price data as reference benchmarks in raw material supply contracts and procurement negotiations for lithium, nickel, cobalt, and graphite.
  name: Supply Chain Procurement
- description: Investors, banks, and financial institutions use Benchmark forecasts and price data to evaluate mining projects, battery companies, and energy transition investment opportunities.
  name: Investment and Financial Analysis
- description: Corporate strategy teams and policy makers use Benchmark supply chain databases and forecasts to plan capacity investments and assess raw material availability for battery manufacturing programs.
  name: Strategic Planning
- description: Supply chain managers use Benchmark price data and market intelligence to identify supply risks, monitor market conditions, and develop hedging strategies for critical mineral exposure.
  name: Risk Management
website: https://www.benchmarkminerals.com
---
