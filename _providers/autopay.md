---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 3
  name: Autopay Agentic Access
  operation_count: 30
  slug: autopay-agentic-access
  summary_line: 30 operations · 15 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: The Autopay Accounting API provides Autopay invoicing data to external accounting and ERP systems, enabling automated reconciliation of parking revenue and invoice export.
  name: Autopay Accounting API
  slug: accounting-api
- description: The Autopay Booking API enables assignment of anonymous parking permits to vehicles, supporting short-term and pre-booked parking allocations in managed parking facilities.
  name: Autopay Booking API
  slug: booking-api
- description: The Autopay Parking API handles zone entry notifications and parking session modifications, enabling integration with parking gate systems, sensors, and barrier control equipment to track vehicle arri
  name: Autopay Parking API
  slug: parking-api
- description: The Autopay Payment API enables third-party systems to take payment responsibility for parking sessions, supporting employer-paid parking, fleet-billed parking, and visitor parking validation workflow
  name: Autopay Payment API
  slug: payment-api
- description: The Autopay Permit Tenant API enables tenants in managed properties to manage their parking permits, including adding vehicles, modifying permit allocations, and tracking permit usage within their ass
  name: Autopay Permit Tenant API
  slug: permit-tenant-api
- description: The Autopay Fleet API provides fleet information for company vehicle fleets, enabling fleet managers to track vehicle parking activity, costs, and permit usage across all fleet vehicles.
  name: Autopay Fleet API
  slug: fleet-api
- description: The Autopay Statistics API exports parking statistics for operators and landlords, providing data on occupancy rates, revenue, session volumes, and permit utilization for parking facility management a
  name: Autopay Statistics API
  slug: statistics-api
- description: The Autopay Vehicle API fetches data about a vehicle in a specific parking zone, providing real-time information on vehicle presence, active session status, and permit validity for enforcement and acc
  name: Autopay Vehicle API
  slug: vehicle-api
