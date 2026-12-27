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
    auth_clarity: bearer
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 20.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FlowZap API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FlowZap API
  slug: flowzap-xyz-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/flowzap-xyz/rules/flowzap-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/flowzap-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/flowzap-xyz/json-ld/flowzap-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowzap-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowzap-xyz/vocabulary/flowzap-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowzap-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flowzap-xyz/data-model/flowzap-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowzap-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/flowzap-xyz/conformance/flowzap-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowzap-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowzap-xyz/llms/flowzap-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowzap-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/flowzap-xyz/mcp/flowzap-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flowzap-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flowzap-xyz/well-known/flowzap-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowzap-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowzap-xyz/hosts/flowzap-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowzap-xyz-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowzap.xyz/terms
- group: start
  title: ''
  type: Sandbox
  url: https://flowzap.xyz/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowzap.xyz/privacy
- group: start
  title: ''
  type: Login
  url: https://flowzap.xyz/auth/login
- group: company
  title: ''
  type: Blog
  url: https://flowzap.xyz/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://flowzap.xyz/templates/two-factor-setup-workflow
- group: docs
  title: ''
  type: APIReference
  url: https://flowzap.xyz/docs/mcp
- group: auth
  href: https://artifacts.apis.io/flowzap-xyz/security/flowzap-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowzap-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowzap.xyz/
created: '2026-11-08'
description: FlowZap provides a fast diagram builder for workflows, sequence and architecture diagrams, offering 250+ ready-to-use templates, an AI‑powered MCP server for agents, and free export to n8n and Make.com. It supports multi‑language diagrams and collaborative business diagramming.
image: https://flowzap.xyz/img/og-1200x630.png
json_schemas:
- name: PostApiAgentDiagramsRequest
  property_count: 3
  slug: flowzap-xyz-post-api-agent-diagrams-request
- name: PostApiAgentDiagramsResponse
  property_count: 10
  slug: flowzap-xyz-post-api-agent-diagrams-response
- name: PostApiFixRequest
  property_count: 2
  slug: flowzap-xyz-post-api-fix-request
- name: PostApiFixResponse
  property_count: 3
  slug: flowzap-xyz-post-api-fix-response
- name: PostApiPlaygroundCreateRequest
  property_count: 2
  slug: flowzap-xyz-post-api-playground-create-request
- name: PostApiValidateResponse
  property_count: 6
  slug: flowzap-xyz-post-api-validate-response
jsonld:
- class_count: 13
  name: Flowzap Xyz Context
  property_count: 32
  slug: flowzap-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at flowzap.xyz.
  name: FlowZap MCP Server
  slug: flowzap-xyz-mcp-yml
modified: '2026-11-08'
name: FlowZap
nav: Providers
network: true
overview: 'FlowZap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Diagramming, Artificial Intelligence, Workflows, Collaboration, and Business.


  The FlowZap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlowZap''s developer surface includes sandbox, engineering blog, getting-started guide, API reference, and 14 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: FlowZap API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: flowzap-xyz-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 26.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowzap-xyz/flowzap-xyz-2026-12-08T210112.png
security:
- kind: domain-security
  name: FlowZap Domain Security
  slug: flowzap-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowzap-xyz
tags:
- Diagramming
- Artificial Intelligence
- Workflows
- Collaboration
- Business
website: https://flowzap.xyz/
---
