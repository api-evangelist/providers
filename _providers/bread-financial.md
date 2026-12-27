---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 111
  human_in_the_loop: 2
  name: Bread Financial Agentic Access
  operation_count: 197
  slug: bread-financial-agentic-access
  summary_line: 197 operations · 111 acting · 2 human-in-the-loop
api_count: 10
apis:
- description: The Bread Pay API enables merchants to integrate installment financing options into online and in-store checkout flows. Supports creating financing applications, retrieving loan statuses, managing tra
  name: Bread Pay API
  slug: bread-pay-api
- description: SplitPay is a short-term financing alternative for retail merchants, enabling customers to split purchases into manageable payments and helping retailers attract price-sensitive customers while increa
  name: Bread SplitPay API
  slug: split-pay-api
- baseURL: https://api-preview.platform.breadpayments.com/
  baseurl_source: spec
  description: ''
  name: Bread Financial Application API
  slug: bread-financial-application-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Application API from Bread Financial — 5 operation(s) for application.
  name: Foundations API
  slug: foundations-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The As Low As API from Bread Financial — 2 operation(s) for as low as.
  name: Bread Financial As Low As API
  slug: bread-financial-as-low-as-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: Provides authentication support for BreadPayments platform
  name: Bread Financial Auth API
  slug: bread-financial-auth-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Buyer API from Bread Financial — 9 operation(s) for buyer.
  name: Bread Financial Buyer API
  slug: bread-financial-buyer-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Cart API from Bread Financial — 4 operation(s) for cart.
  name: Bread Financial Cart API
  slug: bread-financial-cart-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Client Management API from Bread Financial — 1 operation(s) for client management.
  name: Bread Financial Client Management API
  slug: bread-financial-client-management-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Disclosure Templates API from Bread Financial — 1 operation(s) for disclosure templates.
  name: Bread Financial Disclosure Templates API
  slug: bread-financial-disclosure-templates-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Disclosures API from Bread Financial — 6 operation(s) for disclosures.
  name: Bread Financial Disclosures API
  slug: bread-financial-disclosures-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: Event status retrieval and replay mechanism
  name: Bread Financial Events API
  slug: bread-financial-events-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Financing Dynamic Disclosure API from Bread Financial — 1 operation(s) for financing dynamic disclosure.
  name: Bread Financial Financing Dynamic Disclosure API
  slug: bread-financial-financing-dynamic-disclosure-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Financing Payment Plan API from Bread Financial — 1 operation(s) for financing payment plan.
  name: Bread Financial Financing Payment Plan API
  slug: bread-financial-financing-payment-plan-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Payment Agreement API from Bread Financial — 1 operation(s) for payment agreement.
  name: Bread Financial Payment Agreement API
  slug: bread-financial-payment-agreement-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Payment Methods API from Bread Financial — 8 operation(s) for payment methods.
  name: Bread Financial Payment Methods API
  slug: bread-financial-payment-methods-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The PaymentProductEnrollments API from Bread Financial — 1 operation(s) for paymentproductenrollments.
  name: Bread Financial Payment Product Enrollments API
  slug: bread-financial-paymentproductenrollments-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Payments API from Bread Financial — 8 operation(s) for payments.
  name: Bread Financial Payments API
  slug: bread-financial-payments-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Refunds API from Bread Financial — 3 operation(s) for refunds.
  name: Bread Financial Refunds API
  slug: bread-financial-refunds-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Reporting API from Bread Financial — 7 operation(s) for reporting.
  name: Bread Financial Reporting API
  slug: bread-financial-reporting-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Service Account API from Bread Financial — 1 operation(s) for service account.
  name: Bread Financial Service Account API
  slug: bread-financial-service-account-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Servicing API from Bread Financial — 48 operation(s) for servicing.
  name: Bread Financial Servicing API
  slug: bread-financial-servicing-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: Managing webhook subscriptions
  name: Bread Financial Subscription Management API
  slug: bread-financial-subscription-management-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Tradein API from Bread Financial — 5 operation(s) for tradein.
  name: Bread Financial Tradein API
  slug: bread-financial-tradein-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Transaction API from Bread Financial — 15 operation(s) for transaction.
  name: Bread Financial Transaction API
  slug: bread-financial-transaction-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Virtual Card API from Bread Financial — 12 operation(s) for virtual card.
  name: Bread Financial Virtual Card API
  slug: bread-financial-virtual-card-api
