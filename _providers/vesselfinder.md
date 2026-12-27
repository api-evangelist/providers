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
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: VesselFinder Agentic Access
  operation_count: 13
  slug: vesselfinder-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 3
apis:
- baseURL: https://container.vesselfinder.com/api/1.0
  baseurl_source: spec
  description: Real-time container track-and-trace.
  name: VesselFinder Containers API
  slug: vesselfinder-containers-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: Sea-route distance and geometry between two points.
  name: VesselFinder Distance API
  slug: vesselfinder-distance-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: Vessels with announced ETAs at a selected port.
  name: VesselFinder Expected Arrivals API
  slug: vesselfinder-expected-arrivals-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: Manage the watchlist of vessels backing the VesselsList method.
  name: VesselFinder List Manager API
  slug: vesselfinder-list-manager-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: All vessels within a predefined geographic area, subscription-based.
  name: VesselFinder Live Data API
  slug: vesselfinder-live-data-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: Static vessel particulars by IMO.
  name: VesselFinder Master Data API
  slug: vesselfinder-master-data-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: Arrival and departure events for vessels or ports.
  name: VesselFinder Port Calls API
  slug: vesselfinder-port-calls-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: Account status and remaining credits.
  name: VesselFinder Status API
  slug: vesselfinder-status-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: On-demand vessel position, voyage, and master data lookups.
  name: VesselFinder Vessels API
  slug: vesselfinder-vessels-api
- baseURL: https://api.vesselfinder.com
  baseurl_source: spec
  description: Predefined-fleet data, subscription-based.
  name: VesselFinder Vessels List API
  slug: vesselfinder-vessels-list-api
artifact_total: 64
collections:
- collection_type: postman
  name: VesselFinder AIS Containers API
  slug: postman-vesselfinder-containers-api
- collection_type: postman
  name: VesselFinder AIS Containers Distance API
  slug: postman-vesselfinder-distance-api
- collection_type: postman
  name: VesselFinder AIS Containers Expected Arrivals API
  slug: postman-vesselfinder-expected-arrivals-api
- collection_type: postman
  name: VesselFinder AIS Containers List Manager API
  slug: postman-vesselfinder-list-manager-api
- collection_type: postman
  name: VesselFinder AIS Containers Live Data API
  slug: postman-vesselfinder-live-data-api
- collection_type: postman
  name: VesselFinder AIS Containers Master Data API
  slug: postman-vesselfinder-master-data-api
- collection_type: postman
  name: VesselFinder AIS Containers Port Calls API
  slug: postman-vesselfinder-port-calls-api
- collection_type: postman
  name: VesselFinder AIS Containers Status API
  slug: postman-vesselfinder-status-api
- collection_type: postman
  name: VesselFinder AIS Containers Vessels API
  slug: postman-vesselfinder-vessels-api
- collection_type: postman
  name: VesselFinder AIS Containers Vessels List API
  slug: postman-vesselfinder-vessels-list-api
- collection_type: open
  name: VesselFinder AIS API
  slug: open-vesselfinder-ais-api
- collection_type: open
  name: VesselFinder Container Tracking API
  slug: open-vesselfinder-container-tracking-api
- collection_type: open
  name: VesselFinder AIS Containers API
  slug: open-vesselfinder-containers-api
- collection_type: open
  name: VesselFinder AIS Containers Distance API
  slug: open-vesselfinder-distance-api
- collection_type: open
  name: VesselFinder AIS Containers Expected Arrivals API
  slug: open-vesselfinder-expected-arrivals-api
- collection_type: open
  name: VesselFinder AIS Containers List Manager API
  slug: open-vesselfinder-list-manager-api
- collection_type: open
  name: VesselFinder AIS Containers Live Data API
  slug: open-vesselfinder-live-data-api
- collection_type: open
  name: VesselFinder AIS Containers Master Data API
  slug: open-vesselfinder-master-data-api
- collection_type: open
  name: VesselFinder AIS Containers Port Calls API
  slug: open-vesselfinder-port-calls-api
- collection_type: open
  name: VesselFinder AIS Containers Status API
  slug: open-vesselfinder-status-api
- collection_type: open
  name: VesselFinder AIS Containers Vessels API
  slug: open-vesselfinder-vessels-api
