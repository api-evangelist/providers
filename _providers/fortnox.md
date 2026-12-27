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
  band: agent-aware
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
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Fortnox Agentic Access
  operation_count: 42
  slug: fortnox-agentic-access
  summary_line: 42 operations · 21 acting
api_count: 1
apis:
- baseURL: wss://ws.fortnox.se/topics-v1
  baseurl_source: declared
  description: Duplex WebSocket stream at wss://ws.fortnox.se/topics-v1 that pushes minimal change-notification events across domains (invoices, supplier-invoices, customers, articles, orders, offers, vouchers, proj
  name: Fortnox Topics WebSocket API
  slug: fortnox-topics-websocket-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Chart of accounts.
  name: Fortnox Accounts API
  slug: fortnox-accounts-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Article (product/service) register.
  name: Fortnox Articles API
  slug: fortnox-articles-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Customer register.
  name: Fortnox Customers API
  slug: fortnox-customers-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Financial (accounting) years.
  name: Fortnox Financial Years API
  slug: fortnox-financial-years-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Accounts-receivable customer invoices.
  name: Fortnox Invoices API
  slug: fortnox-invoices-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Offers (quotations).
  name: Fortnox Offers API
  slug: fortnox-offers-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Sales orders.
  name: Fortnox Orders API
  slug: fortnox-orders-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Projects for tagging and reporting.
  name: Fortnox Projects API
  slug: fortnox-projects-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Inbound accounts-payable supplier invoices.
  name: Fortnox Supplier Invoices API
  slug: fortnox-supplier-invoices-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Supplier register.
  name: Fortnox Suppliers API
  slug: fortnox-suppliers-api
- baseURL: https://api.fortnox.se/3
  baseurl_source: declared
  description: Accounting vouchers (journal entries).
  name: Fortnox Vouchers API
  slug: fortnox-vouchers-api
artifact_total: 54
asyncapis:
- description: AsyncAPI 2.6 description of Fortnox's **real duplex WebSocket API** at `wss://ws.fortnox.se/topics-v1` (the "Topics" service). Unlike the REST API at https://api.fortnox.se/3/, this is a genuine WebSo
  name: Fortnox Topics WebSocket API
  slug: fortnox-asyncapi
collections:
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts API
  slug: open-fortnox-accounts-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Articles API
  slug: open-fortnox-articles-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Customers API
  slug: open-fortnox-customers-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Financial Years API
  slug: open-fortnox-financial-years-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Invoices API
  slug: open-fortnox-invoices-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Offers API
  slug: open-fortnox-offers-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Orders API
  slug: open-fortnox-orders-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Projects API
  slug: open-fortnox-projects-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Supplier Invoices API
  slug: open-fortnox-supplier-invoices-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Suppliers API
  slug: open-fortnox-suppliers-api
- collection_type: open
  name: Fortnox REST API (Representative Subset) Accounts Vouchers API
  slug: open-fortnox-vouchers-api
- collection_type: open
  name: Fortnox REST API
  slug: open-fortnox
common:
- group: design
  href: https://artifacts.apis.io/fortnox/rules/fortnox-rules.yml
  title: ''
  type: Spectral
  url: rules/fortnox-rules.yml
- group: design
  href: https://artifacts.apis.io/fortnox/rules/fortnox-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fortnox-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fortnox/json-ld/fortnox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fortnox-context.jsonld
- group: design
  href: https://artifacts.apis.io/fortnox/vocabulary/fortnox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fortnox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fortnox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fortnox/data-model/fortnox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fortnox-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fortnox.se/om-fortnox/integritet-och-sakerhet/
- group: design
  href: https://artifacts.apis.io/fortnox/errors/fortnox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fortnox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fortnox/conformance/fortnox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortnox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fortnox/llms/fortnox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortnox-llms.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-support-security.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-security.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-fortnox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-fortnox-security.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-buy-guide-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-buy-guide-security.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-apps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-apps-security.txt
- group: auth
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortnox-api-security.txt
- group: agent
  href: https://artifacts.apis.io/fortnox/well-known/fortnox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortnox-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortnox/hosts/fortnox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortnox-hosts.yml
- group: build
  href: https://artifacts.apis.io/fortnox/integrations/fortnox-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fortnox-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/fortnox/packages/fortnox-packages.yml
  title: ''
  type: SDKs
  url: packages/fortnox-packages.yml
- group: build
  href: https://artifacts.apis.io/fortnox/packages/fortnox-packages.yml
  title: ''
  type: Packages
  url: packages/fortnox-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.fortnox.se/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortnox.se/
- group: start
  title: ''
  type: SignUp
  url: https://apps.fortnox.se/integration-developer/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fortnox.se/developer/guides-and-good-to-know/pricing-models
- group: docs
  title: ''
  type: APIReference
  url: https://apps.fortnox.se/apidocs
