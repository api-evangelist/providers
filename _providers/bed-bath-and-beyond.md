---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Seller-facing API for the Bed Bath & Beyond third-party marketplace, which runs as a tenant of the Mirakl Marketplace Platform at bedbathandbeyondus-prod.mirakl.net. Approved sellers generate a Shop A
  name: Bed Bath & Beyond Marketplace Seller API
  slug: bed-bath-beyond-marketplace-seller-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/bed-bath-and-beyond/security/bed-bath-and-beyond-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bed-bath-and-beyond-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bed-bath-and-beyond/security/bed-bath-and-beyond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bed-bath-and-beyond-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bed-bath-and-beyond/well-known/bed-bath-and-beyond-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bed-bath-and-beyond-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bed-bath-and-beyond/well-known/bed-bath-and-beyond-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bed-bath-and-beyond-security.txt
- group: auth
  href: https://artifacts.apis.io/bed-bath-and-beyond/security/bed-bath-and-beyond-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bed-bath-and-beyond-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bed-bath-and-beyond/llms/bed-bath-and-beyond-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bed-bath-and-beyond-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bed-bath-and-beyond/plans/bed-bath-and-beyond-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bed-bath-and-beyond-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bed-bath-and-beyond/rate-limits/bed-bath-and-beyond-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bed-bath-and-beyond-rate-limits.yml
- group: company
  title: Partner (marketplace seller) program
  type: Partners
  url: https://www.bedbathandbeyond.com/partner
- group: operate
  title: Customer Care Help Center
  type: Support
  url: https://help.bedbathandbeyond.com/help/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.bedbathandbeyond.com/help/s/article/TERMS-AND-CONDITIONS
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.bedbathandbeyond.com/help/s/article/PRIVACY-AND-SECURITY-POLICY
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bed-bath-and-beyond
- group: company
  title: ''
  type: Website
  url: https://www.bedbathandbeyond.com
- group: company
  title: Beyond Inc. (Parent Company)
  type: Website
  url: https://www.beyond.com
- group: other
  title: Marketplace Seller Program
  type: Marketplace
  url: https://help.bedbathandbeyond.com/help/s/article/Overstock-Marketplace
- group: build
  title: ''
  type: Integrations
  url: https://www.bedbathandbeyond.com/apps
- group: commercial
  href: https://artifacts.apis.io/bed-bath-and-beyond/terms/bed-bath-and-beyond-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bed-bath-and-beyond-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bed-bath-and-beyond/privacy/bed-bath-and-beyond-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bed-bath-and-beyond-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bed-bath-and-beyond/eligibility/bed-bath-and-beyond-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bed-bath-and-beyond-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bed-bath-and-beyond/ai-preferences/bed-bath-and-beyond-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bed-bath-and-beyond-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bed-bath-and-beyond/data-license/bed-bath-and-beyond-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bed-bath-and-beyond-data-license.yml
coverage:
  checked: '2026-09-18'
  detail: The only API is a Mirakl-tenant marketplace seller API at bedbathandbeyondus-prod.mirakl.net (GET /api/version answers publicly, every other resource 401s) whose Shop API key is issued in the seller portal only after the partner application form at bedbathandbeyond.com/partner is reviewed; the contract is Mirakl's vendor specification and Bed Bath & Beyond publishes no developer documentation of its own.
  evidence:
  - status: 200
    url: https://www.bedbathandbeyond.com/partner
  - status: 200
    url: https://bedbathandbeyondus-prod.mirakl.net/api/version
  - status: 401
    url: https://bedbathandbeyondus-prod.mirakl.net/api/offers
  - status: 404
    url: https://www.bedbathandbeyond.com/developers
  reason: sales-gate
  state: gated
created: '2026-03-23'
description: Bed Bath & Beyond was a chain of domestic merchandise retail stores selling home furnishings, bedding, kitchenware, and other home goods. The company filed for Chapter 11 bankruptcy in April 2023. The brand was subsequently acquired by Beyond Inc. (formerly Overstock.com), which relaunched Bed Bath & Beyond as an online retail destination. Beyond Inc. also owns Overstock, buybuy BABY, and related brands.
features:
- description: Bed Bath & Beyond operates as an online-only retail destination following the 2023 bankruptcy and brand acquisition by Beyond Inc.
  name: Online Retail
