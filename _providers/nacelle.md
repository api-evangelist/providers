---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: Nacelle Delta Agentic Access
  operation_count: 55
  slug: nacelle-agentic-access
  summary_line: 55 operations · 51 acting
api_count: 4
apis:
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The `allProducts` query on Nacelle's Storefront GraphQL API returns normalized product entries (variants, pricing, media, metafields) drawn from ingested Shopify or other commerce sources, with Relay-
  name: Nacelle Storefront Products API
  slug: nacelle-storefront-products-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The `allProductCollections` query returns merchandised collections of products (the normalized equivalent of Shopify collections) with their member product references, for building category and listin
  name: Nacelle Storefront Product Collections API
  slug: nacelle-storefront-product-collections-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The `allContent` query returns CMS content entries (pages, articles, marketing blocks, media) ingested from sources such as Contentful, with a configurable entryDepth for resolving nested content refe
  name: Nacelle Storefront Content API
  slug: nacelle-storefront-content-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: 'The `navigation` and `spaceProperties` queries return a space''s navigation groups (menus) and space-level configuration (locales, currency, metadata) used to render a headless storefront''s chrome and '
  name: Nacelle Storefront Navigation and Spaces API
  slug: nacelle-storefront-navigation-spaces-api
- baseURL: https://admin.api.nacelle.com/graphql
  baseurl_source: declared
  description: The Admin GraphQL API triggers and monitors the indexing / ingestion pipeline that pulls data from connected sources (Shopify, CMS) into a space - starting or resetting index jobs for a data source, e
  name: Nacelle Admin Indexing and Ingestion API
  slug: nacelle-admin-indexing-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The addresses API from Nacelle — 1 operation(s) for addresses.
  name: Nacelle Addresses API
  slug: nacelle-addresses-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The checkout API from Nacelle — 2 operation(s) for checkout.
  name: Nacelle Checkout API
  slug: nacelle-checkout-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The credentials API from Nacelle — 4 operation(s) for credentials.
  name: Nacelle Credentials API
  slug: nacelle-credentials-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The customers API from Nacelle — 3 operation(s) for customers.
  name: Nacelle Customers API
  slug: nacelle-customers-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The entries (ALPHA) API from Nacelle — 3 operation(s) for entries (alpha).
  name: Nacelle entries (ALPHA) API
  slug: nacelle-entries-alpha-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The entries API from Nacelle — 7 operation(s) for entries.
  name: Nacelle Entries API
  slug: nacelle-entries-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: Entry operations
  name: Nacelle entries (BETA) API
  slug: nacelle-entries-beta-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The fulfillments API from Nacelle — 2 operation(s) for fulfillments.
  name: Nacelle Fulfillments API
  slug: nacelle-fulfillments-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The index API from Nacelle — 4 operation(s) for index.
  name: Nacelle Index API
  slug: nacelle-index-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The multiorders API from Nacelle — 3 operation(s) for multiorders.
  name: Nacelle Multiorders API
  slug: nacelle-multiorders-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The orderitems API from Nacelle — 1 operation(s) for orderitems.
  name: Nacelle Orderitems API
  slug: nacelle-orderitems-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The payment API from Nacelle — 1 operation(s) for payment.
  name: Nacelle Payment API
  slug: nacelle-payment-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The paymentintent API from Nacelle — 5 operation(s) for paymentintent.
  name: Nacelle Paymentintent API
  slug: nacelle-paymentintent-api
- baseURL: https://storefront.api.nacelle.com/graphql/v1/spaces
  baseurl_source: declared
  description: The token API from Nacelle — 2 operation(s) for token.
  name: Nacelle Token API
  slug: nacelle-token-api
artifact_total: 51
collections:
- collection_type: open
  name: Nacelle GraphQL API
  slug: open-nacelle
common:
- group: auth
  title: ''
  type: Compliance
  url: https://nacelle.com/terms-and-conditions
- group: build
  href: https://artifacts.apis.io/nacelle/packages/nacelle-packages.yml
  title: ''
  type: SDKs
  url: packages/nacelle-packages.yml
- group: build
  href: https://artifacts.apis.io/nacelle/packages/nacelle-packages.yml
  title: ''
  type: Packages
  url: packages/nacelle-packages.yml
- group: agent
  href: https://artifacts.apis.io/nacelle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/nacelle/changelog/nacelle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nacelle-changelog.yml
- group: other
  href: https://artifacts.apis.io/nacelle/overlays/nacelle-index-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nacelle-index-api-certification-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nacelle/integrations/nacelle-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nacelle-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nacelle.com/docs/getting-started
- group: other
  href: https://artifacts.apis.io/nacelle/capabilities/nacelle-capability-edges.yml
  title: Nacelle Business Capability Map
  type: CapabilityMap
  url: capabilities/nacelle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nacelle/agentic-access/nacelle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nacelle-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nacelle/rules/nacelle-rules.yml
  title: ''
  type: Spectral
  url: rules/nacelle-rules.yml
- group: design
  href: https://artifacts.apis.io/nacelle/json-ld/nacelle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nacelle-context.jsonld
- group: design
  href: https://artifacts.apis.io/nacelle/vocabulary/nacelle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nacelle-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nacelle/data-model/nacelle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nacelle-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nacelle/security/nacelle-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nacelle-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nacelle/errors/nacelle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nacelle-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/nacelle/llms/nacelle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nacelle-llms.txt
- group: other
  href: https://artifacts.apis.io/nacelle/hosts/nacelle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nacelle-hosts.yml
