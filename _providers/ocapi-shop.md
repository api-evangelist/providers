---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 1
  name: ocapi-shop Agentic Access
  operation_count: 113
  slug: ocapi-shop-agentic-access
  summary_line: 113 operations · 66 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: The signed-in user and what their token can do.
  name: ocapi-shop Account API
  slug: ocapi-shop-account-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: Categories group products on the storefront. Products refer to their category by name, so renaming a category renames it on its products.
  name: ocapi-shop Categories API
  slug: ocapi-shop-categories-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'Discount codes customers type at checkout or open as a link (`https://<store>/d/CODE`, or any storefront page with `?discount=CODE`), and automatic discounts (`automatic: true`) that apply without a c'
  name: ocapi-shop Discounts API
  slug: ocapi-shop-discounts-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'Custom domains for the storefront. Add a domain, have its owner create the DNS record in `dns` at their domain provider, then verify it: a verified (`ready`) domain serves the storefront. Owners can a'
  name: ocapi-shop Domains API
  slug: ocapi-shop-domains-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'The store''s own riders for local deliveries. A driver has no Ocapi account: each one gets a private link to a page with the orders assigned to them for the day, where they mark each on its way (the or'
  name: ocapi-shop Drivers API
  slug: ocapi-shop-drivers-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: Get images into Ocapi, then use the returned `public_url` in a product's `image_urls` or a store's `logo_url` and `cover_url`. Upload a file with a presigned URL, or import one that is already online.
  name: ocapi-shop Images API
  slug: ocapi-shop-images-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: Storefront analytics and the newsletter's subscribers.
  name: ocapi-shop Insights API
  slug: ocapi-shop-insights-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: Orders placed on the storefront or recorded by hand. Online payments update themselves through the payment provider; orders paid outside Ocapi (`manualPayment`) are marked paid by the merchant.
  name: ocapi-shop Orders API
  slug: ocapi-shop-orders-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'For members of the Ocapi partner program: the client stores they brought in or work on, each store''s billing status and the partner''s earnings. Partners see nothing else of a client''s store unless its'
  name: ocapi-shop Partners API
  slug: ocapi-shop-partners-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: The store's catalog. Products have a price, optional variants (sizes, colors...) with their own price and stock, images, deals (combos, bulk discounts, buy X get Y) and addons (extra choices such as g
  name: ocapi-shop Products API
  slug: ocapi-shop-products-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: How the store gets paid and ships (owners only), the greetings that start a customer's WhatsApp message, and the storefront's tracking pixels.
  name: ocapi-shop Settings API
  slug: ocapi-shop-settings-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'The storefront''s design, as the dashboard''s store editor edits it: the look (colors, font, corners), the announcement bar, the home (the profile page, or a brand home built from blocks), the menu and '
  name: ocapi-shop Storefront API
  slug: ocapi-shop-storefront-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'The stores the user owns or is a member of, and their public profile. Start here: every other endpoint takes a `store_id`.'
  name: ocapi-shop Stores API
  slug: ocapi-shop-stores-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'Dine-in ordering for cafés and restaurants: each table (or area, like a bar or terrace) has a QR code with a signed link. Scanning it opens the storefront for that table, with no shipping or address, '
  name: ocapi-shop Tables API
  slug: ocapi-shop-tables-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: Who can manage the store. Owners invite people by email as owners or members, change their role and take their access away.
  name: ocapi-shop Team API
  slug: ocapi-shop-team-api
- baseURL: https://dashboard.ocapi.shop
  baseurl_source: declared
  description: 'Webhooks push the store''s events to a URL of yours as they happen, instead of you polling for them. Owners only. A store has up to 10 endpoints (IDs `whk_`), each listening for some of these events: |'
  name: ocapi-shop Webhooks API
  slug: ocapi-shop-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Ocapi Shop Webhooks
  slug: ocapi-shop-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ocapi-shop/capabilities/ocapi-shop-capability-edges.yml
  title: ocapi-shop Business Capability Map
  type: CapabilityMap
  url: capabilities/ocapi-shop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ocapi-shop/agentic-access/ocapi-shop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ocapi-shop-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ocapi-shop/plans/ocapi-shop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ocapi-shop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ocapi-shop/rules/ocapi-shop-rules.yml
  title: ''
  type: Spectral
  url: rules/ocapi-shop-rules.yml
