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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Kushki Agentic Access
  operation_count: 28
  slug: kushki-agentic-access
  summary_line: 28 operations · 20 acting
api_count: 5
apis:
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: 'Create, update, retrieve, charge, and cancel scheduled card subscriptions and one-click recurring payments. Plans support monthly, weekly, daily, biweekly, quarterly, and yearly periodicity, fixed or '
  name: Kushki Subscriptions API
  slug: kushki-subscriptions-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: 'Disburse funds to suppliers, partners, payroll, marketplace sellers, and refunds via bank transfer, card push, or cash pickup. Supports same-day and standard rails, batch upload, and country-specific '
  name: Kushki Payouts API
  slug: kushki-payouts-api
- description: Real-time event notifications for approved, declined, voided, refunded, and captured transactions across every product (card, transfer, cash, subscription, payout). Webhooks ship a signed JSON payload
  name: Kushki Webhooks
  slug: kushki-webhooks
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Branch / sucursal management
  name: Kushki Branches API
  slug: kushki-branches-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Sale, void, and settlement for card-present
  name: Kushki Card Present Charges API
  slug: kushki-card-present-charges-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Cash voucher generation and lookup
  name: Kushki Cash API
  slug: kushki-cash-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Direct charge against a previously created card token
  name: Kushki Charges API
  slug: kushki-charges-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Two-step authorize + capture flow
  name: Kushki Pre-Authorization API
  slug: kushki-pre-authorization-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Kushki One terminal management
  name: Kushki Terminals API
  slug: kushki-terminals-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Card tokenization (client-side via Kushki.js, returns a one-time transactionToken)
  name: Kushki Tokens API
  slug: kushki-tokens-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Bank-rail transfer charges
  name: Kushki Transfer API
  slug: kushki-transfer-api
- baseURL: https://api.kushkipagos.com
  baseurl_source: declared
  description: Void or refund a previously captured charge
  name: Kushki Voids and Refunds API
  slug: kushki-voids-and-refunds-api
artifact_total: 103
collections:
- collection_type: open
  name: Kushki Card Payments Branches API
  slug: open-kushki-branches-api
- collection_type: open
  name: Kushki Card Payments API
  slug: open-kushki-card-payments-api
- collection_type: open
  name: Kushki Card Present API
  slug: open-kushki-card-present-api
- collection_type: open
  name: Kushki Card Payments Branches Card Present Charges API
  slug: open-kushki-card-present-charges-api
- collection_type: open
  name: Kushki Card Payments Branches Cash API
  slug: open-kushki-cash-api
- collection_type: open
  name: Kushki Cash Payments API
  slug: open-kushki-cash-payments-api
- collection_type: open
  name: Kushki Card Payments Branches Charges API
  slug: open-kushki-charges-api
- collection_type: open
  name: Kushki Merchants and Branches API
  slug: open-kushki-merchants-api
- collection_type: open
  name: Kushki Card Payments Branches Payouts API
  slug: open-kushki-payouts-api
- collection_type: open
  name: Kushki Card Payments Branches Pre-Authorization API
  slug: open-kushki-pre-authorization-api
- collection_type: open
  name: Kushki Card Payments Branches Subscriptions API
  slug: open-kushki-subscriptions-api
- collection_type: open
  name: Kushki Card Payments Branches Terminals API
  slug: open-kushki-terminals-api
- collection_type: open
  name: Kushki Card Payments Branches Tokens API
  slug: open-kushki-tokens-api
- collection_type: open
  name: Kushki Card Payments Branches Transfer API
  slug: open-kushki-transfer-api
- collection_type: open
  name: Kushki Transfer Payments API
  slug: open-kushki-transfer-payments-api
- collection_type: open
  name: Kushki Card Payments Branches Voids and Refunds API
  slug: open-kushki-voids-and-refunds-api
common:
- group: design
  href: https://artifacts.apis.io/kushki/rules/kushki-rules.yml
  title: ''
  type: Spectral
  url: rules/kushki-rules.yml
