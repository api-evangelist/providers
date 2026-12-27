---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Type.com MCP (Machine Control Protocol) API referenced in documentation.
  name: Type MCP
  slug: type-mcp
- baseURL: https://type.com
  baseurl_source: declared
  description: Savvy Learn, Inc. API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Savvy Learn, Inc. API
  slug: type-com-api
artifact_total: 9
asyncapis:
- description: ''
  name: Type Com Webhooks
  slug: type-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/type-com/plans/type-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/type-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/type-com/rules/type-com-rules.yml
  title: ''
  type: Spectral
  url: rules/type-com-rules.yml
- group: design
  href: https://artifacts.apis.io/type-com/json-ld/type-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/type-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/type-com/vocabulary/type-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/type-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/type-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/type-com/asyncapi/type-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/type-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/type-com/data-model/type-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/type-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/type-com/cli/type-com-cli.yml
  title: ''
  type: CLI
  url: cli/type-com-cli.yml
- group: design
  href: https://artifacts.apis.io/type-com/conformance/type-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/type-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/type-com/llms/type-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/type-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/type-com/well-known/type-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/type-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/type-com/hosts/type-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/type-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/type-com/vendors/type-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/type-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://type.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://type.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.type.com/getting-started/create-space/index
- group: auth
  href: https://artifacts.apis.io/type-com/security/type-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/type-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://type.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.type.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.type.com/reference/type-cli/index.md
- group: commercial
  title: ''
  type: Pricing
  url: https://type.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://type.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://type.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://type.com/support
- group: company
  title: ''
  type: Blog
  url: https://type.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.type.com
coverage:
  checked: '2026-11-27'
  detail: Documentation is public but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL spec could be found on any discovered host.
  evidence:
  - status: 404
    url: https://api.type.com/openapi.json
  - status: 404
    url: https://api.type.com/openapi.yaml
  - status: 404
    url: https://docs.type.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: 'type-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://type.com/og-image.png
json_schemas:
- name: GetApiAgentsAgentidTasksTaskidResponse
  property_count: 1
  slug: type-com-get-api-agents-agentid-tasks-taskid-response
- name: GetV1IncidentsResponse
  property_count: 1
  slug: type-com-get-v1-incidents-response
jsonld:
- class_count: 2
  name: Type Com Context
  property_count: 2
  slug: type-com-context
layout: provider
modified: '2026-11-27'
name: Savvy Learn, Inc.
nav: Providers
network: true
overview: 'Savvy Learn, Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Savvy Learn, Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Savvy Learn, Inc.''s developer surface includes CLI, changelog, getting-started guide, documentation, API reference, pricing, support, and 19 more developer resources.'
plans:
- name: Savvy Learn, Inc. Plans Pricing
  plan_count: 5
  slug: type-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Savvy Learn, Inc. API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: type-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 38.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.48
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 12.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.5
    developer_ergonomics: 45.8
    discoverability: 48.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Savvy Learn, Inc. Domain Security
  slug: type-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: type-com
tags:
- Company
website: https://type.com/
---
