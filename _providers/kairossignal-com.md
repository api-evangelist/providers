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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: kairossignal-com Agentic Access
  operation_count: 27
  slug: kairossignal-com-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 2
apis:
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Brief API from kairossignal-com — 1 operation(s) for brief.
  name: kairossignal-com Brief API
  phrasing_intents:
  - id: getV1Brief
    intent: Read the daily partner brief
    question: What does the partner brief say about capacity versus demand divergence?
  phrasing_ops: 1
  slug: kairossignal-com-brief-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Credits API from kairossignal-com — 6 operation(s) for credits.
  name: kairossignal-com Credits API
  phrasing_intents:
  - id: getV1CreditsBalance
    intent: Check my credit balance
    question: How many credits are left on my API key?
  - id: getV1CreditsPricing
    intent: Get the credit pricing catalog
    question: How much does each product cost in credits?
  - id: postV1CreditsPurchase
    intent: Spend credits on a dataset
    question: How do I buy a dataset with my credits?
  - id: postV1CreditsRegister
    intent: Register for a free API key with credits
    question: How do I get a free API key with $5 in credits?
  - id: listPurchases
    intent: List my credit purchase history
    question: Which datasets have I bought with my credits?
  - id: getPurchaseReceipt
    intent: Verify a credit purchase receipt
    question: How do I verify a credit purchase receipt?
  phrasing_ops: 6
  slug: kairossignal-com-credits-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  description: The Export API from kairossignal-com — 1 operation(s) for export.
  name: kairossignal-com Export API
  phrasing_intents:
  - id: getV1Export
    intent: Export a dataset as a CSV or NDJSON file
    question: Can I download an entire dataset I'm entitled to as a single file?
  phrasing_ops: 1
  slug: kairossignal-com-export-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  description: The Market API from kairossignal-com — 1 operation(s) for market.
  name: kairossignal-com Market API
  phrasing_intents:
  - id: getV1Market
    intent: Get price, market cap and FDV for 256 networks
    question: What is the current price, market cap and fully diluted valuation of the top 256 networks?
  phrasing_ops: 1
  slug: kairossignal-com-market-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  description: The Mcp API from kairossignal-com — 1 operation(s) for mcp.
  name: kairossignal-com MCP API
  phrasing_intents:
  - id: postMcp
    intent: Send an MCP JSON-RPC request to an agent
    question: How do I send a JSON-RPC request to an MCP agent over HTTP?
  phrasing_ops: 1
  slug: kairossignal-com-mcp-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Network API from kairossignal-com — 1 operation(s) for network.
  name: kairossignal-com Network API
  phrasing_intents:
  - id: getV1NetworkBySymbol
    intent: Get metrics for one network
    question: What metrics are available for a given network symbol?
  phrasing_ops: 1
  slug: kairossignal-com-network-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Networks API from kairossignal-com — 1 operation(s) for networks.
  name: kairossignal-com Networks API
  phrasing_intents:
  - id: getV1Networks
    intent: List all networks
    question: Which networks are available to monitor?
  phrasing_ops: 1
  slug: kairossignal-com-networks-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Provenance API from kairossignal-com — 1 operation(s) for provenance.
  name: kairossignal-com Provenance API
  phrasing_intents:
  - id: getV1Provenance
    intent: Get provenance for all values
    question: Which sources, verify URLs and staleness flags back every value?
  phrasing_ops: 1
  slug: kairossignal-com-provenance-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Revenue API from kairossignal-com — 1 operation(s) for revenue.
  name: kairossignal-com Revenue API
  phrasing_intents:
  - id: getV1Revenue
    intent: Get protocol fees and TVL across 92 networks
    question: What are the protocol fees and TVL across the 92 supported networks?
  phrasing_ops: 1
  slug: kairossignal-com-revenue-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Supply API from kairossignal-com — 1 operation(s) for supply.
  name: kairossignal-com Supply API
  phrasing_intents:
  - id: getV1Supply
    intent: Get first-party supply telemetry
    question: How much first-party supply telemetry is available?
  phrasing_ops: 1
  slug: kairossignal-com-supply-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Try API from kairossignal-com — 1 operation(s) for try.
  name: kairossignal-com Try API
  phrasing_intents:
  - id: getTry
    intent: Try the API without a key
    question: Can I try the API without signing up or getting an API key?
  phrasing_ops: 1
  slug: kairossignal-com-try-api