- group: design
  href: https://artifacts.apis.io/kushki/rules/kushki-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kushki-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/kushki/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kushki/data-model/kushki-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kushki-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.kushkipagos.com/
- group: design
  href: https://artifacts.apis.io/kushki/errors/kushki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kushki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kushki/conformance/kushki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kushki-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kushki/llms/kushki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kushki-llms.txt
- group: agent
  href: https://artifacts.apis.io/kushki/well-known/kushki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kushki-well-known.yml
- group: other
  href: https://artifacts.apis.io/kushki/hosts/kushki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kushki-hosts.yml
- group: other
  href: https://artifacts.apis.io/kushki/vendors/kushki-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kushki-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.kushkipagos.com/blog/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kushkipagos.com/terminos-y-condiciones
- group: auth
  href: https://artifacts.apis.io/kushki/security/kushki-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kushki-trust-center.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kushki/overview
- group: other
  href: https://artifacts.apis.io/kushki/capabilities/kushki-capability-edges.yml
  title: Kushki Business Capability Map
  type: CapabilityMap
  url: capabilities/kushki-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.kushkipagos.com/
- group: agent
  href: https://artifacts.apis.io/kushki/agentic-access/kushki-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kushki-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kushki/security/kushki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kushki-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kushki/authentication/kushki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kushki-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://kushkipagos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kushki.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.kushkipagos.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kushki.com/
- group: operate
  title: ''
  type: Support
  url: https://soporte.kushkipagos.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kushkipagos.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kushki
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/Kushki/kushki-php
- group: build
  title: Android SDK (Kotlin)
  type: SDKs
  url: https://github.com/Kushki/kushki-android
- group: build
  title: iOS SDK (Swift)
  type: SDKs
  url: https://github.com/Kushki/kushki-ios
- group: build
  title: iOS SDK INTEL processor
  type: SDKs
  url: https://github.com/Kushki/kushki-ios-intel
- group: build
  title: iOS SDK ARM processor
  type: SDKs
  url: https://github.com/Kushki/kushki-ios-arm
- group: build
  title: WooCommerce Plugin
  type: Plugin
  url: https://github.com/Kushki/kushki-woocommerce
- group: build
  title: Magento Plugin
  type: Plugin
  url: https://github.com/Kushki/kushki-magento
- group: build
  title: PrestaShop Plugin
  type: Plugin
  url: https://github.com/Kushki/kushki-prestashop
- group: build
  title: VTEX Plugin
  type: Plugin
  url: https://github.com/Kushki/kushki-vtex
- group: build
  title: Backend Examples (Node.js)
  type: Examples
  url: https://github.com/Kushki/kushki-backend-examples
- group: build
  title: PHP Demo App
  type: Examples
  url: https://github.com/Kushki/kushki-demo-php
- group: other
  title: Kushki Public Docker Images
  type: Docker
  url: https://github.com/Kushki/kushki-docker
- group: start
  title: UAT Console
  type: Console
  url: https://uat-console.kushkipagos.com/
- group: start
  title: Production Console
  type: Console
  url: https://console.kushkipagos.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kushki/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kushkipagos
- group: auth
  title: Public-Merchant-Id / Private-Merchant-Id headers
  type: Authentication
  url: https://docs.kushki.com/
- group: other
  title: ''
  type: Environments
  url: ''
- group: other
  title: ''
  type: Regions
  url: ''
- group: commercial
  href: https://artifacts.apis.io/kushki/plans/kushki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kushki-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kushki/rate-limits/kushki-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kushki-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kushki/finops/kushki-finops.yml
  title: ''
  type: FinOps
  url: finops/kushki-finops.yml
- group: design
  href: https://artifacts.apis.io/kushki/vocabulary/kushki-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kushki-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kushki/rules/kushki-rules.yml
  title: ''
  type: SpectralRules
  url: rules/kushki-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kushkipagos.com/blog
