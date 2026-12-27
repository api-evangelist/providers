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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 7
  name: neruva-io Agentic Access
  operation_count: 166
  slug: neruva-io-agentic-access
  summary_line: 166 operations · 104 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Internal API for Neruva platform.
  name: Neruva Internal API
  slug: neruva-internal-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The agent-cognitive API from neruva-io — 13 operation(s) for agent-cognitive.
  name: neruva-io Agent Cognitive API
  slug: neruva-io-agent-cognitive-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The agent-federated API from neruva-io — 20 operation(s) for agent-federated.
  name: neruva-io Agent Federated API
  slug: neruva-io-agent-federated-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The audit API from neruva-io — 3 operation(s) for audit.
  name: neruva-io Audit API
  slug: neruva-io-audit-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The commons API from neruva-io — 39 operation(s) for commons.
  name: neruva-io Commons API
  slug: neruva-io-commons-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The hd-native API from neruva-io — 37 operation(s) for hd-native.
  name: neruva-io Hd Native API
  slug: neruva-io-hd-native-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The Health API from neruva-io — 1 operation(s) for health.
  name: neruva-io Health API
  slug: neruva-io-health-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The Indexes API from neruva-io — 16 operation(s) for indexes.
  name: neruva-io Indexes API
  slug: neruva-io-indexes-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The me API from neruva-io — 5 operation(s) for me.
  name: neruva-io Me API
  slug: neruva-io-me-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The Memory API from neruva-io — 1 operation(s) for memory.
  name: neruva-io Memory API
  slug: neruva-io-memory-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The Neruva API from neruva-io — 1 operation(s) for neruva.
  name: neruva-io Neruva API
  slug: neruva-io-neruva-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The pii API from neruva-io — 4 operation(s) for pii.
  name: neruva-io Pii API
  slug: neruva-io-pii-api
- baseURL: https://api.neruva.io
  baseurl_source: declared
  description: The records API from neruva-io — 12 operation(s) for records.
  name: neruva-io Records API
  slug: neruva-io-records-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/neruva-io/capabilities/neruva-io-capability-edges.yml
  title: neruva-io Business Capability Map
  type: CapabilityMap
  url: capabilities/neruva-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/neruva-io/agentic-access/neruva-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neruva-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/neruva-io/rules/neruva-io-rules.yml
  title: ''
  type: Spectral
  url: rules/neruva-io-rules.yml
- group: design
  href: https://artifacts.apis.io/neruva-io/json-ld/neruva-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neruva-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/neruva-io/vocabulary/neruva-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neruva-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/neruva-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/neruva-io/data-model/neruva-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neruva-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/neruva-io/authentication/neruva-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neruva-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/neruva-io/errors/neruva-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neruva-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neruva-io/conformance/neruva-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neruva-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/neruva-io/mcp/neruva-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/neruva-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/neruva-io/mcp/neruva-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neruva-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/neruva-io/hosts/neruva-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neruva-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/neruva-io/vendors/neruva-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neruva-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/neruva-io/packages/neruva-io-packages.yml
  title: ''
  type: SDKs
  url: packages/neruva-io-packages.yml
- group: build
  href: https://artifacts.apis.io/neruva-io/packages/neruva-io-packages.yml
  title: ''
  type: Packages
  url: packages/neruva-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neruva.io/terms/
- group: auth
  title: ''
  type: Security
  url: https://neruva.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neruva.io/privacy/
- group: auth
  href: https://artifacts.apis.io/neruva-io/security/neruva-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neruva-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neruva.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.neruva.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.neruva.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://neruva.io/#use
- group: operate
  title: ''
  type: Support
  url: https://simgen.dev/contact
- group: commercial
  href: https://artifacts.apis.io/neruva-io/terms/neruva-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neruva-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neruva-io/privacy/neruva-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neruva-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neruva-io/eligibility/neruva-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neruva-io-eligibility.yml
