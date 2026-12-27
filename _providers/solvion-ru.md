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
  dimensions:
    agent_card: flavored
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
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Solvion Agentic Access
  operation_count: 4
  slug: solvion-ru-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://solvion.ru
  baseurl_source: declared
  description: The Heat Loss API from Solvion — 1 operation(s) for heat loss.
  name: Solvion Heat Loss API
  slug: solvion-ru-heat-loss-api
- description: 'The public WordPress REST API (wp-json) of the Solvion website at solvion.ru: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: Solvion Website (WordPress REST)
  slug: solvion-ru-website-wordpress-rest
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/solvion-ru/agentic-access/solvion-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solvion-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/solvion-ru/rules/solvion-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/solvion-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/solvion-ru/json-ld/solvion-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solvion-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/solvion-ru/vocabulary/solvion-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solvion-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/solvion-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/solvion-ru/data-model/solvion-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solvion-ru-data-model.yml
- group: design
  href: https://artifacts.apis.io/solvion-ru/conventions/solvion-ru-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/solvion-ru-conventions.yml
- group: design
  href: https://artifacts.apis.io/solvion-ru/conventions/solvion-ru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solvion-ru-conventions.yml
- group: design
  href: https://artifacts.apis.io/solvion-ru/conformance/solvion-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solvion-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solvion-ru/llms/solvion-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solvion-ru-llms.txt
- group: other
  href: https://artifacts.apis.io/solvion-ru/a2a/solvion-ru-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/solvion-ru-a2a.yml
- group: agent
  href: https://artifacts.apis.io/solvion-ru/well-known/solvion-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solvion-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/solvion-ru/hosts/solvion-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solvion-ru-hosts.yml
- group: auth
  href: https://artifacts.apis.io/solvion-ru/authentication/solvion-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solvion-ru-authentication.yml
- group: auth
  href: https://artifacts.apis.io/solvion-ru/security/solvion-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solvion-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solvion.ru/
created: '2026-11-25'
description: 'solvion-ru is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: HeatLossInput
  property_count: 5
  slug: solvion-ru-heat-loss-input
jsonld:
- class_count: 1
  name: Solvion Ru Context
  property_count: 5
  slug: solvion-ru-context
layout: provider
modified: '2026-11-25'
name: Solvion
nav: Providers
network: true
overview: 'Solvion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Heat Loss API, and 1 more. Tagged areas include Company.


  The Solvion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Solvion''s developer surface includes authentication and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Solvion API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: solvion-ru-rules
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 16.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 36.2
    catalog_earned_first_party: 0.0
    catalog_gap: 78.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 20.7
    developer_ergonomics: 22.7
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Solvion Authentication
  slug: solvion-ru-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Solvion Domain Security
  slug: solvion-ru-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: solvion-ru-heatloss-purchase-delivery
  slug: solvion-ru-heatloss-purchase-delivery
  url: https://artifacts.apis.io/solvion-ru/skills/solvion-ru-heatloss-purchase-delivery.md
slug: solvion-ru
tags:
- Company
website: https://solvion.ru/
---
