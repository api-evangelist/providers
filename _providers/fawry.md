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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Fawry Agentic Access
  operation_count: 5
  slug: fawry-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://atfawry.fawrystaging.com
  baseurl_source: spec
  description: Bank installment plans available for a merchant.
  name: Fawry Installments API
  slug: fawry-installments-api
- baseURL: https://atfawry.fawrystaging.com
  baseurl_source: spec
  description: Inspect or cancel FawryPay orders.
  name: Fawry Orders API
  slug: fawry-orders-api
- baseURL: https://atfawry.fawrystaging.com
  baseurl_source: spec
  description: Create payment requests and charge cards or wallets.
  name: Fawry Payments API
  slug: fawry-payments-api
- baseURL: https://atfawry.fawrystaging.com
  baseurl_source: spec
  description: Refund settled FawryPay orders.
  name: Fawry Refunds API
  slug: fawry-refunds-api
artifact_total: 31
collections:
- collection_type: open
  name: FawryPay Server Installments API
  slug: open-fawry-installments-api
- collection_type: open
  name: FawryPay Server Installments Orders API
  slug: open-fawry-orders-api
- collection_type: open
  name: FawryPay Server Installments Payments API
  slug: open-fawry-payments-api
- collection_type: open
  name: FawryPay Server Installments Refunds API
  slug: open-fawry-refunds-api
- collection_type: open
  name: FawryPay Server API
  slug: open-fawrypay-server-api
common:
- group: design
  href: https://artifacts.apis.io/fawry/rules/fawry-rules.yml
  title: ''
  type: Spectral
  url: rules/fawry-rules.yml
- group: design
  href: https://artifacts.apis.io/fawry/json-ld/fawry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fawry-context.jsonld
- group: design
  href: https://artifacts.apis.io/fawry/vocabulary/fawry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fawry-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fawry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fawry/data-model/fawry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fawry-data-model.yml
- group: design
  href: https://artifacts.apis.io/fawry/errors/fawry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fawry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fawry/conformance/fawry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fawry-conformance.yml
- group: other
  href: https://artifacts.apis.io/fawry/hosts/fawry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fawry-hosts.yml
- group: build
  href: https://artifacts.apis.io/fawry/integrations/fawry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fawry-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fawry/vendors/fawry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fawry-vendors.yml
- group: build
  href: https://artifacts.apis.io/fawry/packages/fawry-packages.yml
  title: ''
  type: Packages
  url: packages/fawry-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fawry.com/about/news/
- group: company
  title: ''
  type: Blog
  url: https://www.fawry.com/about/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fawry.com/feed/
- group: other
  href: https://artifacts.apis.io/fawry/capabilities/fawry-capability-edges.yml
  title: Fawry Business Capability Map
  type: CapabilityMap
  url: capabilities/fawry-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fawry/agentic-access/fawry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fawry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fawry/security/fawry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fawry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fawry.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.fawrystaging.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fawrystaging.com/docs/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fawrystaging.com/docs-home
- group: docs
  title: Server APIs Overview
  type: Documentation
  url: https://developer.fawrystaging.com/docs/server-apis/server-apis-overview
- group: docs
  title: Mobile SDKs Overview
  type: Documentation
  url: https://developer.fawrystaging.com/docs/sdks/sdks-overview
- group: build
  title: E-Commerce Plugins Overview
  type: Plugins
  url: https://developer.fawrystaging.com/docs/plugins/plugins-overview
- group: docs
  title: Express Checkout
  type: Documentation
  url: https://developer.fawrystaging.com/docs/express-checkout/checkout-integration-overview
- group: docs
  title: Pay By Link
  type: Documentation
  url: https://developer.fawrystaging.com/docs/pay-by-link-overview
- group: start
  title: Merchant Registration
  type: Signup
  url: https://fawrypay.online/merchant/register
- group: operate
  title: ''
  type: Support
  url: https://developer.fawrystaging.com/contact-us
- group: operate
  title: Ticket Tracking
  type: Support
  url: https://developer.fawrystaging.com/ticket-tracking
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FawryPay
- group: build
  title: FawryPaySDK (iOS)
  type: SDKs
  url: https://github.com/FawryPay/FawryPaySDK
- group: build
  title: FawryPaySDK Swift Package Manager (iOS)
  type: SDKs
  url: https://github.com/FawryPay/FawryPaySPM
- group: build
  title: FawryPaySDK-AVL (iOS)
  type: SDKs
  url: https://github.com/FawryPay/FawryPaySDK-AVL
- group: build
  title: FawryPayAVLSPM (iOS SPM)
  type: SDKs
  url: https://github.com/FawryPay/FawryPayAVLSPM
- group: build
  title: FawryPaySDK-Registered (iOS)
  type: SDKs
  url: https://github.com/FawryPay/FawryPaySDK-Registered
- group: build
  title: FawryPaySDK-Microfinance (iOS)
  type: SDKs
  url: https://github.com/FawryPay/FawryPaySDK-Microfinance
- group: build
  title: Android Anonymous Sample
  type: CodeExamples
  url: https://github.com/FawryPay/Android-Fawrypay-Anonymous-sample
- group: build
  title: Android AVL Sample
  type: CodeExamples
  url: https://github.com/FawryPay/Android-Fawrypay-AVL-sample
- group: build
  title: iOS Anonymous Sample
  type: CodeExamples
  url: https://github.com/FawryPay/iOS-Fawrypay-Anonymous-sample
