---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party remote MCP server over Streamable HTTP (JSON-RPC 2.0, protocol 2025-06-18) exposing nine read tools over the same corpus. Anonymous — no key, no account, no install. Probed live on 2026-09
  name: FlightFinder Aviation Safety MCP Server
  slug: flightfinder-aviation-safety-mcp-server
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  description: The Aircraft API from FlightFinder — 1 operation(s) for aircraft.
  name: FlightFinder Aircraft API
  phrasing_intents:
  - id: getAircraftByFamilySafety
    intent: Get safety stats for an aircraft family
    question: How safe is the Boeing 737 family?
  phrasing_ops: 1
  slug: flightfinder-aircraft-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  description: The Airports API from FlightFinder — 1 operation(s) for airports.
  name: FlightFinder Airports API
  phrasing_intents:
  - id: getAirportsByIdent
    intent: Look up an airport by ICAO or IATA code
    question: What is the ICAO code for a given airport?
  phrasing_ops: 1
  slug: flightfinder-airports-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  conformant_ops: 1
  description: The Drone Sightings API from FlightFinder — 2 operation(s) for drone sightings.
  name: FlightFinder Drone Sightings API
  phrasing_intents:
  - id: getDroneSightings
    intent: Get global FAA drone sighting aggregates
    question: How many drone sightings has the FAA reported worldwide?
  - id: getDroneSightingsStateBySlug
    intent: Get FAA drone sightings for one US state
    question: How many drones did pilots report in California last year?
  phrasing_ops: 2
  slug: flightfinder-drone-sightings-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  conformant_ops: 1
  description: The Events API from FlightFinder — 2 operation(s) for events.
  name: FlightFinder Events API
  phrasing_intents:
  - id: getEvents
    intent: List aviation occurrences
    question: Which plane crashes and serious incidents were recorded in a given country?
  - id: getEventsById
    intent: Get one occurrence with sources
    question: What happened in a specific occurrence, with its sources?
  phrasing_ops: 2
  slug: flightfinder-events-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  description: The Keys API from FlightFinder — 2 operation(s) for keys.
  name: FlightFinder Keys API
  phrasing_intents:
  - id: postKeys
    intent: Create an API key
    question: How do I create a new API key for my account?
  - id: getKeys
    intent: List my API keys
    question: Which API keys have I created for FlightFinder?
  - id: deleteKeysById
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: flightfinder-keys-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  conformant_ops: 1
  description: The Laser Strikes API from FlightFinder — 3 operation(s) for laser strikes.
  name: FlightFinder Laser Strikes API
  phrasing_intents:
  - id: getLaserStrikes
    intent: Get global laser strike aggregates
    question: How many laser strikes have been reported worldwide?
  - id: getLaserStrikesStateBySlug
    intent: Get laser strikes in one US state
    question: How many laser strikes happened in California?
  - id: getLaserStrikesAirportBySlug
    intent: Get laser strikes near one airport
    question: How many laser strikes were reported near LAX?
  phrasing_ops: 3
  slug: flightfinder-laser-strikes-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  description: The Narratives API from FlightFinder — 1 operation(s) for narratives.
  name: FlightFinder Narratives API
  phrasing_intents:
  - id: getNarrativesBySourceById
    intent: Read an accident narrative by source and case id
    question: How do I read the full narrative of a crash from a specific aviation authority?
  phrasing_ops: 1
  slug: flightfinder-narratives-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  conformant_ops: 1
  description: The Ping API from FlightFinder — 1 operation(s) for ping.
  name: FlightFinder Ping API
  phrasing_intents:
  - id: getPing
    intent: Check connectivity to the aviation safety corpus
    question: Is the aviation safety data corpus up?
  phrasing_ops: 1
  slug: flightfinder-ping-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  conformant_ops: 1
  description: The Sources API from FlightFinder — 1 operation(s) for sources.
  name: FlightFinder Sources API
  phrasing_intents:
  - id: getSources
    intent: List aviation safety data sources
    question: Which investigation agencies feed the aviation safety corpus?
  phrasing_ops: 1
  slug: flightfinder-sources-api
- baseURL: https://himaxym.com/api/v1/data
  baseurl_source: declared
  conformant_ops: 1
  description: The Wildlife Strikes API from FlightFinder — 3 operation(s) for wildlife strikes.
  name: FlightFinder Wildlife Strikes API
  phrasing_intents:
  - id: getWildlifeStrikes
    intent: Get global wildlife strike aggregates
    question: How many wildlife strikes have happened worldwide?
  - id: getWildlifeStrikesAirportBySlug
    intent: Get wildlife strikes at one airport
    question: How many wildlife strikes hit a particular airport?
  - id: getWildlifeStrikesSpeciesBySlug
    intent: Get wildlife strikes for one species
    question: How many wildlife strikes involved a given bird species?
  phrasing_ops: 3
  slug: flightfinder-wildlife-strikes-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/flightfinder/capabilities/flightfinder-capability-edges.yml
  title: FlightFinder Business Capability Map
  type: CapabilityMap
  url: capabilities/flightfinder-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/flightfinder/overlays/flightfinder-aviation-safety-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flightfinder-aviation-safety-data-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.himaxym.com/
- group: auth
  href: https://artifacts.apis.io/flightfinder/security/flightfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightfinder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flightfinder/authentication/flightfinder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightfinder-authentication.yml
- group: agent
  href: https://artifacts.apis.io/flightfinder/mcp/flightfinder-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flightfinder-mcp.yml