- baseURL: https://kairossignal.com
  baseurl_source: declared
  description: The x402 API from kairossignal-com — 11 operation(s) for x402.
  name: kairossignal-com X402 API
  phrasing_intents:
  - id: x402_depin_provenance
    intent: Get first-party supply snapshots for DePIN networks
    question: What is the current capacity and utilization of a DePIN network?
  - id: x402_depin_networks
    intent: List DePIN networks and their telemetry tiers
    question: Which DePIN networks have on-chain telemetry versus market data only?
  - id: x402_depin_revenue_snapshot
    intent: Get DefiLlama revenue figures for DePIN networks
    question: What are the 24-hour and 30-day revenue figures for DePIN networks?
  - id: x402_node_quality_score
    intent: Compare raw and active node counts for DePIN networks
    question: How many active nodes does a DePIN network have versus its raw count?
  - id: x402_dilution_risk_map
    intent: Get FDV/MC dilution ratios for DePIN networks
    question: Which DePIN networks have the highest dilution risk?
  - id: x402_gpu_supply_demand
    intent: Get GPU inventory and Akash supply for DePIN networks
    question: How much GPU inventory does io.net have by model?
  - id: x402_sector_health_index
    intent: Get a DePIN sector coverage and market index
    question: What is the DePIN sector health index for a category?
  - id: x402_geo_concentration
    intent: Get node counts by country for DePIN networks
    question: How many nodes does a DePIN network have in each country?
  phrasing_ops: 11
  slug: kairossignal-com-x402-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/kairossignal-com/capabilities/kairossignal-com-capability-edges.yml
  title: kairossignal-com Business Capability Map
  type: CapabilityMap
  url: capabilities/kairossignal-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kairossignal-com/agentic-access/kairossignal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kairossignal-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kairossignal-com/rate-limits/kairossignal-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kairossignal-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kairossignal-com/plans/kairossignal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kairossignal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kairossignal-com/rules/kairossignal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kairossignal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kairossignal-com/json-ld/kairossignal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kairossignal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kairossignal-com/vocabulary/kairossignal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kairossignal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kairossignal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kairossignal-com/data-model/kairossignal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kairossignal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kairossignal-com/conventions/kairossignal-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kairossignal-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kairossignal-com/authentication/kairossignal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kairossignal-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kairossignal-com/lifecycle/kairossignal-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kairossignal-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kairossignal-com/errors/kairossignal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kairossignal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kairossignal-com/conformance/kairossignal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kairossignal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kairossignal-com/llms/kairossignal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kairossignal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kairossignal-com/a2a/kairossignal-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kairossignal-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/kairossignal-com/mcp/kairossignal-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kairossignal-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kairossignal-com/mcp/kairossignal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kairossignal-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kairossignal-com/well-known/kairossignal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kairossignal-com-security.txt
- group: auth
  href: https://artifacts.apis.io/kairossignal-com/well-known/kairossignal-com-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kairossignal-com-data-security.txt
- group: auth
  href: https://artifacts.apis.io/kairossignal-com/well-known/kairossignal-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kairossignal-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/kairossignal-com/well-known/kairossignal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kairossignal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kairossignal-com/hosts/kairossignal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kairossignal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kairossignal-com/vendors/kairossignal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kairossignal-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://kairossignal.com/status
- group: start
  title: ''
  type: SignUp
  url: https://kairossignal.com/register
- group: auth
  title: ''
  type: Security
  url: https://kairossignal.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://kairossignal.com/press
- group: auth
  href: https://artifacts.apis.io/kairossignal-com/security/kairossignal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kairossignal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kairossignal-com/security/kairossignal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kairossignal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kairossignal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kairossignal.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kairossignal.com/docs/customer
- group: start
  title: ''
  type: GettingStarted
  url: https://kairossignal.com/docs#quickstart
