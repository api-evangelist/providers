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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: positionstack Agentic Access
  operation_count: 2
  slug: positionstack-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.positionstack.com/v1
  baseurl_source: declared
  description: Convert addresses, place names, or partial location strings into geographic coordinates.
  name: positionstack Forward Geocoding API
  phrasing_intents:
  - id: forwardGeocode
    intent: Geocode an address to coordinates
    question: How do I turn a street address into latitude and longitude?
  phrasing_ops: 1
  slug: positionstack-forward-geocoding-api
- baseURL: https://api.positionstack.com/v1
  baseurl_source: declared
  description: Convert latitude/longitude coordinates into a full address with locality, region, and country.
  name: positionstack Reverse Geocoding API
  phrasing_intents:
  - id: reverseGeocode
    intent: Convert coordinates into an address
    question: How do I get the address for a latitude and longitude?
  phrasing_ops: 1
  slug: positionstack-reverse-geocoding-api
arazzos:
- description: Forward geocode an address and branch on the match confidence to either enrich or re-verify the result.
  name: positionstack Geocode with Confidence Branch
  slug: positionstack-geocode-confidence-branch-workflow
- description: Forward geocode an address, then reverse geocode the resulting coordinates to verify the match.
  name: positionstack Geocode Roundtrip
  slug: positionstack-geocode-roundtrip-workflow
- description: Reverse geocode a coordinate pair with country, timezone, and sun modules to build a full place profile.
  name: positionstack Reverse Geocode Enriched Place Profile
  slug: positionstack-reverse-enrich-place-workflow
artifact_total: 57
collections:
- collection_type: postman
  name: positionstack
  slug: postman-positionstack
- collection_type: open
  name: positionstack Batch Geocoding API
  slug: open-positionstack-batch-geocoding-api
- collection_type: open
  name: positionstack Batch Geocoding Forward Geocoding API
  slug: open-positionstack-forward-geocoding-api
- collection_type: open
  name: positionstack Batch Geocoding Reverse Geocoding API
  slug: open-positionstack-reverse-geocoding-api
- collection_type: open
  name: positionstack
  slug: open-positionstack
common:
- group: agent
  href: https://artifacts.apis.io/positionstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/positionstack/rules/positionstack-rules.yml
  title: ''
  type: Spectral
  url: rules/positionstack-rules.yml
- group: design
  href: https://artifacts.apis.io/positionstack/rules/positionstack-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/positionstack-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/positionstack/data-model/positionstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/positionstack-data-model.yml
- group: design
  href: https://artifacts.apis.io/positionstack/errors/positionstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/positionstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/positionstack/conformance/positionstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/positionstack-conformance.yml
- group: other
  href: https://artifacts.apis.io/positionstack/overlays/positionstack-forward-geocoding-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/positionstack-forward-geocoding-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/positionstack/llms/positionstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/positionstack-llms.txt
- group: other
  href: https://artifacts.apis.io/positionstack/hosts/positionstack-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/positionstack-hosts.yml
- group: other
  href: https://artifacts.apis.io/positionstack/vendors/positionstack-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/positionstack-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://positionstack.com/login
- group: other
  href: https://artifacts.apis.io/positionstack/capabilities/positionstack-capability-edges.yml
  title: positionstack Business Capability Map
  type: X-CapabilityMap
  url: capabilities/positionstack-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apilayer/positionstack/issues
- group: agent
  href: https://artifacts.apis.io/positionstack/agentic-access/positionstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/positionstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/positionstack/security/positionstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/positionstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/positionstack/authentication/positionstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/positionstack-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/positionstack/overview
- group: design
  href: https://artifacts.apis.io/positionstack/arazzo/positionstack-geocode-confidence-branch-workflow.yml
  title: positionstack Geocode with Confidence Branch
  type: Arazzo
  url: arazzo/positionstack-geocode-confidence-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/positionstack/arazzo/positionstack-geocode-roundtrip-workflow.yml
  title: positionstack Geocode Roundtrip
  type: Arazzo
  url: arazzo/positionstack-geocode-roundtrip-workflow.yml
- group: design
  href: https://artifacts.apis.io/positionstack/arazzo/positionstack-reverse-enrich-place-workflow.yml
  title: positionstack Reverse Geocode Enriched Place Profile
  type: Arazzo
  url: arazzo/positionstack-reverse-enrich-place-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://positionstack.com/
- group: start
  title: ''
  type: Portal
  url: https://positionstack.com/dashboard
- group: start
  title: ''
  type: Signup
  url: https://positionstack.com/signup/free
- group: commercial
  title: ''
  type: Pricing
  url: https://positionstack.com/product
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apilayer.com/positionstack/docs/api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apilayer.com/positionstack/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://positionstack.com/api-status
- group: operate
  title: ''
  type: Support
  url: mailto:support@positionstack.com
- group: operate
  title: ''
  type: FAQ
  url: https://positionstack.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ideracorp.com/legal/APILayer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ideracorp.com/Legal/PrivacyPolicy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apilayer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apilayer/positionstack
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/positionstack/plans/positionstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/positionstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/positionstack/rate-limits/positionstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/positionstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/positionstack/finops/positionstack-finops.yml
  title: ''
  type: FinOps
  url: finops/positionstack-finops.yml
- group: design
  href: https://artifacts.apis.io/positionstack/rules/positionstack-rules.yml
  title: ''
  type: SpectralRules
  url: rules/positionstack-rules.yml
- group: design
  href: https://artifacts.apis.io/positionstack/vocabulary/positionstack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/positionstack-vocabulary.yml
