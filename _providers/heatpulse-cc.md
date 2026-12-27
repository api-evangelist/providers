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
    agent_card: conformant
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HeatPulse Agentic Access
  operation_count: 1
  slug: heatpulse-cc-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://heatpulse.cc
  baseurl_source: declared
  description: The Events API from HeatPulse — 1 operation(s) for events.
  name: HeatPulse Events API
  slug: heatpulse-cc-events-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/heatpulse-cc/capabilities/heatpulse-cc-capability-edges.yml
  title: HeatPulse Business Capability Map
  type: CapabilityMap
  url: capabilities/heatpulse-cc-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/heatpulse-cc/vocabulary/heatpulse-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heatpulse-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heatpulse-cc/data-model/heatpulse-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heatpulse-cc-data-model.yml
- group: agent
  href: https://artifacts.apis.io/heatpulse-cc/agentic-access/heatpulse-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heatpulse-cc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/heatpulse-cc/rules/heatpulse-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/heatpulse-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/heatpulse-cc/errors/heatpulse-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heatpulse-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heatpulse-cc/conformance/heatpulse-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heatpulse-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heatpulse-cc/llms/heatpulse-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heatpulse-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/heatpulse-cc/a2a/heatpulse-cc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heatpulse-cc-a2a.yml
- group: agent
  href: https://artifacts.apis.io/heatpulse-cc/mcp/heatpulse-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heatpulse-cc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heatpulse-cc/well-known/heatpulse-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heatpulse-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/heatpulse-cc/hosts/heatpulse-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heatpulse-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/heatpulse-cc/vendors/heatpulse-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heatpulse-cc-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heatpulse.cc/privacy
- group: start
  title: ''
  type: Login
  url: https://heatpulse.cc/login
- group: auth
  href: https://artifacts.apis.io/heatpulse-cc/security/heatpulse-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heatpulse-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heatpulse.cc/
created: '2026-11-11'
description: HeatPulse aggregates AI‑driven news and insights, ranking articles from English, German and French sources by multi‑source heat. The platform offers AI‑generated magazines that surface top AI events, research, and industry developments, helping users stay informed about the rapidly evolving artificial‑intelligence landscape.
image: https://heatpulse.cc/opengraph-image.png?opengraph-image.1j7ejve1yd0l1.png
json_schemas:
- name: EventList
  property_count: 0
  slug: heatpulse-cc-event-list
layout: provider
mcp_servers:
- description: Remote MCP server at heatpulse.cc.
  name: HeatPulse MCP Server
  slug: heatpulse-cc-mcp-yml
modified: '2026-11-11'
name: HeatPulse
nav: Providers
network: true
overview: 'HeatPulse publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Events API. Tagged areas include Artificial Intelligence, News, Aggregator, Magazine, and Technology.


  The HeatPulse catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: HeatPulse API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: heatpulse-cc-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 27.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/heatpulse-cc/heatpulse-cc-2026-12-08T214123.png
security:
- kind: domain-security
  name: HeatPulse Domain Security
  slug: heatpulse-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: heatpulse-cc
tags:
- Artificial Intelligence
- News
- Aggregator
- Magazine
- Technology
- Company
website: https://heatpulse.cc/
---
