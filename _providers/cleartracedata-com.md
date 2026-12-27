---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ClearTrace Agentic Access
  operation_count: 13
  slug: cleartracedata-com-agentic-access
  summary_line: 13 operations
api_count: 2
apis:
- baseURL: https://cleartracedata.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Contract Intelligence API from ClearTrace — 4 operation(s) for contract intelligence.
  name: ClearTrace Contract Intelligence API
  slug: cleartracedata-com-contract-intelligence-api
- baseURL: https://cleartracedata.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Core Data API from ClearTrace — 2 operation(s) for core data.
  name: ClearTrace Core Data API
  slug: cleartracedata-com-core-data-api
- baseURL: https://cleartracedata.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Execution Benchmarks API from ClearTrace — 4 operation(s) for execution benchmarks.
  name: ClearTrace Execution Benchmarks API
  slug: cleartracedata-com-execution-benchmarks-api
- baseURL: https://cleartracedata.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Live Feed API from ClearTrace — 1 operation(s) for live feed.
  name: ClearTrace Live Feed API
  slug: cleartracedata-com-live-feed-api
- baseURL: https://cleartracedata.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Network Status API from ClearTrace — 1 operation(s) for network status.
  name: ClearTrace Network Status API
  slug: cleartracedata-com-network-status-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/cleartracedata-com/capabilities/cleartracedata-com-capability-edges.yml
  title: ClearTrace Business Capability Map
  type: CapabilityMap
  url: capabilities/cleartracedata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cleartracedata-com/agentic-access/cleartracedata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleartracedata-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cleartracedata-com/rate-limits/cleartracedata-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleartracedata-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleartracedata-com/plans/cleartracedata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleartracedata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cleartracedata-com/rules/cleartracedata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cleartracedata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cleartracedata-com/json-ld/cleartracedata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cleartracedata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cleartracedata-com/vocabulary/cleartracedata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleartracedata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cleartracedata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cleartracedata-com/data-model/cleartracedata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cleartracedata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cleartracedata-com/conventions/cleartracedata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleartracedata-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cleartracedata-com/authentication/cleartracedata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleartracedata-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cleartracedata-com/lifecycle/cleartracedata-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cleartracedata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleartracedata-com/lifecycle/cleartracedata-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleartracedata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleartracedata-com/conformance/cleartracedata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleartracedata-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cleartracedata-com/overlays/cleartracedata-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cleartracedata-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cleartracedata-com/llms/cleartracedata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleartracedata-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cleartracedata-com/mcp/cleartracedata-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cleartracedata-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cleartracedata-com/mcp/cleartracedata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleartracedata-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/cleartracedata-com/hosts/cleartracedata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleartracedata-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cleartracedata-com/integrations/cleartracedata-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cleartracedata-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/cleartracedata-com/security/cleartracedata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleartracedata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleartracedata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cleartracedata.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cleartracedata.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cleartracedata.com/docs/quickstart
- group: other
  title: ''
  type: Research
  url: https://cleartracedata.com/research
- group: other
  title: ''
  type: Methodology
  url: https://cleartracedata.com/methodology
- group: other
  title: ''
  type: Dashboard
  url: https://cleartracedata.com/app
- group: company
  title: ''
  type: Newsletter
  url: https://cleartracedata.com/newsletter
- group: company
  title: ''
  type: About
  url: https://cleartracedata.com/about.html
- group: operate
  title: ''
  type: Support
  url: mailto:support@cleartracedata.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleartracedata.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleartracedata.com/privacy.html
- group: other
  title: ''
  type: X
  url: https://x.com/ClearTraceData
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/cleartracedata
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/cleartrace-a4a6
- group: commercial
  href: https://artifacts.apis.io/cleartracedata-com/terms/cleartracedata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleartracedata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleartracedata-com/privacy/cleartracedata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleartracedata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleartracedata-com/eligibility/cleartracedata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleartracedata-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleartracedata-com/ai-preferences/cleartracedata-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleartracedata-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleartracedata-com/data-license/cleartracedata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleartracedata-com-data-license.yml
created: '2026-11-04'
description: ClearTrace (cleartracedata.com) is an independent on-chain execution-intelligence product that describes itself as the neutral referee for DEX execution quality. It benchmarks DEX aggregators on quote accuracy, slippage, revert rates, RFQ routing and MEV exposure across Ethereum, Base, Arbitrum and Optimism, and uses cross-frontend attribution to resolve who is behind untagged on-chain volume for L2 foundations, grant programs and protocols. It offers a free public dashboard and REST API plus paid per-chain integrity reports, and is built and operated by Rantum, a data science and ML studio in the San Francisco Bay Area.
image: https://cleartracedata.com/static/og_image.png?v=2
json_schemas:
- name: AddressAttributionResponse
  property_count: 4
  slug: cleartracedata-com-address-attribution-response
- name: AttributionResponse
  property_count: 4
  slug: cleartracedata-com-attribution-response
- name: GasPricesResponse
  property_count: 1
  slug: cleartracedata-com-gas-prices-response
- name: ProtocolsResponse
  property_count: 5
  slug: cleartracedata-com-protocols-response
- name: RevertRatesResponse
  property_count: 4
  slug: cleartracedata-com-revert-rates-response
- name: RoutingFlowsResponse
  property_count: 4
  slug: cleartracedata-com-routing-flows-response
- name: SandwichesResponse
  property_count: 14
  slug: cleartracedata-com-sandwiches-response
- name: TransactionsResponse
  property_count: 4
  slug: cleartracedata-com-transactions-response
- name: TxAttributionResponse
  property_count: 24
  slug: cleartracedata-com-tx-attribution-response
jsonld:
- class_count: 27
  name: Cleartracedata Com Context
  property_count: 126
  slug: cleartracedata-com-context
layout: provider
mcp_servers:
- description: ClearTrace's official Model Context Protocol server, advertised in the provider's own llms.txt ("Remote endpoint, Streamable HTTP, nothing to install"). Probed 2026-11-04 with JSON-RPC initialize (HTT
  name: ClearTrace MCP Server
  slug: cleartrace-mcp-server
modified: '2026-11-04'
name: ClearTrace
nav: Providers
network: true
overview: 'ClearTrace publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Contract Intelligence API, Core Data API, Execution Benchmarks API, and 2 more. Tagged areas include Company, Blockchain, DeFi, Decentralized Exchange, and Analytics.


  The ClearTrace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClearTrace''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: ClearTrace Plans Pricing
  plan_count: 2
  slug: cleartracedata-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: ClearTrace Rate Limits
  slug: cleartracedata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ClearTrace API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: cleartracedata-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.86
  coverage:
    artifact_dirs: 32
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClearTrace Authentication
  slug: cleartracedata-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ClearTrace Domain Security
  slug: cleartracedata-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: attribute-frontend-volume
  slug: cleartracedata-com-attribute-frontend-volume
  url: https://artifacts.apis.io/cleartracedata-com/skills/cleartracedata-com-attribute-frontend-volume.md
- name: compare-execution-quality
  slug: cleartracedata-com-compare-execution-quality
  url: https://artifacts.apis.io/cleartracedata-com/skills/cleartracedata-com-compare-execution-quality.md
- name: explain-a-transaction
  slug: cleartracedata-com-explain-a-transaction
  url: https://artifacts.apis.io/cleartracedata-com/skills/cleartracedata-com-explain-a-transaction.md
slug: cleartracedata-com
tags:
- Company
- Blockchain
- DeFi
- Decentralized Exchange
- Analytics
- On-Chain Data
- MEV
- Benchmarks
website: https://cleartracedata.com/
---
