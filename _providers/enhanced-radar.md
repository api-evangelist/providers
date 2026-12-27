---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.enhancedradar.com
  baseurl_source: declared
  description: 'REST API for US air traffic control radio data: ATC transcripts and audio links, facilities and channels, airlines, notable events, flight and airport status, PIREPs, natural-language answers over tra'
  name: Enhanced Radar API
  slug: enhanced-radar-api
- description: 'Remote MCP server (streamable HTTP) that gives AI assistants the same ATC transcript, event, status, PIREP and answer data as the REST API, with each tool result reporting its charge. Clients sign in '
  name: Enhanced Radar MCP Server
  slug: enhanced-radar-mcp-server
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/enhanced-radar/plans/enhanced-radar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enhanced-radar-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/json-ld/enhanced-radar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enhanced-radar-context.jsonld
- group: agent
  href: https://artifacts.apis.io/enhanced-radar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/data-model/enhanced-radar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enhanced-radar-data-model.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/conventions/enhanced-radar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enhanced-radar-conventions.yml
- group: auth
  href: https://artifacts.apis.io/enhanced-radar/scopes/enhanced-radar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/enhanced-radar-scopes.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/errors/enhanced-radar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enhanced-radar-problem-types.yml
- group: build
  href: https://artifacts.apis.io/enhanced-radar/mcp/enhanced-radar-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/enhanced-radar-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/rules/enhanced-radar-rules.yml
  title: ''
  type: Spectral
  url: rules/enhanced-radar-rules.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/vocabulary/enhanced-radar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enhanced-radar-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/enhanced-radar/authentication/enhanced-radar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enhanced-radar-authentication.yml
- group: design
  href: https://artifacts.apis.io/enhanced-radar/conformance/enhanced-radar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enhanced-radar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enhanced-radar/llms/enhanced-radar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enhanced-radar-llms.txt
- group: agent
  href: https://artifacts.apis.io/enhanced-radar/well-known/enhanced-radar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enhanced-radar-well-known.yml
- group: other
  href: https://artifacts.apis.io/enhanced-radar/hosts/enhanced-radar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enhanced-radar-hosts.yml
- group: other
  href: https://artifacts.apis.io/enhanced-radar/vendors/enhanced-radar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enhanced-radar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enhanced-radar/security/enhanced-radar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enhanced-radar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enhancedradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://enhancedradar.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://enhancedradar.com/docs/api/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://enhancedradar.com/docs/api/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.enhancedradar.com
- group: start
  title: ''
  type: SignUp
  url: https://api.enhancedradar.com
- group: commercial
  title: ''
  type: Pricing
  url: https://enhancedradar.com/docs/api/pricing
- group: company
  title: ''
  type: Blog
  url: https://enhancedradar.com/introducing-the-enhanced-radar-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enhancedradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enhancedradar.com/privacy
created: '2026-07-17'
description: 'Enhanced Radar is a San Francisco-based applied AI company building intelligent systems for aviation, centered on pilot-controller radio communications, with an in-house pipeline from data collection through labeling and quality assurance. Its Enhanced Radar API serves US air traffic control radio data over REST: transcripts and audio of ATC transmissions, the facilities and channels they come from, and derived data such as notable events (go-arounds, laser strikes, diversions), flight and airport statuses, pilot weather reports and natural-language answers, plus a live WebSocket stream and a remote MCP server for AI assistants signed in over OAuth. Access is pay as you go from a prepaid organization balance, priced per item returned. Other products include Pattern, ATC.com and the Y4 aviation model; the company is backed by DCVC and Initialized Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enhanced-radar.png
json_schemas:
- name: GetApiV0AirportsStatusResponse
  property_count: 6
  slug: enhanced-radar-get-api-v0-airports-status-response
- name: GetApiV0EventsEventidResponse
  property_count: 8
  slug: enhanced-radar-get-api-v0-events-eventid-response
- name: GetApiV0EventsResponse
  property_count: 1
  slug: enhanced-radar-get-api-v0-events-response
- name: GetApiV0FlightsStatusResponse
  property_count: 6
  slug: enhanced-radar-get-api-v0-flights-status-response
- name: GetApiV0PirepsResponse
  property_count: 1
  slug: enhanced-radar-get-api-v0-pireps-response
- name: PostApiV0AnswersRequest
  property_count: 4
  slug: enhanced-radar-post-api-v0-answers-request
jsonld:
- class_count: 11
  name: Enhanced Radar Context
  property_count: 31
  slug: enhanced-radar-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.enhancedradar.com over streamable HTTP requiring OAuth; 13 tools listed.
  name: Enhanced Radar MCP server
  slug: enhanced-radar-mcp-server
modified: '2026-12-03'
name: Enhanced Radar
nav: Providers
network: true
overview: 'Enhanced Radar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Artificial Intelligence, Air Traffic Control, and Aviation Safety.


  The Enhanced Radar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Enhanced Radar''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Enhanced Radar Plans Pricing
  plan_count: 3
  slug: enhanced-radar-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Enhanced Radar Rate Limits
  slug: enhanced-radar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Enhanced Radar API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: enhanced-radar-rules
scopes:
- name: Enhanced Radar Scopes
  scope_count: 6
  slug: enhanced-radar-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 32.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.19
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enhanced-radar/enhanced-radar-2026-07-25T213357.png
security:
- kind: authentication
  name: Enhanced Radar Authentication
  slug: enhanced-radar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Enhanced Radar Domain Security
  slug: enhanced-radar-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: enhanced-radar-operational-status
  slug: enhanced-radar-operational-status
  url: https://artifacts.apis.io/enhanced-radar/skills/enhanced-radar-operational-status.md
- name: enhanced-radar-transcripts
  slug: enhanced-radar-transcripts
  url: https://artifacts.apis.io/enhanced-radar/skills/enhanced-radar-transcripts.md
slug: enhanced-radar
tags:
- Company
- Aviation
- Artificial Intelligence
- Air Traffic Control
- Aviation Safety
- Machine Learning
- Datasets
- Transportation
website: https://enhancedradar.com/
---