- group: design
  href: https://artifacts.apis.io/ocapi-shop/json-ld/ocapi-shop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ocapi-shop-context.jsonld
- group: design
  href: https://artifacts.apis.io/ocapi-shop/vocabulary/ocapi-shop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ocapi-shop-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ocapi-shop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ocapi-shop/asyncapi/ocapi-shop-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ocapi-shop-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ocapi-shop/data-model/ocapi-shop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ocapi-shop-data-model.yml
- group: design
  href: https://artifacts.apis.io/ocapi-shop/errors/ocapi-shop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ocapi-shop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ocapi-shop/conformance/ocapi-shop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ocapi-shop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ocapi-shop/well-known/ocapi-shop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ocapi-shop-well-known.yml
- group: other
  href: https://artifacts.apis.io/ocapi-shop/hosts/ocapi-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ocapi-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/ocapi-shop/vendors/ocapi-shop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ocapi-shop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ocapi.shop/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocapi.shop/privacy
- group: start
  title: ''
  type: Login
  url: https://dashboard.ocapi.shop/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://ocapi.shop/es/blog
- group: auth
  href: https://artifacts.apis.io/ocapi-shop/authentication/ocapi-shop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocapi-shop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ocapi-shop/security/ocapi-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocapi-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ocapi.shop/
created: '2026-11-19'
description: 'ocapi-shop is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://ocapi.shop/assets/share-card-es-15ecdd3b.png
json_schemas:
- name: CatalogImport
  property_count: 16
  slug: ocapi-shop-catalog-import
- name: CheckoutInput
  property_count: 13
  slug: ocapi-shop-checkout-input
- name: Order
  property_count: 42
  slug: ocapi-shop-order
- name: ProductInput
  property_count: 33
  slug: ocapi-shop-product-input
- name: Product
  property_count: 40
  slug: ocapi-shop-product
- name: StorefrontInput
  property_count: 23
  slug: ocapi-shop-storefront-input
jsonld:
- class_count: 103
  name: Ocapi Shop Context
  property_count: 400
  slug: ocapi-shop-context
layout: provider
modified: '2026-11-19'
name: ocapi-shop
nav: Providers
network: true
overview: 'ocapi-shop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Categories API, Discounts API, and 13 more. Tagged areas include AI Catalog and No‑commission sales.


  The ocapi-shop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ocapi-shop''s developer surface includes engineering blog, authentication, and 19 more developer resources.'
plans:
- name: ocapi-shop Plans Pricing
  plan_count: 1
  slug: ocapi-shop-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ocapi-shop API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 11
  slug: ocapi-shop-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 15.7
    discoverability: 48.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ocapi-shop Authentication
  slug: ocapi-shop-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ocapi-shop Domain Security
  slug: ocapi-shop-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: ocapi-shop-create-and-test-webhook
  slug: ocapi-shop-create-and-test-webhook
  url: https://artifacts.apis.io/ocapi-shop/skills/ocapi-shop-create-and-test-webhook.md
- name: ocapi-shop-create-order-with-payment
  slug: ocapi-shop-create-order-with-payment
  url: https://artifacts.apis.io/ocapi-shop/skills/ocapi-shop-create-order-with-payment.md
- name: ocapi-shop-create-store
  slug: ocapi-shop-create-store
  url: https://artifacts.apis.io/ocapi-shop/skills/ocapi-shop-create-store.md
- name: ocapi-shop-list-products
  slug: ocapi-shop-list-products
  url: https://artifacts.apis.io/ocapi-shop/skills/ocapi-shop-list-products.md
slug: ocapi-shop
tags:
- AI Catalog
- No‑commission sales
website: https://ocapi.shop/
---
