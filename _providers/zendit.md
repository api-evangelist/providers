---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Zendit Agentic Access
  operation_count: 29
  slug: zendit-agentic-access
  summary_line: 29 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: Wallet balance and account information
  name: Zendit Account API
  slug: zendit-account-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: Brand catalog
  name: Zendit Brands API
  slug: zendit-brands-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: eSIM plans and activation
  name: Zendit eSIM API
  slug: zendit-esim-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: Mobile credit top-ups, bundles, and data plans
  name: Zendit Mobile Top-Up API
  slug: zendit-mobile-top-up-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: Transaction reporting
  name: Zendit Reports API
  slug: zendit-reports-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: Utility endpoints
  name: Zendit Tools API
  slug: zendit-tools-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: Cross-product transaction queries
  name: Zendit Transactions API
  slug: zendit-transactions-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: Digital gift cards and utility bill payments
  name: Zendit Vouchers API
  slug: zendit-vouchers-api
- baseURL: https://api.zendit.io/v1
  baseurl_source: declared
  description: The Zendit API from Zendit, for zendit.
  name: Zendit Zendit API
  slug: zendit-zendit-api
artifact_total: 123
collections:
- collection_type: postman
  name: Zendit Account API
  slug: postman-zendit-account-api
- collection_type: postman
  name: Zendit Account Brands API
  slug: postman-zendit-brands-api
- collection_type: postman
  name: Zendit Account eSIM API
  slug: postman-zendit-esim-api
- collection_type: postman
  name: Zendit Account Mobile Top-Up API
  slug: postman-zendit-mobile-top-up-api
- collection_type: postman
  name: Zendit Account Reports API
  slug: postman-zendit-reports-api
- collection_type: postman
  name: Zendit Account Tools API
  slug: postman-zendit-tools-api
- collection_type: postman
  name: Zendit Account Transactions API
  slug: postman-zendit-transactions-api
- collection_type: postman
  name: Zendit Account Vouchers API
  slug: postman-zendit-vouchers-api
- collection_type: open
  name: Zendit Account API
  slug: open-zendit-account-api
- collection_type: open
  name: Zendit API
  slug: open-zendit-api
- collection_type: open
  name: Zendit Account Brands API
  slug: open-zendit-brands-api
- collection_type: open
  name: Zendit Account eSIM API
  slug: open-zendit-esim-api
- collection_type: open
  name: Zendit Account Mobile Top-Up API
  slug: open-zendit-mobile-top-up-api
- collection_type: open
  name: Zendit Account Reports API
  slug: open-zendit-reports-api
- collection_type: open
  name: Zendit Account Tools API
  slug: open-zendit-tools-api
- collection_type: open
  name: Zendit Account Transactions API
  slug: open-zendit-transactions-api
- collection_type: open
  name: Zendit Account Vouchers API
  slug: open-zendit-vouchers-api
common:
- group: design
  href: https://artifacts.apis.io/zendit/rules/zendit-rules.yml
  title: ''
  type: Spectral
  url: rules/zendit-rules.yml
- group: design
  href: https://artifacts.apis.io/zendit/rules/zendit-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zendit-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zendit/json-ld/zendit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zendit-context.jsonld
- group: design
  href: https://artifacts.apis.io/zendit/json-ld/zendit-api-voucher-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zendit-api-voucher-context.jsonld
- group: design
  href: https://artifacts.apis.io/zendit/json-ld/zendit-api-topup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zendit-api-topup-context.jsonld
- group: design
  href: https://artifacts.apis.io/zendit/json-ld/zendit-api-esim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zendit-api-esim-context.jsonld
- group: design
  href: https://artifacts.apis.io/zendit/json-ld/zendit-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zendit-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/zendit/vocabulary/zendit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zendit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zendit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zendit/data-model/zendit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zendit-data-model.yml
- group: design
  href: https://artifacts.apis.io/zendit/errors/zendit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zendit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zendit/conformance/zendit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zendit-conformance.yml
- group: other
  href: https://artifacts.apis.io/zendit/hosts/zendit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zendit-hosts.yml
- group: other
  href: https://artifacts.apis.io/zendit/vendors/zendit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zendit-vendors.yml
