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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SimpleFunctions provides prediction market query, world state, market detail, account data, and portfolio memory via a REST API.
  name: SimpleFunctions API
  slug: simplefunctions-api
- baseURL: https://data.simplefunctions.dev
  baseurl_source: declared
  description: 'simplefunctions-dev API as documented publicly: 103 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: simplefunctions-dev API
  slug: simplefunctions-dev-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/simplefunctions-dev/rules/simplefunctions-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/simplefunctions-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/simplefunctions-dev/json-ld/simplefunctions-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplefunctions-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplefunctions-dev/vocabulary/simplefunctions-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplefunctions-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/simplefunctions-dev/data-model/simplefunctions-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplefunctions-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplefunctions-dev/conformance/simplefunctions-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplefunctions-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simplefunctions-dev/llms/simplefunctions-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplefunctions-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/simplefunctions-dev/a2a/simplefunctions-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/simplefunctions-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/simplefunctions-dev/well-known/simplefunctions-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplefunctions-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplefunctions-dev/hosts/simplefunctions-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplefunctions-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplefunctions-dev/vendors/simplefunctions-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplefunctions-dev-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.simplefunctions.dev/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simplefunctions.dev/
- group: auth
  href: https://artifacts.apis.io/simplefunctions-dev/security/simplefunctions-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplefunctions-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplefunctions.dev/
coverage:
  checked: '2026-11-24'
  detail: Documentation is provided as markdown pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://docs.simplefunctions.dev/start/api-quickstart.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: 'simplefunctions-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostApiForumMessagesRequest
  property_count: 6
  slug: simplefunctions-dev-post-api-forum-messages-request
- name: PostApiIntentsRequest
  property_count: 14
  slug: simplefunctions-dev-post-api-intents-request
- name: PostApiSkillRequest
  property_count: 10
  slug: simplefunctions-dev-post-api-skill-request
- name: PostApiThesisIdStrategiesRequest
  property_count: 14
  slug: simplefunctions-dev-post-api-thesis-id-strategies-request
- name: PostApiThesisIdorslugForkRequest
  property_count: 6
  slug: simplefunctions-dev-post-api-thesis-idorslug-fork-request
- name: PutApiPortfolioConfigRequest
  property_count: 19
  slug: simplefunctions-dev-put-api-portfolio-config-request
jsonld:
- class_count: 24
  name: Simplefunctions Dev Context
  property_count: 95
  slug: simplefunctions-dev-context
layout: provider
modified: '2026-11-24'
name: simplefunctions-dev
nav: Providers
network: true
overview: 'simplefunctions-dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The simplefunctions-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  simplefunctions-dev''s developer surface includes getting-started guide, documentation, and 12 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: simplefunctions-dev API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 4
  slug: simplefunctions-dev-rules
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 19.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.12
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: simplefunctions-dev Domain Security
  slug: simplefunctions-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: simplefunctions-dev
tags:
- Company
website: https://simplefunctions.dev/
---
