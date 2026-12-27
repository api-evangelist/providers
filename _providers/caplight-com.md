---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Caplight Agentic Access
  operation_count: 28
  slug: caplight-com-agentic-access
  summary_line: 28 operations
api_count: 1
apis:
- description: Remote MCP server that connects Claude and other MCP clients to live private-market data from Caplight (pricing, funding rounds, investors and trade flow), added as a custom connector at https://platf
  name: Caplight MCP Server
  slug: caplight-mcp-server
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: The Companies API from Caplight, for companies.
  name: Caplight Companies API
  slug: caplight-com-companies-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: The Company API from Caplight, for company.
  name: Caplight Company API
  slug: caplight-com-company-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: 'Canonical Company resource: identity (name, legal name, location), descriptions, and the latest LLM-generated firmographic tags (sectors / verticals / keywords with attribution).'
  name: Caplight Company Details API
  slug: caplight-com-company-details-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: COI (Certificate of Incorporation) filings and related company documents
  name: Caplight Company Filings API
  slug: caplight-com-company-filings-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: Resolves company domains, PitchBook IDs and v1 company IDs to v2 company IDs, in batches.
  name: Caplight Company Lookup API
  slug: caplight-com-company-lookup-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: The Composite Index API from Caplight, for composite index.
  name: Caplight Composite Index API
  slug: caplight-com-composite-index-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: LLM-discovered comparable companies with an overall similarity score, a per-dimension breakdown, a classification, and a short rationale.
  name: Caplight Comps API
  slug: caplight-com-comps-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: 'Approved company financial metrics: revenue, profit, EBITDA, burn, expenses and growth rates, with native and USD amounts and citations.'
  name: Caplight Financials API
  slug: caplight-com-financials-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: Mutual fund mark-to-market valuations from SEC filings
  name: Caplight Fund Marks API
  slug: caplight-com-fund-marks-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: Funding round data including amounts, valuations, participants, and citations
  name: Caplight Funding Rounds API
  slug: caplight-com-funding-rounds-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: Investor participation data for companies
  name: Caplight Investors API
  slug: caplight-com-investors-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: The live order book is the set of bids and offers that are currently live on Caplight. `isLive` is `true` while an order has not yet expired (typically 25-30 days after its last renewal) and has not b
  name: Caplight Live Orderbook API
  slug: caplight-com-live-orderbook-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: Company news articles
  name: Caplight News API
  slug: caplight-com-news-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: Returns the history of bids and offers for the specified company. These orders do not represent completed transactions. The company should be specified using `caplightId`, `pitchbookId` or `domain`. O
  name: Caplight Order History API
  slug: caplight-com-order-history-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: 'Order (bid/offer) updates across companies. ### Optional events Status events are disabled by default and must be enabled for your account by Caplight. Enabled accounts receive an additional EVENT_TYP'
  name: Caplight Order Update Events API
  slug: caplight-com-order-update-events-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: The Stock Splits API from Caplight, for stock splits.
  name: Caplight Stock Splits API
  slug: caplight-com-stock-splits-api
- baseURL: https://us-central1-caplight-prod.cloudfunctions.net/api/public
  baseurl_source: declared
  description: The Trade History API from Caplight, for trade history.
  name: Caplight Trade History API
  slug: caplight-com-trade-history-api
- baseURL: https://platform.caplight.com/mcp
  baseurl_source: declared
  description: Caplight's proprietary MarketPrice estimate, calculated using executed trades, company primary rounds, bids/offers, fund marks, 409a valuations, and comps performance.
  name: Caplight Market Price API
  slug: caplight-com-market-price-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/caplight-com/agentic-access/caplight-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/caplight-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/caplight-com/rate-limits/caplight-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/caplight-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/rules/caplight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/caplight-com-rules.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/json-ld/caplight-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/caplight-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/caplight-com/vocabulary/caplight-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/caplight-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/caplight-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/data-model/caplight-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/caplight-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/components/caplight-com-components.yml
  title: ''
  type: Components
  url: components/caplight-com-components.yml