created: '2026-05-24'
description: Kushki is an Ecuador-headquartered LatAm fintech operating as a regional non-banking acquirer for the Andean and Pacific Alliance markets — Ecuador, Colombia, Peru, Chile, Mexico, and Brazil. The Kushki API unifies card payments, scheduled and one-click subscriptions, bank transfers (PSE, Webpay Transferencia, SPEI, PIX), cash vouchers (OXXO, PagoEfectivo, Boleto), payouts/dispersions, and card-present (Kushki One POS) behind a single REST surface. Authentication is split across a Public-Merchant-Id (used in the browser to tokenize cards) and a Private-Merchant-Id (used server-side to charge). PCI DSS Level 1, 3DS 2.0, multi-layer anti-fraud, hosted fields, Kajita payment forms, Smartlinks, and e-commerce plugins (Shopify, VTEX, WooCommerce, Magento, PrestaShop) round out the platform.
examples:
- key_count: 2
  name: Kushki Create Card Charge Example
  slug: kushki-create-card-charge-example
- key_count: 2
  name: Kushki Create Cash Voucher Example
  slug: kushki-create-cash-voucher-example
- key_count: 2
  name: Kushki Create Subscription Example
  slug: kushki-create-subscription-example
- key_count: 2
  name: Kushki Init Payout Example
  slug: kushki-init-payout-example
- key_count: 2
  name: Kushki Init Transfer Charge Example
  slug: kushki-init-transfer-charge-example
- key_count: 14
  name: Kushki Webhook Event Example
  slug: kushki-webhook-event-example
features:
- Regional non-banking acquirer covering Ecuador, Colombia, Peru, Chile, Mexico, and Brazil from a single integration
- Card tokenization via Kushki.js Hosted Fields, iOS SDK, and Android SDK (PAN never touches the merchant server)
- One-step charge and two-step pre-authorization + capture for card-not-present transactions
- Deferred / installment payments with merchant-defined months and rate-of-interest
- Webpay Plus, Webpay OneClick, and Webpay Transferencia integration on the Chilean rail
- 3DS 1.0 and 3DS 2.0 issuer authentication, with liability shift handling
- Apple Pay support on card-present and card-not-present
- PSE bank-transfer flow for Colombia, SPEI for Mexico, PIX for Brazil
- Cash voucher generation for OXXO, 7-Eleven, PagoEfectivo, Boleto, and regional correspondent networks
- Card-Present POS via Kushki One terminals and the Raw Card Present API with encryption envelope
- Payouts (dispersions) to bank accounts, cards, and cash pickup with batch upload and country compliance metadata
- Scheduled and one-click subscriptions with monthly / weekly / quarterly / yearly periodicity
- Smartlinks shareable payment links for chat, SMS, email, and social channels
- Kajita customizable hosted payment form
- Payment button hosted redirect flow
- Branch / sucursal management for marketplaces, franchises, and aggregators
- Webhook notifications with signed payloads, retry policy, and exponential backoff
- 4+ layer anti-fraud stack (Sift Science, in-house rules, 3DS, velocity checks, behavioural signals)
- PCI DSS Level 1 compliance and PCI-compliant Hosted Fields JS library
- E-commerce plugins for Shopify, VTEX, WooCommerce, Magento, and PrestaShop
- Official SDKs for PHP, iOS (Swift, INTEL + ARM processors), and Android (Kotlin)
- UAT sandbox at api-uat.kushkipagos.com with documented test card numbers
- Public/private merchant key authentication model (Public-Merchant-Id, Private-Merchant-Id headers)
- Status page at status.kushkipagos.com and support knowledge base at soporte.kushkipagos.com
finops:
- has_sources: true
  method: generated
  name: Kushki Finops
  primary_unit: transaction
  service_category: Payments and Financial Services
  slug: kushki-finops
  template: false
