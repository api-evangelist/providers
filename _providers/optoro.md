---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Optoro Agentic Access
  operation_count: 32
  slug: optoro-agentic-access
  summary_line: 32 operations · 23 acting
api_count: 17
apis:
- baseURL: https://catalogs.optiturn.com
  baseurl_source: contract
  description: The Catalog Entry Updates API from Optoro — 1 operation(s) for catalog entry updates.
  name: Optoro Catalog Entry Updates API
  phrasing_intents:
  - id: catalogEntryUpdate
    intent: Create or update a catalog entry
    question: How do I add a new product to the catalog by SKU?
  phrasing_ops: 1
  slug: optoro-catalog-entry-updates-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Dispositions API from Optoro — 1 operation(s) for dispositions.
  name: Optoro Dispositions API
  phrasing_intents:
  - id: dispositions
    intent: Post a unit's disposition update
    question: How do I record that a returned unit moved from one disposition to another?
  phrasing_ops: 1
  slug: optoro-dispositions-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Drop Shipment Cancellation API from Optoro — 1 operation(s) for drop shipment cancellation.
  name: Optoro Drop Shipment Cancellation API
  phrasing_intents:
  - id: drop_shipment_cancellation
    intent: Post a drop shipment cancellation
    question: How does a client tell OptiTurn an order was cancelled after drop shipment?
  phrasing_ops: 1
  slug: optoro-drop-shipment-cancellation-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Drop Shipment Confirmation API from Optoro — 1 operation(s) for drop shipment confirmation.
  name: Optoro Drop Shipment Confirmation API
  phrasing_intents:
  - id: drop_shipment_confirmation
    intent: Confirm a drop-ship shipment
    question: How does a client confirm a drop-ship order was shipped?
  phrasing_ops: 1
  slug: optoro-drop-shipment-confirmation-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Drop Shipment Partial Cancellation API from Optoro — 1 operation(s) for drop shipment partial cancellation.
  name: Optoro Drop Shipment Partial Cancellation API
  phrasing_intents:
  - id: drop_shipment_partial_cancellation
    intent: Cancel part of a drop-shipment order
    question: Can I cancel only part of a drop-shipment order?
  phrasing_ops: 1
  slug: optoro-drop-shipment-partial-cancellation-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Exchange Orders API from Optoro — 1 operation(s) for exchange orders.
  name: Optoro Exchange Orders API
  phrasing_intents:
  - id: exchange_orders
    intent: Create an exchange order
    question: How do I create an exchange order for a returned item?
  phrasing_ops: 1
  slug: optoro-exchange-orders-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The External Bin Changes API from Optoro — 2 operation(s) for external bin changes.
  name: Optoro External Bin Changes API
  phrasing_intents:
  - id: createExternalBinChange
    intent: Perform a bin change for a unit or location
    question: How do I move a unit into a different location using its LP?
  - id: showExternalBinChange
    intent: Get bin-change details for a unit or location
    question: What sorting zone and slot does a unit need for bin change?
  phrasing_ops: 2
  slug: optoro-external-bin-changes-api
- baseURL: https://facilities.optiturn.com
  baseurl_source: contract
  description: The Facilities API from Optoro — 1 operation(s) for facilities.
  name: Optoro Facilities API
  phrasing_intents:
  - id: upsertFacility
    intent: Create or update a facility
    question: How do I add a new facility to Optoro?
  phrasing_ops: 1
  slug: optoro-facilities-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Final Dispositions API from Optoro — 1 operation(s) for final dispositions.
  name: Optoro Final Dispositions API
  phrasing_intents:
  - id: final_dispositions
    intent: Record a unit's final disposition
    question: How do I tell Optoro where a returned unit ended up?
  phrasing_ops: 1
  slug: optoro-final-dispositions-api
