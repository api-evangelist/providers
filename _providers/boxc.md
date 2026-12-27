---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    consent_identity: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Boxc Agentic Access
  operation_count: 92
  slug: boxc-agentic-access
  summary_line: 92 operations · 53 acting
api_count: 1
apis:
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: Calculate the landed cost of a shipment. This is a quick way to calculate the duties and taxes owed for a shipment without having to create one.
  name: Boxc CalculateDuty API
  slug: boxc-calculateduty-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Classify resource permits a user to retrieve the <em>most likely</em> HS code and description for one or more products. Each successful request costs $0.05 (USD) regardless of the number of produc
  name: Boxc Classify API
  slug: boxc-classify-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Credentials resource allows users to store their own carrier account secrets securely. This gives users the ability to reuse their credentials without providing actual secret values in every singl
  name: Boxc Credentials API
  slug: boxc-credentials-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: Not to be confused with Fulfillment [Products](/#tag/Products), Customs Products are for clearing shipments containing regulated items like Food and Cosmetics (PGA). Customs Products contain informati
  name: Boxc CustomsProducts API
  slug: boxc-customsproducts-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: 'The Estimate resource allows a user to retrieve the estimated cost of shipping a package based on weight, dimensions, entry point, destination, and other parameters. No services will be returned if a '
  name: Boxc Estimate API
  slug: boxc-estimate-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Inbound resource is part of the fulfillment component and allows customers to restock their products at warehouses operated by BoxC. An inbound shipment's products can't be modified after creation
  name: Boxc Inbound API
  slug: boxc-inbound-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: Invoices and statements are generated weekly and include a summary of all transactions between the invoice's `start_date` and `end_date`. Users can export an itemized list of all transactions for a bi
  name: Boxc Invoices API
  slug: boxc-invoices-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Labels resource allows a user to create, cancel, retrieve, and track labels for shipments. A label can't be created if there is already an uncancelled or processed label for the shipment. Labels t
  name: Boxc Labels API
  slug: boxc-labels-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Manifests resource is used for generating the paperwork required for dropping off Overpacks at a [collection center](/#tag/EntryPoints) or carrier facility at the end of the day. It also transmits
  name: Boxc Manifests API
  slug: boxc-manifests-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Orders resource allows you to create, read, update, and delete orders that are meant to be fulfilled by BoxC. If you wish to manually create an order for a third party shop you must provide the `s
  name: Boxc Orders API
  slug: boxc-orders-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Overpacks resource allows a user to combine many Shipments into one object for faster clearance with BoxC and Customs. An overpack can be a carton, container, pallet, or bag. Regardless, it must c
  name: Boxc Overpacks API
  slug: boxc-overpacks-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Products resource allows users to add their products to the BoxC system. A product can have one or more Stock Keeping Units (SKUs). This gives users the ability to link their different shops' SKUs
  name: Boxc Products API
  slug: boxc-products-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Reshipments resource allows you to reship one or more returned packages at a time from a BoxC warehouse. When a reshipment is created the `status` of all included returns will change to "Reshippin
  name: Boxc Reshipments API
  slug: boxc-reshipments-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: 'The Returns resource allows a user to retrieve a list of returned shipments processed at a BoxC warehouse. Users may verify, [reship](/#tag/Reshipments), or discard their returns. Discarding a return '
  name: Boxc Returns API
  slug: boxc-returns-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: 'The Shipments resource allows a user to create, update, retrieve, and delete shipments. Only test shipments and shipments without labels can be deleted. Shipments with uncancelled or processed labels '
  name: Boxc Shipments API
  slug: boxc-shipments-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: 'The Shops resource allows a user to manage their fulfillment shop. A shop with orders or SKUs cannot be deleted. Clients should use a third party platform for integrating their ecommerce marketplaces '
  name: Boxc Shops API
  slug: boxc-shops-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Track resource allows clients to retrieve tracking events for shipments by their tracking number. You may only track one shipment per request. This endpoint is rate limited. Some shipments may hav
  name: Boxc Track API
  slug: boxc-track-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Users resources allows an application to retrieve information about the tokenized user such as balances, personal/company address, and subscriptions. Only the addresses can be updated by applicati
  name: Boxc Users API
  slug: boxc-users-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Warehouses resource allows you to retrieve location and identity information for a single warehouse or all warehouses. You should query this endpoint to retrieve an active list of fulfillment ware
  name: Boxc Warehouses API
  slug: boxc-warehouses-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Webhooks resource allows applications to subscribe to topics and receive events for users. Events are pushed to the webhook's `address` with a payload by issuing an HTTP POST request each time. **
  name: Boxc Webhooks API
  slug: boxc-webhooks-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: Use this resource to determine if a product is PGA. Your balance will be debited $0.03 for each `hs_code` submitted.
  name: Boxc PGA API
  slug: boxc-pga-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: Waybills allow commercial and postal clients to transmit pre-alert data to BoxC. Manifests are grouped together under one waybill so that all related overpacks and shipments (parcels) are linked. Both
  name: Boxc Waybills API
  slug: boxc-waybills-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: An entry point is the drop off location / origin for your shipments which affects your rates and the routes available. The `entry_point.id` is required when creating a shipment. You must query this en
  name: Boxc Entry Points API
  slug: boxc-entry-points-api
- baseURL: https://api.boxc.com/v1
  baseurl_source: declared
  description: The Validate Address resource permits a user to validate and retrieve the most likely matches of provided postal addresses. Each successful validation costs $0.03 (USD).
  name: Boxc Validate Address API
  slug: boxc-validate-address-api
artifact_total: 57
asyncapis:
- description: ''
  name: Boxc Webhooks
  slug: boxc-webhooks
collections:
- collection_type: open
  name: BoxC CalculateDuty API
  slug: open-boxc-calculateduty-api
- collection_type: open
  name: BoxC CalculateDuty Classify API
  slug: open-boxc-classify-api
- collection_type: open
  name: BoxC CalculateDuty Credentials API
  slug: open-boxc-credentials-api
- collection_type: open
  name: BoxC CalculateDuty CustomsProducts API
  slug: open-boxc-customsproducts-api
- collection_type: open
  name: BoxC CalculateDuty EntryPoints API
  slug: open-boxc-entrypoints-api
- collection_type: open
  name: BoxC CalculateDuty Estimate API
  slug: open-boxc-estimate-api
- collection_type: open
  name: BoxC CalculateDuty Inbound API
  slug: open-boxc-inbound-api
- collection_type: open
  name: BoxC CalculateDuty Invoices API
  slug: open-boxc-invoices-api
- collection_type: open
  name: BoxC CalculateDuty Labels API
  slug: open-boxc-labels-api
- collection_type: open
  name: BoxC CalculateDuty Manifests API
  slug: open-boxc-manifests-api
- collection_type: open
  name: BoxC CalculateDuty Orders API
  slug: open-boxc-orders-api
- collection_type: open
  name: BoxC CalculateDuty Overpacks API
  slug: open-boxc-overpacks-api
- collection_type: open
  name: BoxC CalculateDuty Products API
  slug: open-boxc-products-api
- collection_type: open
  name: BoxC CalculateDuty Reshipments API
  slug: open-boxc-reshipments-api
- collection_type: open
  name: BoxC CalculateDuty Returns API
  slug: open-boxc-returns-api
- collection_type: open
  name: BoxC CalculateDuty Shipments API
  slug: open-boxc-shipments-api
- collection_type: open
  name: BoxC CalculateDuty Shops API
  slug: open-boxc-shops-api
- collection_type: open
  name: BoxC CalculateDuty Track API
  slug: open-boxc-track-api
- collection_type: open
  name: BoxC CalculateDuty Users API
  slug: open-boxc-users-api
- collection_type: open
  name: BoxC CalculateDuty ValidateAddress API
  slug: open-boxc-validateaddress-api
- collection_type: open
  name: BoxC CalculateDuty Warehouses API
  slug: open-boxc-warehouses-api
- collection_type: open
  name: BoxC CalculateDuty Webhooks API
  slug: open-boxc-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/boxc/capabilities/boxc-capability-edges.yml
  title: Boxc Business Capability Map
  type: CapabilityMap
  url: capabilities/boxc-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://boxc.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.boxc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.boxc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.boxc.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.boxc.com/#tag/Introduction
- group: operate
  title: ''
  type: Support
  url: https://support.boxc.com/support/solutions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boxc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boxc.com/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://accounts.boxc.com
- group: docs
  href: https://artifacts.apis.io/boxc/openapi/_original/boxc-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/boxc-openapi.yml
- group: auth
  href: https://artifacts.apis.io/boxc/authentication/boxc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boxc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boxc/scopes/boxc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boxc-scopes.yml
- group: design
  href: https://artifacts.apis.io/boxc/conventions/boxc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boxc-conventions.yml
- group: operate
  href: https://artifacts.apis.io/boxc/conventions/boxc-conventions.yml
  title: ''
  type: RateLimits
  url: conventions/boxc-conventions.yml
- group: design
  href: https://artifacts.apis.io/boxc/errors/boxc-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/boxc-error-codes.yml
- group: design
  href: https://artifacts.apis.io/boxc/lifecycle/boxc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boxc-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/boxc/changelog/boxc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/boxc-changelog.yml
- group: design
  href: https://artifacts.apis.io/boxc/asyncapi/boxc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/boxc-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/boxc/mcp/boxc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/boxc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boxc/well-known/boxc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boxc-well-known.yml
- group: build
  href: https://artifacts.apis.io/boxc/packages/boxc-packages.yml
  title: ''
  type: Packages
  url: packages/boxc-packages.yml
- group: design
  href: https://artifacts.apis.io/boxc/conformance/boxc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boxc-conformance.yml
- group: design
  href: https://artifacts.apis.io/boxc/data-model/boxc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boxc-data-model.yml
- group: start
  href: https://artifacts.apis.io/boxc/sandbox/boxc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/boxc-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/boxc/llms/boxc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boxc-llms.txt
- group: other
  href: https://artifacts.apis.io/boxc/overlays/boxc-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/boxc-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/boxc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/boxc/security/boxc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boxc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/boxc/agentic-access/boxc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boxc-agentic-access.yml
created: '2026-07-17'
description: BoxC (BoxC Logistics, Inc.) is an international e-commerce logistics management platform. Its single RESTful API drives cross-border ecommerce by integrating dozens of carriers, customs clearance, duties and taxes, warehousing and fulfillment, and returns through one integration. A routing engine can complete every leg of a shipment's journey or only selected steps on the merchant's behalf. The v1 API (currently 1.123) exposes 83 operations across 34 resources including Shipments, Labels, Orders, Products, Shops, Warehouses, Manifests, Overpacks, Inbound, Returns, Reshipments, Webhooks, Carrier Credentials, Customs Products, Entry Points, Tracking, Calculate Duty, Validate Address, and Classify. Authentication is OAuth 2.0 / OpenID Connect with RS256 JWT bearer tokens.
image: https://storage.googleapis.com/boxc_cdn/public/boxc-logo.png
layout: provider
modified: '2026-07-18'
name: Boxc
nav: Providers
network: true
overview: 'Boxc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including CalculateDuty API, Classify API, Credentials API, and 21 more. Tagged areas include Company, Logistics, Shipping, E-Commerce, and Cross-Border.


  The Boxc catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Boxc''s developer surface includes documentation, API reference, getting-started guide, support, authentication, changelog, sandbox, and 23 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Boxc API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 14
  slug: boxc-rules
scopes:
- name: Boxc Scopes
  scope_count: 19
  slug: boxc-scopes
  summary_line: 19 scopes · authorizationCode
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/boxc/boxc-2026-07-25T203656.png
security:
- kind: authentication
  name: Boxc Authentication
  slug: boxc-authentication
  summary_line: oauth2/openIdConnect/http · 2 schemes
- kind: domain-security
  name: Boxc Domain Security
  slug: boxc-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: Calculate landed cost (duties and taxes)
  slug: boxc-calculate-landed-cost
  url: https://artifacts.apis.io/boxc/skills/boxc-calculate-landed-cost.md
- name: Create and label an international shipment
  slug: boxc-create-and-label-shipment
  url: https://artifacts.apis.io/boxc/skills/boxc-create-and-label-shipment.md
- name: Import and fulfill an order
  slug: boxc-fulfill-order
  url: https://artifacts.apis.io/boxc/skills/boxc-fulfill-order.md
- name: Subscribe to and verify webhooks
  slug: boxc-subscribe-webhooks
  url: https://artifacts.apis.io/boxc/skills/boxc-subscribe-webhooks.md
- name: Track a shipment
  slug: boxc-track-shipment
  url: https://artifacts.apis.io/boxc/skills/boxc-track-shipment.md
slug: boxc
tags:
- Company
- Logistics
- Shipping
- E-Commerce
- Cross-Border
- Fulfillment
- Customs
- Tracking
- Webhook
website: https://boxc.com
---