- description: Browser-side JavaScript SDK that exposes the BreadPayments object for rendering the Bread modal, embedded placements, prequalification, and cart/checkout flows on merchant sites. Loaded from Bread CDN
  name: Bread JavaScript SDK
  slug: bread-javascript-sdk
- description: Official Bread Financial mobile SDK for iOS published as breadfinancial-brand-partners-ios on the bppub GitHub organization. Provides batch prescreen, unified prequalification, placement rendering, ap
  name: Bread Financial Brand Partners iOS SDK
  slug: bread-financial-brand-partners-ios-sdk
- description: Official Bread Financial mobile SDK for Android (Kotlin) published as breadfinancial-brand-partners-android on the bppub GitHub organization. Provides batch prescreen, unified prequalification, placem
  name: Bread Financial Brand Partners Android SDK
  slug: bread-financial-brand-partners-android-sdk
- description: Outbound webhook system for the BreadPay Platform that notifies merchant systems of transaction lifecycle events. Documented under the BreadPay developer site with setup, concepts, validation, and cli
  name: Bread Webhooks
  slug: bread-webhooks
- description: Manage Bread shopping carts that initiate the BNPL checkout flow.
  name: Alliance Data Systems (Bread Financial Holdings) Carts API
  slug: alliance-data-systems-carts-api
- description: Attach carrier and tracking-number information to a transaction.
  name: Alliance Data Systems (Bread Financial Holdings) Shipping API
  slug: alliance-data-systems-shipping-api
- description: Manage completed Bread Pay transactions.
  name: Alliance Data Systems (Bread Financial Holdings) Transactions API
  slug: alliance-data-systems-transactions-api
artifact_total: 43
asyncapis:
- description: ''
  name: Bread Financial Webhooks
  slug: bread-financial-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bread-financial/agentic-access/bread-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bread-financial-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/rules/bread-financial-rules.yml
  title: ''
  type: Spectral
  url: rules/bread-financial-rules.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/json-ld/bread-financial-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bread-financial-context.jsonld
- group: design
  href: https://artifacts.apis.io/bread-financial/vocabulary/bread-financial-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bread-financial-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/data-model/bread-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bread-financial-data-model.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/errors/bread-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bread-financial-problem-types.yml
- group: other
  href: https://artifacts.apis.io/bread-financial/hosts/bread-financial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bread-financial-hosts.yml
- group: other
  href: https://artifacts.apis.io/bread-financial/vendors/bread-financial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bread-financial-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mysavings.breadfinancial.com/login
- group: other
  href: https://artifacts.apis.io/bread-financial/capabilities/bread-financial-capability-edges.yml
  title: Bread Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/bread-financial-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-checkout-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-checkout-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-merchant-operations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-merchant-operations-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bread-financial/skills/bread-authorize-and-settle-a-transaction.md
  title: ''
  type: AgentSkill
  url: skills/bread-authorize-and-settle-a-transaction.md
- group: agent
  href: https://artifacts.apis.io/bread-financial/skills/bread-refund-or-cancel-a-transaction.md
  title: ''
  type: AgentSkill
  url: skills/bread-refund-or-cancel-a-transaction.md
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-servicing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-servicing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bread-financial/skills/bread-take-a-payment-on-a-payment-agreement.md
  title: ''
  type: AgentSkill
  url: skills/bread-take-a-payment-on-a-payment-agreement.md
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-buyer-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-buyer-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-foundations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-foundations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-webhook-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-webhook-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bread-financial/skills/bread-subscribe-to-webhooks.md
  title: ''
  type: AgentSkill
  url: skills/bread-subscribe-to-webhooks.md
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-program-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-program-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bread-financial/overlays/bread-tradein-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bread-tradein-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.breadfinancial.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform-docs.breadpayments.com/bread-developers/docs
- group: docs
  title: ''
  type: Documentation
  url: https://platform-docs.breadpayments.com/bread-developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://platform-docs.breadpayments.com/bread-developers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://platform-docs.breadpayments.com/bread-developers/docs/api-access
- group: operate
  title: ''
  type: Support
  url: https://platform-docs.breadpayments.com/bread-onboarding/docs/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bppub
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breadfinancial.com/en/privacy-policy.html
- group: build
  href: https://artifacts.apis.io/bread-financial/packages/bread-financial-packages.yml
  title: ''
  type: Packages
  url: packages/bread-financial-packages.yml
- group: build
  href: https://artifacts.apis.io/bread-financial/packages/bread-financial-packages.yml
  title: ''
  type: SDKs
  url: packages/bread-financial-packages.yml