- group: build
  title: iOS AVL Sample
  type: CodeExamples
  url: https://github.com/FawryPay/IOS-Fawrypay-AVL-Sample
- group: build
  title: Flutter Anonymous Sample
  type: CodeExamples
  url: https://github.com/FawryPay/Flutter-Fawrypay-Anonymous-sample
- group: build
  title: Flutter NFC Sample
  type: CodeExamples
  url: https://github.com/FawryPay/Flutter-Fawry-NFC-Sample
- group: build
  title: React Native Anonymous Sample
  type: CodeExamples
  url: https://github.com/FawryPay/ReactNative-Fawrypay-Anonymous-sample
- group: build
  title: React Native Registered Sample
  type: CodeExamples
  url: https://github.com/FawryPay/ReactNative-Fawrypay-Registered-Sample
- group: other
  title: Online Checkout
  type: Product
  url: https://www.fawry.com/business/acceptance/online-checkout/
- group: other
  title: Payment Link
  type: Product
  url: https://www.fawry.com/business/acceptance/payment-link/
- group: other
  title: Pay-Out
  type: Product
  url: https://fawry.com/business/pay-out/
- group: other
  title: Commerce Enablement (SMEs)
  type: Product
  url: https://www.fawry.com/fawry-for-business/smes/commerce-enablement/
- group: other
  title: myfawry App
  type: Product
  url: https://www.fawry.com/consumer/myfawry-app/
- group: other
  title: Digital and Bill Payment
  type: Product
  url: https://www.fawry.com/consumer/bill-payment/
- group: company
  title: ''
  type: InvestorRelations
  url: https://fawry.com/investor-relations/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fawry
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fawry
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@FawryEgypt
coverage:
  checked: '2026-12-08'
  detail: Developer portal pages are unreachable or return errors, providing no machine‑readable spec.
  evidence:
  - status: unreachable
    url: https://developer.fawrystaging.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-24'
description: Fawry is Cairo-based Egypt's leading provider of e-payments and digital finance solutions, operating a nationwide network for card, e-wallet, and cash-based bill, merchant, government, and education payments. The FawryPay acceptance platform exposes a server-to-server REST API plus native Android, iOS, Flutter, and React Native SDKs and certified plugins for Magento, Shopify, and WooCommerce that let merchants charge cards (including 3DS), e-wallets, ValU, and bank installments, generate FawryPay reference numbers payable across more than 250,000 Fawry POS locations and partner channels, issue refunds, cancel unpaid orders, and reconcile via signed server notifications. Fawry also offers consumer products (myfawry super app, yellowcard prepaid card, FawryPlus, TicketsMall), enterprise and SME acceptance, pay-out, micro-finance, and consumer-finance services. Fawry is publicly listed on the Egyptian Exchange as FWRY.CA.
features:
- Server-to-server REST API for card, 3DS, e-wallet, ValU, installments, and PayAtFawry reference-number payments
- Refund and cancel-unpaid-order endpoints
- Pull (v2) and push (server notification v2) payment status reconciliation
- Express Checkout: self-hosted Checkout Button and Fawry-hosted Checkout Link
- Pay By Link for one-time and recurring invoices for merchants without a website
- Native Mobile SDKs for Android, iOS, Flutter, and React Native (anonymous, registered, AVL, microfinance, NFC)
- Certified e-commerce plugins for Magento 2, Shopify, and WooCommerce
- PayAtFawry retail acceptance across 250,000+ Fawry POS locations and partner channels in Egypt
- SHA-256 request signing using per-merchant secureKey
- Multi-language (Arabic and English) payment flows
- Bank installment plan discovery API for partner banks
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fawry.png
json_schemas:
- name: CancelRequest
  property_count: 4
  slug: fawry-cancel-request
- name: ChargeRequest
  property_count: 15
  slug: fawry-charge-request
- name: ChargeResponse
  property_count: 15
  slug: fawry-charge-response
- name: InstallmentPlan
  property_count: 5
  slug: fawry-installment-plan
- name: RefundRequest
  property_count: 5
  slug: fawry-refund-request
- name: StatusResponse
  property_count: 3
  slug: fawry-status-response
jsonld:
- class_count: 8
  name: Fawry Context
  property_count: 40
  slug: fawry-context
layout: provider
modified: '2026-10-06'
name: Fawry
nav: Providers
network: true
overview: 'Fawry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Installments API, Orders API, Payments API, and 1 more. Tagged areas include Payments, E-Payments, Digital Finance, Fintech, and Egypt.


  The Fawry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fawry''s developer surface includes engineering blog, developer portal, getting-started guide, documentation, signup flow, support, code examples, and 47 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Fawry API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: fawry-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 52.9
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fawry/fawry-2026-06-20T181100.png
security:
- kind: domain-security
  name: Fawry Domain Security
  slug: fawry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: fawry-check-and-cancel-unpaid-order
  slug: fawry-check-and-cancel-unpaid-order
  url: https://artifacts.apis.io/fawry/skills/fawry-check-and-cancel-unpaid-order.md
slug: fawry
tags:
- Payments
- E-Payments
- Digital Finance
- Fintech
- Egypt
- Cards
- Wallets
- Bill Payments
- Point-of-Sale
- Microfinance
- Installments
- 3D Secure
- Refunds
- Webhook
- Mobile SDK
- E-Commerce Plugins
- Magento
- Shopify
- WooCommerce
- MENA
website: https://fawry.com/
---
