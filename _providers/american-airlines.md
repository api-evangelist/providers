---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: American Airlines Agentic Access
  operation_count: 4
  slug: american-airlines-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://developer.aa.com/api
  baseurl_source: declared
  description: Booking management operations
  name: American Airlines Bookings API
  phrasing_intents:
  - id: createBooking
    intent: Book a flight
    question: How do I book a flight for a group of passengers?
  - id: getBooking
    intent: Get a booking
    question: What are the details of a specific booking?
  phrasing_ops: 2
  slug: american-airlines-bookings-api
- baseURL: https://developer.aa.com/api
  baseurl_source: declared
  description: Flight information and status operations
  name: American Airlines Flights API
  phrasing_intents:
  - id: getFlights
    intent: Search flights
    question: What flights are operating from New York to Los Angeles today?
  - id: getFlightStatus
    intent: Check a flight's status
    question: Is my flight delayed or cancelled?
  phrasing_ops: 2
  slug: american-airlines-flights-api
artifact_total: 42
collections:
- collection_type: open
  name: American Airlines Runway Developer Bookings API
  slug: open-american-airlines-bookings-api
- collection_type: open
  name: American Airlines Runway Developer Bookings Flights API
  slug: open-american-airlines-flights-api
- collection_type: open
  name: American Airlines Runway Developer API
  slug: open-american-airlines-runway-developer-api
common:
- group: commercial
  href: https://artifacts.apis.io/american-airlines/plans/american-airlines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/american-airlines-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/american-airlines/rate-limits/american-airlines-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/american-airlines-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/american-airlines/finops/american-airlines-finops.yml
  title: ''
  type: FinOps
  url: finops/american-airlines-finops.yml
- group: other
  href: https://artifacts.apis.io/american-airlines/capabilities/american-airlines-capability-edges.yml
  title: American Airlines Business Capability Map
  type: CapabilityMap
  url: capabilities/american-airlines-capability-edges.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/AmericanAirlines/backstage/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/american-airlines/agentic-access/american-airlines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/american-airlines-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/american-airlines/security/american-airlines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/american-airlines-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/american-airlines
- group: company
  title: ''
  type: Website
  url: https://www.aa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.aa.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmericanAirlines
- group: company
  title: ''
  type: Blog
  url: https://tech.aa.com/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AmericanAirlines/backstage
- group: build
  title: Flight Engine Mock API
  type: Tools
  url: https://github.com/AmericanAirlines/Flight-Engine
- group: build
  title: Hangar Hackathon Tool
  type: Tools
  url: https://github.com/AmericanAirlines/Hangar
created: '2026-04-19'
description: American Airlines is one of the world's largest airlines, operating an extensive domestic and international route network. The company's Runway developer experience platform, built on Spotify's Backstage, provides internal developer tooling and API management for engineering teams. American Airlines exposes flight data, status, and booking capabilities through its developer portal, and maintains an active open-source presence via the AmericanAirlines GitHub organization.
examples:
- key_count: 4
  name: Runway Developer Api Booking Example
  slug: runway-developer-api-booking-example
- key_count: 2
  name: Runway Developer Api Booking Request Example
  slug: runway-developer-api-booking-request-example
- key_count: 7
  name: Runway Developer Api Flight Example
  slug: runway-developer-api-flight-example
- key_count: 1
  name: Runway Developer Api Flight List Example
  slug: runway-developer-api-flight-list-example
- key_count: 4
  name: Runway Developer Api Flight Status Example
  slug: runway-developer-api-flight-status-example
features:
- description: Internal developer platform built on Spotify's Backstage providing centralized API management, service catalog, and self-service infrastructure tooling for engineering teams.
  name: Runway Developer Experience Platform
- description: APIs for querying flight schedules, routes, status information, and operational data across American Airlines' domestic and international network.
  name: Flight Data APIs
- description: APIs supporting flight search, booking, reservation management, and passenger services integration for travel applications.
  name: Booking and Reservation APIs
- description: Runway provides integrated API management with security, authentication toggles, and corporate authentication capabilities for development teams.
  name: Built-In API Management
- description: Kong-based service mesh enabling reliable microservices communication and traffic management across the American Airlines platform.
  name: Service Mesh Integration
- description: American Airlines maintains open-source tools including Flight Engine (mock flight data API), Hangar (hackathon management), and Backstage plugins via the AmericanAirlines GitHub organization.
  name: Open Source Tooling
