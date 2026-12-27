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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 5
  name: EU Trade Explorer Agentic Access
  operation_count: 68
  slug: tradedashboard-eu-agentic-access
  summary_line: 68 operations · 27 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: 'Self-service personal API key management: generate, rotate and revoke the Bearer credential used for headless/programmatic REST access.'
  name: EU Trade Explorer API Key API
  slug: tradedashboard-eu-api-key-api
- description: 'Account lifecycle: register, email verification, login/logout, password reset and per-user preferences.'
  name: EU Trade Explorer Auth API
  slug: tradedashboard-eu-auth-api
- description: 'Industrial-autonomy indicators built on the PRODCOM sub-contracting / own-account split: how much of EU (and member-state) sold production is toll manufacturing for others.'
  name: EU Trade Explorer Autonomy API
  slug: tradedashboard-eu-autonomy-api
- description: 'Concentration analysis via the Herfindahl-Hirschman Index (HHI): trade concentration across partners/Member States (overall, per sub-code and on the map) and intra-EU specialisation.'
  name: EU Trade Explorer Concentration API
  slug: tradedashboard-eu-concentration-api
- description: 'Descriptive statistics for the main dashboard: overview totals, partner/reporter breakdowns, the map view and entity tables.'
  name: EU Trade Explorer Dashboard API
  slug: tradedashboard-eu-dashboard-api
- description: 'OAuth 2.1 authorization server backing MCP-client logins (e.g. an editor): dynamic client registration, the authorize/token/ revoke endpoints, and the account panel''s connected-apps list/revoke.'
  name: EU Trade Explorer OAuth API
  slug: tradedashboard-eu-oauth-api
- description: 'PRODCOM production volumes: EU27 and per-country production series, and how concentrated that production is across the reporting countries (HHI).'
  name: EU Trade Explorer Production API
  slug: tradedashboard-eu-production-api
- description: 'Public reference data: country lists, UI language detection, customs-code validation/search and nomenclature trees.'
  name: EU Trade Explorer Reference API
  slug: tradedashboard-eu-reference-api
- description: 'On-demand report generation: request reports, list request history and trial usage, plus the report pages'' account gate and the full report text for registered readers.'
  name: EU Trade Explorer Reports API
  slug: tradedashboard-eu-reports-api
- description: 'Account search lifecycle: record recent dashboard searches, save searches and remove saved searches.'
  name: EU Trade Explorer Searches API
  slug: tradedashboard-eu-searches-api
- description: Cross-section views comparing sub-codes or several codes side by side.
  name: EU Trade Explorer Subcodes API
  slug: tradedashboard-eu-subcodes-api
- description: 'The theme builder: an organisation''s two brand colours in, chart palettes for day, night and print and the interface colours of day and night out. Registered users only.'
  name: EU Trade Explorer Theme API
  slug: tradedashboard-eu-theme-api
- description: 'Volatility and shock detection: coefficient-of-variation grids, sudden volume collapses, rapid price shifts and pattern shifts.'
  name: EU Trade Explorer Volatility API
  slug: tradedashboard-eu-volatility-api
- description: 'Industrial-exposure indicators that join PRODCOM production with Comext trade data: Net Import Reliance, Trade Intensity and Export Propensity.'
  name: EU Trade Explorer Vulnerability API
  slug: tradedashboard-eu-vulnerability-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/tradedashboard-eu/capabilities/tradedashboard-eu-capability-edges.yml
  title: EU Trade Explorer Business Capability Map
  type: CapabilityMap
  url: capabilities/tradedashboard-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tradedashboard-eu/agentic-access/tradedashboard-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradedashboard-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tradedashboard-eu/rules/tradedashboard-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/tradedashboard-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/tradedashboard-eu/json-ld/tradedashboard-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tradedashboard-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/tradedashboard-eu/vocabulary/tradedashboard-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradedashboard-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tradedashboard-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tradedashboard-eu/data-model/tradedashboard-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradedashboard-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/tradedashboard-eu/errors/tradedashboard-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradedashboard-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradedashboard-eu/conformance/tradedashboard-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradedashboard-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradedashboard-eu/llms/tradedashboard-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradedashboard-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradedashboard-eu/well-known/tradedashboard-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradedashboard-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradedashboard-eu/hosts/tradedashboard-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradedashboard-eu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tradedashboard-eu/authentication/tradedashboard-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradedashboard-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradedashboard-eu/security/tradedashboard-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradedashboard-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradedashboard.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://tradedashboard.eu/about-en.html
- group: docs
  title: ''
  type: APIReference
  url: https://tradedashboard.eu/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://tradedashboard.eu/blog/
- group: operate
  title: ''
  type: Support
  url: https://tradedashboard.eu/faq-en.html
- group: operate
  title: ''
  type: StatusPage
  url: https://tradedashboard.eu/status-en.html
created: '2026-11-26'
description: EU Trade Explorer provides a modern, user‑friendly interface to explore European Union merchandise trade flows using Eurostat’s official COMEXT and PRODCOM databases. Users can analyse imports and exports by product, trading partner, EU member state, and time period, with data refreshed monthly from public Eurostat sources.
image: https://tradedashboard.eu/og-image.png
json_schemas:
- name: CountriesResponse
  property_count: 10
  slug: tradedashboard-eu-countries-response
- name: DashboardQuery
  property_count: 14
  slug: tradedashboard-eu-dashboard-query
- name: RecentSearchReq
  property_count: 10
  slug: tradedashboard-eu-recent-search-req
- name: ReportRequestReq
  property_count: 12
  slug: tradedashboard-eu-report-request-req
- name: SavedSearchReq
  property_count: 10
  slug: tradedashboard-eu-saved-search-req
- name: ValidateCustomsCodeResponse
  property_count: 12
  slug: tradedashboard-eu-validate-customs-code-response
jsonld:
- class_count: 120
  name: Tradedashboard Eu Context
  property_count: 212
  slug: tradedashboard-eu-context
layout: provider
modified: '2026-11-26'
name: EU Trade Explorer
nav: Providers
network: true
overview: 'EU Trade Explorer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including API Key API, Auth API, Autonomy API, and 11 more. Tagged areas include Company, Trade, Data, Eurostat, and Analytics.


  The EU Trade Explorer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EU Trade Explorer''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 15 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: EU Trade Explorer API Rules
  rule_count: 54
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 17
  slug: tradedashboard-eu-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.19
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EU Trade Explorer Authentication
  slug: tradedashboard-eu-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: EU Trade Explorer Domain Security
  slug: tradedashboard-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: tradedashboard-eu-dashboard-full-overview
  slug: tradedashboard-eu-dashboard-full-overview
  url: https://artifacts.apis.io/tradedashboard-eu/skills/tradedashboard-eu-dashboard-full-overview.md
- name: tradedashboard-eu-get-production-data
  slug: tradedashboard-eu-get-production-data
  url: https://artifacts.apis.io/tradedashboard-eu/skills/tradedashboard-eu-get-production-data.md
slug: tradedashboard-eu
tags:
- Company
- Trade
- Data
- Eurostat
- Analytics
website: https://tradedashboard.eu/
---
