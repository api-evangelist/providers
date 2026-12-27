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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Moovit Agentic Access
  operation_count: 34
  slug: moovit-agentic-access
  summary_line: 34 operations
api_count: 1
apis:
- baseURL: https://app5.moovitapp.com/services-app/services/
  baseurl_source: declared
  description: Metro agencies and supported transit types.
  name: Moovit General API
  slug: moovit-general-api
- baseURL: https://app5.moovitapp.com/services-app/services/
  baseurl_source: declared
  description: GTFS-RT feeds for vehicles, trip updates, and service alerts.
  name: Moovit GTFSRealtime API
  slug: moovit-gtfsrealtime-api
- baseURL: https://app5.moovitapp.com/services-app/services/
  baseurl_source: declared
  description: Line metadata, stops, geometry, schedules, and alerts.
  name: Moovit Lines API
  slug: moovit-lines-api
- baseURL: https://app5.moovitapp.com/services-app/services/
  baseurl_source: declared
  description: Locate stops, bikes, and scooters near a coordinate.
  name: Moovit Nearby API
  slug: moovit-nearby-api
- baseURL: https://app5.moovitapp.com/services-app/services/
  baseurl_source: declared
  description: Live arrival predictions for stops and lines.
  name: Moovit RealTime API
  slug: moovit-realtime-api
- baseURL: https://app5.moovitapp.com/services-app/services/
  baseurl_source: declared
  description: Search stops and lines by name or number.
  name: Moovit Search API
  slug: moovit-search-api
- baseURL: https://app5.moovitapp.com/services-app/services/
  baseurl_source: declared
  description: Stop metadata, lines served, reviews, and photos.
  name: Moovit Stops API
  slug: moovit-stops-api
- baseURL: https://app5.moovitapp.com/services-app/services
  baseurl_source: declared
  description: Metro service alerts and details.
  name: Moovit Service Alerts API
  slug: moovit-service-alerts-api
- baseURL: https://app5.moovitapp.com/services-app/services
  baseurl_source: declared
  description: Multimodal trip planning and itinerary details.
  name: Moovit Trip Plan API
  slug: moovit-trip-plan-api
artifact_total: 39
collections:
- collection_type: open
  name: Moovit Public Transit APIs General API
  slug: open-moovit-general-api
- collection_type: open
  name: Moovit Public Transit APIs General GTFSRealtime API
  slug: open-moovit-gtfsrealtime-api
- collection_type: open
  name: Moovit Public Transit APIs General Lines API
  slug: open-moovit-lines-api
- collection_type: open
  name: Moovit Public Transit APIs General Nearby API
  slug: open-moovit-nearby-api
- collection_type: open
  name: Moovit Public Transit APIs
  slug: open-moovit-public-transit-api
- collection_type: open
  name: Moovit Public Transit APIs General RealTime API
  slug: open-moovit-realtime-api
- collection_type: open
  name: Moovit Public Transit APIs General Search API
  slug: open-moovit-search-api
- collection_type: open
  name: Moovit Public Transit APIs General ServiceAlerts API
  slug: open-moovit-servicealerts-api
- collection_type: open
  name: Moovit Public Transit APIs General Stops API
  slug: open-moovit-stops-api
- collection_type: open
  name: Moovit Public Transit APIs General TripPlan API
  slug: open-moovit-tripplan-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moovit.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moovit.com/pt/legal/privacy/
- group: design
  href: https://artifacts.apis.io/moovit/rules/moovit-rules.yml
  title: ''
  type: Spectral
  url: rules/moovit-rules.yml
- group: design
  href: https://artifacts.apis.io/moovit/vocabulary/moovit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moovit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/moovit/conformance/moovit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moovit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moovit/llms/moovit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moovit-llms.txt
- group: agent
  href: https://artifacts.apis.io/moovit/well-known/moovit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moovit-well-known.yml
- group: other
  href: https://artifacts.apis.io/moovit/hosts/moovit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moovit-hosts.yml
- group: build
  href: https://artifacts.apis.io/moovit/integrations/moovit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/moovit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/moovit/vendors/moovit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moovit-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://moovit.com/team/
- group: other
  href: https://artifacts.apis.io/moovit/capabilities/moovit-capability-edges.yml
  title: Moovit Business Capability Map
  type: CapabilityMap
  url: capabilities/moovit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moovit/agentic-access/moovit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moovit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moovit/security/moovit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moovit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moovit/authentication/moovit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moovit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://moovit.com
- group: other
  title: ''
  type: ConsumerApp
  url: https://moovitapp.com
- group: start
  title: ''
  type: Portal
  url: https://moovit.com/maas-solutions/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.moovit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.moovit.com/api-docs/5.1/MoovitPublicTransitAPIs.html
- group: other
  title: ''
  type: Developers
  url: https://moovit.com/developers/
- group: other
  title: ''
  type: ProductPage
  url: https://moovit.com/maas-solutions/transit-apis/