- baseURL: https://orders.optiturn.com
  baseurl_source: contract
  description: The Forward Orders API from Optoro — 1 operation(s) for forward orders.
  name: Optoro Forward Orders API
  phrasing_intents:
  - id: postForwardOrders
    intent: Create or update forward orders
    question: How do I send new orders from my system to Optoro?
  phrasing_ops: 1
  slug: optoro-forward-orders-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Inventory Receipt API from Optoro — 1 operation(s) for inventory receipt.
  name: Optoro Inventory Receipt API
  phrasing_intents:
  - id: postInventoryReceipt
    intent: Record a unit received against an ASN
    question: How do I tell Optiturn a unit was received against an ASN?
  phrasing_ops: 1
  slug: optoro-inventory-receipt-api
- baseURL: https://drop-ship.optiturn.com
  baseurl_source: contract
  description: The Listings API from Optoro — 2 operation(s) for listings.
  name: Optoro Listings API
  phrasing_intents:
  - id: listingsIndex
    intent: List drop ship listings
    question: Which products are available to ship on a given channel?
  - id: listingsShow
    intent: Get a drop ship listing
    question: What are the details of one listing?
  - id: listingsUpdate
    intent: Reduce a listing's quantity
    question: How do I take some units off a channel listing?
  phrasing_ops: 3
  slug: optoro-listings-api
- baseURL: https://drop-ship.optiturn.com
  baseurl_source: contract
  description: The Orders API from Optoro — 3 operation(s) for orders.
  name: Optoro Orders API
  phrasing_intents:
  - id: OrdersIndex
    intent: List pending payment orders
    question: Which of my pending payment orders were updated recently?
  - id: ordersCreate
    intent: Notify Optoro of a unit or lot purchase
    question: How do I tell Optoro that a customer bought a unit or lot?
  - id: batchOrdersCreate
    intent: Create orders in batches
    question: Can I create many orders in one request?
  - id: ordersShow
    intent: Get an order's details
    question: What are the details of a specific order?
  - id: ordersUpdate
    intent: Accept a pending payment order
    question: How do I accept a pending payment order?
  - id: ordersCancel
    intent: Cancel a pending payment order
    question: How do I cancel a pending payment order?
  phrasing_ops: 6
  slug: optoro-orders-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Outbound Asn API from Optoro — 1 operation(s) for outbound asn.
  name: Optoro Outbound Asn API
  phrasing_intents:
  - id: outbound_asns
    intent: Post an outbound ASN
    question: How do I tell Optoro a shipment is leaving the warehouse?
  phrasing_ops: 1
  slug: optoro-outbound-asn-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Returns Portal Orders API from Optoro — 1 operation(s) for returns portal orders.
  name: Optoro Returns Portal Orders API
  phrasing_intents:
  - id: returns_portal_orders
    intent: Create a returns portal order
    question: Can I create a returns portal order for a customer returning an item?
  phrasing_ops: 1
  slug: optoro-returns-portal-orders-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Rmas API from Optoro — 1 operation(s) for rmas.
  name: Optoro Rmas API
  phrasing_intents:
  - id: rmas
    intent: Report an RMA event
    question: How do I send an RMA event from the returns portal?
  phrasing_ops: 1
  slug: optoro-rmas-api
- baseURL: https://drop-ship.optiturn.com
  baseurl_source: contract
  description: The Shipments API from Optoro — 3 operation(s) for shipments.
  name: Optoro Shipments API
  phrasing_intents:
  - id: shipmentsIndex
    intent: List shipments updated since a time
    question: Which shipments were updated since a given time?
  - id: shipmentsShow
    intent: Get a shipment by tracking number
    question: What carrier shipped a package with a given tracking number?
  - id: shipmentsShowByIdentifier
    intent: List shipments for an order
    question: Which packages were shipped for a given order?
  phrasing_ops: 3
  slug: optoro-shipments-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Sku API from Optoro — 1 operation(s) for sku.
  name: Optoro Sku API
  phrasing_intents:
  - id: variants
    intent: List variants for an exchange
    question: What variants are available to exchange a returned item for?
  phrasing_ops: 1
  slug: optoro-sku-api
