---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Mnemoverse Agentic Access
  operation_count: 36
  slug: mnemoverse-com-agentic-access
  summary_line: 36 operations · 20 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://core.mnemoverse.com
  baseurl_source: declared
  conformant_ops: 2
  description: The health API from Mnemoverse — 2 operation(s) for health.
  name: Mnemoverse Health API
  phrasing_intents:
  - id: health_api_v1_health_get
    intent: Check that the process is alive
    question: Is the Mnemoverse process up right now?
  - id: ready_api_v1_ready_get
    intent: Check that the service is ready to serve
    question: Is the Mnemoverse service ready to take traffic?
  phrasing_ops: 2
  slug: mnemoverse-com-health-api
- baseURL: https://core.mnemoverse.com
  baseurl_source: declared
  conformant_ops: 1
  description: Mnemoverse Core memory extensions for batch write and read, structured query, atom chains, lookup by external reference, export and readiness, on core.mnemoverse.com.
  name: Mnemoverse Memory V1 API
  phrasing_intents:
  - id: get_atom_api_v1_memory_atoms__atom_id__get
    intent: Get a single memory atom by ID
    question: How do I fetch one memory atom's full details by its ID?
  - id: health_ready_api_v1_health_ready_get
    intent: Check Mnemoverse readiness
    question: Is Mnemoverse ready for traffic right now?
  - id: write_batch_api_v1_memory_write_batch_post
    intent: Write up to 500 memory atoms in one batch
    question: How do I store many memories in a single request?
  - id: read_batch_api_v1_memory_read_batch_post
    intent: Read up to 50 memory queries in one batch
    question: Can I run several memory reads in one request?
  - id: query_memory_api_v1_memory_query_post
    intent: Query memories with filters and metadata
    question: How do I find memories about a topic across domains?
  - id: get_atom_chain_api_v1_memory_atoms__atom_id__chain_get
    intent: Get the full revision chain of an atom
    question: How do I see every revision of a memory atom?
  - id: get_atom_by_external_ref_api_v1_memory_atoms_by_external_ref_post
    intent: Resolve a memory atom by external reference
    question: How do I find a memory atom using an external reference?
  - id: export_memories_api_v1_memory_export_get
    intent: Export all memories as JSONL
    question: How do I download every memory for my organization?
  phrasing_ops: 8
  slug: mnemoverse-com-memory-v1-api
- baseURL: https://core.mnemoverse.com
  baseurl_source: declared
  description: The vault API from Mnemoverse — 2 operation(s) for vault.
  name: Mnemoverse Vault API
  phrasing_intents:
  - id: create_secret_api_v1_vault_secrets_post
    intent: Store a vault secret
    question: How do I store a secret in the vault?
  - id: list_secrets_api_v1_vault_secrets_get
    intent: List my vault secrets
    question: Which vault secrets do I have stored?
  - id: fetch_sealed_by_alias_api_v1_vault_secrets_by_alias__alias__get
    intent: Read a sealed vault secret
    question: How do I read the sealed value of a secret by its alias?
  - id: retire_secret_api_v1_vault_secrets_by_alias__alias__delete
    intent: Retire a vault secret
    question: How do I retire a secret so it can't be read?
  - id: replace_secret_api_v1_vault_secrets_by_alias__alias__put
    intent: Replace a vault secret
    question: How do I rotate a secret's value?
  phrasing_ops: 5
  slug: mnemoverse-com-vault-api
- description: Core API providing memory operations and other services.
  name: Mnemoverse Core API
  slug: mnemoverse-com-core-api
- baseURL: https://core.mnemoverse.com
  baseurl_source: declared
  description: The Memory API from Mnemoverse, for memory.
  name: Mnemoverse Memory API
  phrasing_intents:
  - id: write_memory_api_v1_memory_write_post
    intent: Store a new memory atom
    question: How do I store a new lesson or preference so it persists across sessions?
  - id: write_batch_legacy
    intent: Store many memory atoms in one request
    question: Can I store several memories in a single request?
  - id: read_memory_api_v1_memory_read_post
    intent: Search memory with a natural language query
    question: How do I find memories that answer a question I just asked?
  - id: read_graph_api_v1_memory_graph_post
    intent: Read the concept association graph
    question: Which concepts are most strongly associated with a given seed concept?
  - id: recent_memory_api_v1_memory_recent_post
    intent: List the newest memories
    question: What is the newest memory I wrote?
  - id: feedback_api_v1_memory_feedback_post
    intent: Rate memories as helpful or harmful
    question: How do I tell the system which retrieved memories were useful?
  - id: consolidate_api_v1_memory_consolidate_post
    intent: Run soft consolidation
    question: How do I run consolidation on a domain?
  - id: list_rooms_for_agent_api_v1_memory_rooms_get
    intent: List rooms the agent can use
    question: Which rooms does my agent account own or belong to?
  phrasing_ops: 17
  slug: mnemoverse-com-memory-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/mnemoverse-com/overlays/mnemoverse-com-health-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mnemoverse-com-health-api-phrasing-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/mnemoverse-com/finops/mnemoverse-com-finops.yml
  title: ''
  type: FinOps
  url: finops/mnemoverse-com-finops.yml
