---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 44.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Rappi Partners REST API is the integration surface used by approved restaurants, grocery and retail merchants, and middleware/POS providers to operate on the Rappi marketplace. Authentication is O
  name: Rappi Partners REST API
  slug: partners-api
- baseURL: https://api.dev.rappi.com
  baseurl_source: declared
  description: Rappi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Rappi API
  slug: rappi-api
artifact_total: 36
asyncapis:
- description: ''
  name: Rappi Webhooks
  slug: rappi-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/rappi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rappi/asyncapi/rappi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rappi-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/rappi/changelog/rappi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rappi-changelog.yml
- group: auth
  href: https://artifacts.apis.io/rappi/authentication/rappi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rappi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rappi/scopes/rappi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rappi-scopes.yml
- group: design
  href: https://artifacts.apis.io/rappi/rules/rappi-rules.yml
  title: ''
  type: Spectral
  url: rules/rappi-rules.yml
- group: design
  href: https://artifacts.apis.io/rappi/json-ld/rappi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rappi-context.jsonld
- group: design
  href: https://artifacts.apis.io/rappi/vocabulary/rappi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rappi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rappi/data-model/rappi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rappi-data-model.yml
- group: design
  href: https://artifacts.apis.io/rappi/conformance/rappi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rappi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rappi/mcp/rappi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rappi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rappi/well-known/rappi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rappi-well-known.yml
- group: other
  href: https://artifacts.apis.io/rappi/hosts/rappi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rappi-hosts.yml
- group: build
  href: https://artifacts.apis.io/rappi/integrations/rappi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rappi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rappi/vendors/rappi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rappi-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://dev-portal.rappi.com/en/getting-started/
- group: auth
  href: https://artifacts.apis.io/rappi/security/rappi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rappi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rappi.com/
- group: company
  title: ''
  type: About
  url: https://about.rappi.com/about-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev-portal.rappi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev-portal.rappi.com/en/api-reference/
- group: auth
  title: ''
  type: Authentication
  url: https://dev-portal.rappi.com/en/api-reference/authentication/
- group: design
  title: ''
  type: Webhooks
  url: https://dev-portal.rappi.com/en/api-reference/webhooks/
- group: build
  title: ''
  type: IntegrationStandards
  url: https://dev-portal.rappi.com/integration-standards/
- group: operate
  title: ''
  type: FAQ
  url: https://dev-portal.rappi.com/en/faqs/
- group: operate
  title: ''
  type: Deprecations
  url: https://dev-portal.rappi.com/en/deprecations/
- group: other
  title: ''
  type: Merchants
  url: https://merchants.rappi.com/
- group: start
  title: ''
  type: StoreSignUp
  url: https://mitienda.rappi.com.mx/
- group: other
  title: ''
  type: Couriers
  url: https://soyrappi.com.mx/
- group: other
  title: ''
  type: RappiPay
  url: https://www.rappipay.mx/
- group: company
  title: ''
  type: Blog
  url: https://blog.rappi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rappiinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rappi
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/rappi
- group: operate
  href: https://artifacts.apis.io/rappi/deprecation/rappi-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/rappi-deprecation-policy.yml
created: '2026-05-24'
description: Rappi is a Colombian-founded pan-Latin American super-app headquartered in Bogotá, with regional hubs in São Paulo and Mexico City. Founded in 2015 by Simón Borrero, Sebastián Mejía, and Felipe Villamarín, and accelerated through Y Combinator's W16 batch, Rappi operates across Argentina, Brazil, Chile, Colombia, Costa Rica, Ecuador, Mexico, Peru, and Uruguay. The platform bundles on-demand delivery (restaurants, groceries via "Súper" and Turbo Fresh, pharmacies, retail, alcohol) with consumer fintech (RappiPay, RappiCard, RappiCash) and adjacent services such as RappiTravel and the RappiPrime subscription. Rappi's developer surface is operated through its Partners program at dev-portal.rappi.com, where approved restaurants, retailers, and middleware providers obtain OAuth 2.0 client credentials to integrate with a REST API for menu and catalog management, store availability, order lifecycle events, financial reconciliation, and webhook subscriptions. Access is not self-serve
  — a Rappi business contact must approve onboarding, after which partners receive development-environment credentials and an integration path to production. SoftBank-backed since 2019, Rappi competes regionally with iFood, Uber Eats, and DiDi Food, with fintech ambitions overlapping Nubank, Mercado Pago, and regional neobanks.
features:
- description: Restaurant, grocery (Súper), pharmacy, retail, and alcohol delivery fulfilled by the Rappi courier fleet across nine LatAm countries.
  name: On-Demand Delivery
- description: Sub-15-minute grocery and convenience delivery from Rappi-operated dark stores in major metropolitan areas.
  name: Turbo Fresh
- description: Consumer fintech wallet, debit, and co-branded credit card products embedded in the super-app and operated as regulated entities in select markets.
  name: RappiPay & RappiCard