- baseURL: https://rtv.optiturn.com
  baseurl_source: contract
  description: The Vendor Updates API from Optoro — 1 operation(s) for vendor updates.
  name: Optoro Vendor Updates API
  phrasing_intents:
  - id: vendorUpdate
    intent: Create or update a vendor
    question: How do I add a new vendor to my RTV agreements?
  phrasing_ops: 1
  slug: optoro-vendor-updates-api
- baseURL: https://asn.optiturn.com
  baseurl_source: contract
  description: The Asns API from Optoro — 2 operation(s) for asns.
  name: Optoro Asns API
  phrasing_intents:
  - id: postAsns
    intent: Create an inbound advance shipping notice
    question: How do I tell Optoro an inbound shipment is on its way?
  - id: putAsnsByAsnNumber
    intent: Update an inbound advance shipping notice
    question: Can I change the status of an ASN after it's created?
  phrasing_ops: 2
  slug: optoro-asns-api
- baseURL: https://auth.optiturn.com
  baseurl_source: declared
  description: The Oauth API from Optoro — 1 operation(s) for oauth.
  name: Optoro OAUTH API
  phrasing_intents:
  - id: oauthTokenFetch
    intent: Get an access token for Optoro APIs
    question: How do I get an access token to call Optoro's other APIs?
  phrasing_ops: 1
  slug: optoro-oauth-api
artifact_total: 36
asyncapis:
- description: ''
  name: Optoro Webhooks
  slug: optoro-webhooks
common:
- group: other
  href: https://artifacts.apis.io/optoro/capabilities/optoro-capability-edges.yml
  title: Optoro Business Capability Map
  type: CapabilityMap
  url: capabilities/optoro-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-catalogs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-catalogs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-facilities-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-facilities-overlay.yaml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-rtv-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-rtv-overlay.yaml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-asn-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-asn-overlay.yaml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-external-bin-changes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-external-bin-changes-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/optoro/skills/optoro-drop-ship-order.md
  title: ''
  type: AgentSkill
  url: skills/optoro-drop-ship-order.md
- group: agent
  href: https://artifacts.apis.io/optoro/skills/optoro-returns-experience.md
  title: ''
  type: AgentSkill
  url: skills/optoro-returns-experience.md
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-returns-portal-orders-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-returns-portal-orders-overlay.yaml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-rmas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-rmas-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/optoro/agentic-access/optoro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optoro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/optoro/security/optoro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/optoro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optoro/security/optoro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optoro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optoro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.optoro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.optoro.com/content/api_overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.optoro.com/openapi/rmas/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.optoro.com/content/rx_integration_guide
- group: company
  title: ''
  type: Blog
  url: https://www.optoro.com/returns-blog/
- group: operate
  title: ''
  type: Support
  url: https://help.optoro.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optoro.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optoro.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://optiturn.com/session/new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/optoro
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optiturn.com/
- group: agent
  href: https://artifacts.apis.io/optoro/llms/optoro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optoro-llms.txt
- group: design
  href: https://artifacts.apis.io/optoro/asyncapi/optoro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/optoro-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/optoro/authentication/optoro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optoro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/optoro/scopes/optoro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/optoro-scopes.yml
- group: design
  href: https://artifacts.apis.io/optoro/conventions/optoro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optoro-conventions.yml
- group: design
  href: https://artifacts.apis.io/optoro/errors/optoro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optoro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optoro/lifecycle/optoro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optoro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/optoro/conformance/optoro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optoro-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.optoro.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.optoro.com/security/
- group: design
  href: https://artifacts.apis.io/optoro/data-model/optoro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optoro-data-model.yml
- group: start
  href: https://artifacts.apis.io/optoro/sandbox/optoro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/optoro-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/optoro/changelog/optoro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/optoro-changelog.yml
