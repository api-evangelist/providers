---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-11-28'
api_count: 6
apis:
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The CarrierInvoiceSetting API from MyCarrier — 5 operation(s) for carrierinvoicesetting.
  name: MyCarrier Carrier Invoice Setting API
  slug: mycarrier-carrierinvoicesetting-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The CustomerInvoiceSetting API from MyCarrier — 6 operation(s) for customerinvoicesetting.
  name: MyCarrier Customer Invoice Setting API
  slug: mycarrier-customerinvoicesetting-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Dispatch API from MyCarrier — 1 operation(s) for dispatch.
  name: MyCarrier Dispatch API
  slug: mycarrier-dispatch-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Dispute API from MyCarrier — 6 operation(s) for dispute.
  name: MyCarrier Dispute API
  slug: mycarrier-dispute-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Download API from MyCarrier — 1 operation(s) for download.
  name: MyCarrier Download API
  slug: mycarrier-download-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Export API from MyCarrier — 6 operation(s) for export.
  name: MyCarrier Export API
  slug: mycarrier-export-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The FreightAssist API from MyCarrier — 2 operation(s) for freightassist.
  name: MyCarrier Freight Assist API
  slug: mycarrier-freightassist-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The FreightAudit API from MyCarrier — 11 operation(s) for freightaudit.
  name: MyCarrier Freight Audit API
  slug: mycarrier-freightaudit-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Import API from MyCarrier — 2 operation(s) for import.
  name: MyCarrier Import API
  slug: mycarrier-import-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Integrations API from MyCarrier — 5 operation(s) for integrations.
  name: MyCarrier Integrations API
  slug: mycarrier-integrations-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Invoice API from MyCarrier — 3 operation(s) for invoice.
  name: MyCarrier Invoice API
  slug: mycarrier-invoice-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Invoice Management API from MyCarrier — 4 operation(s) for invoice management.
  name: MyCarrier Invoice Management API
  slug: mycarrier-invoice-management-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The InvoiceAnalytics API from MyCarrier — 5 operation(s) for invoiceanalytics.
  name: MyCarrier Invoice Analytics API
  slug: mycarrier-invoiceanalytics-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The InvoiceOverviewV3 API from MyCarrier — 3 operation(s) for invoiceoverviewv3.
  name: MyCarrier Invoice Overview V3 API
  slug: mycarrier-invoiceoverviewv3-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The InvoiceV3 API from MyCarrier — 4 operation(s) for invoicev3.
  name: MyCarrier Invoice V3 API
  slug: mycarrier-invoicev3-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Notes API from MyCarrier — 2 operation(s) for notes.
  name: MyCarrier Notes API
  slug: mycarrier-notes-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Notes Management API from MyCarrier — 2 operation(s) for notes management.
  name: MyCarrier Notes Management API
  slug: mycarrier-notes-management-api
- baseURL: https://order-public-api.api.mycarriertms.com
  baseurl_source: contract
  description: The Orders API from MyCarrier — 5 operation(s) for orders.
  name: MyCarrier Orders API
  slug: mycarrier-orders-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Payment API from MyCarrier — 5 operation(s) for payment.
  name: MyCarrier Payment API
  slug: mycarrier-payment-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Payment Management API from MyCarrier — 2 operation(s) for payment management.
  name: MyCarrier Payment Management API
  slug: mycarrier-payment-management-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The PaymentV3 API from MyCarrier — 1 operation(s) for paymentv3.
  name: MyCarrier Payment V3 API
  slug: mycarrier-paymentv3-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Rating API from MyCarrier — 2 operation(s) for rating.
  name: MyCarrier Rating API
  slug: mycarrier-rating-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Routing Guide API from MyCarrier — 7 operation(s) for routing guide.
  name: MyCarrier Routing Guide API
  slug: mycarrier-routing-guide-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Shipments API from MyCarrier — 5 operation(s) for shipments.
  name: MyCarrier Shipments API
  slug: mycarrier-shipments-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The ShippingLocations API from MyCarrier — 2 operation(s) for shippinglocations.
  name: MyCarrier Shipping Locations API
  slug: mycarrier-shippinglocations-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Tags API from MyCarrier — 3 operation(s) for tags.
  name: MyCarrier Tags API
  slug: mycarrier-tags-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The UserInvoiceSettingV3 API from MyCarrier — 2 operation(s) for userinvoicesettingv3.
  name: MyCarrier User Invoice Setting V3 API
  slug: mycarrier-userinvoicesettingv3-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The View Invoices API from MyCarrier — 2 operation(s) for view invoices.
  name: MyCarrier View Invoices API
  slug: mycarrier-view-invoices-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The View Notes API from MyCarrier — 1 operation(s) for view notes.
  name: MyCarrier View Notes API
  slug: mycarrier-view-notes-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Webhook API from MyCarrier — 5 operation(s) for webhook.
  name: MyCarrier Webhook API
  slug: mycarrier-webhook-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The WebhookHttpHeader API from MyCarrier — 2 operation(s) for webhookhttpheader.
  name: MyCarrier Webhook HTTP Header API
  slug: mycarrier-webhookhttpheader-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The WebhookType API from MyCarrier — 2 operation(s) for webhooktype.
  name: MyCarrier Webhook Type API
  slug: mycarrier-webhooktype-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Bulk Import API from MyCarrier — 4 operation(s) for bulk import.
  name: MyCarrier Bulk Import API
  slug: mycarrier-bulk-import-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Shipment details API from MyCarrier — 1 operation(s) for shipment details.
  name: MyCarrier Shipment details API
  slug: mycarrier-shipment-details-api
