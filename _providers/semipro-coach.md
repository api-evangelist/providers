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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SEMIPRO Coach Agentic Access
  operation_count: 4
  slug: semipro-coach-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.semipro.coach
  baseurl_source: declared
  description: The Event Demands API from SEMIPRO Coach — 1 operation(s) for event demands.
  name: SEMIPRO Coach Event Demands API
  slug: semipro-coach-event-demands-api
- baseURL: https://api.semipro.coach
  baseurl_source: declared
  description: The Health API from SEMIPRO Coach — 1 operation(s) for health.
  name: SEMIPRO Coach Health API
  slug: semipro-coach-health-api
- baseURL: https://api.semipro.coach
  baseurl_source: declared
  description: The Mcp API from SEMIPRO Coach — 1 operation(s) for mcp.
  name: SEMIPRO Coach MCP API
  slug: semipro-coach-mcp-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/semipro-coach/capabilities/semipro-coach-capability-edges.yml
  title: SEMIPRO Coach Business Capability Map
  type: CapabilityMap
  url: capabilities/semipro-coach-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/semipro-coach/agentic-access/semipro-coach-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semipro-coach-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/semipro-coach/rules/semipro-coach-rules.yml
  title: ''
  type: Spectral
  url: rules/semipro-coach-rules.yml
- group: design
  href: https://artifacts.apis.io/semipro-coach/json-ld/semipro-coach-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/semipro-coach-context.jsonld
- group: design
  href: https://artifacts.apis.io/semipro-coach/vocabulary/semipro-coach-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/semipro-coach-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/semipro-coach/data-model/semipro-coach-data-model.yml
  title: ''
  type: DataModel
  url: data-model/semipro-coach-data-model.yml
- group: operate
  href: https://artifacts.apis.io/semipro-coach/changelog/semipro-coach-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/semipro-coach-changelog.yml
- group: design
  href: https://artifacts.apis.io/semipro-coach/conventions/semipro-coach-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/semipro-coach-conventions.yml
- group: design
  href: https://artifacts.apis.io/semipro-coach/conventions/semipro-coach-conventions.yml
  title: ''
  type: Conventions
  url: conventions/semipro-coach-conventions.yml
- group: design
  href: https://artifacts.apis.io/semipro-coach/errors/semipro-coach-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/semipro-coach-problem-types.yml
- group: design
  href: https://artifacts.apis.io/semipro-coach/conformance/semipro-coach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semipro-coach-conformance.yml
- group: agent
  href: https://artifacts.apis.io/semipro-coach/llms/semipro-coach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semipro-coach-llms.txt
- group: agent
  href: https://artifacts.apis.io/semipro-coach/well-known/semipro-coach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/semipro-coach-well-known.yml
- group: other
  href: https://artifacts.apis.io/semipro-coach/hosts/semipro-coach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semipro-coach-hosts.yml
- group: other
  href: https://artifacts.apis.io/semipro-coach/vendors/semipro-coach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/semipro-coach-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://semipro.coach/llms.txt
- group: auth
  href: https://artifacts.apis.io/semipro-coach/security/semipro-coach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semipro-coach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semipro.coach/
- group: operate
  title: ''
  type: ChangeLog
  url: https://semipro.coach/updates
- group: start
  title: ''
  type: Login
  url: https://semipro.coach/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://semipro.coach/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://semipro.coach/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://semipro.coach/legal/terms
created: '2026-11-24'
description: SEMIPRO Coach provides an athlete-focused platform offering coaching direction, performance tracking, and event preparation tools. Users can explore their power across durations, understand event demands, and connect with coaches for personalized guidance. The service integrates data-driven insights with goal setting, delivering a comprehensive space for athletes to improve performance and plan routes.
json_schemas:
- name: EventDemandRequest
  property_count: 3
  slug: semipro-coach-event-demand-request
- name: JsonRpcRequest
  property_count: 4
  slug: semipro-coach-json-rpc-request
jsonld:
- class_count: 3
  name: Semipro Coach Context
  property_count: 11
  slug: semipro-coach-context
layout: provider
modified: '2026-11-24'
name: SEMIPRO Coach
nav: Providers
network: true
overview: 'SEMIPRO Coach publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Event Demands API, Health API, and MCP API. Tagged areas include Company, Coaching, Athlete, Performance, and Event Planning.


  The SEMIPRO Coach catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SEMIPRO Coach''s developer surface includes changelog, API reference, support, and 20 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: SEMIPRO Coach API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: semipro-coach-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.32
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 11.6
    discoverability: 80.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SEMIPRO Coach Domain Security
  slug: semipro-coach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: semipro-coach
tags:
- Company
- Coaching
- Athlete
- Performance
- Event Planning
- Sports Tech
website: https://semipro.coach/
---
