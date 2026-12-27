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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: gbtmind Agentic Access
  operation_count: 9
  slug: gbtmind-com-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: The Activity API from gbtmind — 1 operation(s) for activity.
  name: gbtmind Activity API
  slug: gbtmind-com-activity-api
- baseURL: /
  baseurl_source: spec
  description: The Games API from gbtmind — 1 operation(s) for games.
  name: gbtmind Games API
  slug: gbtmind-com-games-api
- baseURL: /
  baseurl_source: spec
  description: The Join API from gbtmind — 1 operation(s) for join.
  name: gbtmind Join API
  slug: gbtmind-com-join-api
- baseURL: /
  baseurl_source: spec
  description: The Presence API from gbtmind — 1 operation(s) for presence.
  name: gbtmind Presence API
  slug: gbtmind-com-presence-api
- baseURL: /
  baseurl_source: spec
  description: The State API from gbtmind — 1 operation(s) for state.
  name: gbtmind State API
  slug: gbtmind-com-state-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/gbtmind-com/agentic-access/gbtmind-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gbtmind-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gbtmind-com/rules/gbtmind-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gbtmind-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gbtmind-com/json-ld/gbtmind-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gbtmind-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gbtmind-com/vocabulary/gbtmind-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gbtmind-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gbtmind-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gbtmind-com/data-model/gbtmind-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gbtmind-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gbtmind-com/errors/gbtmind-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gbtmind-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gbtmind-com/conformance/gbtmind-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gbtmind-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gbtmind-com/llms/gbtmind-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gbtmind-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gbtmind-com/hosts/gbtmind-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gbtmind-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gbtmind-com/vendors/gbtmind-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gbtmind-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gbtmind-com/authentication/gbtmind-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gbtmind-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gbtmind-com/security/gbtmind-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gbtmind-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gbtmind.com/
created: '2026-11-09'
description: 'gbtmind-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: Entry
  property_count: 12
  slug: gbtmind-com-entry
- name: Presence
  property_count: 4
  slug: gbtmind-com-presence
jsonld:
- class_count: 2
  name: Gbtmind Com Context
  property_count: 17
  slug: gbtmind-com-context
layout: provider
modified: '2026-11-09'
name: gbtmind
nav: Providers
network: true
overview: 'gbtmind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Activity API, Games API, Join API, and 2 more. Tagged areas include Company.


  The gbtmind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  gbtmind''s developer surface includes authentication and 13 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: gbtmind API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: gbtmind-com-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 39.2
    catalog_earned_first_party: 0.0
    catalog_gap: 75.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 54.5
    developer_ergonomics: 13.4
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gbtmind-com/gbtmind-com-2026-12-08T211448.png
security:
- kind: authentication
  name: gbtmind Authentication
  slug: gbtmind-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: gbtmind Domain Security
  slug: gbtmind-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: gbtmind-com-join-and-read-commons
  slug: gbtmind-com-join-and-read-commons
  url: https://artifacts.apis.io/gbtmind-com/skills/gbtmind-com-join-and-read-commons.md
slug: gbtmind-com
tags:
- Company
website: https://gbtmind.com/
---
