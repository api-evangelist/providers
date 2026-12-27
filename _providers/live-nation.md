---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Bookings API from Live Nation — 2 operation(s) for bookings.
  name: Live Nation Bookings API
  slug: live-nation-bookings-api
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Events API from Live Nation — 4 operation(s) for events.
  name: Live Nation Events API
  slug: live-nation-events-api
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Healhtcheck API from Live Nation — 1 operation(s) for healhtcheck.
  name: Live Nation Healhtcheck API
  slug: live-nation-healhtcheck-api
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Manifests API from Live Nation — 1 operation(s) for manifests.
  name: Live Nation Manifests API
  slug: live-nation-manifests-api
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Mfxapi API from Live Nation — 3 operation(s) for mfxapi.
  name: Live Nation Mfxapi API
  slug: live-nation-mfxapi-api
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Orders API from Live Nation — 2 operation(s) for orders.
  name: Live Nation Orders API
  slug: live-nation-orders-api
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Tm 3Pi Api API from Live Nation — 2 operation(s) for tm 3pi api.
  name: Live Nation Tm 3Pi API
  slug: live-nation-tm-3pi-api-api
- baseURL: https://app.ticketmaster.eu
  baseurl_source: declared
  description: The Health Check API from Live Nation — 1 operation(s) for health check.
  name: Live Nation Health Check API
  slug: live-nation-health-check-api
artifact_total: 24
common:
- group: design
  href: https://artifacts.apis.io/live-nation/rules/live-nation-rules.yml
  title: ''
  type: Spectral
  url: rules/live-nation-rules.yml
- group: design
  href: https://artifacts.apis.io/live-nation/json-ld/live-nation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/live-nation-context.jsonld
- group: design
  href: https://artifacts.apis.io/live-nation/vocabulary/live-nation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/live-nation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/live-nation/data-model/live-nation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/live-nation-data-model.yml
- group: auth
  href: https://artifacts.apis.io/live-nation/authentication/live-nation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/live-nation-authentication.yml
- group: design
  href: https://artifacts.apis.io/live-nation/conformance/live-nation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/live-nation-conformance.yml
- group: other
  href: https://artifacts.apis.io/live-nation/hosts/live-nation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/live-nation-hosts.yml
- group: other
  href: https://artifacts.apis.io/live-nation/vendors/live-nation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/live-nation-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.livenation.com/help
- group: start
  title: ''
  type: GettingStarted
  url: http://developer.ticketmaster.com/products-and-docs/apis/getting-started/
- group: auth
  href: https://artifacts.apis.io/live-nation/security/live-nation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/live-nation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.livenation.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ticketmaster.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ticketmaster.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ticketmaster.com
coverage:
  checked: '2026-10-13'
  detail: Access to the Live Nation API requires a partner login via the Ticketmaster developer portal.
  evidence:
  - status: 401
    url: https://api.livenation.com/graphql
  reason: partner-login
  state: gated
created: '2026-10-13'
description: Live Nation is a global entertainment company that produces, promotes, and sells tickets for live events, including concerts, festivals, and theater productions. It operates a network of venues and partners with artists and brands to deliver experiences worldwide. The company also owns Ticketmaster, providing a comprehensive ticketing platform. Through its digital services, Live Nation offers fans access to event information, ticket purchasing, and exclusive content, while supporting artists with promotion and touring logistics.
image: https://assets.livenationcdn.com/uploads/b9a18840-8205-44c4-9914-5ec9d9b1f75a.png
json_schemas:
- name: GetEventsResponse
  property_count: 2
  slug: live-nation-get-events-response
- name: GetHealhtcheckResponse
  property_count: 3
  slug: live-nation-get-healhtcheck-response
- name: GetHealthcheckResponse
  property_count: 3
  slug: live-nation-get-healthcheck-response
- name: GetManifestsManifestidResponse
  property_count: 1
  slug: live-nation-get-manifests-manifestid-response
- name: GetMfxapiV2EventsEventidIdResponse
  property_count: 3
  slug: live-nation-get-mfxapi-v2-events-eventid-id-response
- name: GetMfxapiV2EventsEventidResponse
  property_count: 3
  slug: live-nation-get-mfxapi-v2-events-eventid-response
- name: GetMfxapiV2V2IdResponse
  property_count: 1
  slug: live-nation-get-mfxapi-v2-v2-id-response
- name: PostBookingsRequest
  property_count: 1
  slug: live-nation-post-bookings-request
- name: PostBookingsResponse
  property_count: 1
  slug: live-nation-post-bookings-response
- name: PostOrdersRequest
  property_count: 1
  slug: live-nation-post-orders-request
- name: PostTm3PiApiLoginRequest
  property_count: 3
  slug: live-nation-post-tm3-pi-api-login-request
- name: PostTm3PiApiLoginResponse
  property_count: 4
  slug: live-nation-post-tm3-pi-api-login-response
jsonld:
- class_count: 20
  name: Live Nation Context
  property_count: 27
  slug: live-nation-context
layout: provider
modified: '2026-10-13'
name: Live Nation
nav: Providers
network: true
overview: 'Live Nation is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Bookings API, Events API, Healhtcheck API, and 5 more. Tagged areas include Entertainment, Ticketing, Live Events, Music, and Technology.


  The Live Nation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Live Nation''s developer surface includes authentication, support, getting-started guide, documentation, API reference, and 10 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Live Nation API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: live-nation-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 53.5
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 26.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/live-nation/live-nation-2026-11-03T134934.png
security:
- kind: authentication
  name: Live Nation Authentication
  slug: live-nation-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Live Nation Domain Security
  slug: live-nation-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: live-nation
tags:
- Entertainment
- Ticketing
- Live Events
- Music
- Technology
website: https://www.livenation.com
---
