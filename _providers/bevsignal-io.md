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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BevSignal Agentic Access
  operation_count: 6
  slug: bevsignal-io-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP, stateless JSON) exposing six read-only tools that mirror the REST endpoints: search_products, get_product, search_stores, get_inventory, get_history and get_coverag'
  name: BevSignal MCP Server
  slug: bevsignal-mcp
- baseURL: https://bevsignal.io
  baseurl_source: declared
  description: The Coverage API from BevSignal, for coverage.
  name: BevSignal Coverage API
  slug: bevsignal-io-coverage-api
- baseURL: https://bevsignal.io
  baseurl_source: declared
  description: The History API from BevSignal, for history.
  name: BevSignal History API
  slug: bevsignal-io-history-api
- baseURL: https://bevsignal.io
  baseurl_source: declared
  description: The Inventory API from BevSignal, for inventory.
  name: BevSignal Inventory API
  slug: bevsignal-io-inventory-api
- baseURL: https://bevsignal.io
  baseurl_source: declared
  description: The Products API from BevSignal, for products.
  name: BevSignal Products API
  slug: bevsignal-io-products-api
- baseURL: https://bevsignal.io
  baseurl_source: declared
  description: The Stores API from BevSignal, for stores.
  name: BevSignal Stores API
  slug: bevsignal-io-stores-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/bevsignal-io/agentic-access/bevsignal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bevsignal-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bevsignal-io/rate-limits/bevsignal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bevsignal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bevsignal-io/plans/bevsignal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bevsignal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bevsignal-io/rules/bevsignal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bevsignal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bevsignal-io/json-ld/bevsignal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bevsignal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bevsignal-io/vocabulary/bevsignal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bevsignal-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bevsignal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bevsignal-io/data-model/bevsignal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bevsignal-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/bevsignal-io/conventions/bevsignal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bevsignal-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bevsignal-io/lifecycle/bevsignal-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bevsignal-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bevsignal-io/lifecycle/bevsignal-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bevsignal-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bevsignal-io/errors/bevsignal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bevsignal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bevsignal-io/conformance/bevsignal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bevsignal-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/bevsignal-io/overlays/bevsignal-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bevsignal-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bevsignal-io/llms/bevsignal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bevsignal-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bevsignal-io/mcp/bevsignal-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bevsignal-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bevsignal-io/mcp/bevsignal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bevsignal-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bevsignal-io/well-known/bevsignal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bevsignal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bevsignal-io/hosts/bevsignal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bevsignal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bevsignal-io/integrations/bevsignal-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bevsignal-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bevsignal-io/vendors/bevsignal-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bevsignal-io-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://bevsignal.io/docs#rest
- group: auth
  href: https://artifacts.apis.io/bevsignal-io/authentication/bevsignal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bevsignal-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bevsignal.io/
- group: auth
  href: https://artifacts.apis.io/bevsignal-io/security/bevsignal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bevsignal-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://bevsignal.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://bevsignal.io/docs#quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://bevsignal.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://bevsignal.io/signup
- group: start
  title: ''
  type: Login
  url: https://bevsignal.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bevsignal.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bevsignal.io/privacy
- group: company
  title: ''
  type: About
  url: https://bevsignal.io/about
- group: operate
  title: ''
  type: Support
  url: https://bevsignal.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bevsignal.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://bevsignal.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://bevsignal.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://bevsignal.io/openapi.json
  - status: 401
    url: https://bevsignal.io/mcp
  - status: 401
    url: https://bevsignal.io/v1/graphql
  - status: 200
    url: https://bevsignal.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: BevSignal is an independent market-data service, operated by Popas Intelligence SRL (Romania), that observes the public product listings of Canadian liquor retailers such as LCBO, SAQ, BC Liquor and The Beer Store several times a day and serves the observed prices, sale flags, store-level stock, daily price history and collection coverage to developers and AI agents through a read-only REST API and a remote MCP server (streamable HTTP), authenticated with a bearer API key or OAuth 2.1. It is not affiliated with any retailer it covers.
image: https://bevsignal.io/static/og.png?v=90d2795ccd
json_schemas:
- name: CoverageDay
  property_count: 5
  slug: bevsignal-io-coverage-day
- name: DayPrice
  property_count: 5
  slug: bevsignal-io-day-price
- name: Product
  property_count: 22
  slug: bevsignal-io-product
- name: Stock
  property_count: 13
  slug: bevsignal-io-stock
- name: Store
  property_count: 11
  slug: bevsignal-io-store
jsonld:
- class_count: 6
  name: Bevsignal Io Context
  property_count: 38
  slug: bevsignal-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at bevsignal.io requiring OAuth; 6 tools listed.
  name: BevSignal MCP Server
  slug: io-bevsignal-bevsignal
modified: '2026-12-24'
name: BevSignal
nav: Providers
network: true
overview: 'BevSignal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Coverage API, History API, Inventory API, and 3 more. Tagged areas include Company, Alcohol, Beverages, Retail, and Pricing Data.


  The BevSignal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BevSignal''s developer surface includes API reference, authentication, documentation, getting-started guide, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: BevSignal Plans Pricing
  plan_count: 4
  slug: bevsignal-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 7
  name: BevSignal Rate Limits
  slug: bevsignal-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: BevSignal API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: bevsignal-io-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    base: 56.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.48
  coverage:
    artifact_dirs: 25
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: BevSignal Authentication
  slug: bevsignal-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: BevSignal Domain Security
  slug: bevsignal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: bevsignal-io-check-coverage
  slug: bevsignal-io-check-coverage
  url: https://artifacts.apis.io/bevsignal-io/skills/bevsignal-io-check-coverage.md
- name: bevsignal-io-price-lookup
  slug: bevsignal-io-price-lookup
  url: https://artifacts.apis.io/bevsignal-io/skills/bevsignal-io-price-lookup.md
- name: bevsignal-io-store-stock
  slug: bevsignal-io-store-stock
  url: https://artifacts.apis.io/bevsignal-io/skills/bevsignal-io-store-stock.md
slug: bevsignal-io
tags:
- Company
- Alcohol
- Beverages
- Retail
- Pricing Data
- Market Data
- MCP
- Canada
- Inventory
website: https://bevsignal.io/
---
