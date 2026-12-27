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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: thirdtrail-life Agentic Access
  operation_count: 26
  slug: thirdtrail-life-agentic-access
  summary_line: 26 operations · 8 acting
api_count: 1
apis:
- baseURL: https://thirdtrail.life
  baseurl_source: declared
  description: Sun and moon rise, set, transit, twilight and phase.
  name: thirdtrail-life Ephemerides API
  phrasing_intents:
  - id: ephemerides_retrieve
    intent: Get sunrise, sunset and twilight for a location
    question: How much earlier does the sun rise at 2000 m elevation?
  - id: ephemerides_bulk_create
    intent: Get ephemerides for many locations
    question: Can I request sunrise and sunset for a list of cities in one call?
  - id: ephemerides_feed.ics_retrieve
    intent: Get ephemerides as an iCalendar feed
    question: Can I subscribe to sunrise and sunset times in my calendar app?
  - id: ephemerides_prayer_times_retrieve
    intent: Get five daily prayer times
    question: What are the five daily prayer times for a mosque?
  - id: ephemerides_webhooks_retrieve
    intent: List ephemerides webhooks
    question: Which webhooks are set up for ephemerides?
  - id: ephemerides_webhooks_create
    intent: Create an ephemerides webhook
    question: How do I get ephemerides events pushed to my server?
  - id: ephemerides_webhooks_retrieve_2
    intent: Get one ephemerides webhook
    question: What URL and events does a specific ephemerides webhook subscribe to?
  - id: ephemerides_webhooks_destroy
    intent: Delete an ephemerides webhook
    question: How do I stop ephemerides events being pushed to my server?
  phrasing_ops: 8
  slug: thirdtrail-life-ephemerides-api
- baseURL: https://thirdtrail.life
  baseurl_source: declared
  description: The mcp API from thirdtrail-life — 1 operation(s) for mcp.
  name: thirdtrail-life MCP API
  phrasing_intents:
  - id: mcp_create
    intent: Get sunrise, sunset and moonrise for a location
    question: Can I get moonrise and moonset times for a place?
  phrasing_ops: 1
  slug: thirdtrail-life-mcp-api
- baseURL: https://thirdtrail.life
  baseurl_source: declared
  description: Solar position and clear-sky irradiance (NREL SPA-equivalent, Bird model).
  name: thirdtrail-life Solar API
  phrasing_intents:
  - id: solar_retrieve
    intent: Get sun position and clear-sky irradiance
    question: Where is the sun in the sky at a specific place and moment, and how strong is the sunlight?
  - id: solar_bulk_create
    intent: Calculate solar values for many locations
    question: Can I compute solar position for a large number of sites in one request?
  - id: solar_dli_retrieve
    intent: Get daily light integral for a date range
    question: How much photosynthetically active radiation does a greenhouse get each day?
  - id: solar_feed.ics_retrieve
    intent: Get solar events as an iCalendar feed
    question: Can I subscribe to sunrise and sunset times as an iCalendar feed?
  - id: solar_path_retrieve
    intent: Get the sun's path across a day
    question: What is the sun's track across the sky for a single day?
  - id: solar_range_retrieve
    intent: Get solar values over a date range
    question: Can I get solar position and irradiance for a whole month?
  - id: solar_webhooks_retrieve
    intent: List solar webhooks
    question: Which webhooks are set up for solar events?
  - id: solar_webhooks_create
    intent: Create a solar webhook
    question: How do I get solar events pushed to my server?
  phrasing_ops: 10
  slug: thirdtrail-life-solar-api
- baseURL: https://thirdtrail.life
  baseurl_source: declared
  description: Astronomical tides from the FES2022 global atlas.
  name: thirdtrail-life Tides API
  phrasing_intents:
  - id: tides_bulk_create
    intent: Batch request tide extremes for many locations
    question: Can I get high and low tide times for a whole list of coastal points in one request?
  - id: tides_constituents_retrieve
    intent: Get harmonic tide constituents at a point
    question: What harmonic constants does FES2022 hold at a given latitude and longitude?
  - id: tides_extremes_retrieve
    intent: Get high and low water times and heights
    question: When are the high and low tides at a coastal point over the next few days?
  - id: tides_heights_retrieve
    intent: Get a water height time series
    question: Can I get a predicted water height time series for a coastal point?
  - id: tides_window_retrieve
    intent: Get tides with sunrise, sunset and moon phase
    question: Can I get high and low tides together with sunrise, sunset and moon phase in one call?
  phrasing_ops: 5
  slug: thirdtrail-life-tides-api