image: https://kushki-cdn-production.s3.amazonaws.com/docs/Logo+Kushki+3+Horizontal+White+2019+08.png
integrations:
- Shopify
- VTEX
- WooCommerce
- Magento
- PrestaShop
- Webpay (Transbank)
- Apple Pay
- Sift Science (anti-fraud)
- PIX (Banco Central do Brasil)
- SPEI (Banco de México)
- PSE (ACH Colombia)
- OXXO
- 7-Eleven
- PagoEfectivo
- Boleto Bancário
json_schemas:
- name: Kushki Charge
  property_count: 10
  slug: kushki-charge
- name: PayoutInitRequest
  property_count: 11
  slug: kushki-payout-init-request
- name: PayoutResponse
  property_count: 6
  slug: kushki-payout-response
- name: Kushki Subscription
  property_count: 9
  slug: kushki-subscription
- name: Kushki Card Token
  property_count: 3
  slug: kushki-token
- name: Kushki Webhook Event
  property_count: 14
  slug: kushki-webhook-event
jsonld:
- class_count: 0
  name: Kushki Context
  property_count: 6
  slug: kushki-context
layout: provider
modified: '2026-05-24'
name: Kushki
nav: Providers
network: true
overview: 'Kushki publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Subscriptions API, Payouts API, Branches API, and 9 more. Tagged areas include Payments, Latin America, Andean Region, Card Payments, and Subscription.


  The Kushki catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Kushki''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, support, code examples, and 43 more developer resources.'
plans:
- name: Kushki Plans Pricing
  plan_count: 6
  slug: kushki-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 7
  name: Kushki Rate Limits
  slug: kushki-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kushki — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: kushki-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Kushki API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: kushki-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 19.5
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.6
  coverage:
    artifact_dirs: 35
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 65.2
    developer_ergonomics: 35.5
    discoverability: 69.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    - chile
    - colombia
    - ecuador
    - mexico
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kushki/kushki-2026-06-20T184217.png
security:
- kind: authentication
  name: Kushki Authentication
  slug: kushki-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kushki Domain Security
  slug: kushki-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Kushki Trust Center
  slug: kushki-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 4
skills:
- name: kushki-create-and-charge-subscription
  slug: kushki-create-and-charge-subscription
  url: https://artifacts.apis.io/kushki/skills/kushki-create-and-charge-subscription.md
- name: kushki-create-and-void-card-present-charge
  slug: kushki-create-and-void-card-present-charge
  url: https://artifacts.apis.io/kushki/skills/kushki-create-and-void-card-present-charge.md
- name: kushki-payout-process
  slug: kushki-payout-process
  url: https://artifacts.apis.io/kushki/skills/kushki-payout-process.md
- name: kushki-pre-authorization-flow
  slug: kushki-pre-authorization-flow
  url: https://artifacts.apis.io/kushki/skills/kushki-pre-authorization-flow.md
slug: kushki
tags:
- Payments
- Latin America
- Andean Region
- Card Payments
- Subscription
- Cash
- Bank Transfers
- Payouts
- PSE
- Webpay
- SPEI
- Pix
- OXXO
- Pago Efectivo
- Fintech
- Ecuador
- Colombia
- Peru
- Chile
- Mexico
- Brazil
use_cases:
- LatAm e-commerce checkout with card, cash, and bank transfer in one integration
- Marketplace payouts to sellers across Andean and Pacific Alliance countries
- SaaS subscription billing with one-click recurring payments
- Cross-border ride-hailing, food-delivery, and gig-economy disbursements
- Omnichannel retail combining Kushki One POS with e-commerce checkout
- Cash-first commerce in markets where cash share remains >40% of consumer payments
- Franchise and multi-branch sub-merchant management for regional brands
- PIX-first checkout in Brazil with card fallback
- PSE bank-transfer integration for Colombian high-ticket purchases
- SPEI mass payouts in Mexico for marketplace sellers
website: https://www.kushkipagos.com/
---