- group: other
  title: ''
  type: ProductPage
  url: https://moovit.com/industries/private-sector/
- group: other
  title: ''
  type: Industries
  url: https://moovit.com/industries/
- group: company
  title: ''
  type: About
  url: https://company.moovit.com/
- group: company
  title: ''
  type: Newsroom
  url: https://moovit.com/press-releases/
- group: company
  title: ''
  type: Blog
  url: https://moovit.com/blog/
- group: other
  title: ''
  type: Insights
  url: https://moovit.com/insights/
- group: company
  title: ''
  type: Careers
  url: https://moovit.com/careers/
- group: operate
  title: ''
  type: Support
  url: https://support.moovitapp.com/hc/en-us
- group: operate
  title: ''
  type: ContactSales
  url: https://moovit.com/contact-sales/
- group: operate
  title: ''
  type: ContactSupport
  url: mailto:support@moovitapp.com
- group: operate
  title: ''
  type: ContactSupport
  url: mailto:helpdesk@moovit.com
- group: other
  title: ''
  type: ParentCompany
  url: https://www.mobileye.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.intel.com/
- group: operate
  title: ''
  type: PressRelease
  url: https://www.intc.com/news-events/press-releases/detail/6/intel-acquires-moovit-to-accelerate-mobileyes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Moovit
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/moovit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moovit
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/moovitapp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/moovit/
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/app/moovit/id498477945
- group: other
  title: ''
  type: PlayStore
  url: https://play.google.com/store/apps/details?id=com.tranzmate
- group: other
  title: ''
  type: WikipediaPage
  url: https://en.wikipedia.org/wiki/Moovit
created: '2026-05-25'
description: Moovit is a Tel Aviv-founded urban mobility company acquired by Intel in May 2020 for approximately $900M and now part of Mobileye's Mobility-as-a- Service (MaaS) business. The Moovit consumer app provides public transit trip planning, real-time arrivals, and service alerts to more than 1.5 billion users across 3,500+ cities in 112+ countries, sourcing both official agency data and crowdsourced transit reports from its global community. Moovit's commercial offering is the Public Transit API suite — a thin, volume-metered HTTP API exposing six API families (Trip Plan, Nearby, Stops, Lines, Real-Time, Service Alerts) plus GTFS-Realtime feeds and a search API. The APIs power Microsoft (Azure Maps), Uber, Lyft, Cubic, and city/transit-agency MaaS deployments. Authentication is HMAC-SHA256 with a metro-scoped request header (USER_LOC or MOOVIT_METRO_ID). Pricing and rate limits are negotiated per customer; there is no self-service developer signup — credentials are issued by helpdesk@moovit.com.
features:
- Multimodal trip-planning API with seamless A-to-B routing across walk, transit, bike, and scooter
- Real-time arrivals with single-stop, multi-stop, and multi-stop-with-alerts batch queries
- Service alerts API (per-line, per-metro, and individual alert detail)
- Stops API — basic info, lines served, reviews, photos, and aggregated details
- Lines API — metadata, stops, shape, pattern shape, schedule, alerts, reviews, and full info
- Nearby API — locate stops, bikes, and scooters within 5km
- GTFS-Realtime feeds (vehicle/trip-updates RT, service-alerts RT, polygon-restricted RT)
- Search API for stops and lines
- HMAC-SHA256 authentication with API_KEY and nonce/timestamp signing
- Metro-scoped requests via USER_LOC (lat, lon) or MOOVIT_METRO_ID header
- Thin, low-latency response surface engineered for high-volume consumer apps
- Volume-metered commercial pricing with negotiated tiers (no self-service)
- 3,500+ cities, 112+ countries, 1.5B+ users covered by Moovit's data graph
- Crowdsourced transit data layered onto official agency feeds
- Customers include Microsoft (Azure Maps), Uber, Lyft, Cubic, and city/transit-agency MaaS deployments
- Directions Widget (web embed) and Deeplinking (mobile) integration options for non-API consumers
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moovit.png
layout: provider
modified: '2026-05-25'
name: Moovit
nav: Providers
network: true
overview: 'Moovit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including General API, GTFSRealtime API, Lines API, and 6 more. Tagged areas include Transit, Public Transit, Mobility, Mobility As A Service, and MaaS.


  The Moovit catalog on APIs.io includes 1 Spectral governance ruleset.


  Moovit''s developer surface includes authentication, developer portal, documentation, engineering blog, support, and 39 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Moovit API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: moovit-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 30.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 37.2
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/moovit/moovit-2026-06-20T185803.png
security:
- kind: authentication
  name: Moovit Authentication
  slug: moovit-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Moovit Domain Security
  slug: moovit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moovit
tags:
- Transit
- Public Transit
- Mobility
- Mobility As A Service
- MaaS
- Trip Planning
- Multimodal Routing
- Real-Time
- GTFS
- GTFS Realtime
- Service Alerts
- Smart Cities
- Transportation
- Mobileye
- Intel
website: https://moovit.com
---