artifact_total: 47
asyncapis:
- description: ''
  name: Mycarrier Events Webhooks
  slug: mycarrier-events-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://go.mycarrier.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/mycarrier/capabilities/mycarrier-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mycarrier-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/overlays/mycarrier-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mycarrier-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mycarrier/overlays/mycarrier-order-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mycarrier-order-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mycarrier/overlays/mycarrier-freightaudit-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mycarrier-freightaudit-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://go.mycarrier.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mycarrier.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mycarrier.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.mycarrier.io/reference/getrates-1
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mycarrier.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/mycarrier/authentication/mycarrier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mycarrier-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://help-center.mycarriertms.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help-center.mycarriertms.com/en/
- group: company
  title: ''
  type: Blog
  url: https://go.mycarrier.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://go.mycarrier.io/plans-and-pricing
- group: start
  title: ''
  type: SignUp
  url: https://go.mycarrier.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://login.mycarriertms.com/a/b38da2f/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://go.mycarrier.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go.mycarrier.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mycarriertms.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mycarrier.io/
- group: auth
  href: https://artifacts.apis.io/mycarrier/security/mycarrier-trust-center.yml
  title: ''
  type: Compliance
  url: security/mycarrier-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/mycarrier/llms/mycarrier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mycarrier-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mycarrier/plans/mycarrier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mycarrier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mycarrier/rate-limits/mycarrier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mycarrier-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/errors/mycarrier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mycarrier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/lifecycle/mycarrier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mycarrier-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/conventions/mycarrier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mycarrier-conventions.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/conventions/mycarrier-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mycarrier-conventions.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/conformance/mycarrier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mycarrier-conformance.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/data-model/mycarrier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mycarrier-data-model.yml
- group: start
  href: https://artifacts.apis.io/mycarrier/sandbox/mycarrier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mycarrier-sandbox.yml
- group: build
  href: https://artifacts.apis.io/mycarrier/packages/mycarrier-packages.yml
  title: ''
  type: Packages
  url: packages/mycarrier-packages.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/asyncapi/mycarrier-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mycarrier-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mycarrier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/mycarrier/security/mycarrier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mycarrier-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mycarrier/terms/mycarrier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mycarrier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/privacy/mycarrier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mycarrier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/compliance/mycarrier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mycarrier-compliance.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/eligibility/mycarrier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mycarrier-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mycarrier/data-license/mycarrier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mycarrier-data-license.yml
created: '2026-08-26'
description: MyCarrier is a transportation management system (TMS) for less-than-truckload (LTL) and full-truckload freight, founded in 2018 by Michael Bookout and Chris Scheid. The platform lets shippers quote, book, dispatch, track, audit and pay freight from a single connected workspace using direct carrier rates rather than broker markups, and connects to more than a dozen national LTL carriers. MyCarrier publishes a public REST API on developer.mycarrier.io covering order creation and management, rate quoting and dispatch, routing-guide rules, shipping locations, shipment detail retrieval, and a FreightAudit / invoice surface for freight bill audit, disputes, notes and payments. It also publishes a webhook catalog for shipment and invoice lifecycle events.
finops:
- has_sources: true
  method: derived
  name: MyCarrier Finops
  primary_unit: user
  service_category: ''
  slug: mycarrier-finops
  template: false
image: https://apporderprocessprodsa.blob.core.windows.net/$web/images/tms-logo.svg
layout: provider
modified: '2026-10-06'
name: MyCarrier
nav: Providers
network: true
overview: 'MyCarrier publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Carrier Invoice Setting API, Customer Invoice Setting API, Dispatch API, and 31 more. Tagged areas include Company, Logistics, Transportation, Freight, and Shipping.


  The MyCarrier catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MyCarrier''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: MyCarrier Plans Pricing
  plan_count: 11
  slug: mycarrier-plans-pricing
- name: MyCarrier Price Estimates
  plan_count: 0
  slug: mycarrier-price-estimates
random_paper: 12
rate_limits:
- limit_count: 0
  name: MyCarrier Rate Limits
  slug: mycarrier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: MyCarrier API Rules
  rule_count: 48
  severity_counts:
    error: 33
    hint: 0
    info: 8
    warn: 7
  slug: mycarrier-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.7
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 58.7
    developer_ergonomics: 66.1
    discoverability: 78.6
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.8
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mycarrier/mycarrier-2026-09-02T150703.png
security:
- kind: authentication
  name: MyCarrier Authentication
  slug: mycarrier-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: MyCarrier Domain Security
  slug: mycarrier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MyCarrier Vulnerability Disclosure
  slug: mycarrier-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: MyCarrier Trust Center
  slug: mycarrier-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: mycarrier-order-integration
  slug: mycarrier-order-integration
- name: mycarrier-quote-and-dispatch
  slug: mycarrier-quote-and-dispatch
- name: mycarrier-routing-guide
  slug: mycarrier-routing-guide
slug: mycarrier
tags:
- Company
- Logistics
- Transportation
- Freight
- Shipping
- LTL
- Supply Chain
- Transportation Management
- Freight Audit
- Invoicing
website: https://go.mycarrier.io/
---
