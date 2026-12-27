---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    pagination_ratio: false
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: VigLink (Sovrn Commerce) Agentic Access
  operation_count: 16
  slug: viglink-agentic-access
  summary_line: 16 operations · 1 acting
api_count: 8
apis:
- baseURL: https://rest.viglink.com/api
  baseurl_source: declared
  description: The Account API from VigLink (Sovrn Commerce) — 1 operation(s) for account.
  name: VigLink (Sovrn Commerce) Account API
  phrasing_intents:
  - id: campaigns
    intent: List or search campaigns
    question: How do I find a campaign by name or ID?
  phrasing_ops: 1
  slug: viglink-account-api
- baseURL: https://shopping-gallery.prd-commerce.sovrnservices.com
  baseurl_source: declared
  description: The Ai Orchestration API from VigLink (Sovrn Commerce) — 1 operation(s) for ai orchestration.
  name: VigLink (Sovrn Commerce) Ai Orchestration API
  phrasing_intents:
  - id: get_product_recommendations
    intent: Get AI product recommendations for content
    question: Can I get personalized product recommendations for a page's content?
  phrasing_ops: 1
  slug: viglink-ai-orchestration-api
- baseURL: https://api.viglink.com
  baseurl_source: declared
  description: The Bid API from VigLink (Sovrn Commerce) — 1 operation(s) for bid.
  name: VigLink (Sovrn Commerce) Bid API
  phrasing_intents:
  - id: getBid
    intent: Get a real-time bid on a click
    question: Can I get a Sovrn bid for a click before redirecting the user?
  phrasing_ops: 1
  slug: viglink-bid-api
- baseURL: https://api.viglink.com/api
  baseurl_source: declared
  description: The Link API from VigLink (Sovrn Commerce) — 1 operation(s) for link.
  name: VigLink (Sovrn Commerce) Link API
  phrasing_intents:
  - id: link
    intent: Check whether a URL can be monetized
    question: Can this URL be monetized with VigLink?
  phrasing_ops: 1
  slug: viglink-link-api
- baseURL: https://viglink.io/merchants/rates
  baseurl_source: declared
  description: The Merchant Group Summaries API from VigLink (Sovrn Commerce) — 2 operation(s) for merchant group summaries.
  name: VigLink (Sovrn Commerce) Merchant Group Summaries API
  phrasing_intents:
  - id: postSummaries
    intent: List approved merchants for a campaign
    question: Which approved merchants can I work with on a campaign?
  - id: getSummariesDelta
    intent: List merchants changed since last query
    question: Which merchants changed since my last merchant list?
  phrasing_ops: 2
  slug: viglink-merchant-group-summaries-api
- baseURL: https://viglink.io/coupons
  baseurl_source: declared
  description: The Product Coupons API from VigLink (Sovrn Commerce) — 1 operation(s) for product coupons.
  name: VigLink (Sovrn Commerce) Product Coupons API
  phrasing_intents:
  - id: getProduct
    intent: Get coupons for a product URL
    question: What coupon codes are available for a product page?
  phrasing_ops: 1
  slug: viglink-product-coupons-api
- baseURL: https://viglink.io/v1
  baseurl_source: declared
  description: The reports API from VigLink (Sovrn Commerce) — 8 operation(s) for reports.
  name: VigLink (Sovrn Commerce) reports API
  phrasing_intents:
  - id: getReportsTransactions
    intent: List commission events for a date
    question: How do I see every commission event that happened on a given day?
  - id: getReportsMerchants
    intent: Report merchant performance over a date range
    question: Which merchants earned the most over a date range?
  - id: getReportsMerchantsbydate
    intent: Report merchant performance by day
    question: How did each merchant perform day by day?
  - id: getReportsLinks
    intent: Report link performance over a date range
    question: Which merchant links earned the most over a date range?
  - id: getReportsPages
    intent: Report page performance over a date range
    question: Which pages earned the most over a date range?
  - id: getReportsMerchandise
    intent: Report product performance over a date range
    question: Which products sold the most over a date range?
  - id: getReportsNetworks
    intent: Report network performance over a date range
    question: Which networks earned the most over a date range?
  - id: getReportsCuids
    intent: Report CUID performance over a date range
    question: Which custom tracking IDs earned the most over a date range?
  phrasing_ops: 8
  slug: viglink-reports-api
