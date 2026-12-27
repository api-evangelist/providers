---
access_model:
  confidence: medium
  label: Free with account
  onboarding: unknown
  pricing: free
  public: true
  source:
  - https://platform.sovrn.com/account/signup
  - https://developer.sovrn.com/docs/authorization
  - https://knowledge.sovrn.com/kb/api-onboarding-guide-for-commerce
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
  score: 32.3
  scored_at: '2026-12-26'
api_count: 26
apis:
- description: Hosted, beta Model Context Protocol server exposing Sovrn Commerce affiliate data, campaigns and products to AI clients — twelve tools covering price search, link checking, product recommendations and
  name: Sovrn Commerce MCP Server
  slug: sovrn-commerce-mcp-server
- baseURL: https://rest.viglink.com/api
  baseurl_source: contract
  description: The Account API from Sovrn — 1 operation(s) for account.
  name: Sovrn Account API
  phrasing_intents:
  - id: campaigns
    intent: List or search my campaigns
    question: How do I find a campaign by name or campaign ID?
  phrasing_ops: 1
  slug: sovrn-account-api
- baseURL: https://shopping-gallery.prd-commerce.sovrnservices.com
  baseurl_source: contract
  description: The Ai Orchestration API from Sovrn — 1 operation(s) for ai orchestration.
  name: Sovrn Ai Orchestration API
  phrasing_intents:
  - id: get_product_recommendations
    intent: Get product recommendations for content
    question: How do I get product recommendations for a page of content?
  phrasing_ops: 1
  slug: sovrn-ai-orchestration-api
- baseURL: https://api.viglink.com
  baseurl_source: contract
  description: The Bid API from Sovrn — 1 operation(s) for bid.
  name: Sovrn Bid API
  phrasing_intents:
  - id: getBid
    intent: Check a real-time bid on a click
    question: Can I check whether a click on my site is worth a bid in real time?
  phrasing_ops: 1
  slug: sovrn-bid-api
- baseURL: https://api.viglink.com/api
  baseurl_source: declared
  description: The Link API from Sovrn — 1 operation(s) for link.
  name: Sovrn Link API
  phrasing_intents:
  - id: link
    intent: Check whether a URL can be monetized
    question: Can this URL be monetized on Sovrn?
  phrasing_ops: 1
  slug: sovrn-link-api
- baseURL: https://viglink.io/merchants/rates
  baseurl_source: contract
  description: The Merchant Group Summaries API from Sovrn — 2 operation(s) for merchant group summaries.
  name: Sovrn Merchant Group Summaries API
  phrasing_intents:
  - id: getSummariesDelta
    intent: Get merchants updated since my last query
    question: Which merchants have changed since my last merchant list request?
  - id: postSummaries
    intent: List all approved merchants
    question: What approved merchants can I work with?
  phrasing_ops: 2
  slug: sovrn-merchant-group-summaries-api
- baseURL: https://viglink.io/coupons
  baseurl_source: contract
  description: The Product Coupons API from Sovrn — 1 operation(s) for product coupons.
  name: Sovrn Product Coupons API
  phrasing_intents:
  - id: getProduct
    intent: Get coupons for a product URL
    question: What coupon codes are available for a product page?
  phrasing_ops: 1
  slug: sovrn-product-coupons-api
- baseURL: https://api.sovrn.com
  baseurl_source: contract
  description: The reporting API from Sovrn — 1 operation(s) for reporting.
  name: Sovrn Reporting API
  phrasing_intents:
  - id: getReportingAdvertisingPublishersByPublisherId
    intent: Get advertising reporting for a publisher
    question: How do I pull ad performance data for one publisher over a date range?
  phrasing_ops: 1
  slug: sovrn-reporting-api
- baseURL: https://viglink.io/v1
  baseurl_source: contract
  description: The reports API from Sovrn — 8 operation(s) for reports.
  name: Sovrn Reports API
  phrasing_intents:
  - id: getReportsCuids
    intent: Report performance by CUID
    question: How do I see which custom tracking IDs earned the most?
  - id: getReportsLinks
    intent: Report performance by merchant link
    question: How do I see which merchant links performed best?
  - id: getReportsMerchandise
    intent: Report performance by product
    question: How do I see which products sold the most?
  - id: getReportsMerchants
    intent: Report performance by merchant
    question: How do I see which merchants earned the most?
  - id: getReportsMerchantsbydate
    intent: Report merchant performance by day
    question: How do I see merchant performance day by day?
  - id: getReportsNetworks
    intent: Report performance by network
    question: How do I see which networks earned the most?
  - id: getReportsPages
    intent: Report performance by page
    question: How do I see which pages earned the most?
  - id: getReportsTransactions
    intent: Report commission transactions
    question: How do I see all commission events for a given date?
  phrasing_ops: 8
  slug: sovrn-reports-api