- description: The Autopay Tap and Park API enables third-party applications to validate parking sessions in Autopay-managed zones, supporting contactless parking validation via NFC, mobile apps, or access control s
  name: Autopay Tap and Park API
  slug: tap-park-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Invoice export for accounting and ERP reconciliation
  name: Autopay Accounting API
  phrasing_intents:
  - id: getAccountingV1Invoices
    intent: List invoices
    question: Can I pull invoices issued between two dates?
  phrasing_ops: 1
  slug: autopay-accounting-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Permit booking creation, modification, status, and availability
  name: Autopay Booking API
  phrasing_intents:
  - id: getBookingV3PermitDefinitions
    intent: List permit definitions for parking
    question: What permit types can I offer for parking bookings?
  - id: getBookingV3Availability
    intent: Check parking spot availability
    question: Are parking spots available for a given date and time?
  - id: getBookingV3ByIdStatus
    intent: Get a booking's status
    question: Is my parking booking confirmed or still pending?
  - id: postBookingV3
    intent: Create a parking booking
    question: How do I book a parking spot for a customer?
  - id: putBookingV3ById
    intent: Modify an existing parking booking
    question: Can I change the dates or details of an existing parking booking?
  - id: deleteBookingV3ById
    intent: Cancel an unused parking booking
    question: How do I cancel a parking booking I no longer need?
  phrasing_ops: 6
  slug: autopay-booking-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Customer club membership management
  name: Autopay Customer Club API
  phrasing_intents:
  - id: postCustomerClubV2Join
    intent: Add a vehicle to a customer club
    question: How do I add a car to a customer club membership?
  - id: getCustomerClubV2StatusByRegistrationId
    intent: Check a customer club membership status
    question: Is my car registered in a customer club?
  - id: deleteCustomerClubV2LeaveByRegistrationId
    intent: Cancel a customer club membership
    question: How do I cancel a customer club membership?
  phrasing_ops: 3
  slug: autopay-customer-club-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Fleet vehicle management and parking/toll service retrieval
  name: Autopay Fleet API
  phrasing_intents:
  - id: getFleetV2Vehicles
    intent: List fleet vehicles
    question: Which vehicles are registered in our fleet?
  - id: postFleetV2Vehicles
    intent: Add a vehicle to the fleet
    question: How do I add a new car to our fleet?
  - id: deleteFleetV2Vehicles
    intent: Remove a vehicle from the fleet
    question: How do I remove a car from our fleet?
  - id: postFleetV2VehiclesDetach
    intent: Detach a vehicle from all user profiles
    question: How do I unlink a vehicle from every user profile?
  - id: getFleetV2Services
    intent: List fleet parkings and toll road passings
    question: What parkings and toll road passings are recorded for the fleet?
  - id: getFleetV2ServicesByUpdatedAt
    intent: List fleet services by last update time
    question: Which fleet services were recently changed or added, ordered by their update timestamp?
  - id: getFleetV2VehiclesServices
    intent: List fleet services for one vehicle
    question: What parkings and toll road passings has a specific vehicle had?
  - id: postFleetV2VehiclesDisablePayments
    intent: Lock payments for a vehicle's unpaid services
    question: How do I stop payments on a vehicle with unpaid services?
  phrasing_ops: 8
  slug: autopay-fleet-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Parking session product changes
  name: Autopay Parking API
  phrasing_intents:
  - id: putParkingProductByParkingSessionId
    intent: Change the product on an active parking session
    question: Can I change the parking product on a session that is already running?
  phrasing_ops: 1
  slug: autopay-parking-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: External payment registration and parking connection
  name: Autopay Payment API
  phrasing_intents:
  - id: postPaymentV1ConnectParking
    intent: Register an external payment and connect it to parking
    question: How do I record a payment made outside the system against a parking session?
  - id: postPaymentV1ManualStop
    intent: Request manual stopping of parking
    question: How do I stop a parking session manually?
  phrasing_ops: 2
  slug: autopay-payment-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Tenant permit allocations and end-user permit lifecycle
  name: Autopay Permit API
  phrasing_intents:
  - id: getPermitV3TenantPermitAllocations
    intent: List a tenant's permit allocations
    question: How many parking permits does my tenant have available?
  - id: getPermitV3TenantIssuedPermits
    intent: List permits issued to end users
    question: Which permits has my tenant issued to end users?
  - id: postPermitV3EndUserPermit
    intent: Issue a permit to an end user
    question: How do I issue a parking permit to an end user?
  - id: putPermitV3EndUserPermitByPermitId
    intent: Change a permit's validity dates
    question: Can I extend the validity of an existing permit?
  - id: deletePermitV3EndUserPermitByPermitId
    intent: Revoke a permit
    question: How do I revoke a permit that was issued by mistake?
  phrasing_ops: 5
  slug: autopay-permit-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Parking statistics export
  name: Autopay Statistics API
  phrasing_intents:
  - id: getStatisticsV1Parking
    intent: Export parking statistics
    question: How many parking sessions happened in a zone over a date range?
  phrasing_ops: 1
  slug: autopay-statistics-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Zone availability and detailed parking session status
  name: Autopay Status API
  phrasing_intents:
  - id: getStatusV1ZoneByZoneCode
    intent: Get available spaces and active sessions in a zone
    question: How many spaces are free in a parking zone right now?
  - id: getStatusV1ZoneDetailsByZoneCode
    intent: List detailed parking sessions in a zone
    question: Which vehicles are currently parked in a zone and how long have they been there?
  phrasing_ops: 2
  slug: autopay-status-api
- baseURL: https://api.autopay.io
  baseurl_source: declared
  description: Vehicle permit and session lookups
  name: Autopay Vehicle API
  phrasing_intents:
  - id: getVehicleV1Permit
    intent: Look up a vehicle's permit and session in a zone
    question: Does a car have an active permit and session in a zone?
  phrasing_ops: 1
  slug: autopay-vehicle-api
artifact_total: 58
asyncapis:
- description: ''
  name: Autopay Webhooks
  slug: autopay-webhooks
collections:
- collection_type: open
  name: Autopay Accounting API
  slug: open-autopay-accounting-api
- collection_type: open
  name: Autopay Accounting Booking API
  slug: open-autopay-booking-api