- group: operate
  href: https://artifacts.apis.io/caplight-com/changelog/caplight-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/caplight-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/conventions/caplight-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/caplight-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/caplight-com/sandbox/caplight-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/caplight-com-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/caplight-com/lifecycle/caplight-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/caplight-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/lifecycle/caplight-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/caplight-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/errors/caplight-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/caplight-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/errors/caplight-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/caplight-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/caplight-com/conformance/caplight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caplight-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/caplight-com/overlays/caplight-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/caplight-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/caplight-com/mcp/caplight-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/caplight-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/caplight-com/hosts/caplight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caplight-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/caplight-com/integrations/caplight-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/caplight-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/caplight-com/vendors/caplight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caplight-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/caplight-com/security/caplight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caplight-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/caplight-com/authentication/caplight-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caplight-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.caplight.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.caplight.com/products/api
- group: docs
  title: ''
  type: Documentation
  url: https://platform.caplight.com/api/documentation.html
- group: company
  title: ''
  type: Blog
  url: https://www.caplight.com/insights
- group: start
  title: ''
  type: Login
  url: https://platform.caplight.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caplight.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caplight.com/legal/privacy-policy
created: '2026-12-14'
description: Caplight (caplight.com) is a private markets data and trading platform that calls itself "the Standard for Private Markets". It offers secondary trade insights, historical pricing trends, Caplight MarketPrice quotes and real-time market alerts on venture-backed companies. Its API and MCP server give access to pricing, company, investor and people data across the private capital market. Brokerage is through its affiliate Caplight Markets LLC, member FINRA/SIPC.
image: https://www.caplight.com/_next/static/immutable/media/caplight-logo.3dlzom2ovz3d_.svg
json_schemas:
- name: CompositeIndexResponse
  property_count: 6
  slug: caplight-com-composite-index-response
- name: FundingRoundSnapshot
  property_count: 14
  slug: caplight-com-funding-round-snapshot
- name: MarketPriceHistory
  property_count: 5
  slug: caplight-com-market-price-history
- name: OrderUpdateEventsResponse
  property_count: 2
  slug: caplight-com-order-update-events-response
- name: PublicCompanyDetails
  property_count: 11
  slug: caplight-com-public-company-details
- name: QuarterlyMarketSummary
  property_count: 4
  slug: caplight-com-quarterly-market-summary
jsonld:
- class_count: 67
  name: Caplight Com Context
  property_count: 222
  slug: caplight-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at platform.caplight.com over streamable HTTP requiring OAuth; 15 tools listed.
  name: Caplight MCP Server
  slug: caplight
modified: '2026-12-14'
name: Caplight
nav: Providers
network: true
overview: 'Caplight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Companies API, Company API, Company Details API, and 16 more. Tagged areas include Company, Private Markets, Secondary Market, Market Data, and Financial Data.


  The Caplight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Caplight''s developer surface includes changelog, sandbox, authentication, documentation, engineering blog, and 25 more developer resources.'
plans:
- name: Caplight Plans Pricing
  plan_count: 0
  slug: caplight-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Caplight Rate Limits
  slug: caplight-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Caplight API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 12
  slug: caplight-com-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 20.6
      score: 25.9
      weight: 0.15
    base: 47.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.47
  coverage:
    artifact_dirs: 28
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -5.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 41.3
    discoverability: 68.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Caplight Authentication
  slug: caplight-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Caplight Domain Security
  slug: caplight-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: sync-order-update-events
  slug: caplight-com-sync-order-update-events
  url: https://artifacts.apis.io/caplight-com/skills/caplight-com-sync-order-update-events.md
slug: caplight-com
tags:
- Company
- Private Markets
- Secondary Market
- Market Data
- Financial Data
- Venture Capital
- Trading
- MCP
website: https://www.caplight.com/
---