created: '2026-10-29'
description: Neruva provides a memory layer for AI coding agents, enabling them to recall prior decisions, facts, and session data across runs. Built for Claude Code, it offers an MCP server at api.neruva.io that stores records, knowledge graphs, causal links, analogies, and memory indexes. The platform powers the SECOND STRIKE game and supports developers to build stateful AI applications with persistent memory, versioned records, and secure storage.
image: https://neruva.io/brand/og_image.png
json_schemas:
- name: AgentRecallRequest
  property_count: 7
  slug: neruva-io-agent-recall-request
- name: AgentRememberRequest
  property_count: 10
  slug: neruva-io-agent-remember-request
- name: AnalogyRequest
  property_count: 5
  slug: neruva-io-analogy-request
- name: BlendQueryRequest
  property_count: 5
  slug: neruva-io-blend-query-request
- name: CausalAddWorldsRequest
  property_count: 5
  slug: neruva-io-causal-add-worlds-request
- name: EmbedRequest
  property_count: 1
  slug: neruva-io-embed-request
- name: EmbedResponse
  property_count: 3
  slug: neruva-io-embed-response
- name: HDCBRDescribeResponse
  property_count: 7
  slug: neruva-io-hdcbrdescribe-response
- name: IndexDescription
  property_count: 6
  slug: neruva-io-index-description
- name: IndexStats
  property_count: 4
  slug: neruva-io-index-stats
- name: KGQueryTopKRequest
  property_count: 6
  slug: neruva-io-kgquery-top-krequest
- name: KGReplaceFactRequest
  property_count: 4
  slug: neruva-io-kgreplace-fact-request
- name: ModelBeliefAddRequest
  property_count: 12
  slug: neruva-io-model-belief-add-request
- name: PIIDetectRequest
  property_count: 3
  slug: neruva-io-piidetect-request
- name: PIIDetectResponse
  property_count: 2
  slug: neruva-io-piidetect-response
- name: PIIRedactRequest
  property_count: 4
  slug: neruva-io-piiredact-request
- name: PIIRedactResponse
  property_count: 2
  slug: neruva-io-piiredact-response
- name: PIIRuleCreateRequest
  property_count: 1
  slug: neruva-io-piirule-create-request
- name: PIIRuleSummary
  property_count: 7
  slug: neruva-io-piirule-summary
- name: QueryRequest
  property_count: 7
  slug: neruva-io-query-request
- name: ReadRolesRequest
  property_count: 5
  slug: neruva-io-read-roles-request
- name: RecordQueryRequest
  property_count: 11
  slug: neruva-io-record-query-request
- name: RungIn
  property_count: 15
  slug: neruva-io-rung-in
- name: Rung
  property_count: 22
  slug: neruva-io-rung
- name: TextQueryRequest
  property_count: 6
  slug: neruva-io-text-query-request
- name: UpdateRequest
  property_count: 4
  slug: neruva-io-update-request
jsonld:
- class_count: 120
  name: Neruva Io Context
  property_count: 265
  slug: neruva-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at simgen.dev.
  name: neruva-io MCP Server
  slug: neruva-io-mcp-yml
modified: '2026-10-29'
name: neruva-io
nav: Providers
network: true
overview: 'neruva-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent Cognitive API, Agent Federated API, Audit API, and 10 more. Tagged areas include Company, Memory, Artificial Intelligence, Agents, and MCP.


  The neruva-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  neruva-io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 23 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: neruva-io API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 6
  slug: neruva-io-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.53
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 51.6
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/neruva-io/neruva-io-2026-11-03T140106.png
security:
- kind: authentication
  name: neruva-io Authentication
  slug: neruva-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: neruva-io Domain Security
  slug: neruva-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: neruva-io-hd-native
  slug: neruva-io-hd-native
  url: https://artifacts.apis.io/neruva-io/skills/neruva-io-hd-native.md
slug: neruva-io
tags:
- Company
- Memory
- Artificial Intelligence
- Agents
- MCP
website: https://neruva.io/
---