- group: company
  title: ''
  type: Blog
  url: https://kairossignal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kairossignal.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kairossignal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kairossignal.com/privacy
- group: commercial
  href: https://artifacts.apis.io/kairossignal-com/terms/kairossignal-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kairossignal-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kairossignal-com/privacy/kairossignal-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kairossignal-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kairossignal-com/eligibility/kairossignal-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kairossignal-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kairossignal-com/data-license/kairossignal-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kairossignal-com-data-license.yml
created: '2026-10-30'
description: Live supply, revenue and first-party telemetry across 440+ symbols (310+ networks + 129 Bittensor subnets, 285+ first-party), from a 731-entry catalog. Every value carries a source + verify_url and each daily batch is Bitcoin-anchored.
finops:
- has_sources: true
  method: derived
  name: kairossignal-com Finops
  primary_unit: ''
  service_category: ''
  slug: kairossignal-com-finops
  template: true
image: https://kairossignal.com/kairos_logo.png
json_schemas:
- name: MarketData
  property_count: 5
  slug: kairossignal-com-market-data
- name: Network
  property_count: 5
  slug: kairossignal-com-network
- name: ProvenanceRecord
  property_count: 5
  slug: kairossignal-com-provenance-record
- name: RevenueData
  property_count: 6
  slug: kairossignal-com-revenue-data
- name: SupplyData
  property_count: 7
  slug: kairossignal-com-supply-data
jsonld:
- class_count: 5
  name: Kairossignal Com Context
  property_count: 19
  slug: kairossignal-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at kairossignal.com.
  name: kairossignal-com MCP Server
  slug: kairossignal-com-mcp-yml
modified: '2026-10-30'
name: kairossignal-com
nav: Providers
network: true
overview: 'kairossignal-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Brief API, Credits API, Export API, and 9 more. Tagged areas include Company, DePIN, Data API, Cryptocurrency, and Telemetry.


  The kairossignal-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kairossignal-com''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: kairossignal-com Plans Pricing
  plan_count: 5
  slug: kairossignal-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: kairossignal-com Rate Limits
  slug: kairossignal-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: kairossignal-com API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 1
  slug: kairossignal-com-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.97
  coverage:
    artifact_dirs: 46
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 48.1
    discoverability: 86.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kairossignal-com/kairossignal-com-2026-11-03T134305.png
security:
- kind: authentication
  name: kairossignal-com Authentication
  slug: kairossignal-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: kairossignal-com Domain Security
  slug: kairossignal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: kairossignal-com Vulnerability Disclosure
  slug: kairossignal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 11
skills:
- name: list-purchases
  slug: kairossignal-com-list-purchases
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-list-purchases.md
- name: x402-competitive-landscape
  slug: kairossignal-com-x402_competitive_landscape
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_competitive_landscape.md
- name: x402-depin-networks
  slug: kairossignal-com-x402_depin_networks
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_depin_networks.md
- name: x402-depin-provenance
  slug: kairossignal-com-x402_depin_provenance
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_depin_provenance.md
- name: x402-depin-revenue-snapshot
  slug: kairossignal-com-x402_depin_revenue_snapshot
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_depin_revenue_snapshot.md
- name: x402-dev-velocity
  slug: kairossignal-com-x402_dev_velocity
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_dev_velocity.md
- name: x402-dilution-risk-map
  slug: kairossignal-com-x402_dilution_risk_map
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_dilution_risk_map.md
- name: x402-geo-concentration
  slug: kairossignal-com-x402_geo_concentration
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_geo_concentration.md
- name: x402-gpu-supply-demand
  slug: kairossignal-com-x402_gpu_supply_demand
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_gpu_supply_demand.md
- name: x402-node-quality-score
  slug: kairossignal-com-x402_node_quality_score
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_node_quality_score.md
- name: x402-sector-health-index
  slug: kairossignal-com-x402_sector_health_index
  url: https://artifacts.apis.io/kairossignal-com/skills/kairossignal-com-x402_sector_health_index.md
slug: kairossignal-com
tags:
- Company
- DePIN
- Data API
- Cryptocurrency
- Telemetry
- Analytics
website: https://kairossignal.com/
---
