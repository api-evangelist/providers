---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: AbacatePay Agentic Access
  operation_count: 68
  slug: abacatepay-agentic-access
  summary_line: 68 operations · 32 acting
api_count: 2
apis:
- description: Primary OpenAPI spec for AbacatePay covering core operations.
  name: AbacatePay Main API
  slug: abacatepay-main-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: Outbound webhook event notifications (billing.created, billing.paid, billing.refunded, billing.failed, subscription.created, subscription.canceled) delivered with a webhookSecret query string and HMAC
  name: AbacatePay Webhooks
  slug: abacatepay-webhooks-api
- baseURL: https://api.abacatepay.com/v1
  baseurl_source: declared
  description: Create and list billings (charges) with a shareable checkout URL.
  name: AbacatePay Billing API
  slug: abacatepay-billing-api
- baseURL: https://api.abacatepay.com/v1
  baseurl_source: declared
  description: Create and list discount coupons.
  name: AbacatePay Coupon API
  slug: abacatepay-coupon-api
- baseURL: https://api.abacatepay.com/v1
  baseurl_source: declared
  description: Create and list customers (clients).
  name: AbacatePay Customer API
  slug: abacatepay-customer-api
- baseURL: https://api.abacatepay.com/v1
  baseurl_source: declared
  description: Create, check, and simulate dynamic Pix QR Code payments.
  name: AbacatePay Pix QR Code API
  slug: abacatepay-pix-qr-code-api
- baseURL: https://api.abacatepay.com/v1
  baseurl_source: declared
  description: Create, retrieve, and list withdrawals (payouts) to a Pix key.
  name: AbacatePay Withdraw API
  slug: abacatepay-withdraw-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Bank Statement API from AbacatePay — 1 operation(s) for bank statement.
  name: AbacatePay Bank Statement API
  slug: abacatepay-bank-statement-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Checkouts API from AbacatePay — 5 operation(s) for checkouts.
  name: AbacatePay Checkouts API
  slug: abacatepay-checkouts-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Coupons API from AbacatePay — 5 operation(s) for coupons.
  name: AbacatePay Coupons API
  slug: abacatepay-coupons-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Customer Portal API from AbacatePay — 1 operation(s) for customer portal.
  name: AbacatePay Customer Portal API
  slug: abacatepay-customer-portal-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Customers API from AbacatePay — 4 operation(s) for customers.
  name: AbacatePay Customers API
  slug: abacatepay-customers-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Payment Links API from AbacatePay — 5 operation(s) for payment links.
  name: AbacatePay Payment Links API
  slug: abacatepay-payment-links-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Payouts API from AbacatePay — 3 operation(s) for payouts.
  name: AbacatePay Payouts API
  slug: abacatepay-payouts-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Pix API from AbacatePay — 3 operation(s) for pix.
  name: AbacatePay Pix API
  slug: abacatepay-pix-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Products API from AbacatePay — 4 operation(s) for products.
  name: AbacatePay Products API
  slug: abacatepay-products-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Public Mrr API from AbacatePay — 4 operation(s) for public mrr.
  name: AbacatePay Public Mrr API
  slug: abacatepay-public-mrr-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Stores API from AbacatePay — 2 operation(s) for stores.
  name: AbacatePay Stores API
  slug: abacatepay-stores-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Subscriptions API from AbacatePay — 9 operation(s) for subscriptions.
  name: AbacatePay Subscriptions API
  slug: abacatepay-subscriptions-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Transparents API from AbacatePay — 6 operation(s) for transparents.
  name: AbacatePay Transparents API
  slug: abacatepay-transparents-api
- baseURL: https://api.abacatepay.com/v2
  baseurl_source: declared
  description: The Subaccounts API from AbacatePay, for subaccounts.
  name: AbacatePay Subaccounts API
  slug: abacatepay-subaccounts-api
artifact_total: 76
asyncapis:
- description: ''
  name: Abacatepay Webhooks
  slug: abacatepay-webhooks
collections:
- collection_type: open
  name: AbacatePay Billing API
  slug: open-abacatepay-billing-api
- collection_type: open
  name: AbacatePay Billing Coupon API
  slug: open-abacatepay-coupon-api
- collection_type: open
  name: AbacatePay Billing Customer API
  slug: open-abacatepay-customer-api