finops:
- has_sources: true
  method: generated
  name: American Airlines Finops
  primary_unit: ''
  service_category: Airlines / Travel
  slug: american-airlines-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/american-airlines.png
integrations:
- description: Runway developer portal is built on Spotify's Backstage platform for internal developer experience and service catalog management.
  name: Spotify Backstage
- description: American Airlines uses Kong's Kuma service mesh for microservices networking and API gateway capabilities.
  name: Kong Service Mesh
- description: Integration with HashiCorp Vault for secrets management in build pipelines via open-source vault-action GitHub Action.
  name: HashiCorp Vault
- description: Python API client for Dynatrace integration maintained in the AmericanAirlines GitHub organization.
  name: Dynatrace
json_schemas:
- name: BookingRequest
  property_count: 2
  slug: runway-developer-api-booking-request
- name: Booking
  property_count: 4
  slug: runway-developer-api-booking
- name: FlightList
  property_count: 1
  slug: runway-developer-api-flight-list
- name: Flight
  property_count: 7
  slug: runway-developer-api-flight
- name: FlightStatus
  property_count: 4
  slug: runway-developer-api-flight-status
json_structures:
- name: Runway Developer Api Booking Request Structure
  property_count: 2
  slug: runway-developer-api-booking-request-structure
- name: Runway Developer Api Booking Structure
  property_count: 4
  slug: runway-developer-api-booking-structure
- name: Runway Developer Api Flight List Structure
  property_count: 1
  slug: runway-developer-api-flight-list-structure
- name: Runway Developer Api Flight Status Structure
  property_count: 4
  slug: runway-developer-api-flight-status-structure
- name: Runway Developer Api Flight Structure
  property_count: 7
  slug: runway-developer-api-flight-structure
jsonld:
- class_count: 5
  name: American Airlines Runway Context
  property_count: 12
  slug: american-airlines-runway-context
layout: provider
modified: '2026-05-19'
name: American Airlines
nav: Providers
network: true
overview: 'American Airlines publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Bookings API and Flights API. Tagged areas include Airlines, Aviation, Flights, Travel, and Booking.


  The American Airlines catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  American Airlines'' developer surface includes engineering blog, tooling, and 13 more developer resources.'
plans:
- name: American Airlines Plans Pricing
  plan_count: 1
  slug: american-airlines-plans-pricing
press:
- date: ''
  title: American Airlines Reports Second-Quarter 2025 Financial ...
  url: https://americanairlines.gcs-web.com/news-releases/news-release-details/american-airlines-reports-second-quarter-2025-financial-results
- date: ''
  title: News - Corporate - American Airlines Newsroom
  url: https://news.aa.com/news/corporate/2025/default.aspx
- date: ''
  title: 100 years of American Airlines, and they're just getting ...
  url: https://www.instagram.com/p/DXLGgj2DTJg/
- date: ''
  title: How American Airlines Uses AI to Strengthen Human ...
  url: https://adchatdfw.com/how-american-airlines-uses-ai-to-strengthen-human-decision-making/
- date: ''
  title: American Airlines reports fourth-quarter and full-year 2025 ...
  url: https://news.aa.com/news/news-details/2026/American-Airlines-reports-fourth-quarter-and-full-year-2025-financial-results-CORP-FI-01/default.aspx
random_paper: 12
rate_limits:
- limit_count: 1
  name: American Airlines Rate Limits
  slug: american-airlines-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: American Airlines — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: american-airlines-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: American Airlines API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 7
  slug: american-airlines-spectral-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 58.8
    developer_ergonomics: 19.8
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/american-airlines/american-airlines-2026-10-11T141618.png
security:
- kind: domain-security
  name: American Airlines Domain Security
  slug: american-airlines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: american-airlines
tags:
- Airlines
- Aviation
- Flights
- Travel
- Booking
- Developer Experience
- Fortune 100
use_cases:
- description: Travel agencies and booking platforms integrate flight availability, pricing, and reservation APIs to offer American Airlines flights.
  name: Flight Search and Booking
- description: Applications query real-time flight status, departure, arrival, and delay information for American Airlines flights.
  name: Flight Status Tracking
- description: American Airlines engineering teams use Runway to self-service infrastructure, register APIs in the service catalog, and manage deployments.
  name: Internal Developer Tooling
- description: Open-source Hangar tool enables hackathon management for tech innovation events sponsored by or affiliated with American Airlines.
  name: Hackathon and Innovation
website: https://www.aa.com/
---
