---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tickermint.cards
  baseurl_source: declared
  description: TickerMint API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: TickerMint API
  slug: tickermint-cards-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/tickermint-cards/plans/tickermint-cards-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickermint-cards-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tickermint-cards/rules/tickermint-cards-rules.yml
  title: ''
  type: Spectral
  url: rules/tickermint-cards-rules.yml
- group: design
  href: https://artifacts.apis.io/tickermint-cards/json-ld/tickermint-cards-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickermint-cards-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickermint-cards/vocabulary/tickermint-cards-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickermint-cards-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tickermint-cards/data-model/tickermint-cards-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickermint-cards-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tickermint-cards/security/tickermint-cards-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tickermint-cards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickermint-cards/authentication/tickermint-cards-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickermint-cards-authentication.yml
- group: design
  href: https://artifacts.apis.io/tickermint-cards/conformance/tickermint-cards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickermint-cards-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickermint-cards/llms/tickermint-cards-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickermint-cards-llms.txt
- group: build
  href: https://artifacts.apis.io/tickermint-cards/mcp/tickermint-cards-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tickermint-cards-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tickermint-cards/mcp/tickermint-cards-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tickermint-cards-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tickermint-cards/well-known/tickermint-cards-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickermint-cards-security.txt
- group: agent
  href: https://artifacts.apis.io/tickermint-cards/well-known/tickermint-cards-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickermint-cards-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickermint-cards/hosts/tickermint-cards-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickermint-cards-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickermint-cards/vendors/tickermint-cards-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickermint-cards-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tickermint.cards/support
- group: commercial
  title: ''
  type: Pricing
  url: https://tickermint.cards/pricing.json
- group: company
  title: ''
  type: Newsroom
  url: https://tickermint.cards/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://tickermint.cards/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://tickermint.cards/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tickermint.cards`
- group: auth
  href: https://artifacts.apis.io/tickermint-cards/security/tickermint-cards-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickermint-cards-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickermint-cards/security/tickermint-cards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickermint-cards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickermint.cards/
- group: docs
  title: ''
  type: Documentation
  url: https://tickermint.cards/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tickermint.cards/openapi.json
created: '2026-11-26'
description: TickerMint provides a daily price record for trading cards across multiple games, offering public API endpoints that deliver JSON, CSV, and Google Sheets data without authentication. The service tracks market prices for Pokémon, One Piece, Lorcana, Riftbound, Gundam, Yu‑Gi‑Oh, and Dragon Ball Super Fusion World cards, with over a thousand days of historical data. Users can access product details, price movements, sets, raffles, and portfolio information via the API, which supports up to 25 lookups per day without a key.
image: https://tickermint.cards/opengraph-image?9136f59342c035d6
json_schemas:
- name: GetDeskHighsResponse
  property_count: 2
  slug: tickermint-cards-get-desk-highs-response
- name: GetDeskLowsResponse
  property_count: 2
  slug: tickermint-cards-get-desk-lows-response
- name: GetDeskMostValuableResponse
  property_count: 2
  slug: tickermint-cards-get-desk-most-valuable-response
- name: GetSheetsPricesResponse
  property_count: 5
  slug: tickermint-cards-get-sheets-prices-response
- name: PostV1GradedProductsBatchRequest
  property_count: 1
  slug: tickermint-cards-post-v1-graded-products-batch-request
- name: PostV1WebhooksRequest
  property_count: 5
  slug: tickermint-cards-post-v1-webhooks-request
jsonld:
- class_count: 11
  name: Tickermint Cards Context
  property_count: 12
  slug: tickermint-cards-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tickermint.cards.
  name: TickerMint MCP Server
  slug: tickermint-cards-mcp-yml
modified: '2026-11-26'
name: TickerMint
nav: Providers
network: true
overview: 'TickerMint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trading Cards, Pricing Data, JSON, and CSV.


  The TickerMint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TickerMint''s developer surface includes authentication, support, pricing, changelog, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: TickerMint Plans Pricing
  plan_count: 6
  slug: tickermint-cards-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: TickerMint API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: tickermint-cards-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 38.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.11
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TickerMint Authentication
  slug: tickermint-cards-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TickerMint Domain Security
  slug: tickermint-cards-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TickerMint Vulnerability Disclosure
  slug: tickermint-cards-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tickermint-cards
tags:
- Trading Cards
- Pricing Data
- JSON
- CSV
website: https://tickermint.cards/
---