- group: build
  href: https://artifacts.apis.io/zendit/packages/zendit-packages.yml
  title: ''
  type: SDKs
  url: packages/zendit-packages.yml
- group: build
  href: https://artifacts.apis.io/zendit/packages/zendit-packages.yml
  title: ''
  type: Packages
  url: packages/zendit-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://zendit.io/support/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.zendit.io
- group: commercial
  href: https://artifacts.apis.io/zendit/plans/zendit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zendit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zendit/rate-limits/zendit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zendit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zendit/finops/zendit-finops.yml
  title: ''
  type: FinOps
  url: finops/zendit-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zendit/overview
- group: agent
  href: https://artifacts.apis.io/zendit/agentic-access/zendit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zendit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zendit/security/zendit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zendit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zendit/authentication/zendit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zendit-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenditplatform
- group: company
  title: Zendit Website
  type: Website
  url: https://zendit.io/
- group: docs
  title: User Guide
  type: Documentation
  url: https://zendit.io/user-guide/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://zendit.io/user-guide/getting-started/
- group: docs
  title: Zendit API Reference
  type: APIReference
  url: https://developers.zendit.io/api/
- group: start
  title: Zendit Console Login
  type: Login
  url: https://console.zendit.io/login
- group: operate
  title: Zendit Releases
  type: ChangeLog
  url: https://zendit.io/zendit-new-features/
- group: build
  title: Zendit GitHub Organization
  type: GitHubOrganization
  url: https://github.com/zenditplatform
- group: design
  title: Zendit Spectral Ruleset
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/zendit/refs/heads/main/rules/zendit-rules.yml
- group: design
  title: Zendit Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/zendit/refs/heads/main/vocabulary/zendit-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://zendit.io/blog/
created: '2025-02-08'
description: Zendit is a cloud-based Prepay-as-a-Service platform that provides API access to a global prepaid ecosystem. The API enables businesses to offer mobile top-ups, data packages, digital gift cards, prepaid utility bill payments, and eSIM products through a single integration.
examples:
- key_count: 3
  name: Zendit Api Balance Example
  slug: zendit-api-balance-example
- key_count: 5
  name: Zendit Api Brand Example
  slug: zendit-api-brand-example
- key_count: 4
  name: Zendit Api Brand List Example
  slug: zendit-api-brand-list-example
- key_count: 5
  name: Zendit Api Esim Plan Example
  slug: zendit-api-esim-plan-example
- key_count: 2
  name: Zendit Api Esim Plan List Example
  slug: zendit-api-esim-plan-list-example
- key_count: 3
  name: Zendit Api Esim Purchase Request Example
  slug: zendit-api-esim-purchase-request-example
- key_count: 9
  name: Zendit Api Offer Example
  slug: zendit-api-offer-example
- key_count: 4
  name: Zendit Api Offer List Example
  slug: zendit-api-offer-list-example
- key_count: 5
  name: Zendit Api Phone Lookup Example
  slug: zendit-api-phone-lookup-example
- key_count: 2
  name: Zendit Api Price Example
  slug: zendit-api-price-example
- key_count: 8
  name: Zendit Api Purchase Example
  slug: zendit-api-purchase-example
- key_count: 4
  name: Zendit Api Purchase List Example
  slug: zendit-api-purchase-list-example
- key_count: 3
  name: Zendit Api Redemption Instructions Example
  slug: zendit-api-redemption-instructions-example
- key_count: 5
  name: Zendit Api Refund Example
  slug: zendit-api-refund-example
- key_count: 4
  name: Zendit Api Report Example
  slug: zendit-api-report-example
- key_count: 3
  name: Zendit Api Report Request Example
  slug: zendit-api-report-request-example
- key_count: 4
  name: Zendit Api Topup Purchase Request Example
  slug: zendit-api-topup-purchase-request-example
- key_count: 5
  name: Zendit Api Transaction Example
  slug: zendit-api-transaction-example
- key_count: 4
  name: Zendit Api Transaction List Example
  slug: zendit-api-transaction-list-example
- key_count: 4
  name: Zendit Api Voucher Purchase Request Example
  slug: zendit-api-voucher-purchase-request-example
