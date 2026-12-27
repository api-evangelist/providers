---
access_model:
  confidence: high
  label: Enterprise · Sales-gated, credentials issued by ArcBest
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - sandbox
  - lifecycle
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ArcBest Agentic Access
  operation_count: 17
  slug: arcbest-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 9
apis:
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Pickup scheduling and management
  name: ArcBest Pickups API
  slug: arcbest-pickups-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Freight rate quote services
  name: ArcBest Rates API
  slug: arcbest-rates-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Shipment booking and management
  name: ArcBest Shipments API
  slug: arcbest-shipments-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Shipment tracking and visibility
  name: ArcBest Tracking API
  slug: arcbest-tracking-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Exchange a ClientId and ClientSecret for a bearer access token.
  name: ArcBest Authorize API
  slug: arcbest-authorize-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Booking requests placed against a quote, and their asynchronous status.
  name: ArcBest Booking API
  slug: arcbest-booking-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Bill of Lading retrieval and reference-number updates on a booked order.
  name: ArcBest Order API
  slug: arcbest-order-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Rate quote requests for expedite loads.
  name: ArcBest Quote API
  slug: arcbest-quote-api
- baseURL: https://api.arcb.com
  baseurl_source: declared
  description: Submit expedite rate quotes, request bookings against them, and poll booking status.
  name: ArcBest Quotes API
  slug: arcbest-quotes-api
artifact_total: 80
asyncapis:
- description: ''
  name: Arcbest Track And Trace Webhooks
  slug: arcbest-track-and-trace-webhooks
collections:
- collection_type: open
  name: ArcBest Pickups API
  slug: open-arcbest-pickups-api
- collection_type: open
  name: ArcBest Pickups Rates API
  slug: open-arcbest-rates-api
- collection_type: open
  name: ArcBest Pickups Shipments API
  slug: open-arcbest-shipments-api
- collection_type: open
  name: ArcBest Pickups Tracking API
  slug: open-arcbest-tracking-api
common:
- group: commercial
  href: https://artifacts.apis.io/arcbest/finops/arcbest-finops.yml
  title: ''
  type: FinOps
  url: finops/arcbest-finops.yml
- group: other
  href: https://artifacts.apis.io/arcbest/overlays/arcbest-expedite-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arcbest-expedite-customer-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arcbest/overlays/arcbest-expedite-tms-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arcbest-expedite-tms-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://arcb.com/
- group: design
  href: https://artifacts.apis.io/arcbest/conventions/arcbest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcbest-conventions.yml
- group: design
  href: https://artifacts.apis.io/arcbest/conformance/arcbest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcbest-conformance.yml
- group: design
  href: https://artifacts.apis.io/arcbest/lifecycle/arcbest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arcbest-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arcbest/errors/arcbest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcbest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arcbest/data-model/arcbest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcbest-data-model.yml
- group: design
  href: https://artifacts.apis.io/arcbest/asyncapi/arcbest-track-and-trace-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arcbest-track-and-trace-webhooks.yml
- group: start
  href: https://artifacts.apis.io/arcbest/sandbox/arcbest-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/arcbest-sandbox.yml
- group: build
  href: https://artifacts.apis.io/arcbest/packages/arcbest-packages.yml
  title: ''
  type: Packages
  url: packages/arcbest-packages.yml
- group: agent
  href: https://artifacts.apis.io/arcbest/mcp/arcbest-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcbest-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arcbest/llms/arcbest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcbest-llms.txt
- group: agent
  href: https://artifacts.apis.io/arcbest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/arcbest/plans/arcbest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcbest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arcbest/rate-limits/arcbest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcbest-rate-limits.yml
- group: docs
  title: ''
  type: Documentation
  url: https://arcb.com/technology/shippers/API
- group: docs
  title: ''
  type: APIReference
  url: https://arcb.com/technology/shippers/API/expedite-setup-documentation-download
- group: start
  title: ''
  type: DeveloperPortal
  url: https://arcb.com/technology/shippers
- group: start
  title: ''
  type: GettingStarted
  url: https://arcb.com/technology/shippers/API/expedite-setup-documentation-download
- group: operate
  title: ''
  type: Support
  url: https://support.arcb.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.arcb.com/en/collections/900749-quote-tools
- group: company
  title: ''
  type: Blog
  url: https://arcb.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://arcb.com/registration/customer
- group: start
  title: ''
  type: Login
  url: https://arcb.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcb.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcb.com/privacy-policy
- group: other
  title: ''
  type: Standard
  url: https://arcb.com/technology/shippers/EDI
- group: agent
  href: https://artifacts.apis.io/arcbest/agentic-access/arcbest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcbest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arcbest/security/arcbest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcbest-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arcbest/authentication/arcbest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcbest-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArcBest-Technologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arcbest
- group: start
  title: ''
  type: Portal
  url: https://arcb.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/arcbest/refs/heads/main/rules/arcbest-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/arcbest/refs/heads/main/vocabulary/arcbest-vocabulary.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/arcbest/refs/heads/main/json-ld/arcbest-api-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/arcbest/terms/arcbest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcbest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcbest/privacy/arcbest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcbest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcbest/eligibility/arcbest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcbest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arcbest/ai-preferences/arcbest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arcbest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arcbest/data-license/arcbest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arcbest-data-license.yml
