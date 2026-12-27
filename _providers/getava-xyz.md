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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Ava provides a JSON over HTTPS API for agents and mandates. Documentation at https://getava.xyz/docs.
  name: Ava API
  slug: ava-api
- baseURL: https://ava-v4-api.fly.dev
  baseurl_source: declared
  description: 'Ava API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Ava API
  slug: getava-xyz-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/getava-xyz/capabilities/getava-xyz-capability-edges.yml
  title: Ava Business Capability Map
  type: CapabilityMap
  url: capabilities/getava-xyz-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/getava-xyz/rules/getava-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/getava-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/getava-xyz/json-ld/getava-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getava-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/getava-xyz/vocabulary/getava-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getava-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getava-xyz/data-model/getava-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getava-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/getava-xyz/conformance/getava-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getava-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getava-xyz/llms/getava-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getava-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/getava-xyz/mcp/getava-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getava-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/getava-xyz/hosts/getava-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getava-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/getava-xyz/vendors/getava-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getava-xyz-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://getava.xyz/docs
- group: company
  title: ''
  type: Blog
  url: https://getava.xyz/blog
- group: auth
  href: https://artifacts.apis.io/getava-xyz/security/getava-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getava-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getava.xyz/
created: '2026-11-09'
description: 'getava-xyz is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.getava.xyz/opengraph-image?bf4fe36aadf49779
json_schemas:
- name: GetV1AgentsAgentinstanceidRecordResponse
  property_count: 7
  slug: getava-xyz-get-v1-agents-agentinstanceid-record-response
- name: GetV1ReceiptsExecLendAave62D2A6763C984Af8Be707A58Response
  property_count: 14
  slug: getava-xyz-get-v1-receipts-exec-lend-aave62-d2-a6763-c984-af8-be707-a58-response
- name: PostV1MandatesIdEvaluateResponse
  property_count: 13
  slug: getava-xyz-post-v1-mandates-id-evaluate-response
- name: PostV1MandatesRequest
  property_count: 3
  slug: getava-xyz-post-v1-mandates-request
- name: PostV1MandatesResponse
  property_count: 15
  slug: getava-xyz-post-v1-mandates-response
- name: PostV1UsersSessionResponse
  property_count: 8
  slug: getava-xyz-post-v1-users-session-response
jsonld:
- class_count: 10
  name: Getava Xyz Context
  property_count: 66
  slug: getava-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at getava.xyz.
  name: Ava MCP Server
  slug: getava-xyz-mcp-yml
modified: '2026-11-09'
name: Ava
nav: Providers
network: true
overview: 'Ava is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Wallets, MCP, DeFi, and Execution Layer.


  The Ava catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ava''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Ava API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: getava-xyz-rules
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 18.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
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
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getava-xyz/getava-xyz-2026-12-08T211955.png
security:
- kind: domain-security
  name: Ava Domain Security
  slug: getava-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getava-xyz
tags:
- AI Agents
- Wallets
- MCP
- DeFi
- Execution Layer
- Mandates
- Receipts
website: https://getava.xyz/
---