created: '2026-05-28'
description: Forward and Reverse Batch Geocoding REST API by positionstack (an apilayer product, owned by Idera, Inc.). Convert addresses to coordinates and coordinates to addresses across 2+ billion global places, with optional data modules for country, timezone, sun, and bounding-box enrichment.
examples:
- key_count: 2
  name: positionstack Batch Forward Example
  slug: positionstack-batch-forward-example
- key_count: 2
  name: positionstack Error Example
  slug: positionstack-error-example
- key_count: 2
  name: positionstack Forward Geocode Example
  slug: positionstack-forward-geocode-example
- key_count: 2
  name: positionstack Reverse Geocode Example
  slug: positionstack-reverse-geocode-example
features:
- description: Convert addresses, place names, and postal codes into geographic coordinates.
  name: Forward Geocoding
- description: Convert latitude/longitude coordinates into structured address data.
  name: Reverse Geocoding
- description: Run up to 80 forward or reverse lookups per request (Professional plan and above).
  name: Batch Geocoding
- description: Responses available in JSON, XML, and GeoJSON.
  name: Multiple Output Formats
- description: Each result includes a `map_url` that can be embedded via iFrame.
  name: Embeddable Maps
- description: Localize results in multiple languages via the `language` parameter.
  name: Multi-Language Results
- description: Optional enrichment adding ISO codes, currency, languages, flag, dial code, and area.
  name: Country Module
- description: Optional enrichment with IANA timezone, GMT offset, abbreviation, and DST status.
  name: Timezone Module
- description: Optional enrichment with sunrise, sunset, and solar transit times.
  name: Sun Module
- description: Optional enrichment with bounding box coordinates per result.
  name: BBox Module
- description: Global coverage across 2+ billion addresses and places.
  name: 2+ Billion Places
- description: Average reported availability across forward, reverse, and batch endpoints.
  name: 99.9% Uptime
- description: Email and dashboard alerts at 75%, 90%, and 100% of monthly quota.
  name: Overage Notifications
finops:
- has_sources: true
  method: derived
  name: positionstack Finops
  primary_unit: requests
  service_category: ''
  slug: positionstack-finops
  template: false
image: https://positionstack.com/site_images/positionstack_square.png
integrations:
- description: Sibling apilayer API providing weather data for resolved coordinates.
  name: weatherstack
- description: Sibling apilayer API offering IP geolocation that pairs with positionstack lookups.
  name: ipstack
- description: Sibling apilayer API for address verification and autocomplete.
  name: streetlayer
- description: Display positionstack results on third-party map libraries via the embeddable `map_url`.
  name: Mapbox / Leaflet / OpenStreetMap
- description: Bulk-enrich spreadsheet data with coordinates via the batch endpoint.
  name: Power BI / Tableau / Excel
json_schemas:
- name: ErrorResponse
  property_count: 2
  slug: positionstack-error
- name: Location
  property_count: 20
  slug: positionstack-location
json_structures:
- name: positionstack Location Structure
  property_count: 0
  slug: positionstack-location-structure
jsonld:
- class_count: 21
  name: Positionstack Context
  property_count: 6
  slug: positionstack-context
layout: provider
modified: '2026-05-29'
name: positionstack
nav: Providers
network: true
overview: 'positionstack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Forward Geocoding API and Reverse Geocoding API. Tagged areas include Geocoding, Reverse Geocoding, Maps, Location, and Address Validation.


  The positionstack catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  positionstack''s developer surface includes authentication, developer portal, signup flow, pricing, documentation, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: positionstack Plans Pricing
  plan_count: 5
  slug: positionstack-plans-pricing
- name: positionstack Price Estimates
  plan_count: 0
  slug: positionstack-price-estimates
random_paper: 19
rate_limits:
- limit_count: 5
  name: positionstack Rate Limits
  slug: positionstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: positionstack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: positionstack-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: positionstack API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: positionstack-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 58.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.04
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 63.3
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/positionstack/positionstack-2026-08-17T124828.png
security:
- kind: authentication
  name: positionstack Authentication
  slug: positionstack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: positionstack Domain Security
  slug: positionstack-domain-security
  summary_line: TLSv1.3 · DMARC
slug: positionstack
solutions:
- description: 100 requests/month, personal use, JSON output, no HTTPS.
  name: Free / Hobbyist
- description: 100k req/mo, $9.99/mo, HTTPS, multi-format, commercial license.
  name: Basic
- description: 1M req/mo, $49.99/mo, batch endpoint enabled.
  name: Professional
- description: 3M req/mo, $99.99/mo.
  name: Business
- description: Custom volume + SLA + dedicated account team.
  name: Enterprise / Platinum
tags:
- Geocoding
- Reverse Geocoding
- Maps
- Location
- Address Validation
- APILayer
- Public APIs
- Geospatial
use_cases:
- description: Power address autocomplete and validation in signup or checkout flows.
  name: Address Autocomplete
- description: Resolve GPS coordinates from vehicles, IoT devices, or pet trackers into addresses.
  name: Fleet & Asset Tracking
- description: Geocode user-entered addresses to find nearest stores or service centers.
  name: Store Locator
- description: Cleanse and standardize delivery addresses across bulk shipment manifests.
  name: Logistics & Delivery
- description: Map property listings by geocoding street addresses.
  name: Real Estate Listings
- description: Enrich CRM records with geographic, country, and timezone data.
  name: Market Analysis
- description: Pair coordinates with weather APIs (e.g. weatherstack) for hyper-local services.
  name: Weather & Local Services
website: https://positionstack.com/
---
