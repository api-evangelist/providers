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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Perigee Tides Agentic Access
  operation_count: 18
  slug: perigeetides-com-agentic-access
  summary_line: 18 operations · 2 acting
api_count: 1
apis:
- baseURL: https://perigeetides.com
  baseurl_source: declared
  description: Sun and moon calculations.
  name: Perigee Tides Astronomy API
  slug: perigeetides-com-astronomy-api
- baseURL: https://perigeetides.com
  baseurl_source: declared
  description: Place-first answers. One call from a place name, coordinates, or station ID.
  name: Perigee Tides Coast API
  slug: perigeetides-com-coast-api
- baseURL: https://perigeetides.com
  baseurl_source: declared
  description: Explainable planning decisions with provenance and freshness.
  name: Perigee Tides Decisions API
  slug: perigeetides-com-decisions-api
- baseURL: https://perigeetides.com
  baseurl_source: declared
  description: Predictions and observed conditions.
  name: Perigee Tides Observations API
  slug: perigeetides-com-observations-api
- baseURL: https://perigeetides.com
  baseurl_source: declared
  description: Developer status and diagnostics.
  name: Perigee Tides Platform API
  slug: perigeetides-com-platform-api
- baseURL: https://perigeetides.com
  baseurl_source: declared
  description: Station discovery and metadata.
  name: Perigee Tides Stations API
  slug: perigeetides-com-stations-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/perigeetides-com/capabilities/perigeetides-com-capability-edges.yml
  title: Perigee Tides Business Capability Map
  type: CapabilityMap
  url: capabilities/perigeetides-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perigeetides-com/agentic-access/perigeetides-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perigeetides-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/perigeetides-com/rules/perigeetides-com-rules.yml
  title: ''
  type: Spectral
  url: rules/perigeetides-com-rules.yml
- group: design
  href: https://artifacts.apis.io/perigeetides-com/json-ld/perigeetides-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perigeetides-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/perigeetides-com/vocabulary/perigeetides-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perigeetides-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/perigeetides-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/perigeetides-com/data-model/perigeetides-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perigeetides-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/perigeetides-com/errors/perigeetides-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perigeetides-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perigeetides-com/conformance/perigeetides-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perigeetides-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perigeetides-com/llms/perigeetides-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perigeetides-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/perigeetides-com/mcp/perigeetides-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perigeetides-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/perigeetides-com/well-known/perigeetides-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perigeetides-com-security.txt
- group: agent
  href: https://artifacts.apis.io/perigeetides-com/well-known/perigeetides-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perigeetides-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/perigeetides-com/hosts/perigeetides-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perigeetides-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/perigeetides-com/vendors/perigeetides-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perigeetides-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/perigeetides-com/packages/perigeetides-com-packages.yml
  title: ''
  type: SDKs
  url: packages/perigeetides-com-packages.yml
- group: build
  href: https://artifacts.apis.io/perigeetides-com/packages/perigeetides-com-packages.yml
  title: ''
  type: Packages
  url: packages/perigeetides-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://perigeetides.com/security
- group: auth
  href: https://artifacts.apis.io/perigeetides-com/authentication/perigeetides-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perigeetides-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/perigeetides-com/security/perigeetides-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perigeetides-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/perigeetides-com/security/perigeetides-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perigeetides-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perigeetides-com/security/perigeetides-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perigeetides-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perigeetides.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://perigeetides.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://perigeetides.com/developers/reference
- group: docs
  title: ''
  type: APIReference
  url: https://perigeetides.com/developers/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://perigeetides.com/pricing
- group: operate
  title: ''
  type: Help
  url: https://perigeetides.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perigeetides.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perigeetides.com/terms
- group: operate
  title: ''
  type: Status
  url: https://perigeetides.com/status
- group: operate
  title: ''
  type: Changelog
  url: https://perigeetides.com/changelog
created: '2026-11-20'
description: Perigee Tides provides live NOAA tide charts, high/low tide predictions, water levels, currents, marine weather, and astronomical data for over 3,000 US coastal stations. It offers a public REST API and hosted MCP server for developers and AI agents to access structured coastal data.
image: https://perigeetides.com/opengraph-image?2ea8625483cdfbe6
json_schemas:
- name: BestTimeResult
  property_count: 17
  slug: perigeetides-com-best-time-result
- name: ConditionsResult
  property_count: 18
  slug: perigeetides-com-conditions-result
- name: PlacesResult
  property_count: 9
  slug: perigeetides-com-places-result
- name: SunMoonResult
  property_count: 12
  slug: perigeetides-com-sun-moon-result
- name: TidesResult
  property_count: 16
  slug: perigeetides-com-tides-result
- name: TripHealthDecision
  property_count: 13
  slug: perigeetides-com-trip-health-decision
jsonld:
- class_count: 11
  name: Perigeetides Com Context
  property_count: 59
  slug: perigeetides-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at perigeetides.com.
  name: Perigee Tides MCP Server
  slug: perigeetides-com-mcp-yml
modified: '2026-11-20'
name: Perigee Tides
nav: Providers
network: true
overview: 'Perigee Tides publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Astronomy API, Coast API, Decisions API, and 3 more. Tagged areas include Company, Tides, NOAA, and Marine Weather.


  The Perigee Tides catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Perigee Tides'' developer surface includes authentication, documentation, API reference, pricing, status page, changelog, and 26 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Perigee Tides API Rules
  rule_count: 73
  severity_counts:
    error: 68
    hint: 0
    info: 3
    warn: 2
  slug: perigeetides-com-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 45.9
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Perigee Tides Authentication
  slug: perigeetides-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Perigee Tides Domain Security
  slug: perigeetides-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Perigee Tides Vulnerability Disclosure
  slug: perigeetides-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Perigee Tides Trust Center
  slug: perigeetides-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: get-tides
  slug: perigeetides-com-get-tides
  url: https://artifacts.apis.io/perigeetides-com/skills/perigeetides-com-get-tides.md
slug: perigeetides-com
tags:
- Company
- Tides
- NOAA
- Marine Weather
website: https://perigeetides.com/
---
