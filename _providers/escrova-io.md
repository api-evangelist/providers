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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://www.escrova.io
  baseurl_source: declared
  description: Same-origin REST API under https://www.escrova.io/api for searching the connected marketplaces, browsing departments, category trees, the directory and deals, and reading fees, live prices and current
  name: Escrova API
  slug: escrova-api
- description: Remote streamable-HTTP MCP server for a person's AI assistant (Claude, ChatGPT and other connector apps). Browsing tools need no sign-in; account tools (whoami, list_addresses, get_order, prepare_chec
  name: Escrova MCP Server
  slug: escrova-mcp
- description: Remote streamable-HTTP MCP server for autonomous agents that sign with their own Solana wallet. Besides the browsing tools it exposes auth_challenge and wallet-signed tools that, under a person's live
  name: Escrova Agent MCP Server
  slug: escrova-agent-mcp
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/escrova-io/plans/escrova-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/escrova-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/escrova-io/rules/escrova-io-rules.yml
  title: ''
  type: Spectral
  url: rules/escrova-io-rules.yml
- group: design
  href: https://artifacts.apis.io/escrova-io/json-ld/escrova-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/escrova-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/escrova-io/vocabulary/escrova-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/escrova-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/escrova-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/escrova-io/data-model/escrova-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/escrova-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/escrova-io/conventions/escrova-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/escrova-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/escrova-io/authentication/escrova-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/escrova-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/escrova-io/scopes/escrova-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/escrova-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/escrova-io/conformance/escrova-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/escrova-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/escrova-io/llms/escrova-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/escrova-io-llms.txt
- group: build
  href: https://artifacts.apis.io/escrova-io/mcp/escrova-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/escrova-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/escrova-io/well-known/escrova-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/escrova-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/escrova-io/hosts/escrova-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/escrova-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/escrova-io/integrations/escrova-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/escrova-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/escrova-io/vendors/escrova-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/escrova-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/escrova-io/security/escrova-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/escrova-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.escrova.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.escrova.io/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://www.escrova.io/agents
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.escrova.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.escrova.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.escrova.io/how-it-works
- group: other
  title: ''
  type: X
  url: https://x.com/Escrova_IO
created: '2026-12-24'
description: Escrova, Inc. (Delaware) runs a shopping site that searches Amazon, eBay, Walmart, Best Buy, Home Depot and Wayfair in one place, takes payment in USDC on Solana, and operates a peer-to-peer marketplace with on-chain escrow. Its public same-origin REST API lets anyone search products, browse the category tree and deals, and read fees, prices and legal documents without authentication, and its remote MCP servers let a person's AI assistant (OAuth 2.1) or a wallet-signing agent search the stores and prepare orders or listing drafts that only the person approves, pays for or publishes.
image: https://www.escrova.io/og-image.jpg?v=5
json_schemas:
- name: GetApiAgentBrowseDealsResponse
  property_count: 2
  slug: escrova-io-get-api-agent-browse-deals-response
- name: GetApiAgentBrowseTreeResponse
  property_count: 11
  slug: escrova-io-get-api-agent-browse-tree-response
- name: GetApiProductsSearchResponse
  property_count: 3
  slug: escrova-io-get-api-products-search-response
- name: PostApiAgentAuthChallengeRequest
  property_count: 3
  slug: escrova-io-post-api-agent-auth-challenge-request
- name: PostApiAgentAuthChallengeResponse
  property_count: 2
  slug: escrova-io-post-api-agent-auth-challenge-response
- name: PostApiAgentCheckoutIntentsResponse
  property_count: 1
  slug: escrova-io-post-api-agent-checkout-intents-response
jsonld:
- class_count: 10
  name: Escrova Io Context
  property_count: 29
  slug: escrova-io-context
layout: provider
mcp_servers:
- description: ''
  name: Escrova MCP Server
  slug: mcp
- description: ''
  name: Escrova MCP Server
  slug: agent
modified: '2026-12-25'
name: Escrova
nav: Providers
network: true
overview: 'Escrova is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Shopping, Product Search, and Marketplace.


  The Escrova catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Escrova''s developer surface includes authentication, documentation, getting-started guide, pricing, and 20 more developer resources.'
plans:
- name: Escrova Plans Pricing
  plan_count: 1
  slug: escrova-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Escrova Rate Limits
  slug: escrova-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Escrova API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: escrova-io-rules
scopes:
- name: Escrova Scopes
  scope_count: 4
  slug: escrova-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 19.5
      score: 29.7
      weight: 0.15
    base: 35.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 34.3
    discoverability: 90.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Escrova Authentication
  slug: escrova-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Escrova Domain Security
  slug: escrova-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: escrova-io-draft-listing
  slug: escrova-io-draft-listing
  url: https://artifacts.apis.io/escrova-io/skills/escrova-io-draft-listing.md
- name: escrova-io-find-and-compare-products
  slug: escrova-io-find-and-compare-products
  url: https://artifacts.apis.io/escrova-io/skills/escrova-io-find-and-compare-products.md
- name: escrova-io-prepare-order-for-approval
  slug: escrova-io-prepare-order-for-approval
  url: https://artifacts.apis.io/escrova-io/skills/escrova-io-prepare-order-for-approval.md
slug: escrova-io
tags:
- Company
- Commerce
- Shopping
- Product Search
- Marketplace
- Crypto Payments
- Stablecoins
- Solana
- Escrow
- MCP
- Agentic Commerce
website: https://www.escrova.io/
---