- collection_type: open
  name: VesselFinder AIS Containers Vessels List API
  slug: open-vesselfinder-vessels-list-api
common:
- group: design
  href: https://artifacts.apis.io/vesselfinder/rules/vesselfinder-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vesselfinder-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vesselfinder/data-model/vesselfinder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vesselfinder-data-model.yml
- group: design
  href: https://artifacts.apis.io/vesselfinder/errors/vesselfinder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vesselfinder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vesselfinder/conformance/vesselfinder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vesselfinder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vesselfinder/llms/vesselfinder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vesselfinder-llms.txt
- group: other
  href: https://artifacts.apis.io/vesselfinder/hosts/vesselfinder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vesselfinder-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.vesselfinder.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.vesselfinder.com/
- group: other
  href: https://artifacts.apis.io/vesselfinder/capabilities/vesselfinder-capability-edges.yml
  title: VesselFinder Business Capability Map
  type: CapabilityMap
  url: capabilities/vesselfinder-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vesselfinder/overview
- group: agent
  href: https://artifacts.apis.io/vesselfinder/agentic-access/vesselfinder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vesselfinder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vesselfinder/security/vesselfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesselfinder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vesselfinder/authentication/vesselfinder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vesselfinder-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.vesselfinder.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.vesselfinder.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://container.vesselfinder.com/api/1.0/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.vesselfinder.com/docs/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.vesselfinder.com/api
- group: docs
  title: Implementation
  type: Documentation
  url: https://api.vesselfinder.com/docs/
- group: operate
  title: FAQ
  type: FAQ
  url: https://api.vesselfinder.com/docs/
- group: docs
  title: Flag Codes
  type: Documentation
  url: https://api.vesselfinder.com/docs/flags.html
- group: docs
  title: AIS Ship Types
  type: Documentation
  url: https://api.vesselfinder.com/docs/aistypes.html
- group: docs
  title: AIS NavStat Codes
  type: Documentation
  url: https://api.vesselfinder.com/docs/navstat.html
- group: operate
  title: ''
  type: Support
  url: https://www.vesselfinder.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vesselfinder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vesselfinder.com/privacy
- group: build
  title: Route Planner
  type: Tools
  url: https://route.vesselfinder.com
- group: company
  title: ''
  type: Blog
  url: https://www.vesselfinder.com/news
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/VesselFinder
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/vesselfinder
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/vesselfinder
- group: other
  title: VesselFinder for iOS
  type: Application
  url: https://apps.apple.com/us/app/vesselfinder-lite/id918080862
- group: other
  title: VesselFinder for Android
  type: Application
  url: https://play.google.com/store/apps/details?id=com.astrapaging.vff
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VesselFinder
- group: build
  title: VesselFinder AIS API Wrapper (PHP, Python)
  type: SDKs
  url: https://github.com/VesselFinder/vesselfinder-api-wrapper
- group: build
  title: VesselFinder Container Tracking API Wrapper (PHP, Python)
  type: SDKs
  url: https://github.com/VesselFinder/container-tracking-api-wrapper
- group: commercial
  href: https://artifacts.apis.io/vesselfinder/plans/vesselfinder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vesselfinder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vesselfinder/rate-limits/vesselfinder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vesselfinder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vesselfinder/finops/vesselfinder-finops.yml
  title: ''
  type: FinOps
  url: finops/vesselfinder-finops.yml
- group: design
  href: https://artifacts.apis.io/vesselfinder/vocabulary/vesselfinder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vesselfinder-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vesselfinder/rules/vesselfinder-rules.yml
  title: ''
  type: Spectral
  url: rules/vesselfinder-rules.yml
- group: commercial
  href: https://artifacts.apis.io/vesselfinder/terms/vesselfinder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vesselfinder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vesselfinder/privacy/vesselfinder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vesselfinder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vesselfinder/eligibility/vesselfinder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vesselfinder-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vesselfinder/ai-preferences/vesselfinder-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vesselfinder-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vesselfinder/data-license/vesselfinder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vesselfinder-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: VesselFinder is a maritime intelligence company operating a global AIS vessel-tracking network (terrestrial AIS plus satellite AIS) and offering ship positions, voyage history, vessel particulars, port-call events, sea-distance routing, and ocean-container track-and-trace through its developer APIs. The platform pairs a credit-metered AIS REST API (Vessels, PortCalls, ExpectedArrivals, MasterData, Distance, plus subscription feeds VesselsList and LiveData) with a separate Container Tracking API that returns shipment schedules and real-time vessel positions by container number. VesselFinder also runs a public web map, iOS/Android apps, an embeddable map widget, a fleet explorer, and a route planner.
