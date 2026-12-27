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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SeatGeek Agentic Access
  operation_count: 9
  slug: seatgeek-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.seatgeek.com/2
  baseurl_source: declared
  description: The Events API from SeatGeek — 2 operation(s) for events.
  name: SeatGeek Events API
  slug: seatgeek-events-api
- baseURL: https://api.seatgeek.com/2
  baseurl_source: declared
  description: The Performers API from SeatGeek — 2 operation(s) for performers.
  name: SeatGeek Performers API
  slug: seatgeek-performers-api
- baseURL: https://api.seatgeek.com/2
  baseurl_source: declared
  description: The Recommendations API from SeatGeek — 2 operation(s) for recommendations.
  name: SeatGeek Recommendations API
  slug: seatgeek-recommendations-api
- baseURL: https://api.seatgeek.com/2
  baseurl_source: declared
  description: The Taxonomies API from SeatGeek — 1 operation(s) for taxonomies.
  name: SeatGeek Taxonomies API
  slug: seatgeek-taxonomies-api
- baseURL: https://api.seatgeek.com/2
  baseurl_source: declared
  description: The Venues API from SeatGeek — 2 operation(s) for venues.
  name: SeatGeek Venues API
  slug: seatgeek-venues-api
artifact_total: 36
collections:
- collection_type: postman
  name: SeatGeek Platform Events API
  slug: postman-seatgeek-events-api
- collection_type: postman
  name: SeatGeek Platform Events Performers API
  slug: postman-seatgeek-performers-api
- collection_type: postman
  name: SeatGeek Platform Events Recommendations API
  slug: postman-seatgeek-recommendations-api
- collection_type: postman
  name: SeatGeek Platform Events Taxonomies API
  slug: postman-seatgeek-taxonomies-api
- collection_type: postman
  name: SeatGeek Platform Events Venues API
  slug: postman-seatgeek-venues-api
- collection_type: open
  name: SeatGeek Platform Events API
  slug: open-seatgeek-events-api
- collection_type: open
  name: SeatGeek Platform Events Performers API
  slug: open-seatgeek-performers-api
- collection_type: open
  name: SeatGeek Platform API
  slug: open-seatgeek-platform
- collection_type: open
  name: SeatGeek Platform Events Recommendations API
  slug: open-seatgeek-recommendations-api
- collection_type: open
  name: SeatGeek Platform Events Taxonomies API
  slug: open-seatgeek-taxonomies-api
- collection_type: open
  name: SeatGeek Platform Events Venues API
  slug: open-seatgeek-venues-api
common:
- group: design
  href: https://artifacts.apis.io/seatgeek/rules/seatgeek-rules.yml
  title: ''
  type: Spectral
  url: rules/seatgeek-rules.yml
- group: design
  href: https://artifacts.apis.io/seatgeek/rules/seatgeek-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/seatgeek-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/seatgeek/json-ld/seatgeek-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seatgeek-context.jsonld
- group: design
  href: https://artifacts.apis.io/seatgeek/data-model/seatgeek-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seatgeek-data-model.yml
- group: design
  href: https://artifacts.apis.io/seatgeek/errors/seatgeek-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seatgeek-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seatgeek/conformance/seatgeek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seatgeek-conformance.yml
- group: build
  href: https://artifacts.apis.io/seatgeek/mcp/seatgeek-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/seatgeek-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/seatgeek/hosts/seatgeek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seatgeek-hosts.yml
- group: other
  href: https://artifacts.apis.io/seatgeek/vendors/seatgeek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seatgeek-vendors.yml
- group: build
  href: https://artifacts.apis.io/seatgeek/packages/seatgeek-packages.yml
  title: ''
  type: Packages
  url: packages/seatgeek-packages.yml
- group: commercial
  href: https://artifacts.apis.io/seatgeek/plans/seatgeek-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seatgeek-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/seatgeek/rate-limits/seatgeek-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seatgeek-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seatgeek/finops/seatgeek-finops.yml
  title: ''
  type: FinOps
  url: finops/seatgeek-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/seatgeek/overview
- group: agent
  href: https://artifacts.apis.io/seatgeek/agentic-access/seatgeek-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seatgeek-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/seatgeek/security/seatgeek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seatgeek-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seatgeek/authentication/seatgeek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seatgeek-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seatgeek
- group: company
  title: Website
  type: Website
  url: https://seatgeek.com