created: '2026-03-23'
description: 'ArcBest is a multibillion-dollar freight and logistics provider operating ABF Freight (LTL), Panther Premium Logistics (expedite), MoLo (truckload brokerage) and U-Pack (moving), with managed transportation, warehousing and international forwarding alongside. Its integration surface is published on arcb.com in two forms: REST APIs covering rate quote, volume quote, tracking, document retrieval, transit times, pickup request and Bill of Lading, whose documentation sits behind a customer login; and ANSI X12 EDI, where ArcBest publishes downloadable 204, 210 and 214 mapping specifications openly. The one API surface documented publicly is ArcBest Expedite - a Customer API and a third-party TMS API, each shipped as a downloadable Swagger-Codegen reference with worked JSON examples, live at api.arcb.com with a test environment at test.api.arcb.com.'
examples:
- key_count: 6
  name: ArcBest Api Address Example
  slug: arcbest-api-address-example
- key_count: 2
  name: ArcBest Api Error Response Example
  slug: arcbest-api-error-response-example
- key_count: 7
  name: ArcBest Api Freight Item Example
  slug: arcbest-api-freight-item-example
- key_count: 3
  name: ArcBest Api Pickup Confirmation Example
  slug: arcbest-api-pickup-confirmation-example
- key_count: 4
  name: ArcBest Api Pickup Request Example
  slug: arcbest-api-pickup-request-example
- key_count: 4
  name: ArcBest Api Rate Request Example
  slug: arcbest-api-rate-request-example
- key_count: 5
  name: ArcBest Api Rate Response Example
  slug: arcbest-api-rate-response-example
- key_count: 4
  name: ArcBest Api Shipment Example
  slug: arcbest-api-shipment-example
- key_count: 2
  name: ArcBest Api Shipment List Example
  slug: arcbest-api-shipment-list-example
- key_count: 5
  name: ArcBest Api Shipment Request Example
  slug: arcbest-api-shipment-request-example
- key_count: 3
  name: ArcBest Api Tracking Event Example
  slug: arcbest-api-tracking-event-example
- key_count: 5
  name: ArcBest Api Tracking Status Example
  slug: arcbest-api-tracking-status-example
features:
- description: Real-time less-than-truckload freight rate quotes with transit time estimates.
  name: LTL Rate Quotes
- description: API-based shipment booking and scheduling for LTL and truckload freight.
  name: Shipment Booking
- description: Real-time tracking of freight shipments with status updates and delivery notifications.
  name: Shipment Tracking
- description: Electronic Bill of Lading generation and management through API integration.
  name: BOL Generation
- description: Automated pickup scheduling and confirmation for outbound freight.
  name: Pickup Scheduling
- description: End-to-end supply chain visibility across ArcBest freight and logistics services.
  name: Supply Chain Visibility
finops:
- has_sources: true
  method: derived
  name: ArcBest Finops
  primary_unit: ''
  service_category: ''
  slug: arcbest-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arcbest.png
integrations:
- description: Integration with SAP ERP for freight cost allocation and logistics management.
  name: SAP
- description: Connect to Oracle ERP and WMS systems for automated freight operations.
  name: Oracle
- description: Integrate shipment tracking and freight data with Salesforce CRM.
  name: Salesforce
- description: Multi-carrier shipping management platform integration.
  name: ShipStation
- description: E-commerce platform integration for LTL freight rate display and booking.
  name: Shopify
json_schemas:
- name: Address
  property_count: 6
  slug: arcbest-api-address
- name: ErrorResponse
  property_count: 2
  slug: arcbest-api-error-response
- name: FreightItem
  property_count: 7
  slug: arcbest-api-freight-item
- name: PickupConfirmation
  property_count: 3
  slug: arcbest-api-pickup-confirmation
- name: PickupRequest
  property_count: 4
  slug: arcbest-api-pickup-request
- name: RateRequest
  property_count: 4
  slug: arcbest-api-rate-request
- name: RateResponse
  property_count: 5
  slug: arcbest-api-rate-response
- name: ShipmentList
  property_count: 2
  slug: arcbest-api-shipment-list
- name: ShipmentRequest
  property_count: 5
  slug: arcbest-api-shipment-request
- name: Shipment
  property_count: 4
  slug: arcbest-api-shipment
- name: TrackingEvent
  property_count: 3
  slug: arcbest-api-tracking-event
- name: TrackingStatus
  property_count: 5
  slug: arcbest-api-tracking-status
- name: Arcbest Expedite Quote Request Model
  property_count: 0
  slug: arcbest-expedite-quote-request-model
- name: Arcbest Expedite Quote Response Model
  property_count: 0
  slug: arcbest-expedite-quote-response-model
json_structures:
- name: ArcBest Api Address Structure
  property_count: 6
  slug: arcbest-api-address-structure
- name: ArcBest Api Error Response Structure
  property_count: 2
  slug: arcbest-api-error-response-structure
- name: ArcBest Api Freight Item Structure
  property_count: 7
  slug: arcbest-api-freight-item-structure
