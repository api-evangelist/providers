---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: partial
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Shell Agentic Access
  operation_count: 28
  slug: shell-agentic-access
  summary_line: 28 operations · 9 acting
api_count: 3
apis:
- description: The Shell Aviation Fuel Reseller API enables aviation fuel resellers and operators to manage fuel procurement, pricing queries, order placement, and delivery logistics for Shell Aviation fuel products
  name: Shell Aviation Fuel Reseller API
  slug: aviation-fuel-reseller
- baseURL: https://api.shell.com/mobility/v2
  baseurl_source: spec
  description: Manage B2B fuel cards
  name: Shell Cards API
  slug: shell-cards-api
- baseURL: https://api.shell.com/loyalty/v1
  baseurl_source: spec
  description: Browse loyalty rewards catalogue
  name: Shell Catalogue API
  slug: shell-catalogue-api
- baseURL: https://api.shell.com/mobility/v2
  baseurl_source: spec
  description: Manage fuel card invoices
  name: Shell Invoices API
  slug: shell-invoices-api
- baseURL: https://api.shell.com/mobility/v2
  baseurl_source: spec
  description: Manage card spending limits and restrictions
  name: Shell Limits API
  slug: shell-limits-api
- baseURL: https://api.shell.com/loyalty/v1
  baseurl_source: spec
  description: Manage loyalty offers
  name: Shell Offers API
  slug: shell-offers-api
- baseURL: https://api.shell.com/lubricants/v1
  baseurl_source: spec
  description: Manage lubricants orders
  name: Shell Orders API
  slug: shell-orders-api
- baseURL: https://api.shell.com/loyalty/v1
  baseurl_source: spec
  description: Query and manage loyalty points
  name: Shell Points API
  slug: shell-points-api
- baseURL: https://api.shell.com/lubricants/v1
  baseurl_source: spec
  description: Browse lubricants product catalogue
  name: Shell Products API
  slug: shell-products-api
- baseURL: https://api.shell.com/mobility/v2
  baseurl_source: spec
  description: Query Shell fuel and EV charging sites
  name: Shell Sites API
  slug: shell-sites-api
- baseURL: https://api.shell.com/loyalty/v1
  baseurl_source: declared
  description: Manage loyalty accounts
  name: Shell Accounts API
  slug: shell-accounts-api
- baseURL: https://api.shell.com/mobility/v2
  baseurl_source: declared
  description: Retrieve fuel card transaction data
  name: Shell Transactions API
  slug: shell-transactions-api
artifact_total: 89
collections:
- collection_type: postman
  name: Shell B2B Mobility Accounts API
  slug: postman-shell-accounts-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Cards API
  slug: postman-shell-cards-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Catalogue API
  slug: postman-shell-catalogue-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Invoices API
  slug: postman-shell-invoices-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Limits API
  slug: postman-shell-limits-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Offers API
  slug: postman-shell-offers-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Orders API
  slug: postman-shell-orders-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Points API
  slug: postman-shell-points-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Products API
  slug: postman-shell-products-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Sites API
  slug: postman-shell-sites-api
- collection_type: postman
  name: Shell B2B Mobility Accounts Transactions API
  slug: postman-shell-transactions-api
- collection_type: open
  name: Shell B2B Mobility Accounts API
  slug: open-shell-accounts-api
- collection_type: open
  name: Shell B2B Mobility API
  slug: open-shell-b2b-mobility
- collection_type: open
  name: Shell B2B Mobility Accounts Cards API
  slug: open-shell-cards-api
- collection_type: open
  name: Shell B2B Mobility Accounts Catalogue API
  slug: open-shell-catalogue-api
- collection_type: open
  name: Shell B2B Mobility Accounts Invoices API
  slug: open-shell-invoices-api
- collection_type: open
  name: Shell B2B Mobility Accounts Limits API
  slug: open-shell-limits-api
- collection_type: open
  name: Shell Loyalty API
  slug: open-shell-loyalty
- collection_type: open
  name: Shell Lubricants API
  slug: open-shell-lubricants
- collection_type: open
  name: Shell B2B Mobility Accounts Offers API
  slug: open-shell-offers-api
- collection_type: open
  name: Shell B2B Mobility Accounts Orders API
  slug: open-shell-orders-api
- collection_type: open
  name: Shell B2B Mobility Accounts Points API
  slug: open-shell-points-api
- collection_type: open
  name: Shell B2B Mobility Accounts Products API
  slug: open-shell-products-api
