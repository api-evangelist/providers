---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: GoTo Group (Gojek + Tokopedia) Agentic Access
  operation_count: 13
  slug: goto-gojek-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- description: GoSend is Gojek's on-demand last-mile courier service. The GoSend API lets e-commerce platforms, marketplaces, and ERP systems book GoSend Instant and Same-Day deliveries, fetch quotes, track couriers
  name: GoSend Logistics API
  slug: gosend
- description: GoBiz is the merchant operating platform for restaurants and retailers selling through GoFood and Gojek's on-demand services. Partner POS / SaaS vendors integrate with GoBiz to manage menus, store ava
  name: GoBiz Merchant Platform
  slug: gobiz
- description: GoPay is GoTo Financial's e-money and digital wallet platform in Indonesia. Online and offline merchants integrate via partner payment service providers (e.g. Midtrans, Xendit, DOKU) to accept GoPay f
  name: GoPay Payments API
  slug: gopay
- description: Midtrans is GoTo Financial's payment service provider business in Indonesia. The Midtrans API offers full payment gateway coverage — credit/debit cards, bank transfer (Permata, Mandiri, BCA, BNI), e-w
  name: Midtrans Payment Gateway API
  slug: midtrans
- description: Moka is GoTo Financial's cloud POS for Indonesian SMBs, acquired in 2020. It exposes integration APIs and webhooks for inventory sync, sales reporting, employee management, and customer loyalty progra
  name: Moka POS Platform
  slug: moka-pos
- description: Following GoTo's 2024 divestment of Tokopedia's e-commerce operations to TikTok Shop, integrations for what was formerly the Tokopedia Open API and Mitra Tokopedia developer surface are now served via
  name: Tokopedia / TikTok Shop Open Platform
  slug: tokopedia-tiktok-shop
- baseURL: https://api.gojekapi.com
  baseurl_source: declared
  description: The Tokenization API from GoTo Group (Gojek + Tokopedia) — 3 operation(s) for tokenization.
  name: GoTo Group (Gojek + Tokopedia) Tokenization API
  slug: goto-gojek-tokenization-api
- baseURL: https://api.gojekapi.com
  baseurl_source: declared
  description: The Transactions API from GoTo Group (Gojek + Tokopedia) — 10 operation(s) for transactions.
  name: GoTo Group (Gojek + Tokopedia) Transactions API
  slug: goto-gojek-transactions-api
artifact_total: 25
collections:
- collection_type: open
  name: Midtrans Core API (GoTo Financial) Tokenization API
  slug: open-goto-gojek-tokenization-api
- collection_type: open
  name: Midtrans Core API (GoTo Financial) Tokenization Transactions API
  slug: open-goto-gojek-transactions-api
- collection_type: open
  name: Midtrans Core API (GoTo Financial)
  slug: open-goto-gojek
common:
- group: agent
  href: https://artifacts.apis.io/goto-gojek/mcp/goto-gojek-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goto-gojek-mcp.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.midtrans.com/docs/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.gotocompany.com/news
- group: design
  href: https://artifacts.apis.io/goto-gojek/rules/goto-gojek-rules.yml
  title: ''
  type: Spectral
  url: rules/goto-gojek-rules.yml
- group: design
  href: https://artifacts.apis.io/goto-gojek/json-ld/goto-gojek-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goto-gojek-context.jsonld
- group: design
  href: https://artifacts.apis.io/goto-gojek/vocabulary/goto-gojek-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goto-gojek-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/goto-gojek/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goto-gojek/data-model/goto-gojek-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goto-gojek-data-model.yml
- group: design
  href: https://artifacts.apis.io/goto-gojek/conventions/goto-gojek-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goto-gojek-conventions.yml
- group: design
  href: https://artifacts.apis.io/goto-gojek/conventions/goto-gojek-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goto-gojek-conventions.yml
- group: start
  href: https://artifacts.apis.io/goto-gojek/sandbox/goto-gojek-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/goto-gojek-sandbox.yml
- group: design
  href: https://artifacts.apis.io/goto-gojek/errors/goto-gojek-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goto-gojek-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goto-gojek/conformance/goto-gojek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goto-gojek-conformance.yml
- group: other
  href: https://artifacts.apis.io/goto-gojek/hosts/goto-gojek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goto-gojek-hosts.yml
- group: other
  href: https://artifacts.apis.io/goto-gojek/vendors/goto-gojek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goto-gojek-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gotocompany.com/terms-and-condition/privacy-notice
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.midtrans.com/docs/snap-preparation
- group: commercial
  href: https://artifacts.apis.io/goto-gojek/plans/goto-gojek-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goto-gojek-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goto-gojek/rate-limits/goto-gojek-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goto-gojek-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goto-gojek/finops/goto-gojek-finops.yml
  title: ''
  type: FinOps
  url: finops/goto-gojek-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gotocompany.com/news/press
- group: agent
  href: https://artifacts.apis.io/goto-gojek/agentic-access/goto-gojek-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goto-gojek-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/goto-gojek/security/goto-gojek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goto-gojek-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/goto-gojek/authentication/goto-gojek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goto-gojek-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gotocompany.com/
