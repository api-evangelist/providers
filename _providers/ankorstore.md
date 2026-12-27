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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: The Applications API from Ankorstore — 1 operation(s) for applications.
  name: Ankorstore Applications API
  slug: ankorstore-applications-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: The Brands API from Ankorstore — 8 operation(s) for brands.
  name: Ankorstore Brands API
  slug: ankorstore-brands-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: 'ℹ️ This section describes the API endpoints that you can use to manage your catalog resources, such as products, product variants etc. ## 💡 Working with Products Here you will find information about t'
  name: Ankorstore Catalog API
  slug: ankorstore-catalog-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: The Catalog Exchange API from Ankorstore — 3 operation(s) for catalog exchange.
  name: Ankorstore Catalog Exchange API
  slug: ankorstore-catalog-exchange-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: '## 👋 Getting Started The catalogue integration process relies on the concept of operations. An operation is a batch of records representing the products to create, update or delete. The completion sta'
  name: Ankorstore Catalog Integrations API
  slug: ankorstore-catalog-integrations-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: ℹ️ Here you can find the endpoints which are currently deprecated and will be removed in the future versions of the API. We strongly encourage you to migrate away from these endpoints in order to prev
  name: Ankorstore Deprecated API
  slug: ankorstore-deprecated-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: 'ℹ️ Here you can find the information and endpoint specification related to fulfillment of the orders. ## 💡 About Fulfillment _Fulfillment_ is the process of preparing and shipping orders to customers '
  name: Ankorstore Fulfillment API
  slug: ankorstore-fulfillment-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  conformant_ops: 1
  description: 'ℹ️ This section contains general-purpose endpoints that are transversal to the system. These endpoints provide reference data useful across different integration scenarios. ## 💡 Currency Rates The cur'
  name: Ankorstore General API
  slug: ankorstore-general-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: The Integration API from Ankorstore — 1 operation(s) for integration.
  name: Ankorstore Integration API
  slug: ankorstore-integration-api
- baseURL: http://www.ankorlocal.com:8000
  baseurl_source: declared
  description: The Locations API from Ankorstore — 1 operation(s) for locations.
  name: Ankorstore Locations API
  slug: ankorstore-locations-api
- baseURL: http://www.ankorlocal.com:8000
  baseurl_source: declared
  description: Operations for documents linked to fulfillment requests
  name: Ankorstore Media API
  slug: ankorstore-media-api
- baseURL: http://www.ankorlocal.com:8000
  baseurl_source: declared
  description: The Movements API from Ankorstore — 2 operation(s) for movements.
  name: Ankorstore Movements API
  slug: ankorstore-movements-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: ℹ️ This section of API allows to manage different types of orders in the system. Depending on the order type, there are different endpoints available to manage them. Before starting to work with the A
  name: Ankorstore Ordering API
  slug: ankorstore-ordering-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: ℹ️ This section describes the API endpoints for managing _OrderPay_ orders and customers. OrderPay allows brands to create and manage orders for their own customers, handle payments, and track order l
  name: Ankorstore OrderPay API
  slug: ankorstore-orderpay-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: ℹ️ Here your can find endpoints related to different types of shipping, available on the platform. <div class="warning"> Please note, that shipping information described here is only available for _In
  name: Ankorstore Shipping API
  slug: ankorstore-shipping-api
- baseURL: http://www.ankorlocal.com:8000
  baseurl_source: declared
  description: The State API from Ankorstore — 1 operation(s) for state.
  name: Ankorstore State API
  slug: ankorstore-state-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: The Stock Management API from Ankorstore — 1 operation(s) for stock management.
  name: Ankorstore Stock Management API
  slug: ankorstore-stock-management-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: 'ℹ️ This section is dedicated to the testing API during development process. The listed endpoints are **not available** on production environment. ### Creating Test Orders When using the public sandbox'
  name: Ankorstore Testing API
  slug: ankorstore-testing-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: 'ℹ️ This section describes the API endpoints for retrieving user and platform configuration. ## 💡 User Configuration The user configuration endpoints return locale and currency settings for the authent'
  name: Ankorstore User API
  slug: ankorstore-user-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Users API from Ankorstore — 1 operation(s) for users.
  name: Ankorstore Users API
  slug: ankorstore-users-api
- baseURL: https://www.public.ankorstore-sandbox.com
  baseurl_source: declared
  description: 'ℹ️ This section describes the API endpoints which can be used for managing webhook subscriptions. ## 💡 Overview In order to be able to manage Webhook Subscriptions via API you should understand the re'
  name: Ankorstore Webhooks API
  slug: ankorstore-webhooks-api
artifact_total: 50
asyncapis:
- description: ''
  name: Ankorstore Webhooks
  slug: ankorstore-webhooks