- collection_type: open
  name: Autopay Accounting Customer Club API
  slug: open-autopay-customer-club-api
- collection_type: open
  name: Autopay Accounting Fleet API
  slug: open-autopay-fleet-api
- collection_type: open
  name: Autopay Accounting Parking API
  slug: open-autopay-parking-api
- collection_type: open
  name: Autopay Accounting Payment API
  slug: open-autopay-payment-api
- collection_type: open
  name: Autopay Accounting Permit API
  slug: open-autopay-permit-api
- collection_type: open
  name: Autopay Accounting Statistics API
  slug: open-autopay-statistics-api
- collection_type: open
  name: Autopay Accounting Status API
  slug: open-autopay-status-api
- collection_type: open
  name: Autopay Accounting Vehicle API
  slug: open-autopay-vehicle-api
- collection_type: open
  name: Autopay API
  slug: open-autopay
common:
- group: other
  href: https://artifacts.apis.io/autopay/capabilities/autopay-capability-edges.yml
  title: Autopay Business Capability Map
  type: CapabilityMap
  url: capabilities/autopay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autopay/agentic-access/autopay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autopay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/autopay/security/autopay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autopay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autopay/security/autopay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autopay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/autopay/authentication/autopay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autopay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autopay/scopes/autopay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autopay-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autopay
- group: start
  title: ''
  type: Portal
  url: https://developer.autopay.io
- group: company
  title: ''
  type: Website
  url: https://autopay.io
- group: docs
  title: ''
  type: Documentation
  url: https://developer.autopay.io
- group: auth
  title: ''
  type: Authentication
  url: https://developer.autopay.io/authentication/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.autopay.io/usage_agreement/
- group: other
  title: ''
  type: Company
  url: https://solutions.autopay.io
- group: docs
  title: ''
  type: APIReference
  url: https://developer.autopay.io
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.autopay.io/authentication/
- group: operate
  title: ''
  type: Support
  url: https://help.autopay.io/kb/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.autopay.io/kb/en
- group: company
  title: ''
  type: Blog
  url: https://solutions.autopay.io/latest-news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solutions.autopay.io/privacy-policy
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.autopay.io/api_deprecation/
- group: design
  href: https://artifacts.apis.io/autopay/lifecycle/autopay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autopay-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/autopay/security/autopay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/autopay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autopay/well-known/autopay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autopay-security.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://solutions.autopay.io/about-us/iso-certifications
- group: auth
  href: https://artifacts.apis.io/autopay/security/autopay-trust-center.yml
  title: ''
  type: Compliance
  url: security/autopay-trust-center.yml
- group: design
  href: https://artifacts.apis.io/autopay/conformance/autopay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autopay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autopay/well-known/autopay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autopay-well-known.yml
- group: design
  href: https://artifacts.apis.io/autopay/conventions/autopay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autopay-conventions.yml
- group: design
  href: https://artifacts.apis.io/autopay/errors/autopay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autopay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autopay/asyncapi/autopay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autopay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autopay/data-model/autopay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autopay-data-model.yml
- group: agent
  href: https://artifacts.apis.io/autopay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/autopay/llms/autopay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autopay-llms.txt
- group: build
  href: https://artifacts.apis.io/autopay/packages/autopay-packages.yml
  title: ''
  type: Packages
  url: packages/autopay-packages.yml
- group: agent
  href: https://artifacts.apis.io/autopay/mcp/autopay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/autopay-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/autopay/plans/autopay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autopay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autopay/rate-limits/autopay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autopay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autopay/finops/autopay-finops.yml
  title: ''
  type: FinOps
  url: finops/autopay-finops.yml
- group: commercial
  href: https://artifacts.apis.io/autopay/terms/autopay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autopay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autopay/privacy/autopay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autopay-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/autopay/deprecation/autopay-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/autopay-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/autopay/compliance/autopay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/autopay-compliance.yml
created: '2025-02-08'
description: Autopay is a Norwegian parking payment and management platform that provides APIs for parking operators, landlords, fleet managers, and third-party integrators. The platform enables automated parking permit management, payment processing, fleet tracking, and parking statistics with 13+ distinct API endpoints. All integrators must accept the Autopay API Usage Agreement before accessing the APIs.
features:
- description: All Autopay APIs use OAuth for secure authentication and authorization. Integrators must obtain API credentials and accept the Usage Agreement before accessing production endpoints.
  name: OAuth Authentication