- description: Third-party sellers can list products through the Bed Bath & Beyond marketplace, integrated via Rithum (formerly CommerceHub).
  name: Marketplace
- description: Supplier integrations use X12 EDI documents transmitted through value-added networks, including EDI 850 purchase orders, EDI 856 advance ship notices, and EDI 846 inventory feeds.
  name: EDI Integration
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bed-bath-and-beyond.png
integrations:
- description: Primary integration platform for marketplace sellers to connect inventory, orders, and shipment tracking with Bed Bath & Beyond.
  name: Rithum (CommerceHub)
- description: Multi-channel ecommerce platform supporting Bed Bath & Beyond marketplace order management via API and EDI.
  name: Sellercloud
- description: Shopify and Supplier Oasis integration for connecting vendor catalogs with the Bed Bath & Beyond and Overstock marketplace channels.
  name: Dscopify (Supplier Oasis)
layout: provider
modified: '2026-09-18'
name: Bed Bath And Beyond
nav: Providers
network: true
overview: 'Bed Bath And Beyond is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bedding, Beyond, E-Commerce, Home Goods, and Kitchenware.


  Bed Bath And Beyond''s developer surface includes support and 21 more developer resources.'
plans:
- name: Bed Bath And Beyond Plans Pricing
  plan_count: 0
  slug: bed-bath-and-beyond-plans-pricing
press:
- date: ''
  title: Bed Bath & Beyond to Cut Headcount with AI Integration
  url: https://www.linkedin.com/posts/paul-young-055632b_bed-bath-beyond-ceo-ai-will-lead-to-significant-activity-7454940752268288000-uCFl
- date: ''
  title: Letter to Shareholders and Stakeholders from Marcus ...
  url: https://investors.beyond.com/news-events/press-releases/news-details/2026/Letter-to-Shareholders-and-Stakeholders-from-Marcus-Lemonis-Executive-Chairman-and-Chief-Executive-Officer-of-Bed-Bath--Beyond/default.aspx
- date: ''
  title: Bed Bath & Beyond hires Kyla Robinson as tech chief
  url: https://www.stocktitan.net/news/BBBY/bed-bath-beyond-appoints-kyla-robinson-to-lead-technology-zeo6fey1p452.html
- date: ''
  title: Bed Bath & Beyond Appoints Kyla Robinson to Lead ...
  url: https://www.businesswire.com/news/home/20260427725853/en/Bed-Bath-Beyond-Appoints-Kyla-Robinson-to-Lead-Technology-Transformation-Across-Everything-Home
- date: ''
  title: Bed Bath & Beyond CEO sends stark AI warning to workers
  url: https://sg.finance.yahoo.com/news/bed-bath-beyond-ceo-sends-150700273.html
random_paper: 37
rate_limits:
- limit_count: 0
  name: Bed Bath And Beyond Rate Limits
  slug: bed-bath-and-beyond-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bed-bath-and-beyond/bed-bath-and-beyond-2026-06-20T173120.png
security:
- kind: domain-security
  name: Bed Bath And Beyond Domain Security
  slug: bed-bath-and-beyond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bed Bath And Beyond Vulnerability Disclosure
  slug: bed-bath-and-beyond-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bed-bath-and-beyond
tags:
- Bedding
- Beyond
- E-Commerce
- Home Goods
- Kitchenware
- Marketplace
- Retail
use_cases:
- description: Third-party vendors can list and sell products on the Bed Bath & Beyond marketplace by integrating through approved channel management platforms.
  name: Marketplace Selling
- description: Suppliers submit catalog data, receive purchase orders, and send shipment notifications via EDI through the vendor portal.
  name: Supplier Integration
website: https://www.bedbathandbeyond.com
---