- collection_type: open
  name: Shell B2B Mobility Accounts Sites API
  slug: open-shell-sites-api
- collection_type: open
  name: Shell B2B Mobility Accounts Transactions API
  slug: open-shell-transactions-api
common:
- group: design
  href: https://artifacts.apis.io/shell/rules/shell-rules.yml
  title: ''
  type: Spectral
  url: rules/shell-rules.yml
- group: design
  href: https://artifacts.apis.io/shell/rules/shell-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/shell-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/shell/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shell/data-model/shell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shell-data-model.yml
- group: design
  href: https://artifacts.apis.io/shell/conformance/shell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shell-conformance.yml
- group: other
  href: https://artifacts.apis.io/shell/hosts/shell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shell-hosts.yml
- group: build
  href: https://artifacts.apis.io/shell/integrations/shell-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shell-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shell/vendors/shell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shell-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://account.shell.com/register?response_type=code&client_id=we4xtd5v4tm3axxgpte4d38wcqfzqam9&redirect_uri=https%3A//developer.shell.com/hybridauth-connect/authenticate/hybridauth_connect_external_sso&scope=openid&state=HA-ZLSU06YPN4VO2RWG1J5D8FTHMBKQ9ECAI3X7
- group: company
  title: ''
  type: Newsroom
  url: https://www.shell.com/news-and-insights/newsroom/email-alerts.html
- group: other
  title: ''
  type: Leadership
  url: https://www.shell.com/who-we-are/leadership/board-of-directors.html
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shell.com/
- group: commercial
  href: https://artifacts.apis.io/shell/plans/shell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shell-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shell/rate-limits/shell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shell-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shell/finops/shell-finops.yml
  title: ''
  type: FinOps
  url: finops/shell-finops.yml
- group: other
  href: https://artifacts.apis.io/shell/capabilities/shell-capability-edges.yml
  title: Shell Business Capability Map
  type: CapabilityMap
  url: capabilities/shell-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/shell/overview
- group: agent
  href: https://artifacts.apis.io/shell/agentic-access/shell-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shell-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shell/security/shell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shell-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shell/authentication/shell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shell-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shell/scopes/shell-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shell-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shell
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.shell.com
- group: other
  title: ''
  type: API Catalog
  url: https://developer.shell.com/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.shell.com/docs/welcome-shell-developer-portal
- group: auth
  title: ''
  type: API Key Registration
  url: https://developer.shell.com/signup
- group: auth
  title: ''
  type: Authentication
  url: https://developer.shell.com/docs/authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shell.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shell.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://developer.shell.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.shell.com/support/api-status
- group: company
  title: ''
  type: Blog
  url: https://developer.shell.com/latest-updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shell
- group: company
  title: ''
  type: Website
  url: https://www.shell.com
- group: design
  href: https://artifacts.apis.io/shell/json-ld/shell-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shell-context.jsonld
- group: design
  href: https://artifacts.apis.io/shell/vocabulary/shell-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shell-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/shell/privacy/shell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shell-privacy-policy.yml
created: '2025-03-01'
description: Royal Dutch Shell plc is a global energy company operating across oil, gas, renewable energy, lubricants, aviation fuel, and mobility sectors. The Shell Developer Portal provides APIs for B2B mobility card management, loyalty programs, lubricants ordering, aviation fuel reselling, and fleet management. SDKs are available in Java, .NET, TypeScript, PHP, Python, and Ruby.
examples:
- key_count: 4
  name: Shell List Transactions Example
  slug: shell-list-transactions-example
finops:
- has_sources: true
  method: generated
  name: Shell Finops
  primary_unit: ''
  service_category: Energy / Mobility B2B
  slug: shell-finops
  template: false
image: https://www.shell.com/etc/designs/shell/clientlib-main/img/shell-logo.png
json_schemas:
- name: AccountEnrollRequest
  property_count: 8
  slug: shell-account-enroll-request
- name: AccountUpdateRequest
  property_count: 5
  slug: shell-account-update-request
- name: AccountEnrollRequest
  property_count: 8
  slug: shell-accountenrollrequest
- name: AccountUpdateRequest
  property_count: 5
  slug: shell-accountupdaterequest
- name: Card
  property_count: 12
  slug: shell-card
- name: CardLimit
  property_count: 4
  slug: shell-cardlimit
- name: CardLimitUpdateRequest
  property_count: 5
  slug: shell-cardlimitupdaterequest