- collection_type: open
  name: AbacatePay Billing Pix QR Code API
  slug: open-abacatepay-pix-qr-code-api
- collection_type: open
  name: AbacatePay Billing Withdraw API
  slug: open-abacatepay-withdraw-api
- collection_type: open
  name: AbacatePay API
  slug: open-abacatepay
common:
- group: start
  href: https://artifacts.apis.io/abacatepay/sandbox/abacatepay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/abacatepay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/abacatepay/rules/abacatepay-rules.yml
  title: ''
  type: Spectral
  url: rules/abacatepay-rules.yml
- group: design
  href: https://artifacts.apis.io/abacatepay/json-ld/abacatepay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abacatepay-context.jsonld
- group: design
  href: https://artifacts.apis.io/abacatepay/vocabulary/abacatepay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abacatepay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/abacatepay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/abacatepay/asyncapi/abacatepay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/abacatepay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/abacatepay/data-model/abacatepay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abacatepay-data-model.yml
- group: build
  href: https://artifacts.apis.io/abacatepay/cli/abacatepay-cli.yml
  title: ''
  type: CLI
  url: cli/abacatepay-cli.yml
- group: operate
  href: https://artifacts.apis.io/abacatepay/changelog/abacatepay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/abacatepay-changelog.yml
- group: design
  href: https://artifacts.apis.io/abacatepay/errors/abacatepay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abacatepay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abacatepay/conformance/abacatepay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abacatepay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abacatepay/llms/abacatepay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abacatepay-llms.txt
- group: other
  href: https://artifacts.apis.io/abacatepay/a2a/abacatepay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/abacatepay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/abacatepay/mcp/abacatepay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abacatepay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/abacatepay/well-known/abacatepay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abacatepay-well-known.yml
- group: other
  href: https://artifacts.apis.io/abacatepay/hosts/abacatepay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abacatepay-hosts.yml
- group: other
  href: https://artifacts.apis.io/abacatepay/vendors/abacatepay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abacatepay-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.abacatepay.com/api/webhooks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.abacatepay.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.abacatepay.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.abacatepay.com/pages/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.abacatepay.com\
- group: company
  title: ''
  type: Blog
  url: https://www.abacatepay.com/blog
- group: other
  href: https://artifacts.apis.io/abacatepay/capabilities/abacatepay-capability-edges.yml
  title: AbacatePay Business Capability Map
  type: CapabilityMap
  url: capabilities/abacatepay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/abacatepay/agentic-access/abacatepay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abacatepay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/abacatepay/security/abacatepay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abacatepay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/abacatepay/authentication/abacatepay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abacatepay-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AbacatePay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abacatepay
- group: company
  title: ''
  type: Website
  url: https://www.abacatepay.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.abacatepay.com
- group: commercial
  href: https://artifacts.apis.io/abacatepay/plans/abacatepay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abacatepay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abacatepay/rate-limits/abacatepay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abacatepay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abacatepay/finops/abacatepay-finops.yml
  title: ''
  type: FinOps
  url: finops/abacatepay-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/abacatepay/skills
created: '2026-06-21'
description: AbacatePay is a Brazilian payment gateway built for developers and indie hackers, focused on instant Pix payments. Its REST API lets you create billings and charges, generate and check Pix QR Codes, manage customers and coupons, request withdrawals, and receive webhooks - charging a flat per-transaction Pix fee with funds available immediately.
finops:
- has_sources: true
  method: generated
  name: AbacatePay Finops
  primary_unit: ''
  service_category: Payment Processing
  slug: abacatepay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abacatepay.png
json_schemas:
- name: BankStatementItem
  property_count: 8
  slug: abacatepay-bank-statement-item
- name: BillingResponse
  property_count: 2
  slug: abacatepay-billing-response
- name: Billing
  property_count: 8
  slug: abacatepay-billing
- name: BoletoFine
  property_count: 2
  slug: abacatepay-boleto-fine
- name: BoletoInterest
  property_count: 1
  slug: abacatepay-boleto-interest
- name: CouponResponse
  property_count: 2
  slug: abacatepay-coupon-response
- name: Coupon
  property_count: 9
  slug: abacatepay-coupon
- name: CreateBillingRequest
  property_count: 11
  slug: abacatepay-create-billing-request
- name: CreateCouponRequest
  property_count: 6
  slug: abacatepay-create-coupon-request