- baseURL: https://comparisons.sovrn.com/api/affiliate/v3.5
  baseurl_source: contract
  description: The Sites API from Sovrn — 1 operation(s) for sites.
  name: Sovrn Sites API
  phrasing_intents:
  - id: getSitesBySiteApiKeyComparePricesByMarketByAccuracy
    intent: Compare prices across sites for a barcode
    question: How do I compare prices for a product barcode across sites in a market?
  phrasing_ops: 1
  slug: sovrn-sites-api
artifact_total: 34
collections:
- collection_type: open
  name: Sovrn Advertising Performance Reporting API
  slug: open-sovrn-advertising-reporting
- collection_type: open
  name: Sovrn Commerce Bid Check API
  slug: open-sovrn-commerce-bid-check
- collection_type: open
  name: Sovrn Commerce Campaigns API
  slug: open-sovrn-commerce-campaigns
- collection_type: open
  name: Sovrn Commerce Link Check API
  slug: open-sovrn-commerce-link-check
- collection_type: open
  name: Sovrn Commerce Real-Time Reports API
  slug: open-sovrn-commerce-reports
- collection_type: open
  name: Sovrn Commerce Merchant Group Summaries API
  slug: open-sovrn-merchant-summaries
- collection_type: open
  name: Sovrn Commerce Price Comparisons (Product Affiliate) API
  slug: open-sovrn-price-comparisons
- collection_type: open
  name: Sovrn Commerce Product Promo Codes API
  slug: open-sovrn-product-coupons
- collection_type: open
  name: Sovrn Commerce Product Recommendation API
  slug: open-sovrn-product-recommendations
common:
- group: other
  href: https://artifacts.apis.io/sovrn/capabilities/sovrn-capability-edges.yml
  title: Sovrn Business Capability Map
  type: CapabilityMap
  url: capabilities/sovrn-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-commerce-link-check-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-commerce-link-check-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-commerce-bid-check-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-commerce-bid-check-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-commerce-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-commerce-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-commerce-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-commerce-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-merchant-summaries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-merchant-summaries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-product-recommendations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-product-recommendations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-price-comparisons-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-price-comparisons-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-product-coupons-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-product-coupons-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sovrn/overlays/sovrn-advertising-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sovrn-advertising-reporting-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.sovrn.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sovrn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sovrn.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sovrn.com/reference/campaigns
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledge.sovrn.com/kb/api-onboarding-guide-for-commerce
- group: company
  title: ''
  type: Blog
  url: https://www.sovrn.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://knowledge.sovrn.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sovrn
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sovrn.com/
- group: start
  title: ''
  type: SignUp
  url: https://platform.sovrn.com/account/signup
- group: start
  title: ''
  type: Login
  url: https://platform.sovrn.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.sovrn.com/trust-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sovrn.com/privacy-policy/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sovrn.com/legal/msa/
- group: auth
  title: ''
  type: Security
  url: https://www.sovrn.com/responsible-disclosure-policy/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.sovrn.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/sovrn/well-known/sovrn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sovrn-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sovrn/security/sovrn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sovrn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sovrn/security/sovrn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sovrn-domain-security.yml
- group: design
  href: https://artifacts.apis.io/sovrn/lifecycle/sovrn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sovrn-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sovrn/authentication/sovrn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sovrn-authentication.yml
- group: design
  href: https://artifacts.apis.io/sovrn/conventions/sovrn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sovrn-conventions.yml
- group: design
  href: https://artifacts.apis.io/sovrn/errors/sovrn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sovrn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sovrn/conformance/sovrn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sovrn-conformance.yml
- group: design
  href: https://artifacts.apis.io/sovrn/data-model/sovrn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sovrn-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sovrn/rate-limits/sovrn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sovrn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sovrn/plans/sovrn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sovrn-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sovrn/components/sovrn-components.yml
  title: ''
  type: Components
  url: components/sovrn-components.yml