- group: start
  title: Developer Portal
  type: Portal
  url: https://seatgeek.com/build
- group: docs
  title: API Documentation
  type: Documentation
  url: https://seatgeek.github.io/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/seatgeek
- group: build
  title: iOS SDK
  type: SDKs
  url: https://github.com/seatgeek/SGAPI
- group: operate
  title: API Support
  type: Support
  url: https://github.com/seatgeek/api-support
- group: commercial
  title: API Terms
  type: TermsOfService
  url: https://seatgeek.com/api-terms
- group: docs
  href: https://artifacts.apis.io/seatgeek/json-schema/seatgeek-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/seatgeek-event-schema.json
- group: design
  href: https://artifacts.apis.io/seatgeek/json-structure/seatgeek-event-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/seatgeek-event-structure.json
- group: design
  href: https://artifacts.apis.io/seatgeek/json-ld/seatgeek-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/seatgeek-context.jsonld
- group: build
  href: https://artifacts.apis.io/seatgeek/examples/seatgeek-list-events-example.json
  title: ''
  type: Examples
  url: examples/seatgeek-list-events-example.json
- group: design
  href: https://artifacts.apis.io/seatgeek/rules/seatgeek-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/seatgeek-rules.yml
- group: design
  href: https://artifacts.apis.io/seatgeek/vocabulary/seatgeek-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seatgeek-vocabulary.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/seatgeek/mcp-pdb
coverage:
  detail: Developer portal requires login and renders via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.seatgeek.com/
  reason: partner-login
  state: gated
created: '2026-05-02'
description: SeatGeek is a live event ticketing and discovery platform that aggregates ticket inventory from multiple sources and provides a transparent, data-driven ticket buying experience. The SeatGeek Platform API gives developers access to a canonical dataset of live events including concerts, sports, and theater performances, along with performer and venue information, seating maps, ticket pricing, and personalized event recommendations. The API uses HTTP Basic Auth or query parameter authentication with a client ID and supports RESTful access to events, performers, venues, and taxonomies.
examples:
- key_count: 2
  name: SeatGeek List Events Example
  slug: seatgeek-list-events-example
finops:
- has_sources: false
  method: generated
  name: SeatGeek Finops
  primary_unit: request
  service_category: API
  slug: seatgeek-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seatgeek.png
json_schemas:
- name: SeatGeek Event
  property_count: 14
  slug: seatgeek-event
- name: EventsResponse
  property_count: 2
  slug: seatgeek-events-response
- name: Performer
  property_count: 11
  slug: seatgeek-performer
- name: PerformersResponse
  property_count: 2
  slug: seatgeek-performers-response
- name: TaxonomiesResponse
  property_count: 1
  slug: seatgeek-taxonomies-response
- name: Venue
  property_count: 14
  slug: seatgeek-venue
- name: VenuesResponse
  property_count: 2
  slug: seatgeek-venues-response
json_structures:
- name: SeatGeek Event Structure
  property_count: 13
  slug: seatgeek-event-structure
jsonld:
- class_count: 27
  name: Seatgeek Context
  property_count: 4
  slug: seatgeek-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at api.seatgeek.com over HTTP; 3 tools listed.
  name: SeatGeek MCP Server
  slug: seatgeek
modified: '2026-05-19'
name: SeatGeek
nav: Providers
network: true
overview: 'SeatGeek publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Events API, Performers API, Recommendations API, and 2 more. Tagged areas include Event, Ticketing, Live Events, Concerts, and Sports.


  The SeatGeek catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SeatGeek''s developer surface includes authentication, developer portal, documentation, support, code examples, and 27 more developer resources.'
plans:
- name: SeatGeek Plans Pricing
  plan_count: 3
  slug: seatgeek-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: SeatGeek Rate Limits
  slug: seatgeek-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SeatGeek — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: seatgeek-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SeatGeek API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: seatgeek-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 40.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.97
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 43.0
    discoverability: 68.3
    operational_transparency: 11.9
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/seatgeek/seatgeek-2026-06-20T193620.png
security:
- kind: authentication
  name: SeatGeek Authentication
  slug: seatgeek-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SeatGeek Domain Security
  slug: seatgeek-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seatgeek
tags:
- Event
- Ticketing
- Live Events
- Concerts
- Sports
- Venues
website: https://seatgeek.com
---