- baseURL: https://thirdtrail.life
  baseurl_source: declared
  description: Connectivity and key-verification helpers.
  name: thirdtrail-life Utility API
  phrasing_intents:
  - id: echo_retrieve
    intent: Echo a request back unchanged
    question: Can I send a request back exactly as I sent it, to test my key?
  - id: hash_retrieve
    intent: Hash a string deterministically
    question: Can I hash a string deterministically to test rate limiting?
  phrasing_ops: 2
  slug: thirdtrail-life-utility-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/thirdtrail-life/capabilities/thirdtrail-life-capability-edges.yml
  title: thirdtrail-life Business Capability Map
  type: CapabilityMap
  url: capabilities/thirdtrail-life-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thirdtrail-life/agentic-access/thirdtrail-life-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thirdtrail-life-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thirdtrail-life/rate-limits/thirdtrail-life-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thirdtrail-life-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thirdtrail-life/plans/thirdtrail-life-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thirdtrail-life-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thirdtrail-life/rules/thirdtrail-life-rules.yml
  title: ''
  type: Spectral
  url: rules/thirdtrail-life-rules.yml
- group: design
  href: https://artifacts.apis.io/thirdtrail-life/vocabulary/thirdtrail-life-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thirdtrail-life-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thirdtrail-life/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/thirdtrail-life/authentication/thirdtrail-life-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thirdtrail-life-authentication.yml
- group: design
  href: https://artifacts.apis.io/thirdtrail-life/conformance/thirdtrail-life-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thirdtrail-life-conformance.yml
- group: build
  href: https://artifacts.apis.io/thirdtrail-life/mcp/thirdtrail-life-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thirdtrail-life-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thirdtrail-life/mcp/thirdtrail-life-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thirdtrail-life-mcp.yml
- group: other
  href: https://artifacts.apis.io/thirdtrail-life/hosts/thirdtrail-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thirdtrail-life-hosts.yml
- group: other
  href: https://artifacts.apis.io/thirdtrail-life/vendors/thirdtrail-life-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thirdtrail-life-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thirdtrail-life/security/thirdtrail-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirdtrail-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thirdtrail.life/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thirdtrail.life/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://thirdtrail.life/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://thirdtrail.life/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://thirdtrail.life/docs/
- group: operate
  title: ''
  type: Support
  url: https://thirdtrail.life/support/
- group: company
  title: ''
  type: Blog
  url: https://thirdtrail.life/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://thirdtrail.life/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://thirdtrail.life/accounts/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thirdtrail.life/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thirdtrail.life/privacy/
- group: commercial
  href: https://artifacts.apis.io/thirdtrail-life/terms/thirdtrail-life-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thirdtrail-life-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thirdtrail-life/privacy/thirdtrail-life-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thirdtrail-life-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thirdtrail-life/eligibility/thirdtrail-life-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thirdtrail-life-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thirdtrail-life/data-license/thirdtrail-life-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thirdtrail-life-data-license.yml
created: '2026-10-31'
description: Third Trail provides REST APIs delivering precise astronomical and tidal data for any location on Earth. Their services include sunrise and sunset times, twilight phases, moon phases, solar irradiance, and tide heights, all corrected for elevation. The platform offers a free tier with flat monthly pricing, catering to developers building weather, navigation, photography, and marine applications. Detailed documentation, quickstart guides, and SDKs are available to help integrate the data quickly.
finops:
- has_sources: true
  method: derived
  name: thirdtrail-life Finops
  primary_unit: ''
  service_category: ''
  slug: thirdtrail-life-finops
  template: true
layout: provider
mcp_servers:
- description: Remote MCP server at thirdtrail.life.
  name: thirdtrail-life MCP Server
  slug: thirdtrail-life-mcp-yml
modified: '2026-10-31'
name: thirdtrail-life
nav: Providers
network: true
overview: 'thirdtrail-life publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ephemerides API, MCP API, Solar API, and 2 more. Tagged areas include Company, Astronomy, Tides, and Solar.


  The thirdtrail-life catalog on APIs.io includes 1 Spectral governance ruleset.


  thirdtrail-life''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: thirdtrail-life Plans Pricing
  plan_count: 4
  slug: thirdtrail-life-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 6
  name: thirdtrail-life Rate Limits
  slug: thirdtrail-life-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: thirdtrail-life API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: thirdtrail-life-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.69
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.8
    catalog_earned_first_party: 24.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 52.7
    developer_ergonomics: 62.1
    discoverability: 56.7
    operational_transparency: 28.6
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
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thirdtrail-life/thirdtrail-life-2026-11-03T144654.png
security:
- kind: authentication
  name: thirdtrail-life Authentication
  slug: thirdtrail-life-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: thirdtrail-life Domain Security
  slug: thirdtrail-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ephemerides
  slug: thirdtrail-life-ephemerides
  url: https://artifacts.apis.io/thirdtrail-life/skills/thirdtrail-life-ephemerides.md
slug: thirdtrail-life
tags:
- Company
- Astronomy
- Tides
- Solar
website: https://thirdtrail.life/
---
