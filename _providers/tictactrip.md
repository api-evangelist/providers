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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: TicTacTrip Agentic Access
  operation_count: 20
  slug: tictactrip-agentic-access
  summary_line: 20 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.tictactrip.eu
  baseurl_source: declared
  description: The Autocomplete API from TicTacTrip — 1 operation(s) for autocomplete.
  name: TicTacTrip Autocomplete API
  slug: tictactrip-autocomplete-api
- baseURL: https://api.tictactrip.eu
  baseurl_source: declared
  description: The Booking API from TicTacTrip — 9 operation(s) for booking.
  name: TicTacTrip Booking API
  slug: tictactrip-booking-api
- baseURL: https://api.tictactrip.eu
  baseurl_source: declared
  description: The Cities API from TicTacTrip — 2 operation(s) for cities.
  name: TicTacTrip Cities API
  slug: tictactrip-cities-api
- baseURL: https://api.tictactrip.eu
  baseurl_source: declared
  description: The Results API from TicTacTrip — 1 operation(s) for results.
  name: TicTacTrip Results API
  slug: tictactrip-results-api
- baseURL: https://api.tictactrip.eu
  baseurl_source: declared
  description: The SegmentProviders API from TicTacTrip — 1 operation(s) for segmentproviders.
  name: TicTacTrip SegmentProviders API
  slug: tictactrip-segmentproviders-api
- baseURL: https://api.tictactrip.eu
  baseurl_source: declared
  description: The StopClusters API from TicTacTrip — 2 operation(s) for stopclusters.
  name: TicTacTrip StopClusters API
  slug: tictactrip-stopclusters-api
- baseURL: https://api.tictactrip.eu
  baseurl_source: declared
  description: The StopGroups API from TicTacTrip — 2 operation(s) for stopgroups.
  name: TicTacTrip StopGroups API
  slug: tictactrip-stopgroups-api
artifact_total: 21
collections:
- collection_type: open
  name: '@tictactrip/api Autocomplete API'
  slug: open-tictactrip-autocomplete-api
- collection_type: open
  name: '@tictactrip/api Autocomplete Booking API'
  slug: open-tictactrip-booking-api
- collection_type: open
  name: '@tictactrip/api Autocomplete Cities API'
  slug: open-tictactrip-cities-api
- collection_type: open
  name: '@tictactrip/api Autocomplete Results API'
  slug: open-tictactrip-results-api
- collection_type: open
  name: '@tictactrip/api Autocomplete SegmentProviders API'
  slug: open-tictactrip-segmentproviders-api
- collection_type: open
  name: '@tictactrip/api Autocomplete StopClusters API'
  slug: open-tictactrip-stopclusters-api
- collection_type: open
  name: '@tictactrip/api Autocomplete StopGroups API'
  slug: open-tictactrip-stopgroups-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tictactrip.eu/blog/
- group: other
  href: https://artifacts.apis.io/tictactrip/capabilities/tictactrip-capability-edges.yml
  title: TicTacTrip Business Capability Map
  type: CapabilityMap
  url: capabilities/tictactrip-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tictactrip/agentic-access/tictactrip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tictactrip-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tictactrip/security/tictactrip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tictactrip-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tictactrip/authentication/tictactrip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tictactrip-authentication.yml
- group: docs
  href: https://artifacts.apis.io/tictactrip/openapi/_original/tictactrip-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/tictactrip-openapi-original.json
- group: other
  href: https://artifacts.apis.io/tictactrip/overlays/tictactrip-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tictactrip-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tictactrip/mcp/tictactrip-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tictactrip-mcp.yml
- group: design
  href: https://artifacts.apis.io/tictactrip/errors/tictactrip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tictactrip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tictactrip/conformance/tictactrip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tictactrip-conformance.yml
- group: design
  href: https://artifacts.apis.io/tictactrip/lifecycle/tictactrip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tictactrip-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tictactrip.eu/
- group: design
  href: https://artifacts.apis.io/tictactrip/conventions/tictactrip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tictactrip-conventions.yml
- group: design
  href: https://artifacts.apis.io/tictactrip/data-model/tictactrip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tictactrip-data-model.yml
- group: build
  href: https://artifacts.apis.io/tictactrip/packages/tictactrip-packages.yml
  title: ''
  type: Packages
  url: packages/tictactrip-packages.yml
- group: build
  href: https://artifacts.apis.io/tictactrip/packages/tictactrip-packages.yml
  title: ''
  type: SDKs
  url: packages/tictactrip-packages.yml
- group: agent
  href: https://artifacts.apis.io/tictactrip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tictactrip/llms/tictactrip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tictactrip-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.tictactrip.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tictactrip.eu/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.tictactrip.eu/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.tictactrip.eu/docs/intro
- group: build
  title: ''
  type: Postman
  url: https://github.com/tictactrip/documentation/blob/main/static/Tictactrip.postman_collection.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tictactrip
- group: operate
  title: ''
  type: Support
  url: mailto:dev@tictactrip.eu
- group: company
  title: ''
  type: Website
  url: https://tictactrip.eu/
created: '2026-07-17'
description: TicTacTrip is a European multimodal travel search and booking platform (Techstars-backed) that aggregates train and bus inventory from 250+ carriers across 20+ European countries into single, combined itineraries. Its REST API exposes stop and city discovery, multimodal itinerary search with CO2 emissions per journey, and a full booking workflow — cart, order, book, e-ticket and cancellation — authenticated with partner bearer JWTs (API_SEARCH_PARTNER / API_BOOK_PARTNER roles). API access is provisioned via sales@tictactrip.eu.
image: https://developers.tictactrip.eu/img/logoTextBlack.svg
layout: provider
modified: '2026-10-06'
name: TicTacTrip
nav: Providers
network: true
overview: 'TicTacTrip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Autocomplete API, Booking API, Cities API, and 4 more. Tagged areas include Company, Travel, Transportation, Trains, and Bus.


  The TicTacTrip catalog on APIs.io includes 1 Spectral governance ruleset.


  TicTacTrip''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, and 20 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: TicTacTrip API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: tictactrip-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.8
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tictactrip/tictactrip-2026-09-02T163709.png
security:
- kind: authentication
  name: TicTacTrip Authentication
  slug: tictactrip-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TicTacTrip Domain Security
  slug: tictactrip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Book a trip end to end
  slug: tictactrip-book-trip
  url: https://artifacts.apis.io/tictactrip/skills/tictactrip-book-trip.md
- name: Cancel a booked ticket
  slug: tictactrip-cancel-booking
  url: https://artifacts.apis.io/tictactrip/skills/tictactrip-cancel-booking.md
- name: Search multimodal train and bus trips
  slug: tictactrip-search-trips
  url: https://artifacts.apis.io/tictactrip/skills/tictactrip-search-trips.md
slug: tictactrip
tags:
- Company
- Travel
- Transportation
- Trains
- Bus
- Booking
- Mobility
- Multi-Modal
- Ticketing
website: https://tictactrip.eu/
---