- description: In-app flights, hotels, and travel booking surface integrated with the Rappi wallet and loyalty stack.
  name: RappiTravel
- description: Recurring membership offering free delivery, exclusive discounts, and partner perks across the super-app verticals.
  name: RappiPrime Subscription
- description: OAuth-secured REST API for menus, availability, orders, stores, financial reconciliation, and webhooks, gated behind manual partner onboarding.
  name: Partners Developer Portal
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rappi.png
integrations:
- description: Middleware providers connect kitchen and POS platforms to the Rappi Rests API for menu and order flow.
  name: Restaurant POS Systems
- description: Catalog, pricing, and inventory systems push availability updates through the Partners API.
  name: Grocery & Retail ERPs
- description: RappiPay and RappiCard integrate with regional card networks and local payment rails per country.
  name: Payment Networks
- description: RappiTravel aggregates flight and hotel inventory from third-party GDS and travel partners.
  name: Travel Suppliers
json_schemas:
- name: GetApiV2RestaurantsIntegrationsPublicApiMenuResponse
  property_count: 12
  slug: rappi-get-api-v2-restaurants-integrations-public-api-menu-response
- name: GetApiV2RestaurantsIntegrationsPublicApiOrdersOrderidEventsR
  property_count: 4
  slug: rappi-get-api-v2-restaurants-integrations-public-api-orders-orderid-events-r
- name: GetApiV2RestaurantsIntegrationsPublicApiWebhookResponse
  property_count: 5
  slug: rappi-get-api-v2-restaurants-integrations-public-api-webhook-response
- name: PostApiV2RestaurantsIntegrationsPublicApiWebhookResponse
  property_count: 5
  slug: rappi-post-api-v2-restaurants-integrations-public-api-webhook-response
- name: PutApiV2RestaurantsIntegrationsPublicApiAvailabilityStoresEn2
  property_count: 6
  slug: rappi-put-api-v2-restaurants-integrations-public-api-availability-stores-en2
- name: PutApiV2RestaurantsIntegrationsPublicApiAvailabilityStoresEn4
  property_count: 6
  slug: rappi-put-api-v2-restaurants-integrations-public-api-availability-stores-en4
jsonld:
- class_count: 41
  name: Rappi Context
  property_count: 66
  slug: rappi-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rappi.com over HTTP.
  name: Rappi MCP Server
  slug: rappi
modified: '2026-05-24'
name: Rappi
nav: Providers
network: true
overview: 'Rappi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Delivery, Food Delivery, Grocery Delivery, On-Demand, and Last Mile Delivery.


  The Rappi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rappi''s developer surface includes changelog, authentication, getting-started guide, API reference, FAQ, engineering blog, and 29 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Rappi API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: rappi-rules
scopes:
- name: Rappi Scopes
  scope_count: 3
  slug: rappi-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 19.5
      score: 18.8
      weight: 0.15
    base: 22.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 2.9
    discoverability: 60.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 22.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rappi/rappi-2026-06-20T192604.png
security:
- kind: authentication
  name: Rappi Authentication
  slug: rappi-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Rappi Domain Security
  slug: rappi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: rappi-stores-provision-check-deprovision
  slug: rappi-stores-provision-check-deprovision
  url: https://artifacts.apis.io/rappi/skills/rappi-stores-provision-check-deprovision.md
- name: rappi-upsert-menu
  slug: rappi-upsert-menu
  url: https://artifacts.apis.io/rappi/skills/rappi-upsert-menu.md
slug: rappi
solutions:
- description: Onboarding, menu management, order capture, and reconciliation tools for restaurant brands on the Rappi marketplace.
  name: Restaurants
- description: Catalog, stock, and store-availability tooling for supermarket, convenience, and specialty retail partners.
  name: Grocery & Retail
- description: Last-mile fulfillment and Rappi-native commerce for enterprise brands seeking LatAm coverage.
  name: Brands & Enterprises
- description: The Rappi super-app for delivery, fintech, travel, and Prime subscription benefits across nine countries.
  name: Consumers
tags:
- Delivery
- Food Delivery
- Grocery Delivery
- On-Demand
- Last Mile Delivery
- Logistics
- Super App
- Fintech
- Payments
- Marketplace
- Latin America
- Colombia
- Restaurant
use_cases:
- description: Restaurant POS vendors and order aggregators sync menus and push/pull orders between merchant systems and Rappi storefronts.
  name: POS & Aggregator Integration
- description: Supermarket and convenience chains keep large SKU catalogs and real-time stock availability synchronized with Rappi store pages.
  name: Grocery & Retail Catalog Sync
- description: Brands receive Rappi orders via webhook, route them to kitchen or fulfillment systems, and progress status back through the API.
  name: Order Lifecycle Automation
- description: Merchants pull payout, commission, and settlement data through the Financial endpoints for accounting and FP&A pipelines.
  name: Financial Reconciliation
- description: Enterprise brands tap the Rappi courier fleet for branded last-mile delivery in LatAm metros.
  name: Last-Mile as a Service
website: https://www.rappi.com/
---