- group: build
  href: https://artifacts.apis.io/mnemoverse-com/integrations/mnemoverse-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mnemoverse-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mnemoverse-com/capabilities/mnemoverse-com-capability-edges.yml
  title: Mnemoverse Business Capability Map
  type: X-CapabilityMap
  url: capabilities/mnemoverse-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/mnemoverse-com/mcp/mnemoverse-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mnemoverse-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/mnemoverse-com/well-known/mnemoverse-com-cursor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mnemoverse-com-cursor-security.txt
- group: auth
  href: https://artifacts.apis.io/mnemoverse-com/well-known/mnemoverse-com-sigma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mnemoverse-com-sigma-security.txt
- group: auth
  href: https://artifacts.apis.io/mnemoverse-com/well-known/mnemoverse-com-open-vsx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mnemoverse-com-open-vsx-security.txt
- group: agent
  href: https://artifacts.apis.io/mnemoverse-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mnemoverse-com/mcp/mnemoverse-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mnemoverse-com-mcp.yml
- group: design
  href: https://artifacts.apis.io/mnemoverse-com/errors/mnemoverse-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mnemoverse-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/mnemoverse-com/agentic-access/mnemoverse-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mnemoverse-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mnemoverse-com/plans/mnemoverse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mnemoverse-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mnemoverse-com/rules/mnemoverse-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mnemoverse-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mnemoverse-com/json-ld/mnemoverse-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mnemoverse-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mnemoverse-com/vocabulary/mnemoverse-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mnemoverse-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mnemoverse-com/data-model/mnemoverse-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mnemoverse-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mnemoverse-com/changelog/mnemoverse-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mnemoverse-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://mnemoverse.com/docs/api/security
- group: auth
  href: https://artifacts.apis.io/mnemoverse-com/authentication/mnemoverse-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mnemoverse-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mnemoverse-com/conformance/mnemoverse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mnemoverse-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mnemoverse-com/llms/mnemoverse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mnemoverse-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mnemoverse-com/a2a/mnemoverse-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mnemoverse-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/mnemoverse-com/well-known/mnemoverse-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mnemoverse-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mnemoverse-com/well-known/mnemoverse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mnemoverse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mnemoverse-com/hosts/mnemoverse-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mnemoverse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mnemoverse-com/vendors/mnemoverse-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mnemoverse-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/mnemoverse-com/packages/mnemoverse-com-packages.yml
  title: ''
  type: SDKs
  url: packages/mnemoverse-com-packages.yml
- group: build
  href: https://artifacts.apis.io/mnemoverse-com/packages/mnemoverse-com-packages.yml
  title: ''
  type: Packages
  url: packages/mnemoverse-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mnemoverse.com/docs/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://mnemoverse.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mnemoverse.com/docs/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://mnemoverse.com/pricing
- group: start
  title: ''
  type: Login
  url: https://console.mnemoverse.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mnemoverse
- group: docs
  title: ''
  type: Documentation
  url: https://mnemoverse.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://mnemoverse.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://mnemoverse.com/docs/api/chatgpt
- group: docs
  title: ''
  type: APIReference
  url: https://mnemoverse.com/docs/llms.txt
- group: auth
  href: https://artifacts.apis.io/mnemoverse-com/security/mnemoverse-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mnemoverse-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mnemoverse-com/security/mnemoverse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mnemoverse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mnemoverse.com/
- group: commercial
  href: https://artifacts.apis.io/mnemoverse-com/terms/mnemoverse-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mnemoverse-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mnemoverse-com/privacy/mnemoverse-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mnemoverse-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mnemoverse-com/eligibility/mnemoverse-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mnemoverse-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mnemoverse-com/ai-preferences/mnemoverse-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mnemoverse-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mnemoverse-com/data-license/mnemoverse-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mnemoverse-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mnemoverse/agent-memory-discipline
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mnemoverse/mnemoverse-vscode
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mnemoverse/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mnemoverse/cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mnemoverse.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Mnemoverse provides a persistent memory API for AI agents, enabling them to write preferences or lessons once and recall them across a wide range of tools such as Claude, Cursor, ChatGPT, VS Code, Python SDKs, and any HTTP client. The service offers a generous free tier with 1,000 queries per day, supports both OAuth and API key authentication, and includes advanced features like Hebbian associations, feedback‑driven recall tuning, cross‑platform SDKs, and detailed usage analytics. It aims to simplify stateful interactions for LLM‑driven applications, providing reliable, low‑latency storage that scales with developer needs.
finops:
- has_sources: true
  method: derived
  name: Mnemoverse Finops
  primary_unit: subscription
  service_category: ''
  slug: mnemoverse-com-finops
  template: false
