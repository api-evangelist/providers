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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Printful Agentic Access
  operation_count: 31
  slug: printful-agentic-access
  summary_line: 31 operations · 10 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Browse the Printful product catalog, variants, prices, sizes, images, and availability.
  name: Printful Catalog API
  slug: printful-catalog-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Upload and retrieve print files in the file library.
  name: Printful Files API
  slug: printful-files-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Generate product mockup images via asynchronous tasks.
  name: Printful Mockup Generator API
  slug: printful-mockup-generator-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Create, confirm, and manage on-demand fulfillment orders and order items.
  name: Printful Orders API
  slug: printful-orders-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Calculate shipping rates for a set of items and destination.
  name: Printful Shipping Rates API
  slug: printful-shipping-rates-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Manage products synced into a connected store.
  name: Printful Store Products API
  slug: printful-store-products-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: List and retrieve merchant-owned warehouse products.
  name: Printful Warehouse API
  slug: printful-warehouse-api
- baseURL: https://api.printful.com/v2
  baseurl_source: declared
  description: Configure webhook endpoints and per-event subscriptions.
  name: Printful Webhooks API
  slug: printful-webhooks-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: Get information about approval sheets.
  name: Printful Approval Sheets v2 API
  slug: printful-approval-sheets-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: '## What is a catalog product? A catalog product refers to a blank product and its variants. Each variant can be used as the base for custom designs. Catalog product consists of multiple catalog varian'
  name: Printful Catalog v2 API
  slug: printful-catalog-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: To create an order, you have to use country and state codes to specify the recipient address. Both country code and state code are mandatory for orders to the USA, Canada and Australia. For other coun
  name: Printful Countries v2 API
  slug: printful-countries-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: To avoid the need to upload every file again when the same item is ordered, your print files are stored in the File Library and can be reused. You can use this API to directly add files to the library
  name: Printful Files v2 API
  slug: printful-files-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: 'This resource is used to visualize how the designed products will look like. Since this is a resource-heavy operation we process the requests asynchronously. That means that you won''t get the results '
  name: Printful Mockup Generator v2 API
  slug: printful-mockup-generator-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: OAuth API allows receiving data for token
  name: Printful OAuth Scopes v2 API
  slug: printful-oauth-scopes-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: '## Order Building You can create a draft order without order items but you won’t be able to confirm it until at least one order item are added to that order. With this approach, you can create a draft'
  name: Printful Orders v2 API
  slug: printful-orders-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: <div class="alert alert-info"> <p><strong>Note:</strong> The shipping rates endpoints are meant to be called only right before placing an order to display available shipping rates and methods.</p> Dyn
  name: Printful Shipping Rates v2 API
  slug: printful-shipping-rates-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: Stores v2
  name: Printful Stores v2 API
  slug: printful-stores-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: Warehouse Products v2
  name: Printful Warehouse Products v2 API
  slug: printful-warehouse-products-v2-api
- baseURL: https://api.printful.com
  baseurl_source: declared
  description: Webhooks are an API feature that allows your system to receive notifications about certain events. When an event occurs, for example one of the products you use comes back in stock, the Printful serve
  name: Printful Webhook v2 API
  slug: printful-webhook-v2-api
artifact_total: 47
asyncapis:
- description: ''
  name: Printful Webhooks
  slug: printful-webhooks
collections:
- collection_type: open
  name: Printful Catalog API
  slug: open-printful-catalog-api
- collection_type: open
  name: Printful Catalog Files API
  slug: open-printful-files-api
- collection_type: open
  name: Printful Catalog Mockup Generator API
  slug: open-printful-mockup-generator-api
- collection_type: open
  name: Printful Catalog Orders API
  slug: open-printful-orders-api
- collection_type: open
  name: Printful Catalog Shipping Rates API
  slug: open-printful-shipping-rates-api
- collection_type: open
  name: Printful Catalog Store Products API
  slug: open-printful-store-products-api
- collection_type: open
  name: Printful Catalog Warehouse API
  slug: open-printful-warehouse-api
- collection_type: open
  name: Printful Catalog Webhooks API
  slug: open-printful-webhooks-api
- collection_type: open
  name: Printful API
  slug: open-printful
common:
- group: design
  href: https://artifacts.apis.io/printful/asyncapi/printful-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/printful-webhooks.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.printful.com/login
- group: design
  href: https://artifacts.apis.io/printful/rules/printful-rules.yml
  title: ''
  type: Spectral
  url: rules/printful-rules.yml
- group: design
  href: https://artifacts.apis.io/printful/json-ld/printful-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/printful-context.jsonld
- group: design
  href: https://artifacts.apis.io/printful/vocabulary/printful-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/printful-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/printful/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/printful/data-model/printful-data-model.yml
  title: ''
  type: DataModel
  url: data-model/printful-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://developers.printful.com/docs/#tag/Other-resources