examples:
- key_count: 3
  name: VesselFinder Container Tracking Example
  slug: vesselfinder-container-tracking-example
- key_count: 3
  name: VesselFinder Distance Example
  slug: vesselfinder-distance-example
- key_count: 2
  name: VesselFinder Status Example
  slug: vesselfinder-status-example
features:
- Global AIS vessel tracking network — terrestrial receivers plus satellite AIS coverage
- On-demand REST endpoints for vessel positions (Vessels), port arrivals/departures (PortCalls), and expected arrivals (ExpectedArrivals)
- Static vessel particulars (MasterData) including flag, type, dimensions, tonnage, TEU, deadweight
- Three dataset families — AIS (dynamic), Voyage (last port call), Master (static particulars)
- Sea-route distance and routing API with optional canal/strait gateway preferences and ECA handling
- Subscription feeds — VesselsList for a predefined fleet, LiveData for a predefined rectangular area
- Fleet watchlist management via ListManager (GET, POST, PUT, DELETE)
- Container Tracking API — track ocean-freight containers by container number with optional SCAC carrier
- Asynchronous container lookups with 202 polling and 12-hour caching
- Credit-metered AIS billing (terrestrial 1 credit, satellite 10 credits, master 2–3 credits, distance 1 credit)
- Prepaid AIS credit packs (10k / 20k / 50k) priced in EUR; container subscriptions priced in USD
- JSON (default) and XML response formats
- API key authentication via the userkey query parameter
- Reference taxonomies — Flag Codes, AIS Ship Types, AIS NavStat
- Official PHP and Python wrapper libraries on GitHub for both AIS and Container Tracking APIs
- VesselFinder web platform, iOS/Android apps, embeddable maps, fleet explorer, and route planner
finops:
- has_sources: true
  method: generated
  name: VesselFinder Finops
  primary_unit: credit
  service_category: Geospatial and Logistics
  slug: vesselfinder-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vesselfinder.png
json_schemas:
- name: VesselFinder Container Shipment
  property_count: 3
  slug: vesselfinder-container-shipment
- name: VesselFinder Port Call
  property_count: 7
  slug: vesselfinder-port-call
- name: VesselFinder Vessel
  property_count: 3
  slug: vesselfinder-vessel
json_structures:
- name: VesselFinder Vessel Structure
  property_count: 0
  slug: vesselfinder-vessel-structure
jsonld:
- class_count: 0
  name: Vesselfinder Context
  property_count: 6
  slug: vesselfinder-context
layout: provider
modified: '2026-05-25'
name: VesselFinder
nav: Providers
network: true
overview: 'VesselFinder publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Containers API, Distance API, Expected Arrivals API, and 7 more. Tagged areas include AIS, Maritime, Vessel Tracking, Container Tracking, and Geospatial.


  The VesselFinder catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  VesselFinder''s developer surface includes API reference, authentication, developer portal, documentation, getting-started guide, pricing, FAQ, and 39 more developer resources.'
plans:
- name: VesselFinder Plans Pricing
  plan_count: 10
  slug: vesselfinder-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: VesselFinder Rate Limits
  slug: vesselfinder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: VesselFinder — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: vesselfinder-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: VesselFinder API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 3
  slug: vesselfinder-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.8
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 77.7
    developer_ergonomics: 52.3
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vesselfinder/vesselfinder-2026-06-20T201006.png
security:
- kind: authentication
  name: VesselFinder Authentication
  slug: vesselfinder-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: VesselFinder Domain Security
  slug: vesselfinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vesselfinder
tags:
- AIS
- Maritime
- Vessel Tracking
- Container Tracking
- Geospatial
- Logistics
- Ports
- Supply Chain
website: https://www.vesselfinder.com/
---