- description: Comprehensive parking permit lifecycle management for landlords, operators, and tenants including allocation, assignment, modification, and expiration.
  name: Permit Management
- description: Real-time counts of active parking sessions in parking zones via the Status API, enabling dynamic pricing and occupancy monitoring.
  name: Real-Time Zone Status
- description: Corporate fleet parking management with automatic billing to fleet accounts and vehicle-level tracking across parking facilities.
  name: Fleet Parking Integration
- description: Tap and Park API for third-party validation of parking sessions in Autopay zones, supporting retail validation, employer programs, and visitor parking workflows.
  name: Parking Validation
finops:
- has_sources: true
  method: derived
  name: Autopay Finops
  primary_unit: ''
  service_category: ''
  slug: autopay-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autopay.png
integrations:
- description: Export Autopay invoicing data to external ERP and accounting systems via the Accounting API for automated reconciliation.
  name: Accounting Systems
- description: Integration with building access control and gate systems via the Parking API for automated entry/exit tracking.
  name: Building Access Control
- description: Connect corporate fleet management software with Autopay for parking cost tracking and vehicle permit assignment.
  name: Fleet Management Platforms
layout: provider
modified: '2026-09-06'
name: Autopay
nav: Providers
network: true
overview: 'Autopay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Accounting API, Booking API, Customer Club API, and 16 more. Tagged areas include Parking, Parking Payments, Fleet Management, Permits, and Parking Operators.


  The Autopay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Autopay''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: Autopay Plans Pricing
  plan_count: 0
  slug: autopay-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Autopay Rate Limits
  slug: autopay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Autopay API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: autopay-rules
scopes:
- name: Autopay Scopes
  scope_count: 3
  slug: autopay-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.14
      facet: regulatory
      mean: 19.5
      score: 47.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.69
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 47.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autopay/autopay-2026-06-20T172701.png
security:
- kind: authentication
  name: Autopay Authentication
  slug: autopay-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Autopay Domain Security
  slug: autopay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Autopay Vulnerability Disclosure
  slug: autopay-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Autopay Trust Center
  slug: autopay-trust-center
  summary_line: ISO/IEC 27001, ISO 9001, ISO 14001, HSE policy
skill_count: 5
skills:
- name: autopay-authenticate
  slug: autopay-authenticate
  url: https://artifacts.apis.io/autopay/skills/autopay-authenticate.md
- name: autopay-book-a-parking-permit
  slug: autopay-book-a-parking-permit
  url: https://artifacts.apis.io/autopay/skills/autopay-book-a-parking-permit.md
- name: autopay-consume-parking-webhooks
  slug: autopay-consume-parking-webhooks
  url: https://artifacts.apis.io/autopay/skills/autopay-consume-parking-webhooks.md
- name: autopay-export-invoices-and-statistics
  slug: autopay-export-invoices-and-statistics
  url: https://artifacts.apis.io/autopay/skills/autopay-export-invoices-and-statistics.md
- name: autopay-take-payment-responsibility
  slug: autopay-take-payment-responsibility
  url: https://artifacts.apis.io/autopay/skills/autopay-take-payment-responsibility.md
slug: autopay
tags:
- Parking
- Parking Payments
- Fleet Management
- Permits
- Parking Operators
- Norway
use_cases:
- description: Landlords manage tenant parking permits and allocations through the Permit Landlord and Tenant APIs for residential and commercial properties.
  name: Property Parking Management
- description: Companies manage fleet vehicle parking costs and permits using the Fleet API with automatic billing to corporate accounts.
  name: Corporate Fleet Parking
- description: Parking operators export revenue and occupancy statistics from the Statistics API into accounting and BI systems for reporting.
  name: Parking Revenue Reporting
- description: Retail, hospitality, and office tenants validate visitor parking through the Tap and Park API integrated with access control or POS systems.
  name: Visitor Parking Validation
website: https://autopay.io
---
