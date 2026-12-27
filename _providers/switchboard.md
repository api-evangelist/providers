---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Switchboard Agentic Access
  operation_count: 51
  slug: switchboard-agentic-access
  summary_line: 51 operations · 20 acting
api_count: 4
apis:
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: Driver Endpoint Definitions
  name: Switchboard Drivers API
  slug: switchboard-drivers-api
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: The ELD Events API from Switchboard, for eld events.
  name: Switchboard ELD Events API
  slug: switchboard-eld-events-api
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: The HOS Summary API from Switchboard, for hos summary.
  name: Switchboard HOS Summary API
  slug: switchboard-hos-summary-api
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: The Locations API from Switchboard, for locations.
  name: Switchboard Locations API
  slug: switchboard-locations-api
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: The Trailers API from Switchboard, for trailers.
  name: Switchboard Trailers API
  slug: switchboard-trailers-api
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: Trip Inspection Endpoint Definitions
  name: Switchboard Trip Inspection API
  slug: switchboard-trip-inspection-api
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: The Vehicles API from Switchboard, for vehicles.
  name: Switchboard Vehicles API
  slug: switchboard-vehicles-api
- baseURL: https://api.onswitchboard.com
  baseurl_source: declared
  description: Vision Endpoint Definitions
  name: Switchboard Vision API
  slug: switchboard-vision-api
artifact_total: 23
common:
- group: build
  title: ''
  type: SDKs
  url: https://www.onswitchboard.com/libraries
- group: operate
  href: https://artifacts.apis.io/switchboard/changelog/switchboard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/switchboard-changelog.yml
- group: agent
  href: https://artifacts.apis.io/switchboard/agentic-access/switchboard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/switchboard-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/switchboard/rate-limits/switchboard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/switchboard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/switchboard/plans/switchboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/switchboard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/switchboard/rules/switchboard-rules.yml
  title: ''
  type: Spectral
  url: rules/switchboard-rules.yml
- group: design
  href: https://artifacts.apis.io/switchboard/json-ld/switchboard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/switchboard-context.jsonld
- group: design
  href: https://artifacts.apis.io/switchboard/vocabulary/switchboard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/switchboard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/switchboard/data-model/switchboard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/switchboard-data-model.yml
- group: design
  href: https://artifacts.apis.io/switchboard/conventions/switchboard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/switchboard-conventions.yml
- group: operate
  href: https://artifacts.apis.io/switchboard/lifecycle/switchboard-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/switchboard-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/switchboard/lifecycle/switchboard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/switchboard-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/switchboard/errors/switchboard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/switchboard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/switchboard/conformance/switchboard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/switchboard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/switchboard/llms/switchboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/switchboard-llms.txt
- group: agent
  href: https://artifacts.apis.io/switchboard/well-known/switchboard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/switchboard-well-known.yml
- group: other
  href: https://artifacts.apis.io/switchboard/hosts/switchboard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/switchboard-hosts.yml
- group: build
  href: https://artifacts.apis.io/switchboard/integrations/switchboard-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/switchboard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/switchboard/vendors/switchboard-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/switchboard-vendors.yml
- group: auth
  href: https://artifacts.apis.io/switchboard/authentication/switchboard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/switchboard-authentication.yml
- group: auth
  href: https://artifacts.apis.io/switchboard/security/switchboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/switchboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onswitchboard.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.onswitchboard.com/for/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.onswitchboard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.onswitchboard.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.onswitchboard.com/
- group: operate
  title: ''
  type: Support
  url: https://support.onswitchboard.com
- group: company
  title: ''
  type: Blog
  url: https://www.onswitchboard.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onswitchboard.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.onswitchboard.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.onswitchboard.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onswitchboard.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onswitchboard.com/privacy-policy
created: '2026-12-23'
description: 'Switchboard (Switchboard Technology for Fleets) builds electronic logging device (ELD) and fleet telematics software for trucking carriers in the U.S. and Canada: hours-of-service compliance, IFTA automation, asset and trailer GPS tracking, the Vision dashcam, weigh station bypass, trip inspections (DVIRs) and document scan-and-send. Its developer REST API, keyed by x-api-id and x-api-key headers, lets fleets perform CRUD operations on vehicles, trailers and drivers and read GPS locations, ELD events, daily log certifications, dashcam vision events and trip inspections.'
image: https://cdn.prod.website-files.com/645e697f184e4a0dd9e60099/649612f350ee7878957b49f8_Google%20Cover.png
json_schemas:
- name: Driver
  property_count: 23
  slug: switchboard-driver
- name: ELDDailyCertification
  property_count: 16
  slug: switchboard-elddaily-certification
- name: ELDDailyCertificationV2
  property_count: 17
  slug: switchboard-elddaily-certification-v2
- name: Location
  property_count: 18
  slug: switchboard-location
- name: Trailer
  property_count: 13
  slug: switchboard-trailer
- name: TripInspectionCreateRequest
  property_count: 8
  slug: switchboard-trip-inspection-create-request
- name: TripInspection
  property_count: 9
  slug: switchboard-trip-inspection
- name: Vehicle
  property_count: 13
  slug: switchboard-vehicle
jsonld:
- class_count: 15
  name: Switchboard Context
  property_count: 99
  slug: switchboard-context
layout: provider
modified: '2026-12-24'
name: Switchboard
nav: Providers
network: true
overview: 'Switchboard publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Drivers API, ELD Events API, HOS Summary API, and 5 more. Tagged areas include Company, Fleet Management, Telematics, ELD, and Transportation.


  The Switchboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Switchboard''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, engineering blog, and 26 more developer resources.'
plans:
- name: Switchboard Plans Pricing
  plan_count: 7
  slug: switchboard-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Switchboard Rate Limits
  slug: switchboard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Switchboard API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 6
  slug: switchboard-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.08
  coverage:
    artifact_dirs: 24
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 62.8
    discoverability: 78.6
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Switchboard Authentication
  slug: switchboard-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Switchboard Domain Security
  slug: switchboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: switchboard
tags:
- Company
- Fleet Management
- Telematics
- ELD
- Transportation
- Trucking
- GPS Tracking
- Logistics
website: https://www.onswitchboard.com
---
