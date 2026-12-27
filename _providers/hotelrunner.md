---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: HotelRunner Agentic Access
  operation_count: 15
  slug: hotelrunner-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Connected OTA / sales channel status.
  name: HotelRunner Channels API
  slug: hotelrunner-channels-api
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Room types, master rates, availability, and restrictions.
  name: HotelRunner Inventory API
  slug: hotelrunner-inventory-api
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Read-only lookup data used for property and integration setup.
  name: HotelRunner Reference Data API
  slug: hotelrunner-reference-data-api
- baseURL: https://app.hotelrunner.com/api/v2/apps
  baseurl_source: declared
  description: Retrieve, confirm, cancel, and acknowledge reservations.
  name: HotelRunner Reservations API
  slug: hotelrunner-reservations-api
- description: WordPress REST API for agent access.
  name: HotelRunner WordPress API
  slug: hotelrunner-wordpress-api
artifact_total: 24
collections:
- collection_type: open
  name: HotelRunner Custom Apps REST Channels API
  slug: open-hotelrunner-channels-api
- collection_type: open
  name: HotelRunner Custom Apps REST Channels Inventory API
  slug: open-hotelrunner-inventory-api
- collection_type: open
  name: HotelRunner Custom Apps REST Channels Reference Data API
  slug: open-hotelrunner-reference-data-api
- collection_type: open
  name: HotelRunner Custom Apps REST Channels Reservations API
  slug: open-hotelrunner-reservations-api
- collection_type: open
  name: HotelRunner Custom Apps REST API
  slug: open-hotelrunner
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.hotelrunner.com/custom-apps/getting-started
- group: design
  href: https://artifacts.apis.io/hotelrunner/rules/hotelrunner-rules.yml
  title: ''
  type: Spectral
  url: rules/hotelrunner-rules.yml
- group: design
  href: https://artifacts.apis.io/hotelrunner/json-ld/hotelrunner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hotelrunner-context.jsonld
- group: design
  href: https://artifacts.apis.io/hotelrunner/vocabulary/hotelrunner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hotelrunner-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hotelrunner/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hotelrunner/data-model/hotelrunner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hotelrunner-data-model.yml
- group: design
  href: https://artifacts.apis.io/hotelrunner/errors/hotelrunner-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hotelrunner-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hotelrunner/conformance/hotelrunner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotelrunner-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hotelrunner/llms/hotelrunner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotelrunner-llms.txt
- group: agent
  href: https://artifacts.apis.io/hotelrunner/well-known/hotelrunner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotelrunner-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotelrunner/hosts/hotelrunner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotelrunner-hosts.yml
- group: build
  href: https://artifacts.apis.io/hotelrunner/integrations/hotelrunner-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hotelrunner-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hotelrunner/vendors/hotelrunner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotelrunner-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotelrunner.com/en/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.hotelrunner.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotelrunner.com/en/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://hotelrunner.com/en/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://hotelrunner.com/en/news/
- group: other
  href: https://artifacts.apis.io/hotelrunner/capabilities/hotelrunner-capability-edges.yml
  title: HotelRunner Business Capability Map
  type: CapabilityMap
  url: capabilities/hotelrunner-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hotelrunner/agentic-access/hotelrunner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hotelrunner-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hotelrunner/security/hotelrunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelrunner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hotelrunner/authentication/hotelrunner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotelrunner-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hotelrunner
- group: company
  title: ''
  type: Website
  url: https://hotelrunner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hotelrunner.com/
- group: commercial
  href: https://artifacts.apis.io/hotelrunner/plans/hotelrunner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotelrunner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hotelrunner/rate-limits/hotelrunner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hotelrunner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hotelrunner/finops/hotelrunner-finops.yml
  title: ''
  type: FinOps
  url: finops/hotelrunner-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://hotelrunner.com/en/blog/
created: '2026-07-03'
description: HotelRunner is a Turkey-founded global hospitality technology platform - a channel manager, central reservation system, booking engine, and website/content manager for hotels, apartments, and travel agencies. Its Custom Apps program exposes a token-authenticated REST API (and a legacy OTA-style XML/SOAP API) so a property's PMS or revenue management system can pull room and rate configuration, push availability/rate/restriction updates to connected OTAs and channels, retrieve and acknowledge reservations, and receive real-time reservation pushes via an HTTP webhook callback.
finops:
- has_sources: true
  method: generated
  name: HotelRunner Finops
  primary_unit: ''
  service_category: Hospitality Technology / Channel Management
  slug: hotelrunner-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hotelrunner.png
json_schemas:
- name: Channel
  property_count: 5
  slug: hotelrunner-channel
- name: IdNameList
  property_count: 0
  slug: hotelrunner-id-name-list
- name: Reservation
  property_count: 10
  slug: hotelrunner-reservation
- name: Room
  property_count: 16
  slug: hotelrunner-room
- name: StatusResult
  property_count: 2
  slug: hotelrunner-status-result
- name: UpdateResult
  property_count: 2
  slug: hotelrunner-update-result
jsonld:
- class_count: 5
  name: Hotelrunner Context
  property_count: 33
  slug: hotelrunner-context
layout: provider
modified: '2026-07-03'
name: HotelRunner
nav: Providers
network: true
overview: 'HotelRunner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Channels API, Inventory API, Reference Data API, and 2 more. Tagged areas include Hospitality, Hotels, Channel Manager, Booking Engine, and PMS.


  The HotelRunner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HotelRunner''s developer surface includes getting-started guide, support, pricing, authentication, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: HotelRunner Plans Pricing
  plan_count: 5
  slug: hotelrunner-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: HotelRunner Rate Limits
  slug: hotelrunner-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: HotelRunner API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: hotelrunner-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.07
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 54.0
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hotelrunner/hotelrunner-2026-07-25T221503.png
security:
- kind: authentication
  name: HotelRunner Authentication
  slug: hotelrunner-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HotelRunner Domain Security
  slug: hotelrunner-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hotelrunner
tags:
- Hospitality
- Hotels
- Channel Manager
- Booking Engine
- PMS
- Travel
website: https://hotelrunner.com/
---
