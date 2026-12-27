---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Peak Cam Resorts Agentic Access
  operation_count: 19
  slug: peakcam-io-agentic-access
  summary_line: 19 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: The deterministic answer endpoint.
  name: Peak Cam Resorts Ask API
  slug: peakcam-io-ask-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: Several reads in one request.
  name: Peak Cam Resorts Batch API
  slug: peakcam-io-batch-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: Webcams and stills.
  name: Peak Cam Resorts Cams API
  slug: peakcam-io-cams-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: Blended multi-model snow forecast and its verification.
  name: Peak Cam Resorts Forecast API
  slug: peakcam-io-forecast-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: Season history, season-to-date stats and monthly climatology per resort.
  name: Peak Cam Resorts History API
  slug: peakcam-io-history-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: 'Season rankings: 7-day snow, powder days, deepest base, season snowfall.'
  name: Peak Cam Resorts Leaderboards API
  slug: peakcam-io-leaderboards-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: Ranked new-snow queries.
  name: Peak Cam Resorts Powder API
  slug: peakcam-io-powder-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: Catalogue and per-resort conditions.
  name: Peak Cam Resorts Resorts API
  slug: peakcam-io-resorts-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: 'The 0–100 Snow Score: components, history and the sortable snow-report table.'
  name: Peak Cam Resorts Score API
  slug: peakcam-io-score-api
- baseURL: https://www.peakcam.io/api/v1
  baseurl_source: declared
  description: Service health derived from the data.
  name: Peak Cam Resorts Status API
  slug: peakcam-io-status-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/peakcam-io/capabilities/peakcam-io-capability-edges.yml
  title: Peak Cam Resorts Business Capability Map
  type: CapabilityMap
  url: capabilities/peakcam-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/peakcam-io/agentic-access/peakcam-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peakcam-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peakcam-io/rules/peakcam-io-rules.yml
  title: ''
  type: Spectral
  url: rules/peakcam-io-rules.yml
- group: design
  href: https://artifacts.apis.io/peakcam-io/json-ld/peakcam-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peakcam-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/peakcam-io/vocabulary/peakcam-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peakcam-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peakcam-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peakcam-io/data-model/peakcam-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peakcam-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/peakcam-io/errors/peakcam-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peakcam-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peakcam-io/conformance/peakcam-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peakcam-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peakcam-io/llms/peakcam-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peakcam-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/peakcam-io/mcp/peakcam-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peakcam-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/peakcam-io/well-known/peakcam-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peakcam-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/peakcam-io/hosts/peakcam-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peakcam-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/peakcam-io/vendors/peakcam-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peakcam-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peakcam-io/security/peakcam-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peakcam-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peakcam.io/
created: '2026-11-20'
description: Peak Cam Resorts provides real-time ski resort webcams, snow reports, and weather forecasts across 300+ resorts worldwide. The platform aggregates live camera feeds, snow depth, snowfall totals, and five‑day forecasts, offering a free, data‑forward dashboard for skiers and snowboarders to plan trips without needing multiple accounts or apps.
image: https://www.peakcam.io/opengraph-image?6a1e093a3c874b03
json_schemas:
- name: AskAnswer
  property_count: 16
  slug: peakcam-io-ask-answer
- name: ResortConditions
  property_count: 12
  slug: peakcam-io-resort-conditions
- name: Resort
  property_count: 18
  slug: peakcam-io-resort
- name: ResortScoreHistory
  property_count: 18
  slug: peakcam-io-resort-score-history
- name: Status
  property_count: 6
  slug: peakcam-io-status
- name: TimelapseList
  property_count: 13
  slug: peakcam-io-timelapse-list
jsonld:
- class_count: 80
  name: Peakcam Io Context
  property_count: 287
  slug: peakcam-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.peakcam.io.
  name: Peak Cam Resorts MCP Server
  slug: peakcam-io-mcp-yml
modified: '2026-11-20'
name: Peak Cam Resorts
nav: Providers
network: true
overview: 'Peak Cam Resorts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Ask API, Batch API, Cams API, and 7 more. Tagged areas include Ski, Webcams, Snow Report, Weather, and Outdoors.


  The Peak Cam Resorts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Peak Cam Resorts API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 3
  slug: peakcam-io-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.41
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 6.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Peak Cam Resorts Domain Security
  slug: peakcam-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-resorts
  slug: peakcam-io-get-resorts
  url: https://artifacts.apis.io/peakcam-io/skills/peakcam-io-get-resorts.md
slug: peakcam-io
tags:
- Ski
- Webcams
- Snow Report
- Weather
- Outdoors
website: https://www.peakcam.io/
---