- group: operate
  href: https://artifacts.apis.io/optoro/rate-limits/optoro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optoro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/optoro/plans/optoro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optoro-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/optoro/packages/optoro-packages.yml
  title: ''
  type: Packages
  url: packages/optoro-packages.yml
- group: agent
  href: https://artifacts.apis.io/optoro/mcp/optoro-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/optoro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/optoro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/optoro/overlays/optoro-drop-ship-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optoro-drop-ship-overlay.yaml
- group: auth
  title: ''
  type: Security
  url: https://www.optoro.com/security/
created: '2026-08-26'
description: 'Optoro is a returns management and reverse-logistics software company (Washington, DC; acquired by Blue Yonder in August 2025) whose OptiTurn platform powers the full returns lifecycle for retailers, brands and 3PLs — a shopper-facing returns portal and RMA workflow, in-store and warehouse returns processing, disposition and routing decisions, drop-ship fulfillment of returned and excess inventory, return-to-vendor agreements, and resale across secondary channels. Optoro publishes a public, API-first developer portal at developer.optoro.com covering seventeen OpenAPI 3.0/3.1 definitions across two directions: inbound APIs the retailer calls (Catalogs, Facilities, Drop Ship, RTV Vendor, ASN, External Bin Changes, Auth) and outbound webhooks/customer endpoints Optoro calls (RMAs, Disposition Update, Final Disposition, Outbound ASN, Exchange Orders, Exchange Variants, Drop Ship confirmation/cancellation). Authentication is OAuth 2.0 client credentials against auth.optiturn.com
  with 25-hour bearer tokens, and a full sandbox estate is published on *.sandbox.optiturn.com.'
finops:
- has_sources: true
  method: derived
  name: Optoro Finops
  primary_unit: ''
  service_category: ''
  slug: optoro-finops
  template: true
image: https://www.optoro.com/wp-content/uploads/2024/03/optoro-home-hero-lg.png
layout: provider
modified: '2026-08-26'
name: Optoro
nav: Providers
network: true
overview: 'Optoro publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Catalog Entry Updates API, Dispositions API, Drop Shipment Cancellation API, and 18 more. Tagged areas include Returns Management, Reverse Logistics, Retail, Supply Chain, and E-Commerce.


  The Optoro catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Optoro''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 39 more developer resources.'
plans:
- name: Optoro Plans Pricing
  plan_count: 0
  slug: optoro-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Optoro Rate Limits
  slug: optoro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Optoro API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 9
  slug: optoro-rules
scopes:
- name: Optoro Scopes
  scope_count: 0
  slug: optoro-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.68
  coverage:
    artifact_dirs: 35
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 31.8
    contract_quality: 57.4
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 76.2
      derived: 0
      marker_coverage: 9.5
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/optoro/optoro-2026-09-02T150853.png
security:
- kind: authentication
  name: Optoro Authentication
  slug: optoro-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Optoro Domain Security
  slug: optoro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Optoro Vulnerability Disclosure
  slug: optoro-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: optoro-authenticate
  slug: optoro-authenticate
  url: https://artifacts.apis.io/optoro/skills/optoro-authenticate.md
- name: optoro-drop-ship-order
  slug: optoro-drop-ship-order
  url: https://artifacts.apis.io/optoro/skills/optoro-drop-ship-order.md
- name: optoro-returns-experience
  slug: optoro-returns-experience
  url: https://artifacts.apis.io/optoro/skills/optoro-returns-experience.md
- name: optoro-sync-catalog
  slug: optoro-sync-catalog
  url: https://artifacts.apis.io/optoro/skills/optoro-sync-catalog.md
- name: optoro-warehouse-events
  slug: optoro-warehouse-events
  url: https://artifacts.apis.io/optoro/skills/optoro-warehouse-events.md
slug: optoro
tags:
- Returns Management
- Reverse Logistics
- Retail
- Supply Chain
- E-Commerce
- Fulfillment
- Dropship
- Inventory
- Webhook
- Order Management
website: https://www.optoro.com/
---