image: https://mnemoverse.com/assets/images/mnemoverse-com-og-image.jpg
json_schemas:
- name: AtomChainSchema
  property_count: 4
  slug: mnemoverse-com-atom-chain-schema
- name: AtomDetailSchema
  property_count: 17
  slug: mnemoverse-com-atom-detail-schema
- name: CreateSecretRequest
  property_count: 6
  slug: mnemoverse-com-create-secret-request
- name: CreateSecretResponse
  property_count: 2
  slug: mnemoverse-com-create-secret-response
- name: FeedbackRequest
  property_count: 2
  slug: mnemoverse-com-feedback-request
- name: GraphRequestSchema
  property_count: 5
  slug: mnemoverse-com-graph-request-schema
- name: GraphResponseSchema
  property_count: 4
  slug: mnemoverse-com-graph-response-schema
- name: HealthResponseSchema
  property_count: 3
  slug: mnemoverse-com-health-response-schema
- name: QueryRequestSchema
  property_count: 9
  slug: mnemoverse-com-query-request-schema
- name: ReadRequestSchema
  property_count: 21
  slug: mnemoverse-com-read-request-schema
- name: ReadRequest
  property_count: 4
  slug: mnemoverse-com-read-request
- name: ReadResponseSchema
  property_count: 6
  slug: mnemoverse-com-read-response-schema
- name: ReadResponse
  property_count: 2
  slug: mnemoverse-com-read-response
- name: ReadyResponseSchema
  property_count: 8
  slug: mnemoverse-com-ready-response-schema
- name: RecentRequestSchema
  property_count: 9
  slug: mnemoverse-com-recent-request-schema
- name: ReplaceSecretRequest
  property_count: 5
  slug: mnemoverse-com-replace-secret-request
- name: ReplaceSecretResponse
  property_count: 4
  slug: mnemoverse-com-replace-secret-response
- name: RetireSecretResponse
  property_count: 3
  slug: mnemoverse-com-retire-secret-response
- name: SealedSecretResponse
  property_count: 2
  slug: mnemoverse-com-sealed-secret-response
- name: StatsResponse
  property_count: 7
  slug: mnemoverse-com-stats-response
- name: WriteBatchResponseSchema
  property_count: 3
  slug: mnemoverse-com-write-batch-response-schema
- name: WriteRequestSchema
  property_count: 9
  slug: mnemoverse-com-write-request-schema
- name: WriteRequest
  property_count: 3
  slug: mnemoverse-com-write-request
- name: WriteResponse
  property_count: 4
  slug: mnemoverse-com-write-response
jsonld:
- class_count: 8
  name: Mnemoverse Com Context
  property_count: 23
  slug: mnemoverse-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mnemoverse.com requiring OAuth.
  name: Mnemoverse MCP Server
  slug: mnemoverse-com-mcp-yml
modified: '2026-12-02'
name: Mnemoverse
nav: Providers
network: true
overview: 'Mnemoverse publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Memory V1 API, Vault API, and 2 more. Tagged areas include Company, Artificial Intelligence, Memory, and Persistent.


  The Mnemoverse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mnemoverse''s developer surface includes changelog, authentication, support, pricing, documentation, getting-started guide, API reference, and 45 more developer resources.'
plans:
- name: Mnemoverse Plans Pricing
  plan_count: 4
  slug: mnemoverse-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Mnemoverse API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 5
  slug: mnemoverse-com-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.61
  coverage:
    artifact_dirs: 39
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.6
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 52.9
    discoverability: 81.7
    operational_transparency: 28.6
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mnemoverse-com/mnemoverse-com-2026-11-03T135822.png
security:
- kind: authentication
  name: Mnemoverse Authentication
  slug: mnemoverse-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mnemoverse Domain Security
  slug: mnemoverse-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mnemoverse Vulnerability Disclosure
  slug: mnemoverse-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: agent-memory-discipline
  slug: agent-memory-discipline
- name: memory-catch-up
  slug: memory-catch-up
- name: memory-onboard
  slug: memory-onboard
- name: memory-save
  slug: memory-save
- name: memory-search
  slug: memory-search
- name: mnemoverse-docs
  slug: mnemoverse-docs
- name: setup
  slug: setup
slug: mnemoverse-com
tags:
- Company
- Artificial Intelligence
- Memory
- Persistent
website: https://mnemoverse.com/
---