- name: ArcBest Api Pickup Confirmation Structure
  property_count: 3
  slug: arcbest-api-pickup-confirmation-structure
- name: ArcBest Api Pickup Request Structure
  property_count: 4
  slug: arcbest-api-pickup-request-structure
- name: ArcBest Api Rate Request Structure
  property_count: 4
  slug: arcbest-api-rate-request-structure
- name: ArcBest Api Rate Response Structure
  property_count: 5
  slug: arcbest-api-rate-response-structure
- name: ArcBest Api Shipment List Structure
  property_count: 2
  slug: arcbest-api-shipment-list-structure
- name: ArcBest Api Shipment Request Structure
  property_count: 5
  slug: arcbest-api-shipment-request-structure
- name: ArcBest Api Shipment Structure
  property_count: 4
  slug: arcbest-api-shipment-structure
- name: ArcBest Api Tracking Event Structure
  property_count: 3
  slug: arcbest-api-tracking-event-structure
- name: ArcBest Api Tracking Status Structure
  property_count: 5
  slug: arcbest-api-tracking-status-structure
jsonld:
- class_count: 12
  name: Arcbest Api Context
  property_count: 41
  slug: arcbest-api-context
layout: provider
mcp_servers:
- description: MCP server; 12 tools listed. A candidate, not confirmed as published by the provider.
  name: ArcBest MCP Server
  slug: arcbest-mcp-yml
modified: '2026-09-04'
name: ArcBest
nav: Providers
network: true
overview: 'ArcBest is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Pickups API, Rates API, Shipments API, and 6 more. Tagged areas include Logistics, Freight, LTL, Supply Chain, and Shipping.


  The ArcBest catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  ArcBest''s developer surface includes sandbox, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 36 more developer resources.'
plans:
- name: ArcBest Plans Pricing
  plan_count: 0
  slug: arcbest-plans-pricing
press:
- date: ''
  title: ArcBest Continues its Revolutionary Line of Technology ...
  url: https://armoneyandpolitics.com/arcbest-technology/
- date: ''
  title: ArcBest sees gains in operations through AI
  url: https://www.truckingdive.com/news/arcbests-optimization-efforts-improve-truckload-ltl-operations/756526/
- date: ''
  title: ArcBest Highlights Strategic Pillars and Long-Term ...
  url: https://www.businesswire.com/news/home/20250929578216/en/ArcBest-Highlights-Strategic-Pillars-and-Long-Term-Financial-Targets-at-2025-Investor-Day
- date: ''
  title: 'Press Release: ArcBest Introduces Latest Vaux Vision ...'
  url: https://www.facebook.com/ArcBestCorp/posts/press-release-arcbest-introduces-latest-vaux-vision-advancements-and-key-leaders/1241212648014110/
- date: ''
  title: ArcBest Helps Bridge the Gap Between Robotics and ...
  url: https://investors.arcb.com/news-events/news/News-Details/2024/ArcBest-Helps-Bridge-the-Gap-Between-Robotics-and-Logistics-Using-NVIDIA-Technology/
random_paper: 20
rate_limits:
- limit_count: 0
  name: ArcBest Rate Limits
  slug: arcbest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ArcBest — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: arcbest-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: ArcBest API Rules
  rule_count: 24
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 11
  slug: arcbest-spectral-rules
score:
  band: developing
  composite: 42.1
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
    base: 42.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.1
  coverage:
    artifact_dirs: 45
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 30.5
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 60.0
      derived: 9
      marker_coverage: 90.0
      total: 10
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
screenshot: https://apis.io/screenshots/arcbest/arcbest-2026-06-20T172358.png
security:
- kind: authentication
  name: ArcBest Authentication
  slug: arcbest-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ArcBest Domain Security
  slug: arcbest-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: arcbest-quote-and-book-expedite-shipment
  slug: arcbest-quote-and-book-expedite-shipment
  url: https://artifacts.apis.io/arcbest/skills/arcbest-quote-and-book-expedite-shipment.md
- name: arcbest-tms-book-and-document-load
  slug: arcbest-tms-book-and-document-load
  url: https://artifacts.apis.io/arcbest/skills/arcbest-tms-book-and-document-load.md
- name: arcbest-track-expedite-shipment
  slug: arcbest-track-expedite-shipment
  url: https://artifacts.apis.io/arcbest/skills/arcbest-track-expedite-shipment.md
slug: arcbest
tags:
- Logistics
- Freight
- LTL
- Supply Chain
- Shipping
- Transportation
- Expedite
- Truckload
- EDI
- Bill of Lading
- Rate Quote
- Shipment Tracking
use_cases:
- description: Integrate ArcBest freight rates and booking into e-commerce platforms for automated shipping.
  name: E-Commerce Shipping
- description: Connect ArcBest freight services to ERP systems for automated freight procurement and accounting.
  name: ERP Integration
- description: Integrate with Transportation Management Systems for multi-carrier freight optimization.
  name: TMS Integration
- description: Connect ArcBest pickup scheduling with warehouse management systems for outbound logistics automation.
  name: Warehouse Management
website: https://arcb.com/
---
