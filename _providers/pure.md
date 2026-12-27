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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Pure Agentic Access
  operation_count: 69
  slug: pure-agentic-access
  summary_line: 69 operations · 16 acting
api_count: 4
apis:
- description: Hosted remote MCP server for the Pure API documentation, answering anonymous tools/list with documentation search, a read-only docs filesystem query, and docs feedback tools. It serves the docs, not t
  name: Pure API Documentation MCP Server
  slug: pure-api-documentation-mcp
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Quote a sale, then execute the quote by id.
  name: Pure Execution API
  slug: pure-execution-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Inventory management — view items and aggregate statistics for your organization
  name: Pure Inventory API
  slug: pure-inventory-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Listing management — create, update, deactivate, list, and view statistics
  name: Pure Listings API
  slug: pure-listings-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Legacy listing endpoints — use the Listings endpoints instead
  name: Pure Listings (Legacy) API
  slug: pure-listings-legacy-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Spot prices, marketplace statistics, shipping dates, and sitemap data
  name: Pure Marketplace API
  slug: pure-marketplace-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Offer management — create, update, deactivate, list, and view statistics
  name: Pure Offers API
  slug: pure-offers-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Legacy offer endpoints — use the Offers endpoints instead
  name: Pure Offers (Legacy) API
  slug: pure-offers-legacy-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: 'Orders from Pure''s fulfillment side: purchase orders are your sells (inbound to Pure), sale orders are your buys (outbound from Pure)'
  name: Pure Orders API
  slug: pure-orders-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Organization details, settings, and product watchlist management
  name: Pure Organization API
  slug: pure-organization-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Enriched product endpoints — full product details, search, and catalog metadata
  name: Pure Products API
  slug: pure-products-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Legacy product endpoints — use the enriched Products endpoints instead
  name: Pure Products (Legacy) API
  slug: pure-products-legacy-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: API information and status
  name: Pure Root API
  slug: pure-root-api
- baseURL: https://api.collectpure.com/
  baseurl_source: declared
  description: Vault intake address, inventory, inbound and outbound shipments, label quotes, and outbound requests.
  name: Pure Vault API
  slug: pure-vault-api
artifact_total: 25
common:
- group: auth
  href: https://artifacts.apis.io/pure/well-known/pure-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pure-help-security.txt
- group: agent
  href: https://artifacts.apis.io/pure/agentic-access/pure-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pure-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pure/rate-limits/pure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pure-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pure/plans/pure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pure-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pure/rules/pure-rules.yml
  title: ''
  type: Spectral
  url: rules/pure-rules.yml
- group: design
  href: https://artifacts.apis.io/pure/vocabulary/pure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pure-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pure/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pure/conventions/pure-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pure-conventions.yml
- group: design
  href: https://artifacts.apis.io/pure/conventions/pure-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pure-conventions.yml
- group: start
  href: https://artifacts.apis.io/pure/sandbox/pure-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pure-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/pure/lifecycle/pure-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pure-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.collectpure.com/
- group: design
  href: https://artifacts.apis.io/pure/lifecycle/pure-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pure-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pure/errors/pure-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pure-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pure/errors/pure-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pure-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pure/conformance/pure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pure-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pure/llms/pure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pure-llms.txt
- group: other
  href: https://artifacts.apis.io/pure/a2a/pure-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pure-a2a.yml
- group: build
  href: https://artifacts.apis.io/pure/mcp/pure-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pure-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pure/well-known/pure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pure-well-known.yml
- group: other
  href: https://artifacts.apis.io/pure/hosts/pure-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pure-hosts.yml
- group: build
  href: https://artifacts.apis.io/pure/integrations/pure-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pure-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pure/vendors/pure-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pure-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pure/authentication/pure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pure-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pure/security/pure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.collectpure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.collectpure.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.collectpure.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.collectpure.com/api-reference/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.collectpure.com/
- group: company
  title: ''
  type: Blog
  url: https://www.collectpure.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.collectpure.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.collectpure.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.collectpure.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://help.collectpure.com/en/articles/11900515-what-are-the-fees-for-selling-on-pure
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/vWcNbXcAMK
- group: company
  title: ''
  type: Twitter
  url: https://x.com/collectpure
created: '2026-12-23'
description: Pure (CollectPure, operated by PM Technologies Corp.) is a Y Combinator- and a16z-backed peer-to-peer marketplace for buying and selling gold, silver, platinum, palladium bullion and rare numismatic coins, with a public order book of bids and asks, low seller fees, and an insured vault program. Its public REST API (v2) at api.collectpure.com lets developers read products, live order books, spot prices and marketplace statistics, and lets organizations manage listings, offers, orders, inventory, vault shipments and sell into live offers through an idempotent Execution API, with a separate sandbox environment.
image: https://www.collectpure.com/opengraph-image-nkrg6m?be4c50b14b639d19
layout: provider
mcp_servers:
- description: Hosted MCP server for the Pure API documentation (Mintlify-hosted docs MCP). It exposes documentation search, a read-only docs filesystem query, and docs feedback; it does NOT expose the Pure marketpl
  name: Pure API Documentation MCP server
  slug: pure-api-documentation-mcp-server
modified: '2026-12-23'
name: Pure
nav: Providers
network: true
overview: 'Pure publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Execution API, Inventory API, Listings API, and 11 more. Tagged areas include Company, Precious Metals, Marketplace, Bullion, and Coins.


  The Pure catalog on APIs.io includes 1 Spectral governance ruleset.


  Pure''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: Pure Plans Pricing
  plan_count: 4
  slug: pure-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Pure Rate Limits
  slug: pure-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Pure API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: pure-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 20.6
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.8
    developer_ergonomics: 55.2
    discoverability: 90.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.3
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pure Authentication
  slug: pure-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pure Domain Security
  slug: pure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: pure-manage-listings-and-offers
  slug: pure-manage-listings-and-offers
  url: https://artifacts.apis.io/pure/skills/pure-manage-listings-and-offers.md
- name: pure-market-data
  slug: pure-market-data
  url: https://artifacts.apis.io/pure/skills/pure-market-data.md
- name: pure-sell-into-offers
  slug: pure-sell-into-offers
  url: https://artifacts.apis.io/pure/skills/pure-sell-into-offers.md
- name: pure-vault-inbound-and-fill
  slug: pure-vault-inbound-and-fill
  url: https://artifacts.apis.io/pure/skills/pure-vault-inbound-and-fill.md
slug: pure
tags:
- Company
- Precious Metals
- Marketplace
- Bullion
- Coins
- Trading
- Commerce
- Vault
website: https://www.collectpure.com/
---
