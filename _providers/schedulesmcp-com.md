---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SchedulesMCP Agentic Access
  operation_count: 8
  slug: schedulesmcp-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://schedulesmcp-api.fly.dev
  baseurl_source: declared
  description: The Public API from SchedulesMCP — 8 operation(s) for public.
  name: SchedulesMCP Public API
  slug: schedulesmcp-com-public-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/schedulesmcp-com/agentic-access/schedulesmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schedulesmcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/schedulesmcp-com/plans/schedulesmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schedulesmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/schedulesmcp-com/rules/schedulesmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/schedulesmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/schedulesmcp-com/json-ld/schedulesmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schedulesmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/schedulesmcp-com/vocabulary/schedulesmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schedulesmcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/schedulesmcp-com/data-model/schedulesmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schedulesmcp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/schedulesmcp-com/errors/schedulesmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schedulesmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/schedulesmcp-com/conformance/schedulesmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schedulesmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/schedulesmcp-com/llms/schedulesmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schedulesmcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/schedulesmcp-com/hosts/schedulesmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schedulesmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/schedulesmcp-com/vendors/schedulesmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schedulesmcp-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://schedulesmcp.com/pricing
- group: auth
  href: https://artifacts.apis.io/schedulesmcp-com/authentication/schedulesmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schedulesmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/schedulesmcp-com/security/schedulesmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schedulesmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schedulesmcp.com/
created: '2026-11-23'
description: SchedulesMCP provides a pre‑booking decision tool that lets users compare ocean carrier schedules and on‑time reliability for any origin‑destination lane. It offers a web application, a REST API, and a hosted MCP server that AI agents can query. The service tracks real observations of sailings from more than 60 carriers across thousands of lanes and ports.
image: https://schedulesmcp.com/og-image.png
json_schemas:
- name: LaneCarrierReliability
  property_count: 12
  slug: schedulesmcp-com-lane-carrier-reliability
- name: Sailing
  property_count: 25
  slug: schedulesmcp-com-sailing
jsonld:
- class_count: 4
  name: Schedulesmcp Com Context
  property_count: 47
  slug: schedulesmcp-com-context
layout: provider
modified: '2026-11-23'
name: SchedulesMCP
nav: Providers
network: true
overview: 'SchedulesMCP publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Ocean Carrier Schedules and Reliability.


  The SchedulesMCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SchedulesMCP''s developer surface includes pricing, authentication, and 13 more developer resources.'
plans:
- name: SchedulesMCP Plans Pricing
  plan_count: 1
  slug: schedulesmcp-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: SchedulesMCP API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: schedulesmcp-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.58
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SchedulesMCP Authentication
  slug: schedulesmcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SchedulesMCP Domain Security
  slug: schedulesmcp-com-domain-security
  summary_line: TLSv1.3
slug: schedulesmcp-com
tags:
- Ocean Carrier Schedules
- Reliability
website: https://schedulesmcp.com/
---
