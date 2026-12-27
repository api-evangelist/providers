---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/jumia/security/jumia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jumia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jumia/security/jumia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://group.jumia.com
- group: other
  title: ''
  type: Marketplace
  url: https://www.jumia.com.ng
- group: other
  title: ''
  type: JumiaPay
  url: https://pay.jumia.com.ng
- group: other
  title: ''
  type: JumiaPayBusiness
  url: https://business-pay.jumia.com.ng
- group: other
  title: ''
  type: VendorCenter
  url: https://vendorcenter.jumia.com
- group: other
  title: ''
  type: VendorAPI
  url: https://vendorcenter.jumia.com/api-docs/
- group: other
  title: ''
  type: SellerCenterAPI
  url: http://sellerapi.sellercenter.jumia.com/v2.7.11/overview/getting-started/
- group: docs
  title: ''
  type: SellerCenterGuide
  url: http://guide.sellercenter.jumia.com/
- group: other
  title: ''
  type: JumiaPayAPI
  url: https://merchant-api-doc-pay.jumia.com.ng/
- group: docs
  title: ''
  type: JumiaPayIntegrationGuides
  url: https://business-pay.jumia.com.ng/integration-guides/
- group: start
  title: ''
  type: SandboxBaseUrl
  url: https://api-sandbox-pay.jumia.com.ng
- group: other
  title: ''
  type: ProductionBaseUrl
  url: https://api-pay.jumia.com.ng
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/jumiagandalf/jumia-vendor-api/overview
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Jumia
- group: build
  title: ''
  type: GitHubJumiaPay
  url: https://github.com/JumiaPayAIG
- group: other
  title: ''
  type: OpenSourcePlaybook
  url: https://github.com/Jumia/open-source
- group: company
  title: ''
  type: TechBlog
  url: https://github.com/Jumia/techblog
- group: company
  title: ''
  type: Blog
  url: https://www.jumia-blog.com
- group: company
  title: ''
  type: Investors
  url: https://investor.jumia.com
- group: other
  title: ''
  type: SECFilings
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001756708&type=&dateb=&owner=include&count=40
- group: company
  title: ''
  type: Newsroom
  url: https://group.jumia.com/press
- group: company
  title: ''
  type: Careers
  url: https://group.jumia.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://group.jumia.com/contact
- group: other
  title: ''
  type: VendorHubNigeria
  url: https://www.jumia.com.ng/sp-vendor-hub-jumia/
- group: other
  title: ''
  type: SellOnJumiaEgypt
  url: https://www.jumia.com.eg/sell-on-jumia/
- group: build
  title: ''
  type: WooCommercePlugin
  url: https://github.com/JumiaPayAIG/woocommerce-plugin
- group: build
  title: ''
  type: MagentoPlugin
  url: https://github.com/JumiaPayAIG/magento-plugin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jumia-group
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/JumiaGroup
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@JumiaGroup
created: '2026-05-24'
description: 'Jumia is a pan-African e-commerce company often described as the "Amazon of Africa." Headquartered in Berlin and listed on the New York Stock Exchange under the ticker JMIA since its 2019 IPO, Jumia Technologies AG operates a third-party marketplace, a logistics network (Jumia Logistics), and a digital payments arm (JumiaPay) across eight African markets as of 2026: Egypt, Ghana, Ivory Coast, Kenya, Morocco, Nigeria, Senegal, and Uganda. The company exited Algeria in February 2026 and previously wound down Cameroon, Gabon, Rwanda, and Tunisia as part of a multi-year restructuring program targeting full-year profitability in 2027. Jumia''s commerce platform connects more than 100,000 sellers with consumers across diverse categories including phones and electronics, fashion, home and living, beauty, FMCG, and groceries. Its developer surface is non-trivial: the Jumia Vendor API (vendor center, OAuth 2.0) supports order, inventory, product, and shipment integration for marketplace
  sellers, while the legacy SellerCenter API (a SellerCenter / Rocket Internet lineage shared with Lazada and Daraz) remains documented with PHP, Python, Ruby, and Node SDKs. JumiaPay exposes a Merchant API for payment creation, verification, refund, recurring-payment agreements, and callback-based webhooks, plus official WooCommerce and Magento payment-gateway plugins. The Jumia GitHub organization is sparse (an open-source playbook, Jumia Tech Blog, and Tech in Porto event site) while the JumiaPay AIG GitHub org hosts the WooCommerce and Magento gateway plugins under Apache 2.0.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jumia.png
layout: provider
modified: '2026-05-24'
name: Jumia
nav: Providers
network: true
overview: 'Jumia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Africa, Pan-African, and Retail.


  Jumia''s developer surface includes GitHub presence, engineering blog, YouTube channel, and 29 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - dach
    - europe
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jumia/jumia-2026-06-20T183828.png
security:
- kind: domain-security
  name: Jumia Domain Security
  slug: jumia-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Jumia Vulnerability Disclosure
  slug: jumia-vulnerability-disclosure
  summary_line: Hackerone
slug: jumia
tags:
- E-Commerce
- Marketplace
- Africa
- Pan-African
- Retail
- Payments
- Logistics
- Vendor Management
- Sellers
- Merchant Services
- Mobile Commerce
- Emerging Markets
- Public Company
website: https://group.jumia.com
---
