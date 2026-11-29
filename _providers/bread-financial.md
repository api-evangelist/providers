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
    agent_skills: unknown
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-11-28'
api_count: 9
apis:
- description: Next-generation Bread Pay REST API for managing buyers, merchant accounts, personalized payment options and pricing, and the merchant transaction lifecycle (authorize, capture, cancel, refund). Secure
  name: BreadPay Platform API
  slug: breadpay-platform-api
- description: The Bread Pay API enables merchants to integrate installment financing options into online and in-store checkout flows. Supports creating financing applications, retrieving loan statuses, managing tra
  name: Bread Pay API
  slug: bread-pay-api
- description: SplitPay is a short-term financing alternative for retail merchants, enabling customers to split purchases into manageable payments and helping retailers attract price-sensitive customers while increa
  name: Bread SplitPay API
  slug: split-pay-api
- baseURL: https://api.platform.breadpayments.com/api
  baseurl_source: declared
  description: The Application API from Bread Financial — 5 operation(s) for application.
  name: Bread Financial Application API
  slug: bread-financial-application-api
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
artifact_total: 34
asyncapis:
- description: ''
  name: Bread Financial Webhooks
  slug: bread-financial-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bread-financial/capabilities/bread-financial-capability-edges.yml
  title: ''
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
- group: agent
  href: https://artifacts.apis.io/bread-financial/llms/bread-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bread-financial-llms.txt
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getbread
- group: docs
  title: ''
  type: Documentation
  url: https://developers.breadfinancial.com/
created: '2026-07-17'
description: 'Bread Financial (formerly Alliance Data Systems) is a US consumer financial services company providing branded and co-brand credit cards, private-label and general-purpose lending, and point-of-sale buy-now-pay-later financing under the Bread Pay brand. Its developer surface, Bread Pay, exposes a REST API platform for merchants to embed installment and revolving financing into online and in-store checkout: the next-generation BreadPay Platform API (api.platform.breadpayments.com) manages buyers, merchant accounts, payment options, pricing, and the transaction lifecycle (authorize, capture, cancel, refund), secured with OAuth 2.0 client-credentials and JWT access tokens; a legacy Bread Classic Merchant API manages checkout carts and transactions; and browser (JavaScript) plus native iOS and Android SDKs render placements, prequalification (RTPS), and the Bread checkout modal on merchant storefronts. Bread also ships e-commerce platform plugins (Shopify, Magento 2, BigCommerce,
  WooCommerce, Miva, Volusion, Salesforce Commerce Cloud) and a partner sandbox. This profile was surfaced as a portfolio company of Bessemer Venture Partners.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bread-financial.png
layout: provider
modified: '2026-07-18'
name: Bread Financial
nav: Providers
network: true
overview: 'Bread Financial publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Application API, As Low As API, Auth API, and 23 more. Tagged areas include Company, Fintech, Payments, Buy Now Pay Later, and Lending.


  The Bread Financial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bread Financial''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, and 31 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Bread Financial API Rules
  rule_count: 60
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 21
  slug: bread-financial-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.1
  coverage:
    artifact_dirs: 27
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 59.8
    developer_ergonomics: 75.5
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 44.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 38.9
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
- name: bread-refund-or-cancel-a-transaction
  slug: bread-refund-or-cancel-a-transaction
- name: bread-subscribe-to-webhooks
  slug: bread-subscribe-to-webhooks
- name: bread-take-a-payment-on-a-payment-agreement
  slug: bread-take-a-payment-on-a-payment-agreement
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
website: https://www.breadfinancial.com
---
