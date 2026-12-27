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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Poisar Agentic Access
  operation_count: 4
  slug: poisar-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://poisar.com
  baseurl_source: declared
  description: The Customer intelligence API from Poisar — 1 operation(s) for customer intelligence.
  name: Poisar Customer intelligence API
  slug: poisar-com-customer-intelligence-api
- baseURL: https://poisar.com
  baseurl_source: declared
  description: The Public discovery API from Poisar — 2 operation(s) for public discovery.
  name: Poisar Public discovery API
  slug: poisar-com-public-discovery-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/poisar-com/capabilities/poisar-com-capability-edges.yml
  title: Poisar Business Capability Map
  type: CapabilityMap
  url: capabilities/poisar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/poisar-com/agentic-access/poisar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poisar-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/poisar-com/rules/poisar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/poisar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/poisar-com/json-ld/poisar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poisar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/poisar-com/vocabulary/poisar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poisar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/poisar-com/data-model/poisar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poisar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/poisar-com/errors/poisar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poisar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poisar-com/conformance/poisar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poisar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/poisar-com/llms/poisar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poisar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/poisar-com/mcp/poisar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poisar-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poisar-com/well-known/poisar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poisar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/poisar-com/hosts/poisar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/poisar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/poisar-com/vendors/poisar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/poisar-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://poisar.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://poisar.com/stocks/DOCS
- group: docs
  title: ''
  type: APIReference
  url: https://poisar.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/poisar-com/authentication/poisar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poisar-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/poisar-com/security/poisar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poisar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poisar.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poisar.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poisar.com/terms
- group: operate
  title: ''
  type: Support
  url: https://poisar.com/support
- group: operate
  title: ''
  type: Contact
  url: https://poisar.com/contact
created: '2026-11-21'
description: Poisar provides market research and trading workspace tools for stocks, crypto, and NFTs. It aggregates timestamped market data, source‑attributed news, and ranked intelligence, offering configurable risk controls and a public view of market snapshots. Users can explore public markets, view price histories, and access research without a paid subscription, while members unlock deeper scoring and trend analysis. The platform emphasizes data‑quality checks and transparent sourcing to support informed investment decisions.
image: https://poisar.com/opengraph-image
json_schemas:
- name: StockIntelligenceResponse
  property_count: 2
  slug: poisar-com-stock-intelligence-response
jsonld:
- class_count: 8
  name: Poisar Com Context
  property_count: 37
  slug: poisar-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at poisar.com.
  name: Poisar MCP Server
  slug: poisar-com-mcp-yml
modified: '2026-11-21'
name: Poisar
nav: Providers
network: true
overview: 'Poisar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Customer intelligence API and Public discovery API. Tagged areas include Finance, Market Data, Research, Trading, and Cryptocurrency.


  The Poisar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Poisar''s developer surface includes documentation, API reference, authentication, support, and 19 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Poisar API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: poisar-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.34
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 32.6
    discoverability: 86.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Poisar Authentication
  slug: poisar-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Poisar Domain Security
  slug: poisar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: poisar-public-overview
  slug: poisar-com-poisar-public-overview
  url: https://artifacts.apis.io/poisar-com/skills/poisar-com-poisar-public-overview.md
slug: poisar-com
tags:
- Finance
- Market Data
- Research
- Trading
- Cryptocurrency
website: https://poisar.com/
---