- group: auth
  href: https://artifacts.apis.io/bread-financial/authentication/bread-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bread-financial-authentication.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/conventions/bread-financial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bread-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/conformance/bread-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bread-financial-conformance.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/lifecycle/bread-financial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bread-financial-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/bread-financial/sandbox/bread-financial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bread-financial-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/components/bread-financial-components.yml
  title: ''
  type: Components
  url: components/bread-financial-components.yml
- group: agent
  href: https://artifacts.apis.io/bread-financial/mcp/bread-financial-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bread-financial-mcp.yml
- group: design
  href: https://artifacts.apis.io/bread-financial/asyncapi/bread-financial-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bread-financial-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bread-financial/well-known/bread-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bread-financial-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bread-financial/security/bread-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bread-financial-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.breadfinancial.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform-docs.breadpayments.com/bread-developers
- group: company
  title: ''
  type: Blog
  url: https://newsroom.breadfinancial.com/rss.xml
created: '2026-07-17'
description: 'Bread Financial (formerly Alliance Data Systems) is a US consumer financial services company providing branded and co-brand credit cards, private-label and general-purpose lending, and point-of-sale buy-now-pay-later financing under the Bread Pay brand. Its developer surface, Bread Pay, exposes a REST API platform for merchants to embed installment and revolving financing into online and in-store checkout: the next-generation BreadPay Platform API (api.platform.breadpayments.com) manages buyers, merchant accounts, payment options, pricing, and the transaction lifecycle (authorize, capture, cancel, refund), secured with OAuth 2.0 client-credentials and JWT access tokens; a legacy Bread Classic Merchant API manages checkout carts and transactions; and browser (JavaScript) plus native iOS and Android SDKs render placements, prequalification (RTPS), and the Bread checkout modal on merchant storefronts. Bread also ships e-commerce platform plugins (Shopify, Magento 2, BigCommerce,
  WooCommerce, Miva, Volusion, Salesforce Commerce Cloud) and a partner sandbox. This profile was surfaced as a portfolio company of Bessemer Venture Partners.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bread-financial.png
jsonld:
- class_count: 41
  name: Bread Financial Context
  property_count: 77
  slug: bread-financial-context
layout: provider
modified: '2026-07-18'
name: Bread Financial
nav: Providers
network: true
overview: 'Bread Financial publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Application API, Foundations API, As Low As API, and 30 more. Tagged areas include Company, Fintech, Payments, Buy Now Pay Later, and Lending.


  The Bread Financial catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bread Financial''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, engineering blog, and 39 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Bread Financial API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 22
  slug: bread-financial-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 20.4
      score: 10.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.04
  coverage:
    artifact_dirs: 38
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 71.5
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 4.3
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/bread-financial/bread-financial-2026-07-25T203733.png
security:
- kind: authentication
  name: Bread Financial Authentication
  slug: bread-financial-authentication
  summary_line: oauth2/http/apiKey · 3 schemes
- kind: domain-security
  name: Bread Financial Domain Security
  slug: bread-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bread-authorize-and-settle-a-transaction
  slug: bread-authorize-and-settle-a-transaction
  url: https://artifacts.apis.io/bread-financial/skills/bread-authorize-and-settle-a-transaction.md
- name: bread-refund-or-cancel-a-transaction
  slug: bread-refund-or-cancel-a-transaction
  url: https://artifacts.apis.io/bread-financial/skills/bread-refund-or-cancel-a-transaction.md
- name: bread-subscribe-to-webhooks
  slug: bread-subscribe-to-webhooks
  url: https://artifacts.apis.io/bread-financial/skills/bread-subscribe-to-webhooks.md
- name: bread-take-a-payment-on-a-payment-agreement
  slug: bread-take-a-payment-on-a-payment-agreement
  url: https://artifacts.apis.io/bread-financial/skills/bread-take-a-payment-on-a-payment-agreement.md
slug: bread-financial
tags:
- Company
- Fintech
- Payments
- Buy Now Pay Later
- Lending
- Consumer Finance
- Point-of-Sale
- E-Commerce
- Financial Services
- Bread Pay
- Private Label Credit
- Co Brand Credit Cards
- Loyalty Programs
- Marketing
- Data Driven Marketing
- Savings
- Personal Loans
- Consumer Banking
- Retail Finance
- NYSE BFH
- Comenity Bank
- Rebrand
website: https://www.breadfinancial.com
---
