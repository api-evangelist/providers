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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Bolt Agentic Access
  operation_count: 45
  slug: bolt-eu-agentic-access
  summary_line: 45 operations · 42 acting
api_count: 3
apis:
- baseURL: https://node.bolt.eu/delivery-provider-pos
  baseurl_source: declared
  description: The ValidateLoyaltyCard API from Bolt — 1 operation(s) for validateloyaltycard.
  name: Bolt ValidateLoyaltyCard API
  phrasing_intents:
  - id: validateLoyaltyCard
    intent: Validate a loyalty card
    question: How do I check whether a customer's loyalty card is valid?
  phrasing_ops: 1
  slug: bolt-eu-validateloyaltycard-api
- baseURL: https://node.bolt.eu/delivery-provider-pos
  baseurl_source: declared
  description: The GenericClient API from Bolt — 17 operation(s) for genericclient.
  name: Bolt Generic Client API
  phrasing_intents:
  - id: genericClient-pushMenu
    intent: Push a menu to a store
    question: How do I push a new menu to a store through the generic client?
  - id: genericClient-getMenu
    intent: Get a store's menu
    question: What items are on my store's menu?
  - id: genericClient-updateMenuItemAvailability
    intent: Update menu item availability
    question: How do I make a menu item temporarily unavailable?
  - id: genericClient-acceptOrder
    intent: Accept an order
    question: How do I accept an order that came in for my store?
  - id: genericClient-rejectOrder
    intent: Reject an order
    question: How do I reject an order I can't fulfill?
  - id: genericClient-markOrderAsReadyForPickup
    intent: Mark an order ready for pickup
    question: How do I tell customers their order is ready to pick up?
  - id: genericClient-markOrderAsPickedUp
    intent: Mark an order picked up
    question: How do I record that a customer picked up their order?
  - id: genericClient-markOrderAsDelivered
    intent: Mark an order delivered
    question: How do I mark an order delivered after the courier leaves?
  phrasing_ops: 17
  slug: bolt-eu-genericclient-api
- baseURL: https://node.bolt.eu/delivery-provider-pos
  baseurl_source: declared
  description: The Pim API from Bolt — 27 operation(s) for pim.
  name: Bolt Pim API
  phrasing_intents:
  - id: pim-v1-products-import-create
    intent: Import a batch of products into PIM
    question: How do I bulk import new products into the product information management system?
  - id: pim-v1-products-import-edit
    intent: Edit products already in PIM
    question: Can I update products that are already in the product information management system?
  - id: pim-v1-products-import-status-retrieve
    intent: Check a product import job's status
    question: Has my product import finished processing?
  - id: pim-v1-products-import-apply
    intent: Apply a product import job
    question: How do I make a product import job go live?
  - id: pim-v1-products-import-cancel
    intent: Cancel a product import job
    question: Can I cancel a product import job before it applies?
  - id: pim-v1-timetable-createInBatch
    intent: Create store timetables in bulk
    question: Can I set store opening and closing times for many stores at once?
  - id: pim-v1-timetable-list
    intent: List store timetables
    question: Which stores have timetables set up?
  - id: pim-v1-products-delist
    intent: Delist products from PIM
    question: How do I remove products from PIM?
  phrasing_ops: 27
  slug: bolt-eu-pim-api
- baseURL: https://node.bolt.eu/delivery-provider-pos
  baseurl_source: declared
  description: The Bolt Delivery API API from Bolt, for bolt delivery api.
  name: Bolt Bolt Delivery API
  slug: bolt-eu-bolt-delivery-api-api
- baseURL: https://node.bolt.eu/delivery-provider-pos
  baseurl_source: declared
  description: The Bolt Food API API from Bolt, for bolt food api.
  name: Bolt Bolt Food API
  slug: bolt-eu-bolt-food-api-api
- baseURL: https://node.bolt.eu/delivery-provider-pos
  baseurl_source: declared
  description: The Bolt Stores API API from Bolt, for bolt stores api.
  name: Bolt Bolt Stores API
  slug: bolt-eu-bolt-stores-api-api
artifact_total: 21
asyncapis:
- description: ''
  name: Bolt Eu Webhooks
  slug: bolt-eu-webhooks
collections:
- collection_type: open
  name: Bolt Delivery GenericClient API
  slug: open-bolt-eu-genericclient-api
- collection_type: open
  name: Bolt Delivery GenericClient Pim API
  slug: open-bolt-eu-pim-api
- collection_type: open
  name: Bolt Delivery GenericClient ValidateLoyaltyCard API
  slug: open-bolt-eu-validateloyaltycard-api