features:
- description: Recharge prepaid mobile credit globally across thousands of carriers.
  name: Mobile Top-Ups
- description: Sell mobile data packages to subscribers worldwide.
  name: Data Bundles
- description: Offer eSIM plans for global travelers with QR-code activation.
  name: eSIM Products
- description: Distribute prepaid gift cards across major brands.
  name: Digital Gift Cards
- description: Process prepaid utility payments for electricity, water, and gas.
  name: Utility Bill Payments
- description: Identify carrier from phone number in E.164 format.
  name: Phone Number Lookup
- description: Receive event notifications for transaction completions.
  name: Webhooks
- description: Generate transaction reports as CSV files asynchronously.
  name: Async Reports
finops:
- has_sources: false
  method: generated
  name: Zendit Finops
  primary_unit: request
  service_category: API
  slug: zendit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zendit.png
integrations:
- description: Inbound webhook endpoints for transaction event notifications.
  name: Webhooks
- description: Bearer-token authenticated REST API over HTTPS.
  name: REST API
json_schemas:
- name: Balance
  property_count: 3
  slug: zendit-api-balance
- name: BrandList
  property_count: 4
  slug: zendit-api-brand-list
- name: Brand
  property_count: 5
  slug: zendit-api-brand
- name: EsimPlanList
  property_count: 2
  slug: zendit-api-esim-plan-list
- name: EsimPlan
  property_count: 5
  slug: zendit-api-esim-plan
- name: EsimPurchaseRequest
  property_count: 3
  slug: zendit-api-esim-purchase-request
- name: OfferList
  property_count: 4
  slug: zendit-api-offer-list
- name: Offer
  property_count: 9
  slug: zendit-api-offer
- name: PhoneLookup
  property_count: 5
  slug: zendit-api-phone-lookup
- name: Price
  property_count: 2
  slug: zendit-api-price
- name: PurchaseList
  property_count: 4
  slug: zendit-api-purchase-list
- name: Purchase
  property_count: 8
  slug: zendit-api-purchase
- name: RedemptionInstructions
  property_count: 3
  slug: zendit-api-redemption-instructions
- name: Refund
  property_count: 5
  slug: zendit-api-refund
- name: ReportRequest
  property_count: 3
  slug: zendit-api-report-request
- name: Report
  property_count: 4
  slug: zendit-api-report
- name: TopupPurchaseRequest
  property_count: 4
  slug: zendit-api-topup-purchase-request
- name: TransactionList
  property_count: 4
  slug: zendit-api-transaction-list
- name: Transaction
  property_count: 5
  slug: zendit-api-transaction
- name: VoucherPurchaseRequest
  property_count: 4
  slug: zendit-api-voucher-purchase-request
- name: dto.BillPayOffer
  property_count: 27
  slug: zendit-dto-bill-pay-offer
- name: dto.BillPayPurchase
  property_count: 34
  slug: zendit-dto-bill-pay-purchase
- name: dto.ESimOffer
  property_count: 24
  slug: zendit-dto-esim-offer
- name: dto.ESimPurchase
  property_count: 39
  slug: zendit-dto-esim-purchase
- name: dto.TopupPurchase
  property_count: 41
  slug: zendit-dto-topup-purchase
- name: dto.VoucherPurchase
  property_count: 34
  slug: zendit-dto-voucher-purchase
json_structures:
- name: Zendit Api Balance Structure
  property_count: 3
  slug: zendit-api-balance-structure
- name: Zendit Api Brand List Structure
  property_count: 4
  slug: zendit-api-brand-list-structure
- name: Zendit Api Brand Structure
  property_count: 5
  slug: zendit-api-brand-structure
- name: Zendit Api Esim Plan List Structure
  property_count: 2
  slug: zendit-api-esim-plan-list-structure
- name: Zendit Api Esim Plan Structure
  property_count: 5
  slug: zendit-api-esim-plan-structure
- name: Zendit Api Esim Purchase Request Structure
  property_count: 3
  slug: zendit-api-esim-purchase-request-structure
- name: Zendit Api Offer List Structure
  property_count: 4
  slug: zendit-api-offer-list-structure
- name: Zendit Api Offer Structure
  property_count: 9
  slug: zendit-api-offer-structure
