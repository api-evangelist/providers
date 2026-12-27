---
access_model:
  confidence: medium
  label: Public docs, seller-account gated credentials, $39.99/mo program fee plus category commission
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://marketplace.sears.com/sell-on-sears/program-fees/
  - https://marketplace.sears.com/docs/api-guide/using-sear-marketplace-apis-for-xml-integration/credentials-and-authentication/
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned XML-over-HTTPS API for third-party sellers on Sears Marketplace (Sears.com, Kmart.com, ShopYourWay.com). GET calls export purchase orders, inventory, item classes, attributes, cancellation r
  name: Sears Marketplace Seller API
  slug: sears-marketplace-seller-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/sears-holdings/security/sears-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sears-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transformco
- group: company
  title: ''
  type: Website
  url: https://www.sears.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sears.com//blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sears.com//blog/feed/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://marketplace.sears.com/
- group: docs
  title: ''
  type: Documentation
  url: https://marketplace.sears.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://marketplace.sears.com/docs/api-guide/
- group: start
  title: ''
  type: GettingStarted
  url: https://marketplace.sears.com/docs/api-guide/using-sear-marketplace-apis-for-xml-integration/
- group: operate
  title: ''
  type: Support
  url: https://marketplace.sears.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://marketplace.sears.com/seller-support/
- group: start
  title: ''
  type: SignUp
  url: https://marketplace.sears.com/sell-on-sears/
- group: start
  title: ''
  type: Login
  url: https://marketplace.sears.com/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://marketplace.sears.com/sell-on-sears/program-fees/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketplace.sears.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sears.com/en_us/customer-service/policies/privacy-policy.html
- group: commercial
  href: https://artifacts.apis.io/sears-holdings/plans/sears-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sears-holdings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sears-holdings/rate-limits/sears-holdings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sears-holdings-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sears-holdings/authentication/sears-holdings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sears-holdings-authentication.yml
- group: design
  href: https://artifacts.apis.io/sears-holdings/errors/sears-holdings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sears-holdings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sears-holdings/conventions/sears-holdings-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sears-holdings-conventions.yml
- group: design
  href: https://artifacts.apis.io/sears-holdings/data-model/sears-holdings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sears-holdings-data-model.yml
- group: design
  href: https://artifacts.apis.io/sears-holdings/lifecycle/sears-holdings-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sears-holdings-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sears-holdings/lifecycle/sears-holdings-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sears-holdings-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sears-holdings/changelog/sears-holdings-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sears-holdings-changelog.yml
- group: design
  href: https://artifacts.apis.io/sears-holdings/conformance/sears-holdings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sears-holdings-conformance.yml
- group: start
  href: https://artifacts.apis.io/sears-holdings/sandbox/sears-holdings-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sears-holdings-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/sears-holdings/llms/sears-holdings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sears-holdings-llms.txt
- group: agent
  href: https://artifacts.apis.io/sears-holdings/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/sears-holdings/xsd/_index.yml
  title: ''
  type: XMLSchema
  url: xsd/_index.yml
- group: build
  href: https://artifacts.apis.io/sears-holdings/packages/sears-holdings-packages.yml
  title: ''
  type: Packages
  url: packages/sears-holdings-packages.yml
created: '2026-03-24'
description: Sears Holdings was the American holding company behind the Sears and Kmart department store chains. It filed for Chapter 11 in October 2018 and its retail operations were acquired in 2019 by Transform Holdco LLC, which trades as Transformco (Transform SR Brands LLC), the entity that operates Sears.com, Kmart.com and ShopYourWay.com today. The live developer surface carried forward from that estate is the Sears Marketplace Seller API — a versioned XML-over-HTTPS integration for third-party sellers covering catalog and item management, item class and attribute libraries, inventory, pricing, purchase order retrieval, order cancellations, returns and partial or full refunds, ASN and shipment updates, order prep time, installation service items, and remittance, removed-item, content-match and processing reports. Every API is published with a downloadable XSD and a sample XML document, both fetchable without credentials from seller.marketplace.sears.com, and calls are signed with
  an HMAC-SHA256 authorization header rather than OAuth. There is no OpenAPI, GraphQL, MCP server or A2A agent card on any Sears, Kmart or Transformco host.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sears-holdings.png
layout: provider
modified: '2026-09-15'
name: Sears Holdings
nav: Providers
network: true
overview: 'Sears Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 100, Retail, E-Commerce, Marketplace, and Order Management.


  Sears Holdings'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, pricing, and 24 more developer resources.'
plans:
- name: Sears Holdings Plans Pricing
  plan_count: 1
  slug: sears-holdings-plans-pricing
press:
- date: ''
  title: Transformco to Close Sears Store in Ft. Lauderdale, Fla.
  url: https://transformco.com/press-releases/pr/2153
- date: ''
  title: Transformco Completes Sale Of Five Kmart Store Leases
  url: https://transformco.com/press-releases/pr/2149
- date: ''
  title: Sears' Property Sales Prevent Q2 Loss
  url: https://www.cfo.com/news/sears-property-sales-prevent-q2-loss/663426/
- date: ''
  title: How Sears Home Services Helped Keep Puerto Rico's Appliances Running When It Mattered Most
  url: https://transformco.com/press-releases/pr/2151
- date: ''
  title: Transform SR Holding Management LLC Identifies and Addresses Data Security Incident
  url: https://transformco.com/press-releases/pr/2152
- date: ''
  title: Sears Auto Center Uses Artificial Intelligence To Put ...
  url: https://searsholdings.com/press-releases/pr/2026
- date: ''
  title: Stanley Black & Decker Completes Purchase Of Craftsman ...
  url: https://www.aftermarketnews.com/stanley-black-decker-completes-purchase-craftsman-brand-sears-holdings/
- date: ''
  title: KULR Welcomes Microsoft Director and Pricing ...
  url: https://www.sec.gov/Archives/edgar/data/1662684/000110465926049843/tm2612908d1_ex99-1.htm
random_paper: 3
rate_limits:
- limit_count: 8
  name: Sears Holdings Rate Limits
  slug: sears-holdings-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sears-holdings/sears-holdings-2026-10-11T125632.png
security:
- kind: authentication
  name: Sears Holdings Authentication
  slug: sears-holdings-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sears Holdings Domain Security
  slug: sears-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: sears-holdings-catalog-inventory-pricing
  slug: sears-holdings-catalog-inventory-pricing
  url: https://artifacts.apis.io/sears-holdings/skills/sears-holdings-catalog-inventory-pricing.md
- name: sears-holdings-fulfill-purchase-order
  slug: sears-holdings-fulfill-purchase-order
  url: https://artifacts.apis.io/sears-holdings/skills/sears-holdings-fulfill-purchase-order.md
- name: sears-holdings-refunds-and-returns
  slug: sears-holdings-refunds-and-returns
  url: https://artifacts.apis.io/sears-holdings/skills/sears-holdings-refunds-and-returns.md
slug: sears-holdings
tags:
- Fortune 100
- Retail
- E-Commerce
- Marketplace
- Order Management
- Inventory
- Product Catalog
- Seller Integration
- XML
- Defunct
website: https://www.sears.com/
---