- group: auth
  href: https://artifacts.apis.io/fortnox/security/fortnox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortnox-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/fortnox/capabilities/fortnox-capability-edges.yml
  title: Fortnox Business Capability Map
  type: CapabilityMap
  url: capabilities/fortnox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fortnox/agentic-access/fortnox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fortnox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fortnox/security/fortnox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortnox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fortnox/authentication/fortnox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortnox-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortnox.se
- group: docs
  title: ''
  type: Documentation
  url: https://www.fortnox.se/developer
- group: commercial
  href: https://artifacts.apis.io/fortnox/plans/fortnox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fortnox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fortnox/rate-limits/fortnox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fortnox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fortnox/finops/fortnox-finops.yml
  title: ''
  type: FinOps
  url: finops/fortnox-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fortnox.se/developer/blog
created: '2026-07-12'
description: Fortnox is a Swedish cloud‑based accounting, ERP and business‑administration platform serving small and medium‑sized enterprises as well as accounting bureaus. It offers a comprehensive REST API (https://api.fortnox.se/3/) that enables programmatic management of invoices, customers, articles, orders, offers, vouchers, accounts, suppliers, supplier invoices, projects and financial years, secured with OAuth2 Authorization Code Flow. In addition, Fortnox provides a duplex WebSocket event stream (wss://ws.fortnox.se/topics-v1) delivering real‑time change notifications, allowing integrations to react instantly without polling.
finops:
- has_sources: true
  method: generated
  name: Fortnox Finops
  primary_unit: ''
  service_category: Business Applications
  slug: fortnox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fortnox.png
json_schemas:
- name: Account
  property_count: 6
  slug: fortnox-account
- name: Article
  property_count: 9
  slug: fortnox-article
- name: Customer
  property_count: 11
  slug: fortnox-customer
- name: FinancialYear
  property_count: 5
  slug: fortnox-financial-year
- name: InvoiceListItem
  property_count: 7
  slug: fortnox-invoice-list-item
- name: Invoice
  property_count: 11
  slug: fortnox-invoice
- name: MetaInformation
  property_count: 3
  slug: fortnox-meta-information
- name: OfferListItem
  property_count: 5
  slug: fortnox-offer-list-item
- name: Offer
  property_count: 8
  slug: fortnox-offer
- name: OrderListItem
  property_count: 5
  slug: fortnox-order-list-item
- name: Order
  property_count: 8
  slug: fortnox-order
- name: Project
  property_count: 6
  slug: fortnox-project
- name: SupplierInvoice
  property_count: 9
  slug: fortnox-supplier-invoice
- name: Supplier
  property_count: 12
  slug: fortnox-supplier
- name: Voucher
  property_count: 6
  slug: fortnox-voucher
jsonld:
- class_count: 18
  name: Fortnox Context
  property_count: 65
  slug: fortnox-context
layout: provider
modified: '2026-07-12'
name: Fortnox
nav: Providers
network: true
overview: 'Fortnox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Topics WebSocket API, Accounts API, Articles API, and 9 more. Tagged areas include Accounting, ERP, Invoicing, Bookkeeping, and Sweden.


  The Fortnox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Fortnox''s developer surface includes support, signup flow, pricing, API reference, authentication, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: Fortnox Plans Pricing
  plan_count: 6
  slug: fortnox-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Fortnox Rate Limits
  slug: fortnox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Fortnox — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: fortnox-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Fortnox API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 3
  slug: fortnox-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.89
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 37.8
    discoverability: 83.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 44.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fortnox/fortnox-2026-07-25T215012.png
security:
- kind: authentication
  name: Fortnox Authentication
  slug: fortnox-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Fortnox Domain Security
  slug: fortnox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fortnox Vulnerability Disclosure
  slug: fortnox-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
skill_count: 4
skills:
- name: fortnox-create-and-retrieve-account
  slug: fortnox-create-and-retrieve-account
  url: https://artifacts.apis.io/fortnox/skills/fortnox-create-and-retrieve-account.md
- name: fortnox-create-and-retrieve-order
  slug: fortnox-create-and-retrieve-order
  url: https://artifacts.apis.io/fortnox/skills/fortnox-create-and-retrieve-order.md
- name: fortnox-create-and-retrieve-voucher
  slug: fortnox-create-and-retrieve-voucher
  url: https://artifacts.apis.io/fortnox/skills/fortnox-create-and-retrieve-voucher.md
- name: fortnox-invoice-create-and-retrieve
  slug: fortnox-invoice-create-and-retrieve
  url: https://artifacts.apis.io/fortnox/skills/fortnox-invoice-create-and-retrieve.md
slug: fortnox
tags:
- Accounting
- ERP
- Invoicing
- Bookkeeping
- Sweden
- Nordic
- Finance
- Vouchers
- Customers
- Software-as-a-Service
- Real-Time
website: https://www.fortnox.se
---