- group: other
  href: https://artifacts.apis.io/nacelle/vendors/nacelle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nacelle-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.nacelle.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nacelle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://nacelle.com/pricing/
- group: auth
  href: https://artifacts.apis.io/nacelle/scopes/nacelle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nacelle-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nacelle/authentication/nacelle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nacelle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nacelle/security/nacelle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nacelle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nacelle/security/nacelle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nacelle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nacelle/security/nacelle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nacelle-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getnacelle
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nacelle
- group: company
  title: ''
  type: Website
  url: https://nacelle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nacelle.com/
- group: commercial
  href: https://artifacts.apis.io/nacelle/plans/nacelle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nacelle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nacelle/rate-limits/nacelle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nacelle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nacelle/finops/nacelle-finops.yml
  title: ''
  type: FinOps
  url: finops/nacelle-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Readme‑hosted documentation returned HTTP 429 rate‑limit errors, preventing retrieval of any machine‑readable spec.
  evidence:
  - status: 429
    url: https://docs.nacelle.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-01'
description: Nacelle is a headless/composable commerce data platform that aggregates and normalizes product, content, and commerce data from sources like Shopify and Contentful, exposing it via a fast GraphQL Storefront API. Over time the company has expanded into AI‑driven personalization, positioning its Storefront API as a legacy offering while focusing on new AI personalization tools that help merchants optimize conversions based on ad‑click signals and shopper behavior.
finops:
- has_sources: true
  method: derived
  name: Nacelle Delta Finops
  primary_unit: platform fee
  service_category: ''
  slug: nacelle-finops
  template: false
graphqls:
- description: Nacelle is a headless / composable commerce data platform. It ingests and normalizes
  name: Nacelle GraphQL APIs
  slug: nacelle-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nacelle.png
json_schemas:
- name: AddressCreate
  property_count: 13
  slug: nacelle-address-create
- name: AddressUpdate
  property_count: 12
  slug: nacelle-address-update
- name: CredentialsRequest represents the request to create a new credentials.
  property_count: 2
  slug: nacelle-credentials-request
- name: Credentials holds information about client credentials.
  property_count: 6
  slug: nacelle-credentials
- name: FulfillmentCreate represents the details of a fulfillment.
  property_count: 15
  slug: nacelle-fulfillment-create
- name: FulfillmentUpdate represents the details of a fulfillment.
  property_count: 15
  slug: nacelle-fulfillment-update
- name: PayloadJWT represents the request to create a new public token.
  property_count: 3
  slug: nacelle-issue-request
- name: JWTResponse represents the structure of a JWT token response.
  property_count: 2
  slug: nacelle-issue-response
- name: MultiOrderCheckout represents the details of a multi-order/multi-cart.
  property_count: 20
  slug: nacelle-multi-order-checkout
- name: OrderCheckout represents the details of an order/order-checkout.
  property_count: 26
  slug: nacelle-order-checkout
- name: OrderItemUpdate represents the details of an order item.
  property_count: 13
  slug: nacelle-order-item-update
- name: PaymentUpdate contains information about an order payment.
  property_count: 11
  slug: nacelle-payment-update
- name: TokenRequest represents the request to create a new token.
  property_count: 4
  slug: nacelle-token-request
- name: Token represents the structure of an access token.
  property_count: 2
  slug: nacelle-token
jsonld:
- class_count: 50
  name: Nacelle Context
  property_count: 127
  slug: nacelle-context
layout: provider
modified: '2026-07-01'
name: Nacelle Delta
nav: Providers
network: true
overview: 'Nacelle Delta publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Nacelle Storefront Products API, Nacelle Storefront Product Collections API, Nacelle Storefront Content API, and 16 more. Tagged areas include Commerce, Headless Commerce, Composable Commerce, GraphQL, and Content.


  The Nacelle Delta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nacelle Delta''s developer surface includes changelog, getting-started guide, support, pricing, authentication, documentation, and 28 more developer resources.'
plans:
- name: Nacelle Delta Plans Pricing
  plan_count: 2
  slug: nacelle-plans-pricing
- name: Nacelle Delta Price Estimates
  plan_count: 0
  slug: nacelle-price-estimates
random_paper: 4
rate_limits:
- limit_count: 3
  name: Nacelle Delta Rate Limits
  slug: nacelle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Nacelle Delta API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 8
  slug: nacelle-rules
scopes:
- name: Nacelle Delta Scopes
  scope_count: 2
  slug: nacelle-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.85
  coverage:
    artifact_dirs: 38
    catalog_earned: 79.8
    catalog_earned_first_party: 8.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.6
  facets:
    access_clarity: 38.3
    contract_governance: 17.4
    contract_quality: 76.3
    developer_ergonomics: 58.6
    discoverability: 78.6
    operational_transparency: 50.0
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 42.9
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nacelle/nacelle-2026-08-07T184601.png
security:
- kind: authentication
  name: Nacelle Delta Authentication
  slug: nacelle-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nacelle Delta Domain Security
  slug: nacelle-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Nacelle Delta Vulnerability Disclosure
  slug: nacelle-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nacelle Delta Trust Center
  slug: nacelle-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: nacelle-create-and-capture-paymentintent
  slug: nacelle-create-and-capture-paymentintent
- name: nacelle-create-multiorder
  slug: nacelle-create-multiorder
- name: nacelle-fulfillments-create-update
  slug: nacelle-fulfillments-create-update
- name: get-index
  slug: nacelle-get-index-skill
slug: nacelle
tags:
- Commerce
- Headless Commerce
- Composable Commerce
- GraphQL
- Content
- Data Indexing
website: https://nacelle.com/
---