- group: design
  href: https://artifacts.apis.io/printful/errors/printful-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/printful-problem-types.yml
- group: design
  href: https://artifacts.apis.io/printful/conformance/printful-conformance.yml
  title: ''
  type: Conformance
  url: conformance/printful-conformance.yml
- group: agent
  href: https://artifacts.apis.io/printful/llms/printful-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printful-llms.txt
- group: auth
  href: https://artifacts.apis.io/printful/well-known/printful-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/printful-security.txt
- group: agent
  href: https://artifacts.apis.io/printful/well-known/printful-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/printful-well-known.yml
- group: other
  href: https://artifacts.apis.io/printful/hosts/printful-hosts.yml
  title: ''
  type: Hosts
  url: hosts/printful-hosts.yml
- group: build
  href: https://artifacts.apis.io/printful/integrations/printful-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/printful-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/printful/vendors/printful-vendors.yml
  title: ''
  type: Vendors
  url: vendors/printful-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.printful.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.printful.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.printful.com/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.printful.com/news
- group: start
  title: ''
  type: Login
  url: https://www.printful.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.printful.com/blog/getting-started-with-printful-and-prestashop
- group: auth
  href: https://artifacts.apis.io/printful/scopes/printful-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/printful-scopes.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.printful.com/pricing
- group: company
  title: ''
  type: Website
  url: https://www.printful.com
- group: other
  href: https://artifacts.apis.io/printful/capabilities/printful-capability-edges.yml
  title: Printful Business Capability Map
  type: CapabilityMap
  url: capabilities/printful-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/printful/agentic-access/printful-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/printful-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/printful/security/printful-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printful-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printful/security/printful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printful-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/printful/authentication/printful-authentication.yml
  title: ''
  type: Authentication
  url: authentication/printful-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.printful.com/blog/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/printful
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/printful
- group: company
  title: ''
  type: Website
  url: https://www.printful.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.printful.com/docs/
- group: commercial
  href: https://artifacts.apis.io/printful/plans/printful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printful-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/printful/rate-limits/printful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/printful-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/printful/finops/printful-finops.yml
  title: ''
  type: FinOps
  url: finops/printful-finops.yml
created: '2026-06-25'
description: Printful is a print-on-demand and order-fulfillment platform that lets merchants design custom products and have them produced and shipped on demand. The Printful API (v2 and v1) exposes the product catalog, store products, order management, file library, mockup generator, shipping rates, warehouse products, and webhooks over a REST interface authenticated with OAuth 2.0 / Bearer tokens.
finops:
- has_sources: true
  method: derived
  name: Printful Finops
  primary_unit: subscription
  service_category: ''
  slug: printful-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/printful.png
json_schemas:
- name: Country
  property_count: 3
  slug: printful-country
- name: File
  property_count: 16
  slug: printful-file
- name: HateoasLink
  property_count: 1
  slug: printful-hateoas-link
- name: Paging
  property_count: 3
  slug: printful-paging
- name: StoreSchema
  property_count: 3
  slug: printful-store-schema
jsonld:
- class_count: 109
  name: Printful Context
  property_count: 225
  slug: printful-context
layout: provider
modified: '2026-06-25'
name: Printful
nav: Providers
network: true
overview: 'Printful publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Catalog API, Files API, Mockup Generator API, and 16 more. Tagged areas include Print on Demand, Fulfillment, E-Commerce, Dropshipping, and Merchandise.


  The Printful catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Printful''s developer surface includes support, getting-started guide, pricing, authentication, engineering blog, documentation, and 32 more developer resources.'
plans:
- name: Printful Plans Pricing
  plan_count: 3
  slug: printful-plans-pricing
- name: Printful Price Estimates
  plan_count: 0
  slug: printful-price-estimates
random_paper: 4
rate_limits:
- limit_count: 3
  name: Printful Rate Limits
  slug: printful-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Printful API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 7
  slug: printful-rules
scopes:
- name: Printful Scopes
  scope_count: 11
  slug: printful-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.72
  coverage:
    artifact_dirs: 37
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 58.7
    discoverability: 85.7
    operational_transparency: 50.0
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/printful/printful-2026-09-02T152031.png
security:
- kind: authentication
  name: Printful Authentication
  slug: printful-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Printful Domain Security
  slug: printful-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Printful Vulnerability Disclosure
  slug: printful-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: printful-mockup-generator-create-and-retrieve
  slug: printful-mockup-generator-create-and-retrieve
  url: https://artifacts.apis.io/printful/skills/printful-mockup-generator-create-and-retrieve.md
- name: printful-webhook-setup
  slug: printful-webhook-setup
  url: https://artifacts.apis.io/printful/skills/printful-webhook-setup.md
slug: printful
tags:
- Print on Demand
- Fulfillment
- E-Commerce
- Dropshipping
- Merchandise
website: https://www.printful.com
---
