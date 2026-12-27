---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: PoloTab Agentic Access
  operation_count: 102
  slug: polotab-agentic-access
  summary_line: 102 operations · 58 acting
api_count: 1
apis:
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: In order to make any requests to the PoloTab API, you must first authenticate your requests using a restaurant's bearer token. This token is unique to each restaurant and app. So if your app manages m
  name: PoloTab Authentication API
  slug: polotab-authentication-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: 'Read B2B-enabled items, base B2B prices, and effective customer prices, or create a new B2B price for the authenticated restaurant. Requires a restaurant bearer token and the `b2b_sales` add-on on an '
  name: PoloTab B2B Catalog API
  slug: polotab-b2b-catalog-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Manage customers shared by this restaurant's chain. Requires the `b2b_sales` add-on on an active or trial subscription; otherwise returns 403 with `B2B_ADD_ON_REQUIRED`. Lists include disabled custome
  name: PoloTab B2B Customers API
  slug: polotab-b2b-customers-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: View this restaurant's cash-register operations.
  name: PoloTab Cash Register Operations API
  slug: polotab-cash-register-operations-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing sales and distribution channels such as POS, Web site, a delivery app, etc. These APIs support the configuration of different service channels. They enable channel-specific menu
  name: PoloTab Channels API
  slug: polotab-channels-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Record and manage this restaurant's clock-in and clock-out events.
  name: PoloTab Employee Clock Events API
  slug: polotab-employee-clock-events-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Manage this restaurant's employees and shared chain staff.
  name: PoloTab Employees API
  slug: polotab-employees-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Query and manage preparation stock and record productions. Requires the **Inventory** add-on with an active subscription or trial; otherwise returns `403 INVENTORY_ADD_ON_REQUIRED`. Stock and producti
  name: PoloTab Inventory API
  slug: polotab-inventory-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing individual menu items and their details. Items are the foundational building blocks of a restaurant's menu. Each item represents a specific product and/or modifier. Items within
  name: PoloTab Items API
  slug: polotab-items-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: 'Endpoints for managing complete restaurant menus and their configurations. A menu is a collection of items such as "Appetizers", "Entrees", "Desserts", "Beverages", "Sides" etc. By default, menus are '
  name: PoloTab Menu API
  slug: polotab-menu-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for organizing menus into logical categories and sections. These APIs allow restaurants to group menus (such as "Appetizers", "Entrees", "Desserts", "Beverages", "Sides") into broader groups
  name: PoloTab Menu groups API
  slug: polotab-menu-groups-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing modifier groups and their configurations. Modifier groups are used to group items (such as toppings, or preparation options) into logical groups that can be applied to menus and
  name: PoloTab Modifier groups API
  slug: polotab-modifier-groups-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for comprehensive order management throughout the entire lifecycle. These APIs support order creation, modification, status updates, fulfillment tracking, and historical order data. They han
  name: PoloTab Orders API
  slug: polotab-orders-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing POS push notifications. These APIs allow you to push notifications to a specific terminal within a restaurant.
  name: PoloTab Push Notifications API
  slug: polotab-push-notifications-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for restaurant management. Restaurants represent physical locations. Restaurant entities belongs to a chain. Restaurant entities can have multiple child virtual locations.
  name: PoloTab Restaurants API
  slug: polotab-restaurants-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for configuring restaurant and virtual location schedules. These APIs manage operating hours. They currently support only recurring schedules for restaurants and virtual locations.
  name: PoloTab Schedules API
  slug: polotab-schedules-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing size groups and their configurations. Size groups are used to group sizes (such as small, medium, large) into logical groups that can be applied to menus and/or other items, ena
  name: PoloTab Size groups API
  slug: polotab-size-groups-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: All points of sale (POS) are connected to the PoloTab API using REST APIs as well as sockets. When an order is created, updated, or deleted, the API will notify the POS via a socket connection. Throug
  name: PoloTab Socket API
  slug: polotab-socket-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing tax rules and their configurations. These APIs allow restaurants to create and organize tax rules.
  name: PoloTab Taxes API
  slug: polotab-taxes-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: List this restaurant's terminals to find the terminalId for a clock event.
  name: PoloTab Terminals API
  slug: polotab-terminals-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing temporarily unavailable items. These APIs handle the marking and tracking of items that are temporarily out of stock or unavailable. They support scheduled unavailability period
  name: PoloTab Unavailable entities API
  slug: polotab-unavailable-entities-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: Endpoints for managing virtual locations. A virtual location is a digital-only restaurant presence that may operate from existing physical locations but maintain separate branding, menus, and operatio
  name: PoloTab Virtual locations API
  slug: polotab-virtual-locations-api
