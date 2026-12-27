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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ATIS Relay Agentic Access
  operation_count: 66
  slug: atisrelay-com-agentic-access
  summary_line: 66 operations · 6 acting
api_count: 1
apis:
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Signed-in account management. RapidAPI is not allowed.
  name: ATIS Relay Account API
  slug: atisrelay-com-account-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Tracked aircraft subscriptions, event feed, and webhook.
  name: ATIS Relay Aircraft activity API
  slug: atisrelay-com-aircraft-activity-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: FAA releasable aircraft registry and type reference data.
  name: ATIS Relay Aircraft registry API
  slug: atisrelay-com-aircraft-registry-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Airport, runway, frequency, remark, chart supplement, AWOS catalog, and security wait times.
  name: ATIS Relay Airports API
  slug: atisrelay-com-airports-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: ATIS Relay iOS app endpoints. Personal API keys receive 403.
  name: ATIS Relay App API
  slug: atisrelay-com-app-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Airport conditions, transcribed ATIS/AWOS, and phone-line dials.
  name: ATIS Relay ATIS and AWOS API
  slug: atisrelay-com-atis-and-awos-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Time-limited audio for a transcribed report.
  name: ATIS Relay Audio API
  slug: atisrelay-com-audio-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Digital ATIS for one airport or every current D-ATIS.
  name: ATIS Relay D ATIS API
  slug: atisrelay-com-d-atis-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: SWIM flight state, bounding box and airport boards, and TFMS programs.
  name: ATIS Relay Live traffic API
  slug: atisrelay-com-live-traffic-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Expand a filed route into ordered points with distances.
  name: ATIS Relay Routes API
  slug: atisrelay-com-routes-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Published and observed airline schedules.
  name: ATIS Relay Schedules API
  slug: atisrelay-com-schedules-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: Fixes, navaids, and airports by ident or nearby location.
  name: ATIS Relay Waypoints API
  slug: atisrelay-com-waypoints-api
- baseURL: https://atisrelay.com
  baseurl_source: declared
  description: NOTAMs, SIGMET/AIRMET/G-AIRMET/international SIGMET/CWA advisories, PIREPs, TAF, METAR, stored AWC products, NWS AFD, NAS status, TFRs, and storms.
  name: ATIS Relay Weather API
  slug: atisrelay-com-weather-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/atisrelay-com/capabilities/atisrelay-com-capability-edges.yml
  title: ATIS Relay Business Capability Map
  type: CapabilityMap
  url: capabilities/atisrelay-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/atisrelay-com/agentic-access/atisrelay-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atisrelay-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/atisrelay-com/plans/atisrelay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atisrelay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/atisrelay-com/rules/atisrelay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/atisrelay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/atisrelay-com/json-ld/atisrelay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atisrelay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/atisrelay-com/vocabulary/atisrelay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atisrelay-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/atisrelay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/atisrelay-com/data-model/atisrelay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atisrelay-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/atisrelay-com/authentication/atisrelay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atisrelay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/atisrelay-com/errors/atisrelay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atisrelay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atisrelay-com/conformance/atisrelay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atisrelay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/atisrelay-com/llms/atisrelay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atisrelay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/atisrelay-com/mcp/atisrelay-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atisrelay-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atisrelay-com/well-known/atisrelay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atisrelay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/atisrelay-com/hosts/atisrelay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atisrelay-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://atisrelay.com/status
- group: start
  title: ''
  type: Login
  url: https://atisrelay.com/login
- group: auth
  href: https://artifacts.apis.io/atisrelay-com/security/atisrelay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atisrelay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atisrelay.com
- group: docs
  title: ''
  type: Documentation
  url: https://atisrelay.com/api_docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atisrelay.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://atisrelay.com/api_docs
- group: start
  title: ''
  type: GettingStarted
  url: https://atisrelay.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://atisrelay.com/help
- group: company
  title: ''
  type: Blog
  url: https://atisrelay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://atisrelay.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atisrelay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atisrelay.com/privacy
created: '2026-11-22'
description: ATIS Relay provides live ATIS, AWOS, and D-ATIS data via a text‑based API, delivering real‑time airport weather and broadcast information for over 1,600 U.S. airports. Users can retrieve ATIS transcripts, METAR/TAF weather reports, NOTAMs, and live traffic data through a simple REST interface, with optional MCP read‑only server for AI assistants. The service also offers commercial plans for unlimited access, a developer portal, and comprehensive documentation covering authentication, rate limits, and usage billing.
image: https://atisrelay.com/og/atis-relay.png
json_schemas:
- name: ActivitySubscriptionRequest
  property_count: 16
  slug: atisrelay-com-activity-subscription-request
- name: ActivitySubscription
  property_count: 8
  slug: atisrelay-com-activity-subscription
- name: Aircraft
  property_count: 18
  slug: atisrelay-com-aircraft
- name: Airport
  property_count: 28
  slug: atisrelay-com-airport
- name: AtisRelayAirportResponse
  property_count: 14
  slug: atisrelay-com-atis-relay-airport-response
- name: NasStatusResponse
  property_count: 10
  slug: atisrelay-com-nas-status-response
jsonld:
- class_count: 73
  name: Atisrelay Com Context
  property_count: 380
  slug: atisrelay-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at atisrelay.com.
  name: ATIS Relay MCP Server
  slug: atisrelay-com-mcp-yml
modified: '2026-11-22'
name: ATIS Relay
nav: Providers
network: true
overview: 'ATIS Relay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Aircraft activity API, Aircraft registry API, and 10 more. Tagged areas include Aviation, Weather, Data, and ATIS.


  The ATIS Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ATIS Relay''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: ATIS Relay Plans Pricing
  plan_count: 10
  slug: atisrelay-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ATIS Relay API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: atisrelay-com-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.13
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 62.1
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atisrelay-com/atisrelay-com-2026-12-08T193138.png
security:
- kind: authentication
  name: ATIS Relay Authentication
  slug: atisrelay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ATIS Relay Domain Security
  slug: atisrelay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-datis
  slug: atisrelay-com-get-datis
  url: https://artifacts.apis.io/atisrelay-com/skills/atisrelay-com-get-datis.md
slug: atisrelay-com
tags:
- Aviation
- Weather
- Data
- ATIS
website: https://atisrelay.com
---