- baseURL: https://comparisons.sovrn.com/api/affiliate/v3.5
  baseurl_source: declared
  description: The Sites API from VigLink (Sovrn Commerce) — 1 operation(s) for sites.
  name: VigLink (Sovrn Commerce) Sites API
  phrasing_intents:
  - id: getSitesBySiteApiKeyComparePricesByMarketByAccuracy
    intent: Compare product prices on a publisher's site
    question: How do I compare the prices of a product on a publisher's site against a market?
  phrasing_ops: 1
  slug: viglink-sites-api
artifact_total: 28
collections:
- collection_type: open
  name: Bid Check Account API
  slug: open-viglink-account-api
- collection_type: open
  name: Bid Check Account Ai Orchestration API
  slug: open-viglink-ai-orchestration-api
- collection_type: open
  name: Check Account Bid API
  slug: open-viglink-bid-api
- collection_type: open
  name: Bid Check Account Link API
  slug: open-viglink-link-api
- collection_type: open
  name: Bid Check Account Merchant Group Summaries API
  slug: open-viglink-merchant-group-summaries-api
- collection_type: open
  name: Bid Check Account Product Coupons API
  slug: open-viglink-product-coupons-api
- collection_type: open
  name: Bid Check Account reports API
  slug: open-viglink-reports-api
- collection_type: open
  name: Bid Check Account Sites API
  slug: open-viglink-sites-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://knowledge.sovrn.com/kb/payments-in-commerce
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sovrn.com/feed/
- group: auth
  href: https://artifacts.apis.io/viglink/security/viglink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/viglink-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sovrn.com/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/viglink/security/viglink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viglink-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/viglink/agentic-access/viglink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viglink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/viglink/authentication/viglink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viglink-authentication.yml
- group: agent
  href: https://artifacts.apis.io/viglink/mcp/viglink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/viglink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/viglink/llms/viglink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viglink-llms.txt
- group: agent
  href: https://artifacts.apis.io/viglink/well-known/viglink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viglink-well-known.yml
- group: design
  href: https://artifacts.apis.io/viglink/errors/viglink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viglink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/viglink/conventions/viglink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viglink-conventions.yml
- group: operate
  href: https://artifacts.apis.io/viglink/rate-limits/viglink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/viglink-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/viglink/sandbox/viglink-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/viglink-sandbox.yml
- group: design
  href: https://artifacts.apis.io/viglink/components/viglink-components.yml
  title: ''
  type: Components
  url: components/viglink-components.yml
- group: design
  href: https://artifacts.apis.io/viglink/data-model/viglink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viglink-data-model.yml
- group: design
  href: https://artifacts.apis.io/viglink/conformance/viglink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viglink-conformance.yml
- group: design
  href: https://artifacts.apis.io/viglink/lifecycle/viglink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viglink-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/viglink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/viglink/overlays/viglink-reports-overlay.yaml
  title: Reports overlay
  type: Overlay
  url: overlays/viglink-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viglink/overlays/viglink-merchant-summaries-overlay.yaml
  title: Merchant summaries overlay
  type: Overlay
  url: overlays/viglink-merchant-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viglink/overlays/viglink-product-promo-codes-overlay.yaml
  title: Product promo codes overlay
  type: Overlay
  url: overlays/viglink-product-promo-codes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viglink/overlays/viglink-price-comparisons-overlay.yaml
  title: Price comparisons overlay
  type: Overlay
  url: overlays/viglink-price-comparisons-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://sovrn.com/commerce/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sovrn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sovrn.com/docs/authorization
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sovrn.com/reference/link
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sovrn.com/docs/authorization
- group: operate
  title: ''
  type: Support
  url: https://knowledge.sovrn.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sovrn.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viglink
