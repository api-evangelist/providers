---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gas Fee Predictor Agentic Access
  operation_count: 7
  slug: gasfeepredictor-com-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- baseURL: https://api.gasfeepredictor.com
  baseurl_source: declared
  description: Layer 2 (Arbitrum, Optimism, Base, Polygon) gas data
  name: Gas Fee Predictor L2 API
  slug: gasfeepredictor-com-l2-api
- baseURL: https://api.gasfeepredictor.com
  baseurl_source: declared
  description: Ethereum mainnet gas data
  name: Gas Fee Predictor Mainnet API
  slug: gasfeepredictor-com-mainnet-api
- baseURL: https://api.gasfeepredictor.com
  baseurl_source: declared
  description: ETH/USD price data
  name: Gas Fee Predictor Price API
  slug: gasfeepredictor-com-price-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/gasfeepredictor-com/capabilities/gasfeepredictor-com-capability-edges.yml
  title: Gas Fee Predictor Business Capability Map
  type: CapabilityMap
  url: capabilities/gasfeepredictor-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gasfeepredictor-com/agentic-access/gasfeepredictor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gasfeepredictor-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gasfeepredictor-com/plans/gasfeepredictor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gasfeepredictor-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gasfeepredictor-com/rules/gasfeepredictor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gasfeepredictor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gasfeepredictor-com/vocabulary/gasfeepredictor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gasfeepredictor-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gasfeepredictor-com/conformance/gasfeepredictor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gasfeepredictor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gasfeepredictor-com/llms/gasfeepredictor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gasfeepredictor-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gasfeepredictor-com/mcp/gasfeepredictor-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gasfeepredictor-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/gasfeepredictor-com/hosts/gasfeepredictor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gasfeepredictor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gasfeepredictor-com/vendors/gasfeepredictor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gasfeepredictor-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gasfeepredictor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gasfeepredictor.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gasfeepredictor.com/pricing
- group: start
  title: ''
  type: Login
  url: https://gasfeepredictor.com/login
- group: company
  title: ''
  type: Blog
  url: https://gasfeepredictor.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.gasfeepredictor.com<!--
- group: docs
  title: ''
  type: APIReference
  url: https://gasfeepredictor.com/docs/api
- group: auth
  href: https://artifacts.apis.io/gasfeepredictor-com/security/gasfeepredictor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gasfeepredictor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gasfeepredictor.com/
created: '2026-11-09'
description: Gas Fee Predictor is a free Ethereum gas utility that provides live mainnet and Layer‑2 gas prices, forecasts fee trends, and offers alerts without requiring sign‑up or API keys. It helps users find cheaper transaction windows, compare L2 costs, and embed gas data via a lightweight widget. The service tracks gas movements minute‑by‑minute and presents them in an easy‑to‑understand dashboard and API.
layout: provider
mcp_servers:
- description: Remote MCP server at api.gasfeepredictor.com.
  name: Gas Fee Predictor MCP Server
  slug: gasfeepredictor-com-mcp-yml
modified: '2026-11-09'
name: Gas Fee Predictor
nav: Providers
network: true
overview: 'Gas Fee Predictor publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: L2 API, Mainnet API, and Price API. Tagged areas include Company, Ethereum, Gas, Utility, and Free.


  The Gas Fee Predictor catalog on APIs.io includes 1 Spectral governance ruleset.


  Gas Fee Predictor''s developer surface includes pricing, engineering blog, API reference, and 16 more developer resources.'
plans:
- name: Gas Fee Predictor Plans Pricing
  plan_count: 1
  slug: gasfeepredictor-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Gas Fee Predictor API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: gasfeepredictor-com-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 37.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 56.3
    developer_ergonomics: 14.0
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gasfeepredictor-com/gasfeepredictor-com-2026-12-08T211424.png
security:
- kind: domain-security
  name: Gas Fee Predictor Domain Security
  slug: gasfeepredictor-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gasfeepredictor-com
tags:
- Company
- Ethereum
- Gas
- Utility
- Free
website: https://gasfeepredictor.com/
---
