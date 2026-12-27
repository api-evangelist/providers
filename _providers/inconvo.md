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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 21.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Inconvo API as documented
  name: Inconvo API
  slug: inconvo-api-2
- baseURL: https://app.inconvo.ai
  baseurl_source: declared
  description: Inconvo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Inconvo API
  slug: inconvo-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/inconvo/rules/inconvo-rules.yml
  title: ''
  type: Spectral
  url: rules/inconvo-rules.yml
- group: design
  href: https://artifacts.apis.io/inconvo/json-ld/inconvo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inconvo-context.jsonld
- group: design
  href: https://artifacts.apis.io/inconvo/vocabulary/inconvo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inconvo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inconvo/data-model/inconvo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inconvo-data-model.yml
- group: build
  href: https://artifacts.apis.io/inconvo/cli/inconvo-cli.yml
  title: ''
  type: CLI
  url: cli/inconvo-cli.yml
- group: auth
  href: https://artifacts.apis.io/inconvo/authentication/inconvo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inconvo-authentication.yml
- group: design
  href: https://artifacts.apis.io/inconvo/conformance/inconvo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inconvo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inconvo/llms/inconvo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inconvo-llms.txt
- group: other
  href: https://artifacts.apis.io/inconvo/hosts/inconvo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inconvo-hosts.yml
- group: other
  href: https://artifacts.apis.io/inconvo/vendors/inconvo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inconvo-vendors.yml
- group: build
  href: https://artifacts.apis.io/inconvo/packages/inconvo-packages.yml
  title: ''
  type: SDKs
  url: packages/inconvo-packages.yml
- group: build
  href: https://artifacts.apis.io/inconvo/packages/inconvo-packages.yml
  title: ''
  type: Packages
  url: packages/inconvo-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://inconvo.com/docs/cli
- group: company
  title: ''
  type: Blog
  url: https://inconvo.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://inconvo.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://inconvo.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/inconvo/security/inconvo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inconvo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inconvo.com
coverage:
  checked: '2026-12-17'
  detail: Documentation provides a Base URL but no publicly accessible OpenAPI spec.
  evidence:
  - status: 0
    url: https://app.inconvo.ai/api/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Inconvo is a developer platform that enables teams to build reliable data agents for querying production databases using semantic models, fine‑grained permissions, and structured outputs. The service integrates with existing data stacks, offering a low‑code interface and API‑first design to accelerate data‑driven applications while ensuring security and compliance. Backed by Y‑Combinator, Inconvo aims to simplify data access across cloud and on‑prem environments, providing robust tooling for developers and data engineers alike.
image: https://inconvo.com/home-og.png
json_schemas:
- name: GetApiV1AgentsAgt123ConversationsConvoAbc123Response
  property_count: 3
  slug: inconvo-get-api-v1-agents-agt123-conversations-convo-abc123-response
- name: GetApiV1AgentsAgt123ConversationsResponse
  property_count: 2
  slug: inconvo-get-api-v1-agents-agt123-conversations-response
- name: PostAgentsAgentidConversationsRequest
  property_count: 2
  slug: inconvo-post-agents-agentid-conversations-request
- name: PostAgentsAgentidDatasetsContextContextkeyContextvalueReques
  property_count: 2
  slug: inconvo-post-agents-agentid-datasets-context-contextkey-contextvalue-reques
- name: PostAgentsAgentidDatasetsUserUseridentifierRequest
  property_count: 2
  slug: inconvo-post-agents-agentid-datasets-user-useridentifier-request
- name: PostAgentsAgentidMcpserversMcpserveridTenantsRequest
  property_count: 1
  slug: inconvo-post-agents-agentid-mcpservers-mcpserverid-tenants-request
jsonld:
- class_count: 25
  name: Inconvo Context
  property_count: 12
  slug: inconvo-context
layout: provider
modified: '2026-12-17'
name: Inconvo
nav: Providers
network: true
overview: 'Inconvo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Platform, Developer Tools, and Integration.


  The Inconvo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inconvo''s developer surface includes CLI, authentication, documentation, engineering blog, API reference, getting-started guide, and 12 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Inconvo API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 5
  slug: inconvo-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 58.1
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 27.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Inconvo Authentication
  slug: inconvo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Inconvo Domain Security
  slug: inconvo-domain-security
  summary_line: TLSv1.3
slug: inconvo
tags:
- Data
- Platform
- Developer Tools
- Integration
website: https://inconvo.com
---