collections:
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications API
  slug: open-ankorstore-applications-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Brands API
  slug: open-ankorstore-brands-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Catalog API
  slug: open-ankorstore-catalog-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Catalog Exchange API
  slug: open-ankorstore-catalog-exchange-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Catalog Integrations API
  slug: open-ankorstore-catalog-integrations-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Deprecated API
  slug: open-ankorstore-deprecated-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Fulfillment API
  slug: open-ankorstore-fulfillment-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications General API
  slug: open-ankorstore-general-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Integration API
  slug: open-ankorstore-integration-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Locations API
  slug: open-ankorstore-locations-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Media API
  slug: open-ankorstore-media-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Movements API
  slug: open-ankorstore-movements-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Ordering API
  slug: open-ankorstore-ordering-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications OrderPay API
  slug: open-ankorstore-orderpay-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Shipping API
  slug: open-ankorstore-shipping-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications State API
  slug: open-ankorstore-state-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Stock Management API
  slug: open-ankorstore-stock-management-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Testing API
  slug: open-ankorstore-testing-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications User API
  slug: open-ankorstore-user-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Users API
  slug: open-ankorstore-users-api
- collection_type: open
  name: Ankorstore Stock Tracking and Logistics Applications Webhooks API
  slug: open-ankorstore-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/ankorstore/capabilities/ankorstore-capability-edges.yml
  title: Ankorstore Business Capability Map
  type: CapabilityMap
  url: capabilities/ankorstore-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ankorstore/overlays/ankorstore-astral-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ankorstore-astral-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://ankorstore.github.io/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://ankorstore.github.io/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ankorstore.github.io/api-docs/#section/Getting-Started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ankorstore
- group: start
  title: ''
  type: SignUp
  url: https://www.ankorstore.com/register
- group: operate
  title: ''
  type: Support
  url: mailto:api@ankorstore.com
- group: auth
  href: https://artifacts.apis.io/ankorstore/authentication/ankorstore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ankorstore-authentication.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/conventions/ankorstore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ankorstore-conventions.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/conventions/ankorstore-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ankorstore-conventions.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/errors/ankorstore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ankorstore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/errors/ankorstore-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/ankorstore-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/lifecycle/ankorstore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ankorstore-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ankorstore/lifecycle/ankorstore-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ankorstore-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ankorstore/changelog/ankorstore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ankorstore-changelog.yml
- group: operate
  href: https://artifacts.apis.io/ankorstore/conventions/ankorstore-conventions.yml
  title: ''
  type: RateLimits
  url: conventions/ankorstore-conventions.yml
- group: start
  href: https://artifacts.apis.io/ankorstore/sandbox/ankorstore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ankorstore-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/asyncapi/ankorstore-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ankorstore-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/data-model/ankorstore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ankorstore-data-model.yml
- group: design
  href: https://artifacts.apis.io/ankorstore/conformance/ankorstore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ankorstore-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ankorstore/mcp/ankorstore-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ankorstore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ankorstore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ankorstore/packages/ankorstore-packages.yml
  title: ''
  type: Packages
  url: packages/ankorstore-packages.yml
- group: agent
  href: https://artifacts.apis.io/ankorstore/llms/ankorstore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ankorstore-llms.txt
- group: auth
  href: https://artifacts.apis.io/ankorstore/security/ankorstore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ankorstore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ankorstore.com
created: '2026-07-17'
description: 'Ankorstore is a European B2B wholesale marketplace that connects independent brands with independent retailers across Europe. Its public developer platform lets brands and their technical partners programmatically manage their presence on the marketplace: sync product catalogs and stock, update prices, process and transition orders, request shipping quotes and schedule pickups, manage Ankorstore Fulfillment Center replenishments, run OrderPay flows for a brand''s own customers, and subscribe to real-time webhook notifications. The API is built on the JSON:API specification, secured with OAuth2 client credentials, and ships alongside the ASTRAL stock-tracking/logistics API and a fulfillment media service, with a public sandbox environment and a downloadable mock server for testing.'
image: https://cdn.ankorstore.com/images/logo/logo-black.svg
layout: provider
modified: '2026-07-17'
name: Ankorstore
nav: Providers
network: true
overview: 'Ankorstore publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Applications API, Brands API, Catalog API, and 18 more. Tagged areas include Company, Retail, Wholesale, Marketplace, and E-Commerce.


  The Ankorstore catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ankorstore''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, changelog, and 20 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Ankorstore API Rules
  rule_count: 74
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 25
  slug: ankorstore-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.4
  coverage:
    artifact_dirs: 28
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 41.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 4.8
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ankorstore/ankorstore-2026-07-25T200257.png
security:
- kind: authentication
  name: Ankorstore Authentication
  slug: ankorstore-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Ankorstore Domain Security
  slug: ankorstore-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: Sync catalog and stock
  slug: ankorstore-catalog-sync
  url: https://artifacts.apis.io/ankorstore/skills/ankorstore-catalog-sync.md
- name: Replenish and track fulfillment
  slug: ankorstore-fulfillment-replenishment
  url: https://artifacts.apis.io/ankorstore/skills/ankorstore-fulfillment-replenishment.md
- name: Process and ship an order
  slug: ankorstore-order-processing
  url: https://artifacts.apis.io/ankorstore/skills/ankorstore-order-processing.md
- name: Subscribe to order webhooks
  slug: ankorstore-webhook-subscription
  url: https://artifacts.apis.io/ankorstore/skills/ankorstore-webhook-subscription.md
slug: ankorstore
tags:
- Company
- Retail
- Wholesale
- Marketplace
- E-Commerce
- Ordering
- Fulfillment
- Catalog
- Webhook
- JSON:API
website: https://www.ankorstore.com
---
