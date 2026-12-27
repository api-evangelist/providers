---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Hotelbeds Agentic Access
  operation_count: 13
  slug: hotelbeds-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Activities API from Hotelbeds — 1 operation(s) for activities.
  name: Hotelbeds Activities API
  slug: hotelbeds-activities-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Booking API from Hotelbeds — 5 operation(s) for booking.
  name: Hotelbeds Booking API
  slug: hotelbeds-booking-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Cache API from Hotelbeds — 1 operation(s) for cache.
  name: Hotelbeds Cache API
  slug: hotelbeds-cache-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Content API from Hotelbeds — 3 operation(s) for content.
  name: Hotelbeds Content API
  slug: hotelbeds-content-api
- baseURL: https://api.hotelbeds.com/hotel-api/1.0
  baseurl_source: declared
  description: The Transfers API from Hotelbeds — 1 operation(s) for transfers.
  name: Hotelbeds Transfers API
  slug: hotelbeds-transfers-api
- baseURL: https://api.test.hotelbeds.com/activity-cache-api/1.0
  baseurl_source: declared
  description: Portfolio Controller
  name: Hotelbeds Activities portfolio API
  slug: hotelbeds-activities-portfolio-api
artifact_total: 29
collections:
- collection_type: open
  name: Hotelbeds APItude Activities API
  slug: open-hotelbeds-activities-api
- collection_type: open
  name: Hotelbeds APItude Activities Booking API
  slug: open-hotelbeds-booking-api
- collection_type: open
  name: Hotelbeds APItude Activities Cache API
  slug: open-hotelbeds-cache-api
- collection_type: open
  name: Hotelbeds APItude Activities Content API
  slug: open-hotelbeds-content-api
- collection_type: open
  name: Hotelbeds APItude Activities Transfers API
  slug: open-hotelbeds-transfers-api
- collection_type: open
  name: Hotelbeds APItude API
  slug: open-hotelbeds
common:
- group: agent
  href: https://artifacts.apis.io/hotelbeds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hotelbeds/rules/hotelbeds-rules.yml
  title: ''
  type: Spectral
  url: rules/hotelbeds-rules.yml
- group: design
  href: https://artifacts.apis.io/hotelbeds/json-ld/hotelbeds-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hotelbeds-context.jsonld
- group: design
  href: https://artifacts.apis.io/hotelbeds/vocabulary/hotelbeds-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hotelbeds-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hotelbeds/data-model/hotelbeds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hotelbeds-data-model.yml
- group: design
  href: https://artifacts.apis.io/hotelbeds/errors/hotelbeds-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hotelbeds-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hotelbeds/conformance/hotelbeds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotelbeds-conformance.yml
- group: other
  href: https://artifacts.apis.io/hotelbeds/hosts/hotelbeds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotelbeds-hosts.yml
- group: build
  href: https://artifacts.apis.io/hotelbeds/integrations/hotelbeds-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hotelbeds-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hotelbeds/vendors/hotelbeds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotelbeds-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://discover.hotelbeds.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://discover.hotelbeds.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hotelbeds.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hotelbeds.com/documentation/activities/cache-api/api-reference/
- group: company
  title: ''
  type: Blog
  url: https://discover.hotelbeds.com/products-and-services/services-for-distributors/insights
- group: agent
  href: https://artifacts.apis.io/hotelbeds/agentic-access/hotelbeds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hotelbeds-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hotelbeds/security/hotelbeds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelbeds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hotelbeds/authentication/hotelbeds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotelbeds-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hbxgroup
- group: company
  title: ''
  type: Website
  url: https://discover.hotelbeds.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hotelbeds.com/documentation/
- group: commercial
  href: https://artifacts.apis.io/hotelbeds/plans/hotelbeds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotelbeds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hotelbeds/rate-limits/hotelbeds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hotelbeds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hotelbeds/finops/hotelbeds-finops.yml
  title: ''
  type: FinOps
  url: finops/hotelbeds-finops.yml
created: '2026-06-25'
description: Hotelbeds (now part of HBX Group) is a global B2B travel bedbank and accommodation wholesaler. Its APItude suite of REST APIs lets travel sellers search, price, and book hotels, activities, and transfers, and pull static content and cached availability, authenticated with an Api-key plus a SHA256 X-Signature of the API key, secret, and request timestamp.
finops:
- has_sources: true
  method: generated
  name: Hotelbeds Finops
  primary_unit: ''
  service_category: Travel and Distribution
  slug: hotelbeds-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hotelbeds.png
json_schemas:
- name: Activity
  property_count: 6
  slug: hotelbeds-activity
- name: AvailabilityRequest
  property_count: 3
  slug: hotelbeds-availability-request
- name: AvailabilityResponse
  property_count: 2
  slug: hotelbeds-availability-response
- name: BookingRequest
  property_count: 3
  slug: hotelbeds-booking-request
- name: Booking
  property_count: 5
  slug: hotelbeds-booking
- name: CheckRateRequest
  property_count: 1
  slug: hotelbeds-check-rate-request
- name: HotelContentResponse
  property_count: 4
  slug: hotelbeds-hotel-content-response
- name: Status
  property_count: 1
  slug: hotelbeds-status
jsonld:
- class_count: 12
  name: Hotelbeds Context
  property_count: 36
  slug: hotelbeds-context
layout: provider
modified: '2026-10-06'
name: Hotelbeds
nav: Providers
network: true
overview: 'Hotelbeds publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Activities API, Booking API, Cache API, and 3 more. Tagged areas include Travel, Hotels, Bedbank, Accommodation, and Booking.


  The Hotelbeds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hotelbeds'' developer surface includes signup flow, API reference, engineering blog, authentication, documentation, and 19 more developer resources.'
plans:
- name: Hotelbeds Plans Pricing
  plan_count: 2
  slug: hotelbeds-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Hotelbeds Rate Limits
  slug: hotelbeds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Hotelbeds API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: hotelbeds-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.76
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 42.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.7
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hotelbeds/hotelbeds-2026-07-25T221500.png
security:
- kind: authentication
  name: Hotelbeds Authentication
  slug: hotelbeds-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Hotelbeds Domain Security
  slug: hotelbeds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: hotelbeds-book-hotel
  slug: hotelbeds-book-hotel
  url: https://artifacts.apis.io/hotelbeds/skills/hotelbeds-book-hotel.md
slug: hotelbeds
tags:
- Travel
- Hotels
- Bedbank
- Accommodation
- Booking
website: https://discover.hotelbeds.com
---