- group: build
  href: https://artifacts.apis.io/flightfinder/mcp/flightfinder-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flightfinder-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flightfinder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flightfinder/well-known/flightfinder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flightfinder-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://himaxym.com/.well-known/api-catalog
- group: other
  title: ''
  type: ContentSignal
  url: https://himaxym.com/robots.txt
- group: design
  href: https://artifacts.apis.io/flightfinder/conventions/flightfinder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flightfinder-conventions.yml
- group: design
  href: https://artifacts.apis.io/flightfinder/errors/flightfinder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flightfinder-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/flightfinder/rate-limits/flightfinder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flightfinder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flightfinder/plans/flightfinder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flightfinder-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/flightfinder/sandbox/flightfinder-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flightfinder-sandbox.yml
- group: design
  href: https://artifacts.apis.io/flightfinder/lifecycle/flightfinder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flightfinder-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flightfinder/conformance/flightfinder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flightfinder-conformance.yml
- group: design
  href: https://artifacts.apis.io/flightfinder/data-model/flightfinder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flightfinder-data-model.yml
- group: build
  href: https://artifacts.apis.io/flightfinder/packages/flightfinder-packages.yml
  title: ''
  type: Packages
  url: packages/flightfinder-packages.yml
- group: agent
  href: https://artifacts.apis.io/flightfinder/llms/flightfinder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightfinder-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://himaxym.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://himaxym.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://himaxym.com/developers
- group: start
  title: ''
  type: SignUp
  url: https://himaxym.com/developers#dev-key-form
- group: operate
  title: ''
  type: Support
  url: https://himaxym.com/contact
- group: company
  title: ''
  type: Blog
  url: https://himaxym.com/aviation-news
- group: commercial
  title: ''
  type: Pricing
  url: https://himaxym.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://himaxym.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://himaxym.com/legal/privacy
- group: other
  title: ''
  type: X-Methodology
  url: https://himaxym.com/methodology
- group: other
  title: ''
  type: X-EditorialStandards
  url: https://himaxym.com/editorial-standards
- group: other
  title: ''
  type: X-AIContentPolicy
  url: https://himaxym.com/ai-content-policy
- group: other
  title: ''
  type: X-Attributions
  url: https://himaxym.com/legal/attributions
- group: commercial
  href: https://artifacts.apis.io/flightfinder/terms/flightfinder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flightfinder-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/flightfinder/ai-preferences/flightfinder-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flightfinder-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flightfinder/data-license/flightfinder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flightfinder-data-license.yml
created: '2026-09-03'
description: 'Read-only JSON API over a merged aviation-safety corpus: 164,068 accident narratives aggregated from 130 official investigation authorities (NTSB, ATSB, AAIB, BEA, MAK and national agencies), deduplicated into one occurrence-level dataset, plus the FAA wildlife-strike, laser-incident and drone-sighting datasets and OurAirports reference data. Every record carries its source, attribution, licence and a deep link, and GET /sources returns the per-source licence and narrative policy. Keyless tier answers without an Authorization header at 100 requests/day/IP, and the same corpus is served to agents by an anonymous remote MCP server at https://himaxym.com/mcp with nine tools.'
finops:
- has_sources: true
  method: derived
  name: FlightFinder Finops
  primary_unit: case
  service_category: ''
  slug: flightfinder-finops
  template: false
image: https://himaxym.com/og-image.png?v=2
layout: provider
mcp_servers:
- description: FlightFinder operates a first-party, anonymous, remote MCP server over Streamable HTTP at https://himaxym.com/mcp. It is a projection of the same merged aviation-safety corpus the REST API serves — an
  name: FlightFinder MCP Server
  slug: flightfinder-safety
modified: '2026-09-03'
name: FlightFinder
nav: Providers
network: true
overview: 'FlightFinder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Aircraft API, Airports API, Drone Sightings API, and 8 more. Tagged areas include Aviation, Aviation Safety, Accident Data, Open Data, and Public Domain.


  The FlightFinder catalog on APIs.io includes 1 Spectral governance ruleset.


  FlightFinder''s developer surface includes authentication, sandbox, API reference, getting-started guide, signup flow, support, engineering blog, and 30 more developer resources.'
plans:
- name: FlightFinder Plans Pricing
  plan_count: 3
  slug: flightfinder-plans-pricing
- name: FlightFinder Price Estimates
  plan_count: 0
  slug: flightfinder-price-estimates
random_paper: 30
rate_limits:
- limit_count: 4
  name: FlightFinder Rate Limits
  slug: flightfinder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: FlightFinder API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: flightfinder-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.97
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 13.6
    contract_quality: 60.1
    developer_ergonomics: 69.2
    discoverability: 91.7
    operational_transparency: 28.6
  previous_composite: 59.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flightfinder/flightfinder-2026-10-11T104530.png
security:
- kind: authentication
  name: FlightFinder Authentication
  slug: flightfinder-authentication
  summary_line: http/none · 2 schemes
- kind: domain-security
  name: FlightFinder Domain Security
  slug: flightfinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: flightfinder-aircraft-safety-record
  slug: flightfinder-aircraft-safety-record
  url: https://artifacts.apis.io/flightfinder/skills/flightfinder-aircraft-safety-record.md
- name: flightfinder-hazard-briefing
  slug: flightfinder-hazard-briefing
  url: https://artifacts.apis.io/flightfinder/skills/flightfinder-hazard-briefing.md
slug: flightfinder
tags:
- Aviation
- Aviation Safety
- Accident Data
- Open Data
- Public Domain
- Transportation
- Government Data
- Research
- Reference Data
website: https://www.himaxym.com/
---
