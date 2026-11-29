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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.scalapay.com
  baseurl_source: declared
  description: The Instore API from Scalapay — 6 operation(s) for instore.
  name: Scalapay Instore API
  slug: scalapay-instore-api
- baseURL: https://api.scalapay.com
  baseurl_source: declared
  description: The Orders API from Scalapay — 8 operation(s) for orders.
  name: Scalapay Orders API
  slug: scalapay-orders-api
- baseURL: https://api.scalapay.com
  baseurl_source: declared
  description: The Reporting API from Scalapay — 6 operation(s) for reporting.
  name: Scalapay Reporting API
  slug: scalapay-reporting-api
artifact_total: 17
asyncapis:
- description: ''
  name: Scalapay Webhooks
  slug: scalapay-webhooks
collections:
- collection_type: open
  name: Scalapay Instore API
  slug: open-scalapay-instore-api
- collection_type: open
  name: Scalapay Orders API
  slug: open-scalapay-orders-api
- collection_type: open
  name: Scalapay Reporting API
  slug: open-scalapay-reporting-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://universe.development.scalapay.com/pricing-table-shortcode/
- group: commercial
  href: https://artifacts.apis.io/scalapay/plans/scalapay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalapay-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/scalapay/capabilities/scalapay-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/scalapay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scalapay/mcp/scalapay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/scalapay-mcp.yml
- group: other
  href: https://artifacts.apis.io/scalapay/overlays/scalapay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scalapay-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.scalapay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.scalapay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.scalapay.com/docs/get-started-with-scalapay
- group: docs
  title: ''
  type: APIReference
  url: https://developers.scalapay.com/reference/api-architecture
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.scalapay.com/docs/get-started-with-scalapay
- group: operate
  title: ''
  type: Support
  url: https://help.scalapay.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://merchant-help.scalapay.com/
- group: start
  title: ''
  type: SignUp
  url: https://portal.scalapay.com/signup
- group: start
  title: ''
  type: Login
  url: https://partner.scalapay.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scalapay.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scalapay.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.scalapay.com/legals
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scalapay.com/
- group: build
  title: ''
  type: SourceCode
  url: https://bitbucket.org/scalapay
- group: auth
  href: https://artifacts.apis.io/scalapay/authentication/scalapay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalapay-authentication.yml
- group: design
  href: https://artifacts.apis.io/scalapay/conventions/scalapay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scalapay-conventions.yml
- group: design
  href: https://artifacts.apis.io/scalapay/conventions/scalapay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scalapay-conventions.yml
- group: build
  href: https://artifacts.apis.io/scalapay/packages/scalapay-packages.yml
  title: ''
  type: Packages
  url: packages/scalapay-packages.yml
- group: build
  href: https://artifacts.apis.io/scalapay/packages/scalapay-packages.yml
  title: ''
  type: SDKs
  url: packages/scalapay-packages.yml
- group: start
  href: https://artifacts.apis.io/scalapay/sandbox/scalapay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/scalapay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/scalapay/components/scalapay-components.yml
  title: ''
  type: Components
  url: components/scalapay-components.yml
- group: design
  href: https://artifacts.apis.io/scalapay/errors/scalapay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scalapay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scalapay/errors/scalapay-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/scalapay-error-codes.yml
- group: design
  href: https://artifacts.apis.io/scalapay/lifecycle/scalapay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scalapay-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/scalapay/changelog/scalapay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scalapay-changelog.yml
- group: design
  href: https://artifacts.apis.io/scalapay/conformance/scalapay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scalapay-conformance.yml
- group: design
  href: https://artifacts.apis.io/scalapay/data-model/scalapay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scalapay-data-model.yml
- group: design
  href: https://artifacts.apis.io/scalapay/asyncapi/scalapay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scalapay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/scalapay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/scalapay/llms/scalapay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalapay-llms.txt
- group: auth
  href: https://artifacts.apis.io/scalapay/security/scalapay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalapay-domain-security.yml
created: '2026-08-02'
description: 'Scalapay is an Italian buy-now-pay-later (BNPL) payment provider that lets shoppers split a purchase into instalments — pay in 3, pay in 4, or pay later — while the merchant is settled by Scalapay. Its REST API is a compact, order-centric surface: create an instalment order, redirect the shopper to Scalapay Checkout, then capture, delay, void or refund against the order token, with a parallel in-store and offline pay-by-link family authenticated by a device-scoped key, plus reporting endpoints for reconciling orders, refunds, payouts and disputes against Scalapay''s bank transfers. Merchants integrate through a CDN-loaded web component (the Scalapay Suite Widget) on the product, cart and checkout pages, or through prebuilt modules for Magento, WooCommerce, PrestaShop, Shopify, Shopware, BigCommerce, VTEX, Salesforce and others. Scalapay operates in EUR across 14 authorised European territories.'
finops:
- has_sources: true
  method: derived
  name: Scalapay Finops
  primary_unit: subscription
  service_category: ''
  slug: scalapay-finops
  template: false
image: https://cdn.prod.website-files.com/614b9948e0cc06785c60efe7/67c9cc48ae95dd9c93be62c3_favicon-256.png
layout: provider
modified: '2026-08-02'
name: Scalapay
nav: Providers
network: true
overview: 'Scalapay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Instore API, Orders API, and Reporting API. Tagged areas include Payments, Buy Now Pay Later, Instalments, E-Commerce, and Checkout.


  The Scalapay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Scalapay''s developer surface includes pricing, documentation, API reference, getting-started guide, support, signup flow, authentication, and 29 more developer resources.'
plans:
- name: Scalapay Plans Pricing
  plan_count: 3
  slug: scalapay-plans-pricing
- name: Scalapay Price Estimates
  plan_count: 0
  slug: scalapay-price-estimates
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Scalapay API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 4
    warn: 3
  slug: scalapay-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.16
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 62.5
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 54.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scalapay/scalapay-2026-08-17T081726.png
security:
- kind: authentication
  name: Scalapay Authentication
  slug: scalapay-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Scalapay Domain Security
  slug: scalapay-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 4
skills:
- name: Create and capture a Scalapay order
  slug: scalapay-create-and-capture-order
- name: Run a Scalapay delayed-capture order
  slug: scalapay-delayed-capture
- name: Take a Scalapay in-store or pay-by-link order
  slug: scalapay-instore-and-pay-by-link
- name: Refund a Scalapay order and reconcile the payout
  slug: scalapay-refund-and-reconcile
slug: scalapay
tags:
- Payments
- Buy Now Pay Later
- Instalments
- E-Commerce
- Checkout
- Financial Services
- Point-of-Sale
- Reconciliation
- Europe
- Company
website: https://www.scalapay.com/
---