- name: CardListResponse
  property_count: 4
  slug: shell-cardlistresponse
- name: CardOrderRequest
  property_count: 7
  slug: shell-cardorderrequest
- name: CardOrderResponse
  property_count: 3
  slug: shell-cardorderresponse
- name: CatalogueItem
  property_count: 10
  slug: shell-catalogueitem
- name: CatalogueListResponse
  property_count: 4
  slug: shell-cataloguelistresponse
- name: Shell Fuel Card
  property_count: 12
  slug: shell-fuel-card
- name: Invoice
  property_count: 9
  slug: shell-invoice
- name: InvoiceListResponse
  property_count: 4
  slug: shell-invoicelistresponse
- name: LoyaltyAccount
  property_count: 11
  slug: shell-loyalty-account
- name: LoyaltyAccount
  property_count: 11
  slug: shell-loyaltyaccount
- name: LoyaltyTransaction
  property_count: 8
  slug: shell-loyaltytransaction
- name: LubricantsAccount
  property_count: 8
  slug: shell-lubricants-account
- name: LubricantsAccount
  property_count: 8
  slug: shell-lubricantsaccount
- name: Offer
  property_count: 7
  slug: shell-offer
- name: OfferListResponse
  property_count: 2
  slug: shell-offerlistresponse
- name: Order
  property_count: 10
  slug: shell-order
- name: OrderCreateRequest
  property_count: 6
  slug: shell-ordercreaterequest
- name: OrderItem
  property_count: 6
  slug: shell-orderitem
- name: OrderListResponse
  property_count: 4
  slug: shell-orderlistresponse
- name: PointsBalance
  property_count: 8
  slug: shell-pointsbalance
- name: Product
  property_count: 10
  slug: shell-product
- name: ProductListResponse
  property_count: 4
  slug: shell-productlistresponse
- name: RedemptionRequest
  property_count: 4
  slug: shell-redemptionrequest
- name: RedemptionResponse
  property_count: 5
  slug: shell-redemptionresponse
- name: Site
  property_count: 10
  slug: shell-site
- name: SiteListResponse
  property_count: 4
  slug: shell-sitelistresponse
- name: TransactionListResponse
  property_count: 4
  slug: shell-transaction-list-response
- name: Shell Fuel Card Transaction
  property_count: 19
  slug: shell-transaction
- name: TransactionListResponse
  property_count: 4
  slug: shell-transactionlistresponse
json_structures:
- name: Shell Fuel Card Structure
  property_count: 0
  slug: shell-fuel-card-structure
- name: Shell Structure
  property_count: 0
  slug: shell-structure
jsonld:
- class_count: 42
  name: Shell Context
  property_count: 14
  slug: shell-context
layout: provider
modified: '2026-05-19'
name: Shell
nav: Providers
network: true
overview: 'Shell publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Cards API, Catalogue API, Invoices API, and 9 more. Tagged areas include Aviation, EV Charging, Energy, Fleet Management, and Fuel.


  The Shell catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shell''s developer surface includes signup flow, documentation, authentication, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: Shell Plans Pricing
  plan_count: 1
  slug: shell-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Shell Rate Limits
  slug: shell-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shell — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: shell-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Shell API Rules
  rule_count: 13
  severity_counts:
    error: 3
    hint: 0
    info: 5
    warn: 5
  slug: shell-rules
scopes:
- name: Shell Scopes
  scope_count: 9
  slug: shell-scopes
  summary_line: 9 scopes · clientCredentials
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.2
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.9
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 70.1
    developer_ergonomics: 51.7
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 49.9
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shell/shell-2026-06-20T193753.png
security:
- kind: authentication
  name: Shell Authentication
  slug: shell-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Shell Domain Security
  slug: shell-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: shell-card-management
  slug: shell-card-management
  url: https://artifacts.apis.io/shell/skills/shell-card-management.md
- name: shell-enroll-and-retrieve-account
  slug: shell-enroll-and-retrieve-account
  url: https://artifacts.apis.io/shell/skills/shell-enroll-and-retrieve-account.md
- name: shell-offer-assignment
  slug: shell-offer-assignment
  url: https://artifacts.apis.io/shell/skills/shell-offer-assignment.md
slug: shell
tags:
- Aviation
- EV Charging
- Energy
- Fleet Management
- Fuel
- Gas
- Loyalty
- Lubricants
- Oil and Gas
- Renewable Energy
website: https://www.shell.com
---
