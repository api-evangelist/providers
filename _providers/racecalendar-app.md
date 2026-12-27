---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Race Calendar Agentic Access
  operation_count: 28
  slug: racecalendar-app-agentic-access
  summary_line: 28 operations
api_count: 1
apis:
- baseURL: https://api.racecalendar.app
  baseurl_source: declared
  description: The App API from Race Calendar — 1 operation(s) for app.
  name: Race Calendar App API
  slug: racecalendar-app-app-api
- baseURL: https://api.racecalendar.app
  baseurl_source: declared
  description: The Editorial API from Race Calendar — 1 operation(s) for editorial.
  name: Race Calendar Editorial API
  slug: racecalendar-app-editorial-api
- baseURL: https://api.racecalendar.app
  baseurl_source: declared
  description: The History API from Race Calendar — 4 operation(s) for history.
  name: Race Calendar History API
  slug: racecalendar-app-history-api
- baseURL: https://api.racecalendar.app
  baseurl_source: declared
  description: The Mcp API from Race Calendar — 3 operation(s) for mcp.
  name: Race Calendar MCP API
  slug: racecalendar-app-mcp-api
- baseURL: https://api.racecalendar.app
  baseurl_source: declared
  description: The Seasons API from Race Calendar — 18 operation(s) for seasons.
  name: Race Calendar Seasons API
  slug: racecalendar-app-seasons-api
- baseURL: https://api.racecalendar.app
  baseurl_source: declared
  description: The Seo Index API from Race Calendar — 1 operation(s) for seo index.
  name: Race Calendar Seo Index API
  slug: racecalendar-app-seo-index-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/racecalendar-app/capabilities/racecalendar-app-capability-edges.yml
  title: Race Calendar Business Capability Map
  type: CapabilityMap
  url: capabilities/racecalendar-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/racecalendar-app/agentic-access/racecalendar-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/racecalendar-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/racecalendar-app/rules/racecalendar-app-rules.yml
  title: ''
  type: Spectral
  url: rules/racecalendar-app-rules.yml
- group: design
  href: https://artifacts.apis.io/racecalendar-app/json-ld/racecalendar-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/racecalendar-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/racecalendar-app/vocabulary/racecalendar-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/racecalendar-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/racecalendar-app/data-model/racecalendar-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/racecalendar-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/racecalendar-app/security/racecalendar-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/racecalendar-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/racecalendar-app/errors/racecalendar-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/racecalendar-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/racecalendar-app/conformance/racecalendar-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/racecalendar-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/racecalendar-app/llms/racecalendar-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/racecalendar-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/racecalendar-app/mcp/racecalendar-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/racecalendar-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/racecalendar-app/well-known/racecalendar-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/racecalendar-app-security.txt
- group: agent
  href: https://artifacts.apis.io/racecalendar-app/well-known/racecalendar-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/racecalendar-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/racecalendar-app/hosts/racecalendar-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/racecalendar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/racecalendar-app/vendors/racecalendar-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/racecalendar-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://racecalendar.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://racecalendar.app/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.racecalendar.app</dd
- group: docs
  title: ''
  type: APIReference
  url: https://racecalendar.app/developers
- group: auth
  href: https://artifacts.apis.io/racecalendar-app/security/racecalendar-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/racecalendar-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/racecalendar-app/security/racecalendar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/racecalendar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://racecalendar.app/
created: '2026-11-22'
description: Race Calendar is an independent Formula 1 companion app and service provided by Tehte Labs, LLC. It offers free, ad‑free access to the F1 schedule, live session times, results, standings, and calendar export for iPhone and iPad. No account is required, and an optional one‑time Pass adds widgets and Apple TV support. The public API and MCP server share the same data, enabling developers to integrate race data into their own applications.
image: https://racecalendar.app/og-race-calendar-v3.png
json_schemas:
- name: HistoricalWebDataPayload
  property_count: 5
  slug: racecalendar-app-historical-web-data-payload
- name: McpCompetitorComparisonPayload
  property_count: 9
  slug: racecalendar-app-mcp-competitor-comparison-payload
- name: McpHistorySearchPayload
  property_count: 6
  slug: racecalendar-app-mcp-history-search-payload
- name: RaceWeekendPreviewPayload
  property_count: 2
  slug: racecalendar-app-race-weekend-preview-payload
- name: SeasonSchedulePayload
  property_count: 7
  slug: racecalendar-app-season-schedule-payload
- name: SeoSessionSummaryPayload
  property_count: 7
  slug: racecalendar-app-seo-session-summary-payload
jsonld:
- class_count: 54
  name: Racecalendar App Context
  property_count: 174
  slug: racecalendar-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at racecalendar.app.
  name: Race Calendar MCP Server
  slug: racecalendar-app-mcp-yml
modified: '2026-11-22'
name: Race Calendar
nav: Providers
network: true
overview: 'Race Calendar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including App API, Editorial API, History API, and 3 more. Tagged areas include Company, F1, Schedule, and Mobile.


  The Race Calendar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Race Calendar''s developer surface includes support, API reference, and 20 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Race Calendar API Rules
  rule_count: 46
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 5
  slug: racecalendar-app-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 34.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.97
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 16.3
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Race Calendar Domain Security
  slug: racecalendar-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Race Calendar Vulnerability Disclosure
  slug: racecalendar-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: racecalendar-app
tags:
- Company
- F1
- Schedule
- Mobile
website: https://racecalendar.app/
---