- group: start
  title: ''
  type: SignUp
  url: https://commerce.sovrn.com/
- group: start
  title: ''
  type: Login
  url: https://platform.sovrn.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sovrn.com/legal/msa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sovrn.com/privacy-policy/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sovrn.com/
- group: build
  href: https://artifacts.apis.io/viglink/packages/viglink-packages.yml
  title: ''
  type: Packages
  url: packages/viglink-packages.yml
- group: build
  href: https://artifacts.apis.io/viglink/packages/viglink-packages.yml
  title: ''
  type: SDKs
  url: packages/viglink-packages.yml
- group: build
  href: https://artifacts.apis.io/viglink/mcp/viglink-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/viglink-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/viglink/plans/viglink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viglink-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/viglink/security/viglink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/viglink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/viglink/security/viglink-trust-center.yml
  title: ''
  type: Compliance
  url: security/viglink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/viglink/well-known/viglink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/viglink-security.txt
created: '2026-07-17'
description: VigLink pioneered automatic affiliate link monetization for publishers, turning ordinary product links into revenue-generating affiliate links across a network of tens of thousands of merchants. Founded in 2009 and backed by investors including Uncork Capital, VigLink was acquired by Sovrn in early 2018 and now operates as Sovrn Commerce. The product's public APIs still run on VigLink infrastructure (api.viglink.com, rest.viglink.com, viglink.io) and cover link monetization checks, real-time bid checks, campaigns, real-time revenue reporting, merchant summaries, product recommendations, promo codes, and price comparisons, documented on the Sovrn Developer Center alongside a hosted Commerce MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: VigLink (Sovrn Commerce) Finops
  primary_unit: ''
  service_category: ''
  slug: viglink-finops
  template: true
image: https://www.sovrn.com/favicon.ico
layout: provider
mcp_servers:
- description: Official hosted Commerce MCP server (beta) that connects affiliate data, campaigns, and products directly to AI tools — affiliate search, reporting, and link generation through natural language.
  name: Commerce MCP Server (Sovrn Commerce, formerly VigLink)
  slug: commerce-mcp-server
modified: '2026-10-06'
name: VigLink (Sovrn Commerce)
nav: Providers
network: true
overview: 'VigLink (Sovrn Commerce) publishes 8 API contracts indexed on the [APIs.io](https://apis.io/) network, including Account API, Ai Orchestration API, Bid API, and 5 more. Tagged areas include Affiliate Marketing, Commerce, Monetization, Publishers, and Links.


  The VigLink (Sovrn Commerce) catalog on APIs.io includes 1 Spectral governance ruleset.


  VigLink (Sovrn Commerce)''s developer surface includes pricing, authentication, sandbox, documentation, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: VigLink (Sovrn Commerce) Plans Pricing
  plan_count: 1
  slug: viglink-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: VigLink (Sovrn Commerce) Rate Limits
  slug: viglink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: VigLink (Sovrn Commerce) API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 12
  slug: viglink-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.87
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 55.0
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/viglink/viglink-2026-08-17T082748.png
security:
- kind: authentication
  name: VigLink (Sovrn Commerce) Authentication
  slug: viglink-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: VigLink (Sovrn Commerce) Domain Security
  slug: viglink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VigLink (Sovrn Commerce) Vulnerability Disclosure
  slug: viglink-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: VigLink (Sovrn Commerce) Trust Center
  slug: viglink-trust-center
  summary_line: TAG Platinum
skill_count: 2
skills:
- name: Build commerce content with campaigns and product recommendations
  slug: viglink-commerce-content
  url: https://artifacts.apis.io/viglink/skills/viglink-commerce-content.md
- name: Check and monetize a merchant link
  slug: viglink-monetize-a-link
  url: https://artifacts.apis.io/viglink/skills/viglink-monetize-a-link.md
slug: viglink
tags:
- Affiliate Marketing
- Commerce
- Monetization
- Publishers
- Links
- Advertising
- Reporting
website: https://sovrn.com/commerce/
---