- name: CreateCustomerRequest
  property_count: 4
  slug: abacatepay-create-customer-request
- name: CreatePixQrCodeRequest
  property_count: 5
  slug: abacatepay-create-pix-qr-code-request
- name: CreateWithdrawRequest
  property_count: 5
  slug: abacatepay-create-withdraw-request
- name: CustomerResponse
  property_count: 2
  slug: abacatepay-customer-response
- name: Customer
  property_count: 2
  slug: abacatepay-customer
- name: PaginationCursor
  property_count: 3
  slug: abacatepay-pagination-cursor
- name: PixQrCodeResponse
  property_count: 2
  slug: abacatepay-pix-qr-code-response
- name: PixQRCode
  property_count: 12
  slug: abacatepay-pix-qrcode
- name: PixStatus
  property_count: 0
  slug: abacatepay-pix-status
- name: PixTransaction
  property_count: 9
  slug: abacatepay-pix-transaction
- name: Product
  property_count: 13
  slug: abacatepay-product
- name: RefundRequestPaymentLink
  property_count: 2
  slug: abacatepay-refund-request-payment-link
- name: RefundRequest
  property_count: 2
  slug: abacatepay-refund-request
- name: RefundResponse
  property_count: 3
  slug: abacatepay-refund-response
- name: Store
  property_count: 3
  slug: abacatepay-store
- name: SubAccount
  property_count: 9
  slug: abacatepay-sub-account
- name: Subscription
  property_count: 13
  slug: abacatepay-subscription
- name: SubscriptionUpdate
  property_count: 7
  slug: abacatepay-subscription-update
- name: SubscriptionUsageRecord
  property_count: 8
  slug: abacatepay-subscription-usage-record
- name: Success
  property_count: 0
  slug: abacatepay-success
- name: Transaction
  property_count: 6
  slug: abacatepay-transaction
- name: TransparentCharge
  property_count: 23
  slug: abacatepay-transparent-charge
- name: TransparentCreateUtm
  property_count: 5
  slug: abacatepay-transparent-create-utm
- name: WebhookCreateInput
  property_count: 4
  slug: abacatepay-webhook-create-input
- name: WebhookResponse
  property_count: 8
  slug: abacatepay-webhook-response
- name: WithdrawResponse
  property_count: 2
  slug: abacatepay-withdraw-response
jsonld:
- class_count: 42
  name: Abacatepay Context
  property_count: 88
  slug: abacatepay-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.abacatepay.com over HTTP.
  name: AbacatePay MCP Server
  slug: abacatepay
modified: '2026-10-06'
name: AbacatePay
nav: Providers
network: true
overview: 'AbacatePay publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Webhooks, Billing API, Coupon API, and 18 more. Tagged areas include Payments, Pix, Brazil, Fintech, and Developers.


  The AbacatePay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AbacatePay''s developer surface includes sandbox, CLI, changelog, pricing, engineering blog, authentication, documentation, and 28 more developer resources.'
plans:
- name: AbacatePay Plans Pricing
  plan_count: 2
  slug: abacatepay-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: AbacatePay Rate Limits
  slug: abacatepay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AbacatePay API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 11
  slug: abacatepay-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.77
  coverage:
    artifact_dirs: 36
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/abacatepay/abacatepay-2026-07-25T181328.png
security:
- kind: authentication
  name: AbacatePay Authentication
  slug: abacatepay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AbacatePay Domain Security
  slug: abacatepay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: abacatepay-create-and-retrieve-payment-link
  slug: abacatepay-create-and-retrieve-payment-link
  url: https://artifacts.apis.io/abacatepay/skills/abacatepay-create-and-retrieve-payment-link.md
- name: abacatepay-create-retrieve-customer
  slug: abacatepay-create-retrieve-customer
  url: https://artifacts.apis.io/abacatepay/skills/abacatepay-create-retrieve-customer.md
- name: abacatepay-payouts-create-get-list
  slug: abacatepay-payouts-create-get-list
  url: https://artifacts.apis.io/abacatepay/skills/abacatepay-payouts-create-get-list.md
- name: abacatepay-webhook-management
  slug: abacatepay-webhook-management
  url: https://artifacts.apis.io/abacatepay/skills/abacatepay-webhook-management.md
slug: abacatepay
tags:
- Payments
- Pix
- Brazil
- Fintech
- Developers
website: https://www.abacatepay.com
---
