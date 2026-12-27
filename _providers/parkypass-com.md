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
  band: agent-native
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Parky Agentic Access
  operation_count: 30
  slug: parkypass-com-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- baseURL: https://api.parkypass.com
  baseurl_source: declared
  description: Live waits, Lightning Lane and streams.
  name: Parky Live API
  slug: parkypass-com-live-api
- baseURL: https://api.parkypass.com
  baseurl_source: declared
  description: Index and this document.
  name: Parky Meta API
  slug: parkypass-com-meta-api
- baseURL: https://api.parkypass.com
  baseurl_source: declared
  description: Supported parks, hours and crowd forecasts.
  name: Parky Parks API
  slug: parkypass-com-parks-api
- baseURL: https://api.parkypass.com
  baseurl_source: declared
  description: Resorts, ticket prices, park reservations, hotels and Walt Disney World buses.
  name: Parky Resorts API
  slug: parkypass-com-resorts-api
- baseURL: https://api.parkypass.com
  baseurl_source: declared
  description: Ride facts, best times and reliability.
  name: Parky Rides API
  slug: parkypass-com-rides-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/parkypass-com/capabilities/parkypass-com-capability-edges.yml
  title: Parky Business Capability Map
  type: CapabilityMap
  url: capabilities/parkypass-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parkypass-com/agentic-access/parkypass-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parkypass-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/parkypass-com/plans/parkypass-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parkypass-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parkypass-com/rules/parkypass-com-rules.yml
  title: ''
  type: Spectral
  url: rules/parkypass-com-rules.yml
- group: design
  href: https://artifacts.apis.io/parkypass-com/json-ld/parkypass-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parkypass-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/parkypass-com/vocabulary/parkypass-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parkypass-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parkypass-com/data-model/parkypass-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parkypass-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/parkypass-com/changelog/parkypass-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parkypass-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/parkypass-com/security/parkypass-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/parkypass-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/parkypass-com/errors/parkypass-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parkypass-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parkypass-com/conformance/parkypass-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parkypass-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parkypass-com/llms/parkypass-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parkypass-com-llms.txt
- group: build
  href: https://artifacts.apis.io/parkypass-com/mcp/parkypass-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/parkypass-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parkypass-com/mcp/parkypass-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parkypass-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/parkypass-com/well-known/parkypass-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parkypass-com-security.txt
- group: agent
  href: https://artifacts.apis.io/parkypass-com/well-known/parkypass-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parkypass-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/parkypass-com/hosts/parkypass-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parkypass-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/parkypass-com/vendors/parkypass-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parkypass-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parkypass.com/terms
- group: operate
  title: ''
  type: Support
  url: https://parkypass.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parkypass.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://parkypass.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parkypass.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://parkypass.com/developers/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://parkypass.com/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://parkypass.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/parkypass-com/authentication/parkypass-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parkypass-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parkypass-com/security/parkypass-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parkypass-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parkypass-com/security/parkypass-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parkypass-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parkypass.com/
created: '2026-11-20'
description: Parky is a theme park companion app for iPhone, iPad, and Apple Watch. It plans the park day around the shortest lines and replans when a ride goes down or a line spikes. It shows live wait times for every attraction at 10 Disney and Universal parks and open restaurant tables at Walt Disney World and Disneyland, alerts you when a ride's wait drops or a sold-out table opens, times the queue you actually stood in, and keeps every ride you complete as a stamp on a personal Pass.
image: https://parkypass.com/opengraph-image?d8f23b70b20e0a8d
json_schemas:
- name: BestTimesResponse
  property_count: 19
  slug: parkypass-com-best-times-response
- name: ConditionsResponse
  property_count: 11
  slug: parkypass-com-conditions-response
- name: HotelAvailabilityResponse
  property_count: 13
  slug: parkypass-com-hotel-availability-response
- name: HoursResponse
  property_count: 15
  slug: parkypass-com-hours-response
- name: RideResponse
  property_count: 21
  slug: parkypass-com-ride-response
- name: TicketsResponse
  property_count: 12
  slug: parkypass-com-tickets-response
jsonld:
- class_count: 43
  name: Parkypass Com Context
  property_count: 127
  slug: parkypass-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.parkypass.com.
  name: Parky MCP Server
  slug: parkypass-com-mcp-yml
modified: '2026-11-20'
name: Parky
nav: Providers
network: true
overview: 'Parky publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Live API, Meta API, Parks API, and 2 more. Tagged areas include Company, Theme Park, Mobile App, Travel, and Disney.


  The Parky catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parky''s developer surface includes changelog, support, getting-started guide, API reference, authentication, and 25 more developer resources.'
plans:
- name: Parky Plans Pricing
  plan_count: 3
  slug: parkypass-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Parky API Rules
  rule_count: 71
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 10
  slug: parkypass-com-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 50.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.71
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 44.2
    discoverability: 86.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Parky Authentication
  slug: parkypass-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Parky Domain Security
  slug: parkypass-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Parky Vulnerability Disclosure
  slug: parkypass-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: parkypass-com
tags:
- Company
- Theme Park
- Mobile App
- Travel
- Disney
- Universal
website: https://parkypass.com/
---