common:
- group: agent
  href: https://artifacts.apis.io/bolt-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bolt-eu/rules/bolt-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/bolt-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/bolt-eu/vocabulary/bolt-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bolt-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bolt-eu/asyncapi/bolt-eu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bolt-eu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bolt-eu/data-model/bolt-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bolt-eu-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bolt.eu/en/security/
- group: design
  href: https://artifacts.apis.io/bolt-eu/conformance/bolt-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bolt-eu-conformance.yml
- group: other
  href: https://artifacts.apis.io/bolt-eu/overlays/bolt-eu-genericclient-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bolt-eu-genericclient-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bolt-eu/well-known/bolt-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bolt-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/bolt-eu/well-known/bolt-eu-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bolt-eu-sandbox-security.txt
- group: agent
  href: https://artifacts.apis.io/bolt-eu/well-known/bolt-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bolt-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/bolt-eu/hosts/bolt-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bolt-eu-hosts.yml
- group: build
  href: https://artifacts.apis.io/bolt-eu/integrations/bolt-eu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bolt-eu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bolt-eu/vendors/bolt-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bolt-eu-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://bolt.eu/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bolt.eu/en/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://bolt.eu/en/company/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://bolt.eu/en/company/leadership/
- group: other
  href: https://artifacts.apis.io/bolt-eu/capabilities/bolt-eu-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/bolt-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bolt-eu/agentic-access/bolt-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bolt-eu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bolt-eu/security/bolt-eu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bolt-eu-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bolt-eu/security/bolt-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bolt-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bolt-eu/security/bolt-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bolt-eu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bolt-eu/authentication/bolt-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bolt-eu-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bolteu
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bolt-eu
- group: company
  title: ''
  type: Website
  url: https://bolt.eu
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bolt.eu/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bolt.eu/
- group: commercial
  href: https://artifacts.apis.io/bolt-eu/plans/bolt-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bolt-eu-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://bolt.eu/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://bolt.eu/en/support/
- group: other
  title: ''
  type: ProductPage
  url: https://fleets.bolt.eu/
- group: other
  href: https://artifacts.apis.io/bolt-eu/compliance/bolt-eu-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bolt-eu-compliance.yml
created: '2026-07-11'
description: Bolt (bolt.eu) is the Estonian mobility super-app operating ride-hailing, ride booking, scooter and e-bike rentals, car-sharing, and food and grocery delivery across 50+ countries in Europe and Africa. This is NOT Bolt the US checkout/payments company (bolt.com). Bolt does not offer a public ride-booking API - the company states it has no public or private APIs for ride-hailing, and business ride booking happens through the Ride Booker web tool and private travel-platform partnerships. Its documented developer surface at developer.bolt.eu is partner-gated and covers the delivery side of the platform - Food, Stores, and Delivery APIs for POS, menu, order, warehouse, and PIM integration - plus a fleet API whose credentials are issued in the Fleet Portal but whose endpoints are not publicly documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bolt-eu.png
json_schemas:
- name: SummarizedRequest
  property_count: 0
  slug: bolt-eu-summarized-request
- name: SummarizedResponse
  property_count: 0
  slug: bolt-eu-summarized-response
layout: provider
modified: '2026-09-16'
name: Bolt
nav: Providers
network: true
overview: 'Bolt publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including ValidateLoyaltyCard API, Generic Client API, Pim API, and 3 more. Tagged areas include Ride Booking, Ride Hailing, Mobility, Transportation, and Food Delivery.


  The Bolt catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bolt''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 29 more developer resources.'
plans:
- name: Bolt Plans Pricing
  plan_count: 3
  slug: bolt-eu-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Bolt API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: bolt-eu-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.33
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.5
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 28.5
    discoverability: 85.7
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bolt-eu/bolt-eu-2026-07-25T203541.png
security:
- kind: authentication
  name: Bolt Authentication
  slug: bolt-eu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bolt Domain Security
  slug: bolt-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bolt Vulnerability Disclosure
  slug: bolt-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Bolt Trust Center
  slug: bolt-eu-trust-center
  summary_line: ISO 27001, PCI DSS
skill_count: 2
skills:
- name: bolt-eu-pim-product-import-workflow
  slug: bolt-eu-pim-product-import-workflow
- name: bolt-eu-process-order
  slug: bolt-eu-process-order
slug: bolt-eu
tags:
- Ride Booking
- Ride Hailing
- Mobility
- Transportation
- Food Delivery
- Micromobility
- Delivery
- Super App
website: https://bolt.eu
---
