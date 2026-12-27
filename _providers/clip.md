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
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Hosted checkout flow that redirects shoppers to a Clip-hosted payment page to capture card data and complete the charge. Returns the authorized payment back to the merchant via redirect plus a postbac
  name: Clip Checkout Redirect API
  slug: clip-checkout-redirect-api
- description: 'Server-side payment processing that tokenizes card data via the Card Token API and charges through the Payments API while keeping the checkout experience entirely on the merchant''s site. Supports 3DS '
  name: Clip Checkout Transparente API
  slug: clip-checkout-transparente-api
- description: Query individual transactions and list transactions across a date range from a Clip merchant account — used for reconciliation across both online Checkout and physical PinPad/POS sales.
  name: Clip Transactions API
  slug: clip-transactions-api
- description: Retrieve detailed deposit reports and deposit summaries for the merchant's Clip Cuenta over a date window (up to 90 days). Use to reconcile payouts to the merchant's bank against captured transactions
  name: Clip Deposits API
  slug: clip-deposits-api
- description: Create full or partial refunds against previously approved Clip payments and query refund status. Supports both Checkout and PinPad sourced transactions.
  name: Clip Refunds API
  slug: clip-refunds-api
- description: Drive a Clip PinPad device (fixed, high-volume terminal) from a merchant's own POS software — initiate card-present sales, query device status, capture authorizations, and reconcile against the Transa
  name: Clip PinPad API
  slug: clip-pinpad-api
- baseURL: https://api.payclip.com
  baseurl_source: declared
  description: Clip API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Clip API
  slug: clip-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/clip/rules/clip-rules.yml
  title: ''
  type: Spectral
  url: rules/clip-rules.yml
- group: design
  href: https://artifacts.apis.io/clip/json-ld/clip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clip-context.jsonld
- group: design
  href: https://artifacts.apis.io/clip/vocabulary/clip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clip-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clip/data-model/clip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clip-data-model.yml
- group: design
  href: https://artifacts.apis.io/clip/conformance/clip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clip-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clip/llms/clip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clip-llms.txt
- group: auth
  href: https://artifacts.apis.io/clip/well-known/clip-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clip-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/clip/well-known/clip-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clip-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/clip/well-known/clip-ayuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clip-ayuda-security.txt
- group: auth
  href: https://artifacts.apis.io/clip/well-known/clip-api-payclip-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clip-api-payclip-com-security.txt
- group: agent
  href: https://artifacts.apis.io/clip/well-known/clip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clip-well-known.yml
- group: other
  href: https://artifacts.apis.io/clip/hosts/clip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clip-hosts.yml
- group: build
  href: https://artifacts.apis.io/clip/integrations/clip-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clip-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clip/vendors/clip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clip/security/clip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clip.mx
- group: start
  title: ''
  type: Portal
  url: https://www.payclip.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clip.mx
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.clip.mx/docs/primeros-pasos
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clip.mx/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clip.mx/reference
- group: docs
  title: llms.txt index
  type: Documentation
  url: https://developer.clip.mx/llms.txt
- group: operate
  title: ''
  type: FAQ
  url: https://developer.clip.mx/page/preguntas-frecuentes
- group: operate
  title: ''
  type: Forums
  url: https://developer.clip.mx/discuss
- group: design
  title: ''
  type: Webhooks
  url: https://developer.clip.mx/reference/referencia-postback-webhook
- group: auth
  title: ''
  type: Compliance
  url: https://developer.clip.mx/reference/pci-compliance
- group: operate
  title: ''
  type: Support
  url: https://ayuda.clip.mx/s/
- group: other
  title: ''
  type: Shop
  url: https://shop.clip.mx
- group: company
  title: ''
  type: Blog
  url: https://blog.clip.mx
- group: company
  title: ''
  type: Careers
  url: https://careers.clip.mx
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:corporate@payclip.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clip.mx/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clip.mx/terminos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClipMX
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Payclip
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/clip_mx
- group: company
  title: ''
  type: LinkedIn
  url: https://mx.linkedin.com/company/payclip
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/clipmx
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/clip.mx/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCWihkxbz5A5xUc8QLnfkEOQ
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@clip.mx
- group: commercial
  href: https://artifacts.apis.io/clip/terms/clip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clip/privacy/clip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clip/eligibility/clip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clip-eligibility.yml
coverage:
  checked: '2026-12-08'
  detail: Developer portal pages return soft-404 HTML shells, no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://developer.clip.mx/docs/api-de-checkout
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-24'
description: Clip (legal name Payclip) is a Mexico City-based fintech and SMB acquirer often described as the Square equivalent in Mexico. Founded in 2012, Clip enables merchants of all sizes to accept card, contactless, and QR payments through a family of mobile point-of-sale (mPOS) terminals — Clip Plus 2, Clip Pro 2, Clip Ultra, Clip Total 3, and the high-volume Clip PinPad — as well as Tap to Pay on iOS/Android smartphones, an online Checkout payment gateway, payment links, and the Clip Cuenta digital business account with same-day settlement and SMB loans. Clip operates the developer portal developer.clip.mx, which publishes the Checkout Redirect, Checkout Transparente, Transactions, Deposits, Refunds, and PinPad APIs along with the Checkout Transparente SDK and a Terminal SDK for embedding card acceptance into third-party POS apps. The company is backed by strategic investors including American Express Ventures, Banorte, Capital Group, and Morgan Stanley, and is consistently ranked
  among Mexico's top private fintech employers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clip.png
json_schemas:
- name: GetV2CheckoutPaymentrequestidResponse
  property_count: 10
  slug: clip-get-v2-checkout-paymentrequestid-response
- name: PostF2FPinpadV1PaymentRequest
  property_count: 4
  slug: clip-post-f2-fpinpad-v1-payment-request
- name: PostV2CheckoutRequest
  property_count: 3
  slug: clip-post-v2-checkout-request
- name: PostV2CheckoutResponse
  property_count: 10
  slug: clip-post-v2-checkout-response
jsonld:
- class_count: 4
  name: Clip Context
  property_count: 12
  slug: clip-context
layout: provider
modified: '2026-05-24'
name: Clip
nav: Providers
network: true
overview: 'Clip is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Acquiring, SMB Payments, Point-of-Sale, and mPOS.


  The Clip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clip''s developer surface includes developer portal, getting-started guide, documentation, FAQ, support, engineering blog, YouTube channel, and 37 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Clip API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: clip-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 30.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 32.6
    discoverability: 80.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 31.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clip/clip-2026-06-20T174527.png
security:
- kind: domain-security
  name: Clip Domain Security
  slug: clip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clip
tags:
- Payments
- Acquiring
- SMB Payments
- Point-of-Sale
- mPOS
- Tap to Pay
- Card Acceptance
- Checkout
- Payment Gateway
- Payment Links
- Mexico
- Latin America
- Fintech
- PCI
website: https://www.clip.mx
---
