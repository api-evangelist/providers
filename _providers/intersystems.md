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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: InterSystems Developer Hub provides documentation and resources for developers.
  name: InterSystems Developer Hub
  slug: intersystems-developer-hub
- description: The Group API from InterSystems — 1 operation(s) for group.
  name: InterSystems Group API
  slug: intersystems-group-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.intersystems.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.intersystems.com/news/index.rss
- group: design
  href: https://artifacts.apis.io/intersystems/rules/intersystems-rules.yml
  title: ''
  type: Spectral
  url: rules/intersystems-rules.yml
- group: design
  href: https://artifacts.apis.io/intersystems/json-ld/intersystems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intersystems-context.jsonld
- group: design
  href: https://artifacts.apis.io/intersystems/vocabulary/intersystems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intersystems-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intersystems/data-model/intersystems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intersystems-data-model.yml
- group: design
  href: https://artifacts.apis.io/intersystems/conformance/intersystems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intersystems-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intersystems/llms/intersystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intersystems-llms.txt
- group: other
  href: https://artifacts.apis.io/intersystems/hosts/intersystems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intersystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/intersystems/vendors/intersystems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intersystems-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.intersystems.com/intersystems-iris-getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.intersystems.com/
- group: auth
  href: https://artifacts.apis.io/intersystems/security/intersystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intersystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intersystems.com
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on InterSystems hosts.
  evidence:
  - status: 404
    url: https://developer.intersystems.com/openapi.json
  - status: 404
    url: https://developer.intersystems.com/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: 'InterSystems is a company surfaced via the API Evangelist harvest backlog (source: gartner-mq) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetGroupResponse
  property_count: 8
  slug: intersystems-get-group-response
jsonld:
- class_count: 1
  name: Intersystems Context
  property_count: 0
  slug: intersystems-context
layout: provider
modified: '2026-10-06'
name: InterSystems
nav: Providers
network: true
overview: 'InterSystems is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Group API, and 1 more. Tagged areas include Company.


  The InterSystems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InterSystems'' developer surface includes engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: InterSystems API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: intersystems-rules
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 20.5
    developer_ergonomics: 23.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/intersystems/intersystems-2026-10-11T105815.png
security:
- kind: domain-security
  name: InterSystems Domain Security
  slug: intersystems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: intersystems
tags:
- Company
website: https://www.intersystems.com
---
