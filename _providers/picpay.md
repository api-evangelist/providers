---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Public REST API on appws.picpay.com that lets merchants charge a PicPay user's wallet from an ecommerce checkout. Creates a payment with a referenceId, returns a payment URL plus a QR code for the buy
  name: PicPay Ecommerce Checkout API
  slug: picpay-ecommerce-checkout-api
- description: 'Unified payment gateway API for accepting credit cards, PIX, and the PicPay wallet through transparent, standard, or lightbox checkout flows. Exposes charges, charge cancellation, card vault storage, '
  name: PicPay Gateway Checkout API
  slug: picpay-gateway-checkout-api
- description: REST API for accepting PIX (Brazil's instant payment rail) as a payment method in ecommerce. Supports PIX cobrança (charge / QR code generation), payment confirmation, refunds, and webhook notificatio
  name: PicPay PIX API
  slug: picpay-pix-api
- description: Lets merchants accept remote sales by generating a hosted PicPay checkout link that can be paid with credit card, PIX, or the PicPay wallet. Useful for social-commerce, invoicing, and conversational s
  name: PicPay Payment Link API
  slug: picpay-payment-link-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/picpay/plans/picpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picpay-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/picpay/llms/picpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picpay-llms.txt
- group: other
  href: https://artifacts.apis.io/picpay/hosts/picpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/picpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/picpay/integrations/picpay-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/picpay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/picpay/vendors/picpay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/picpay-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://picpay.com/pt-br/sala-de-imprensa/institucional/pricing-ipo
- group: auth
  href: https://artifacts.apis.io/picpay/security/picpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.picpay.com
- group: start
  title: ''
  type: Portal
  url: https://developers-business.picpay.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://picpay.github.io/picpay-docs-digital-payments/
- group: docs
  title: ''
  type: Documentation
  url: https://picpay.github.io/picpay-docs-ms-ecommerce-checkout/en/docs/introduction/
- group: other
  title: PicPay Wallet & Banking
  type: Product
  url: https://www.picpay.com
- group: other
  title: PicPay Cofrinho (Yield Account)
  type: Product
  url: https://www.picpay.com
- group: other
  title: PicPay Credit Card
  type: Product
  url: https://www.picpay.com
- group: other
  title: PicPay Loans
  type: Product
  url: https://www.picpay.com
- group: other
  title: PicPay Investments
  type: Product
  url: https://www.picpay.com
- group: other
  title: PicPay Insurance
  type: Product
  url: https://www.picpay.com
- group: other
  title: J&F Investimentos
  type: ParentCompany
  url: https://jfinvest.com.br/en/business/picpay/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.picpay.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.picpay.com/
- group: company
  title: ''
  type: Newsroom
  url: https://meu.picpay.com/imprensa
- group: company
  title: ''
  type: Careers
  url: https://carreiras.picpay.com/
- group: operate
  title: ''
  type: Support
  url: https://meu.picpay.com/ajuda
- group: operate
  title: Negocios PicPay
  type: Contact
  url: mailto:negocios@atendimento.picpay.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PicPay
- group: build
  title: Magento 2 Integration
  type: SDKs
  url: https://github.com/PicPay/magento2
- group: build
  title: Shopify Integration
  type: SDKs
  url: https://github.com/PicPay/ecommerce-integration-shopify
- group: build
  title: Wake Commerce Integration
  type: SDKs
  url: https://github.com/PicPay/ecommerce-integration-wake
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PicPay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/picpay
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@picpay
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/picpay
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meu.picpay.com/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meu.picpay.com/politica-de-privacidade
- group: other
  title: PicPay iOS
  type: AppStore
  url: https://apps.apple.com/br/app/picpay-conta-cart%C3%A3o-e-pix/id606130353
- group: other
  title: PicPay Android
  type: PlayStore
  url: https://play.google.com/store/apps/details?id=com.picpay
coverage:
  checked: '2026-12-21'
  detail: Developer portal pages render only via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 403
    url: https://developers-business.picpay.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: PicPay is a Brazilian fintech super-app and digital bank serving over 67 million users with a digital wallet, payment account, credit and debit cards, personal loans, investments (Cofrinho / fixed income), insurance, and PIX-based money movement. Founded in 2012 and acquired by J&F Investimentos (the holding company behind JBS) in 2015, PicPay is controlled today by J&F Participações and in 2024 incorporated the retail customer base of Banco Original to consolidate the group's consumer banking strategy. For developers and merchants, PicPay Business exposes a set of REST APIs that let online stores accept the PicPay wallet, credit/debit cards, PIX, and payment links as payment methods. The historical Ecommerce Public API on appws.picpay.com is authenticated with the x-picpay-token / x-seller-token headers and remains in use for direct wallet checkout. A newer unified business developer portal at developers-business.picpay.com publishes the Gateway PicPay Checkout API, Carteira
  PicPay Wallet API, PIX API, and Payment Link API, all of which now use OAuth 2.0 client_credentials bearer JWTs minted at api.picpay.com/oauth2/token (5-minute TTL) and webhook callbacks for payment status notifications. PicPay also publishes GitHub repos for Magento, Shopify, and Wake ecommerce integrations, plus its open developer documentation for the wallet and PIX APIs under picpay.github.io. PicPay reported a return to profitability in 2023 and is reportedly working with Citigroup on a U.S. IPO.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/picpay.png
layout: provider
modified: '2026-05-25'
name: PicPay
nav: Providers
network: true
overview: 'PicPay is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Digital Wallet, Digital Bank, Neobank, and Fintech.


  PicPay''s developer surface includes pricing, developer portal, documentation, engineering blog, support, YouTube channel, and 30 more developer resources.'
plans:
- name: PicPay Plans Pricing
  plan_count: 1
  slug: picpay-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 19.5
      score: 10.5
      weight: 0.15
    base: 25.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.1
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 71.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 19.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/picpay/picpay-2026-06-20T191659.png
security:
- kind: domain-security
  name: PicPay Domain Security
  slug: picpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: picpay
tags:
- Payments
- Digital Wallet
- Digital Bank
- Neobank
- Fintech
- Pix
- E-Commerce
- Checkout
- Credit Cards
- Loans
- Investment
- Insurance
- Brazil
- Latin America
- Super App
website: https://www.picpay.com
---