- name: Zendit Api Phone Lookup Structure
  property_count: 5
  slug: zendit-api-phone-lookup-structure
- name: Zendit Api Price Structure
  property_count: 2
  slug: zendit-api-price-structure
- name: Zendit Api Purchase List Structure
  property_count: 4
  slug: zendit-api-purchase-list-structure
- name: Zendit Api Purchase Structure
  property_count: 8
  slug: zendit-api-purchase-structure
- name: Zendit Api Redemption Instructions Structure
  property_count: 3
  slug: zendit-api-redemption-instructions-structure
- name: Zendit Api Refund Structure
  property_count: 5
  slug: zendit-api-refund-structure
- name: Zendit Api Report Request Structure
  property_count: 3
  slug: zendit-api-report-request-structure
- name: Zendit Api Report Structure
  property_count: 4
  slug: zendit-api-report-structure
- name: Zendit Api Topup Purchase Request Structure
  property_count: 4
  slug: zendit-api-topup-purchase-request-structure
- name: Zendit Api Transaction List Structure
  property_count: 4
  slug: zendit-api-transaction-list-structure
- name: Zendit Api Transaction Structure
  property_count: 5
  slug: zendit-api-transaction-structure
- name: Zendit Api Voucher Purchase Request Structure
  property_count: 4
  slug: zendit-api-voucher-purchase-request-structure
jsonld:
- class_count: 17
  name: Zendit Api Context
  property_count: 38
  slug: zendit-api-context
- class_count: 2
  name: Zendit Api Esim Context
  property_count: 4
  slug: zendit-api-esim-context
- class_count: 1
  name: Zendit Api Topup Context
  property_count: 4
  slug: zendit-api-topup-context
- class_count: 2
  name: Zendit Api Voucher Context
  property_count: 6
  slug: zendit-api-voucher-context
- class_count: 21
  name: Zendit Context
  property_count: 46
  slug: zendit-context
layout: provider
modified: '2026-05-19'
name: Zendit
nav: Providers
network: true
overview: 'Zendit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Brands API, eSIM API, and 6 more. Tagged areas include eSIM, Gift Cards, Mobile Top-Up, Payments, and Prepaid.


  The Zendit catalog on APIs.io includes 5 JSON-LD contexts and 2 Spectral governance rulesets.


  Zendit''s developer surface includes support, authentication, documentation, getting-started guide, API reference, changelog, engineering blog, and 29 more developer resources.'
plans:
- name: Zendit Plans Pricing
  plan_count: 3
  slug: zendit-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Zendit Rate Limits
  slug: zendit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zendit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zendit-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 18
  extends: []
  name: Zendit API Rules
  rule_count: 18
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 13
  slug: zendit-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 19.5
      score: 11.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.97
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 28.0
    contract_quality: 67.6
    developer_ergonomics: 65.7
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 90.0
      derived: 2
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zendit/zendit-2026-06-20T201909.png
security:
- kind: authentication
  name: Zendit Authentication
  slug: zendit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zendit Domain Security
  slug: zendit-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: zendit-purchase-esim
  slug: zendit-purchase-esim
  url: https://artifacts.apis.io/zendit/skills/zendit-purchase-esim.md
- name: zendit-purchase-voucher
  slug: zendit-purchase-voucher
  url: https://artifacts.apis.io/zendit/skills/zendit-purchase-voucher.md
- name: zendit-reports-download
  slug: zendit-reports-download
  url: https://artifacts.apis.io/zendit/skills/zendit-reports-download.md
slug: zendit
tags:
- eSIM
- Gift Cards
- Mobile Top-Up
- Payments
- Prepaid
use_cases:
- description: Power top-up and data plan sales for MVNOs and resellers.
  name: Telecom Resellers
- description: Embed eSIM purchases into travel booking flows.
  name: Travel Apps
- description: Aggregate digital gift card inventory across brands.
  name: Gift Card Marketplaces
- description: Enable bill payment and prepaid services within wallets.
  name: Fintech Apps
- description: Reward users with mobile top-ups, gift cards, or eSIM data.
  name: Loyalty Programs
website: https://zendit.io/
---