- group: company
  title: ''
  type: GojekWebsite
  url: https://www.gojek.com/
- group: company
  title: ''
  type: TokopediaWebsite
  url: https://www.tokopedia.com/
- group: other
  title: ''
  type: GoToFinancial
  url: https://www.gotofinancial.com/
- group: other
  title: ''
  type: GoSend
  url: https://www.gojek.com/en-id/gosend/
- group: other
  title: ''
  type: GoBiz
  url: https://gobiz.co.id/
- group: other
  title: ''
  type: GoPay
  url: https://gopay.co.id/
- group: other
  title: ''
  type: Midtrans
  url: https://midtrans.com/
- group: docs
  title: ''
  type: MidtransDocs
  url: https://docs.midtrans.com/
- group: other
  title: ''
  type: MokaPOS
  url: https://www.mokapos.com/
- group: company
  title: ''
  type: TikTokShopPartner
  url: https://partner.tiktokshop.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.gotocompany.com/investor-relations
- group: company
  title: ''
  type: Careers
  url: https://www.gotocompany.com/careers
- group: build
  title: ''
  type: GitHubGojek
  url: https://github.com/gojek
- group: build
  title: ''
  type: GitHubTokopedia
  url: https://github.com/tokopedia
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gotocompany/
created: '2026-05-23'
description: 'GoTo Group (PT GoTo Gojek Tokopedia Tbk) is Indonesia''s largest digital ecosystem, formed by the 2021 merger of ride-hailing / on-demand superapp Gojek and e-commerce marketplace Tokopedia. It operates three business pillars: On-Demand Services (Gojek — ride hailing GoRide / GoCar, food delivery GoFood, parcel delivery GoSend, logistics GoBox, courier GoSend), E-Commerce (Tokopedia marketplace and Mitra Tokopedia), and Financial Technology (GoTo Financial — GoPay, GoPayLater, GoInvestasi). In 2024 GoTo divested Tokopedia''s e-commerce operations to TikTok Shop / ByteDance, retaining a 25% stake in the combined Tokopedia–TikTok Shop entity; the developer.tokopedia.com portal now redirects to TikTok Shop''s partner platform. GoTo continues to operate Gojek and GoTo Financial directly. There is no single GoTo group-wide developer portal — partner integrations happen at the product level (Gojek partner programs, GoPay PSP integrations, TikTok Shop Open Platform for the former
  Tokopedia surface).'
finops:
- has_sources: false
  method: generated
  name: GoTo Group (Gojek + Tokopedia) Finops
  primary_unit: ''
  service_category: API
  slug: goto-gojek-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goto-gojek.png
json_schemas:
- name: ChargeRequest
  property_count: 12
  slug: goto-gojek-charge-request
- name: ChargeResponse
  property_count: 12
  slug: goto-gojek-charge-response
- name: RefundRequest
  property_count: 3
  slug: goto-gojek-refund-request
- name: TransactionStatus
  property_count: 11
  slug: goto-gojek-transaction-status
jsonld:
- class_count: 4
  name: Goto Gojek Context
  property_count: 27
  slug: goto-gojek-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.midtrans.com requiring an API key.
  name: GoTo Group (Gojek + Tokopedia) MCP Server
  slug: goto-gojek-mcp-yml
modified: '2026-10-06'
name: GoTo Group (Gojek + Tokopedia)
nav: Providers
network: true
overview: 'GoTo Group (Gojek + Tokopedia) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Tokenization API, Transactions API, and 6 more. Tagged areas include Super App, Ride Hailing, Food Delivery, Last Mile Delivery, and E-Commerce.


  The GoTo Group (Gojek + Tokopedia) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoTo Group (Gojek + Tokopedia)''s developer surface includes pricing, sandbox, getting-started guide, engineering blog, authentication, and 35 more developer resources.'
plans:
- name: GoTo Group (Gojek + Tokopedia) Plans Pricing
  plan_count: 1
  slug: goto-gojek-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: GoTo Group (Gojek + Tokopedia) Rate Limits
  slug: goto-gojek-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: GoTo Group (Gojek + Tokopedia) API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: goto-gojek-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 19.5
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.78
  coverage:
    artifact_dirs: 29
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 61.3
    developer_ergonomics: 43.6
    discoverability: 70.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goto-gojek/goto-gojek-2026-06-20T182257.png
security:
- kind: authentication
  name: GoTo Group (Gojek + Tokopedia) Authentication
  slug: goto-gojek-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GoTo Group (Gojek + Tokopedia) Domain Security
  slug: goto-gojek-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: goto-gojek-process-transaction
  slug: goto-gojek-process-transaction
  url: https://artifacts.apis.io/goto-gojek/skills/goto-gojek-process-transaction.md
slug: goto-gojek
tags:
- Super App
- Ride Hailing
- Food Delivery
- Last Mile Delivery
- E-Commerce
- Digital Payments
- Indonesia
- Southeast Asia
- Gojek
- Tokopedia
- Consumer
- On-Demand
- Fintech
- Digital Wallet
- Logistics
- Marketplace
website: https://www.gotocompany.com/
---