- baseURL: https://api.polotab.com/
  baseurl_source: declared
  description: PoloTab offers webhooks to provide real-time notifications about events occurring in the system. Open your app in the [developer console](https://developer.polotab.com/console), configure your endpoin
  name: PoloTab Webhooks API
  slug: polotab-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Polotab Webhooks
  slug: polotab-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/polotab/agentic-access/polotab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polotab-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/polotab/plans/polotab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polotab-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/polotab/rules/polotab-rules.yml
  title: ''
  type: Spectral
  url: rules/polotab-rules.yml
- group: design
  href: https://artifacts.apis.io/polotab/json-ld/polotab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polotab-context.jsonld
- group: design
  href: https://artifacts.apis.io/polotab/vocabulary/polotab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polotab-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polotab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polotab/asyncapi/polotab-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/polotab-webhooks.yml
- group: design
  href: https://artifacts.apis.io/polotab/data-model/polotab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polotab-data-model.yml
- group: design
  href: https://artifacts.apis.io/polotab/conventions/polotab-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/polotab-conventions.yml
- group: design
  href: https://artifacts.apis.io/polotab/conventions/polotab-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polotab-conventions.yml
- group: start
  href: https://artifacts.apis.io/polotab/sandbox/polotab-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/polotab-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/polotab/security/polotab-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/polotab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polotab/authentication/polotab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polotab-authentication.yml
- group: design
  href: https://artifacts.apis.io/polotab/lifecycle/polotab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polotab-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polotab/errors/polotab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polotab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polotab/conformance/polotab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polotab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polotab/llms/polotab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polotab-llms.txt
- group: auth
  href: https://artifacts.apis.io/polotab/well-known/polotab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polotab-security.txt
- group: auth
  href: https://artifacts.apis.io/polotab/well-known/polotab-polotab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polotab-polotab-security.txt
- group: agent
  href: https://artifacts.apis.io/polotab/well-known/polotab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polotab-well-known.yml
- group: other
  href: https://artifacts.apis.io/polotab/hosts/polotab-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polotab-hosts.yml
- group: build
  href: https://artifacts.apis.io/polotab/integrations/polotab-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/polotab-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/polotab/security/polotab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polotab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polotab/security/polotab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polotab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polotab.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.polotab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.polotab.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.polotab.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.polotab.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.polotab.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.polotab.com/planes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polotab.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polotab.com/aviso-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://www.polotab.com/soporte
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PoloPay
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.polotab.com/aviso-de-privacidad
created: '2026-12-23'
description: PoloTab is a Mexican point-of-sale (POS) platform for cafes, restaurants, ice-cream shops and food and beverage businesses, founded in 2022 and backed by Y Combinator (operating entity PoloPay Inc.). It combines order taking, kitchen display, inventory with recipes, CFDI 4.0 electronic invoicing, real-time reports, integrated card payments and delivery, and keeps taking orders without internet. Its public PoloTab API lets installed apps and account integrations manage restaurants, menus, items, orders, employees, cash register operations, B2B customers and inventory, with webhooks for change events.
image: https://www.polotab.com/linkImagenes/linkHome.jpg
json_schemas:
- name: menuGroupsResponse
  property_count: 9
  slug: polotab-menu-groups-response
- name: modifierGroupResponse
  property_count: 11
  slug: polotab-modifier-group-response
- name: modifierItem
  property_count: 18
  slug: polotab-modifier-item
- name: orderCreateBody
  property_count: 27
  slug: polotab-order-create-body
- name: orderResponse
  property_count: 41
  slug: polotab-order-response
- name: sizeGroupGetAllResponse
  property_count: 9
  slug: polotab-size-group-get-all-response
jsonld:
- class_count: 120
  name: Polotab Context
  property_count: 193
  slug: polotab-context
layout: provider
modified: '2026-12-23'
name: PoloTab
nav: Providers
network: true
overview: 'PoloTab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Authentication API, B2B Catalog API, B2B Customers API, and 20 more. Tagged areas include Company, Point-of-Sale, Restaurant, Food and Beverage, and Order.


  The PoloTab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PoloTab''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: PoloTab Plans Pricing
  plan_count: 3
  slug: polotab-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: PoloTab Rate Limits
  slug: polotab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PoloTab API Rules
  rule_count: 58
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 17
  slug: polotab-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.76
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.1
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 21.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: PoloTab Authentication
  slug: polotab-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PoloTab Domain Security
  slug: polotab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PoloTab Vulnerability Disclosure
  slug: polotab-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: polotab-create-and-get-b2b-customer
  slug: polotab-create-and-get-b2b-customer
  url: https://artifacts.apis.io/polotab/skills/polotab-create-and-get-b2b-customer.md
- name: polotab-create-and-get-employee
  slug: polotab-create-and-get-employee
  url: https://artifacts.apis.io/polotab/skills/polotab-create-and-get-employee.md
- name: polotab-item-crud
  slug: polotab-item-crud
  url: https://artifacts.apis.io/polotab/skills/polotab-item-crud.md
- name: polotab-order-lifecycle
  slug: polotab-order-lifecycle
  url: https://artifacts.apis.io/polotab/skills/polotab-order-lifecycle.md
- name: polotab-register-production
  slug: polotab-register-production
  url: https://artifacts.apis.io/polotab/skills/polotab-register-production.md
slug: polotab
tags:
- Company
- Point-of-Sale
- Restaurant
- Food and Beverage
- Order
- Menus
- Inventory
- Webhook
- Mexico
website: https://www.polotab.com/
---