- group: agent
  href: https://artifacts.apis.io/sovrn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sovrn/llms/sovrn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sovrn-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developer.sovrn.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/sovrn/terms/sovrn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sovrn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sovrn/privacy/sovrn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sovrn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sovrn/eligibility/sovrn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sovrn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sovrn/data-license/sovrn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sovrn-data-license.yml
created: '2026-07-17'
description: Sovrn is an advertising technology and content monetization company that helps online publishers, advertisers, and creators earn revenue from their websites and audiences. Its platform spans Ad Exchange (an omnichannel programmatic demand pipeline connecting publisher inventory to buyers and DSPs), Signal (ad-inventory and yield optimization), Commerce (affiliate and commerce-content monetization, formerly VigLink, with access to tens of thousands of merchants), and Data solutions for first-party data activation. Sovrn publishes a ReadMe-hosted developer center at developer.sovrn.com carrying eight OpenAPI definitions across seventeen operations — affiliate link checking, real-time bid pricing on clicks, campaign management, real-time commission reporting, merchant rate summaries, product recommendations, price comparisons, promo codes, and Ad Exchange performance reporting — plus a beta hosted Commerce MCP server at mcp.sovrn.com/commerce, an Agent Skills discovery document,
  and llms.txt files on three hosts. Sovrn is headquartered in Boulder, Colorado.
finops:
- has_sources: true
  method: derived
  name: Sovrn Finops
  primary_unit: ''
  service_category: ''
  slug: sovrn-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sovrn.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sovrn.com over HTTP; 12 tools listed.
  name: Commerce MCP Server
  slug: commerce-mcp-server
modified: '2026-08-12'
name: Sovrn
nav: Providers
network: true
overview: 'Sovrn publishes 26 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Ai Orchestration API, Bid API, and 7 more. Tagged areas include Company, AdTech, Advertising, Monetization, and Affiliate Marketing.


  The Sovrn catalog on APIs.io includes 1 Spectral governance ruleset.


  Sovrn''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 38 more developer resources.'
plans:
- name: Sovrn Plans Pricing
  plan_count: 0
  slug: sovrn-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Sovrn Rate Limits
  slug: sovrn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Sovrn API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 12
  slug: sovrn-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.43
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 58.0
    developer_ergonomics: 57.6
    discoverability: 90.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sovrn/sovrn-2026-08-17T082014.png
security:
- kind: authentication
  name: Sovrn Authentication
  slug: sovrn-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: Sovrn Domain Security
  slug: sovrn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sovrn Vulnerability Disclosure
  slug: sovrn-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: Build shoppable content with Sovrn product data
  slug: sovrn-build-shoppable-content
  url: https://artifacts.apis.io/sovrn/skills/sovrn-build-shoppable-content.md
- name: Monetize a destination URL with Sovrn Commerce
  slug: sovrn-monetize-a-destination-url
  url: https://artifacts.apis.io/sovrn/skills/sovrn-monetize-a-destination-url.md
- name: Price a click with Sovrn Commerce Bid Check
  slug: sovrn-price-a-click-with-bid-check
  url: https://artifacts.apis.io/sovrn/skills/sovrn-price-a-click-with-bid-check.md
- name: Pull Sovrn Ad Exchange performance data
  slug: sovrn-pull-advertising-performance
  url: https://artifacts.apis.io/sovrn/skills/sovrn-pull-advertising-performance.md
- name: Pull Sovrn Commerce performance data
  slug: sovrn-pull-commerce-performance
  url: https://artifacts.apis.io/sovrn/skills/sovrn-pull-commerce-performance.md
- name: read-the-docs
  slug: sovrn-read-the-docs
  url: https://artifacts.apis.io/sovrn/skills/sovrn-read-the-docs.md
- name: Sync your approved Sovrn merchants and rates
  slug: sovrn-sync-approved-merchants
  url: https://artifacts.apis.io/sovrn/skills/sovrn-sync-approved-merchants.md
slug: sovrn
tags:
- Company
- AdTech
- Advertising
- Monetization
- Affiliate Marketing
- Programmatic
- Publishers
- Commerce
- Data
- Reporting
- Product Data
- Agent-Native
website: https://www.sovrn.com
---
