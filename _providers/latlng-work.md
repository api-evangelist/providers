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
  band: agent-native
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: latlng-work Agentic Access
  operation_count: 4
  slug: latlng-work-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.latlng.work
  baseurl_source: declared
  conformant_ops: 0
  description: Convert addresses and place names to coordinates, and coordinates to addresses.
  name: latlng-work Geocoding API
  phrasing_intents:
  - id: forwardGeocode
    intent: Geocode an address to coordinates
    question: How do I turn a street address into latitude and longitude?
  - id: reverseGeocode
    intent: Reverse geocode coordinates to an address
    question: How do I get a street address from latitude and longitude?
  phrasing_ops: 2
  slug: latlng-work-geocoding-api
- baseURL: https://api.latlng.work
  baseurl_source: declared
  conformant_ops: 0
  description: Search and discover OpenStreetMap points of interest.
  name: latlng-work Places API
  phrasing_intents:
  - id: placesNearby
    intent: Find points of interest near a coordinate
    question: What restaurants and shops are near a given latitude and longitude?
  - id: getV1PlacesSearch
    intent: Search places by name
    question: Can I search places by name around a city or latitude/longitude?
  phrasing_ops: 2
  slug: latlng-work-places-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/latlng-work/capabilities/latlng-work-capability-edges.yml
  title: latlng-work Business Capability Map
  type: CapabilityMap
  url: capabilities/latlng-work-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/latlng-work/data-model/latlng-work-data-model.yml
  title: ''
  type: DataModel
  url: data-model/latlng-work-data-model.yml
- group: agent
  href: https://artifacts.apis.io/latlng-work/agentic-access/latlng-work-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/latlng-work-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/latlng-work/rules/latlng-work-rules.yml
  title: ''
  type: Spectral
  url: rules/latlng-work-rules.yml
- group: design
  href: https://artifacts.apis.io/latlng-work/vocabulary/latlng-work-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/latlng-work-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/latlng-work/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/latlng-work/authentication/latlng-work-authentication.yml
  title: ''
  type: Authentication
  url: authentication/latlng-work-authentication.yml
- group: design
  href: https://artifacts.apis.io/latlng-work/errors/latlng-work-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/latlng-work-problem-types.yml
- group: design
  href: https://artifacts.apis.io/latlng-work/conformance/latlng-work-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latlng-work-conformance.yml
- group: build
  href: https://artifacts.apis.io/latlng-work/mcp/latlng-work-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/latlng-work-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/latlng-work/mcp/latlng-work-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/latlng-work-mcp.yml
- group: auth
  href: https://artifacts.apis.io/latlng-work/well-known/latlng-work-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/latlng-work-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/latlng-work/well-known/latlng-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latlng-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/latlng-work/hosts/latlng-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latlng-work-hosts.yml
- group: other
  href: https://artifacts.apis.io/latlng-work/vendors/latlng-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latlng-work-vendors.yml
- group: build
  href: https://artifacts.apis.io/latlng-work/packages/latlng-work-packages.yml
  title: ''
  type: SDKs
  url: packages/latlng-work-packages.yml
- group: build
  href: https://artifacts.apis.io/latlng-work/packages/latlng-work-packages.yml
  title: ''
  type: Packages
  url: packages/latlng-work-packages.yml
- group: auth
  href: https://artifacts.apis.io/latlng-work/security/latlng-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latlng-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latlng.work/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dash.latlng.work
- group: docs
  title: ''
  type: Documentation
  url: https://www.latlng.work/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.latlng.work/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.latlng.work/docs
- group: operate
  title: ''
  type: Support
  url: https://www.latlng.work/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.latlng.work/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://dash.latlng.work
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.latlng.work/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.latlng.work/privacy
- group: commercial
  href: https://artifacts.apis.io/latlng-work/terms/latlng-work-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latlng-work-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latlng-work/privacy/latlng-work-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latlng-work-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latlng-work/eligibility/latlng-work-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latlng-work-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/latlng-work/ai-preferences/latlng-work-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/latlng-work-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/latlng-work/data-license/latlng-work-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/latlng-work-data-license.yml
created: '2026-10-30'
description: LatLng provides a free, developer-friendly suite of geocoding, reverse geocoding, places search, and map tile APIs. It offers up to 3,000 free requests per day, with simple HTTP endpoints that return JSON data for converting addresses to latitude/longitude, discovering points of interest, and rendering vector or raster map tiles. The service is built on OpenStreetMap data and aims to be fast, reliable, and easy to integrate into any application, supporting both web and mobile platforms. Developers can obtain an API key via the dashboard and start using the APIs without cost, making it ideal for prototypes, small projects, and learning purposes.
image: https://dash.latlng.work/favicon-32x32.png
json_schemas:
- name: GeoJsonFeatureCollection
  property_count: 0
  slug: latlng-work-geo-json-feature-collection
- name: PlacesResponse
  property_count: 0
  slug: latlng-work-places-response
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.latlng.work requiring an API key.
  name: latlng-work MCP Server
  slug: latlng-work-mcp-yml
modified: '2026-10-30'
name: latlng-work
nav: Providers
network: true
overview: 'latlng-work publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Geocoding API and Places API. Tagged areas include Company, Geocoding, Mapping, and Location.


  The latlng-work catalog on APIs.io includes 1 Spectral governance ruleset.


  latlng-work''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 26 more developer resources.'
random_paper: 18
rate_limits:
- limit_count: 0
  name: latlng-work Rate Limits
  slug: latlng-work-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: latlng-work API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: latlng-work-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 43.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.22
  coverage:
    artifact_dirs: 36
    catalog_earned: 43.2
    catalog_earned_first_party: 0.0
    catalog_gap: 71.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 56.3
    developer_ergonomics: 57.4
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/latlng-work/latlng-work-2026-11-03T134710.png
security:
- kind: authentication
  name: latlng-work Authentication
  slug: latlng-work-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: latlng-work Domain Security
  slug: latlng-work-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: geocoding
  slug: latlng-work-geocoding
  url: https://artifacts.apis.io/latlng-work/skills/latlng-work-geocoding.md
slug: latlng-work
tags:
- Company
- Geocoding
- Mapping
- Location
website: https://latlng.work/
---
