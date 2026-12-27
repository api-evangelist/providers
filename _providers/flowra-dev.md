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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 2
  name: Flowra Agentic Access
  operation_count: 147
  slug: flowra-dev-agentic-access
  summary_line: 147 operations · 83 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: OAuth and API key configs for toolkits
  name: Flowra Auth Configs API
  slug: flowra-dev-auth-configs-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Live browser sessions and view
  name: Flowra Browser API
  slug: flowra-dev-browser-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Threads and streaming agent runs
  name: Flowra Chat API
  slug: flowra-dev-chat-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: OAuth connected accounts and link creation
  name: Flowra Connected Accounts API
  slug: flowra-dev-connected-accounts-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: End-user identities inside a project (x-username)
  name: Flowra External Users API
  slug: flowra-dev-external-users-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Upload, list, and download files
  name: Flowra File API
  slug: flowra-dev-file-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: RAG knowledge collections
  name: Flowra Knowledge API
  slug: flowra-dev-knowledge-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: List AI models and generate completions
  name: Flowra LLM API
  slug: flowra-dev-llm-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: MCP server management
  name: Flowra MCP API
  slug: flowra-dev-mcp-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Ephemeral and durable code sandboxes
  name: Flowra Sandbox API
  slug: flowra-dev-sandbox-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Browse, create, import, and install skills
  name: Flowra Skills API
  slug: flowra-dev-skills-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Collections and documents
  name: Flowra Table API
  slug: flowra-dev-table-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: List and search toolkits
  name: Flowra Toolkits API
  slug: flowra-dev-toolkits-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: List, execute, and manage tools
  name: Flowra Tools API
  slug: flowra-dev-tools-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Schedule and event-based trigger instances
  name: Flowra Triggers API
  slug: flowra-dev-triggers-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Credit balance and usage ledger for the project API key
  name: Flowra Usage API
  slug: flowra-dev-usage-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: User profile
  name: Flowra Users API
  slug: flowra-dev-users-api
- baseURL: https://flowra.dev
  baseurl_source: declared
  description: Create, run, and inspect workflows and agents
  name: Flowra Workflow & Agent API
  slug: flowra-dev-workflow-agent-api
artifact_total: 95
common:
- group: other
  href: https://artifacts.apis.io/flowra-dev/capabilities/flowra-dev-capability-edges.yml
  title: Flowra Business Capability Map
  type: CapabilityMap
  url: capabilities/flowra-dev-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flowra.dev/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flowra.dev/api-reference/users/get-current-user-profile
- group: agent
  href: https://artifacts.apis.io/flowra-dev/agentic-access/flowra-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flowra-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flowra-dev/plans/flowra-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowra-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowra-dev/rules/flowra-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/flowra-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/flowra-dev/json-ld/flowra-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowra-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowra-dev/vocabulary/flowra-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowra-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flowra-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flowra-dev/data-model/flowra-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowra-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/flowra-dev/cli/flowra-dev-cli.yml
  title: ''
  type: CLI
  url: cli/flowra-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/flowra-dev/security/flowra-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flowra-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowra-dev/authentication/flowra-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowra-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/flowra-dev/errors/flowra-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowra-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flowra-dev/conformance/flowra-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowra-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowra-dev/llms/flowra-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowra-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/flowra-dev/a2a/flowra-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flowra-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/flowra-dev/well-known/flowra-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowra-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/flowra-dev/well-known/flowra-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowra-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowra-dev/hosts/flowra-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowra-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowra-dev/vendors/flowra-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowra-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/flowra-dev/packages/flowra-dev-packages.yml
  title: ''
  type: Packages
  url: packages/flowra-dev-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@flowra/sdk
- group: start
  title: ''
  type: Login
  url: https://flowra.dev/login
- group: auth
  href: https://artifacts.apis.io/flowra-dev/security/flowra-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowra-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowra-dev/security/flowra-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowra-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowra.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flowra.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://flowra.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://flowra.dev/support
- group: company
  title: ''
  type: Blog
  url: https://flowra.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://flowra.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowra.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowra.dev/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://flowra.dev/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowradev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flowradev/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.flowra.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.flowra.dev/.well-known/skills/index.json
created: '2026-11-08'
description: Flowra provides an AI‑driven platform that lets users create intelligent agents and automated workflows from a single natural‑language sentence. The service connects to over a thousand applications, enabling approval of risky steps, scheduling, and execution across messengers, websites, and custom integrations. Flowra’s low‑code environment empowers both technical and non‑technical teams to build, test, and deploy AI agents that streamline business processes, improve productivity, and reduce manual effort.
image: https://flowra.dev/og.jpg
json_schemas:
- name: AiModelResponseDtoArraySuccessResponse
  property_count: 3
  slug: flowra-dev-ai-model-response-dto-array-success-response
- name: AuthConfigItemDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-auth-config-item-dto-paginated-response
- name: AuthConfigItemDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-auth-config-item-dto-success-response
- name: ChatDto
  property_count: 5
  slug: flowra-dev-chat-dto
- name: ChatThreadDto
  property_count: 6
  slug: flowra-dev-chat-thread-dto
- name: CollectionDocumentsResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-collection-documents-response-dto-success-response
- name: CollectionInfoDtoArraySuccessResponse
  property_count: 3
  slug: flowra-dev-collection-info-dto-array-success-response
- name: CollectionInfoDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-collection-info-dto-success-response
- name: ConnectedAccountItemDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-connected-account-item-dto-success-response
- name: CreateAuthConfigDto
  property_count: 2
  slug: flowra-dev-create-auth-config-dto
- name: CreateAuthConfigResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-create-auth-config-response-dto-success-response
- name: CreateConnectedAccountDto
  property_count: 5
  slug: flowra-dev-create-connected-account-dto
- name: CreateConnectedAccountLinkResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-create-connected-account-link-response-dto-success-response
- name: CreateConnectedAccountResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-create-connected-account-response-dto-success-response
- name: CreateMcpServerDto
  property_count: 9
  slug: flowra-dev-create-mcp-server-dto
- name: CreateSandboxSessionDto
  property_count: 4
  slug: flowra-dev-create-sandbox-session-dto
- name: CreateSkillDto
  property_count: 9
  slug: flowra-dev-create-skill-dto
- name: CreateThreadDto
  property_count: 1
  slug: flowra-dev-create-thread-dto
- name: DeletedBooleanDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-deleted-boolean-dto-success-response
- name: ExposeViaMcpDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-expose-via-mcp-dto-success-response
- name: ExternalUserResponseDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-external-user-response-dto-paginated-response
- name: ExternalUserResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-external-user-response-dto-success-response
- name: FileResponseDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-file-response-dto-paginated-response
- name: FileStorageBreakdownDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-file-storage-breakdown-dto-success-response
- name: GenerateExternalUserDto
  property_count: 1
  slug: flowra-dev-generate-external-user-dto
- name: GenerateTextDto
  property_count: 5
  slug: flowra-dev-generate-text-dto
- name: GetConnectedAccountsGroupedResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-get-connected-accounts-grouped-response-dto-success-response
- name: GetConnectedAccountsResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-get-connected-accounts-response-dto-success-response
- name: IdDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-id-dto-success-response
- name: ImportSkillFromGithubDto
  property_count: 2
  slug: flowra-dev-import-skill-from-github-dto
- name: InstallSkillFromRegistryDto
  property_count: 5
  slug: flowra-dev-install-skill-from-registry-dto
- name: JsonSuccessResponse
  property_count: 3
  slug: flowra-dev-json-success-response
- name: KnowledgeChunksPageDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-knowledge-chunks-page-dto-success-response
- name: KnowledgeCollectionDetailDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-knowledge-collection-detail-dto-success-response
- name: KnowledgeCollectionInfoDtoArraySuccessResponse
  property_count: 3
  slug: flowra-dev-knowledge-collection-info-dto-array-success-response
- name: KnowledgeCollectionInfoDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-knowledge-collection-info-dto-success-response
- name: KnowledgeSearchResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-knowledge-search-response-dto-success-response
- name: KnowledgeSourceDtoArraySuccessResponse
  property_count: 3
  slug: flowra-dev-knowledge-source-dto-array-success-response
- name: McpRequestDto
  property_count: 4
  slug: flowra-dev-mcp-request-dto
- name: McpServerConfigDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-mcp-server-config-dto-success-response
- name: McpServerResponseDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-mcp-server-response-dto-paginated-response
- name: McpServerResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-mcp-server-response-dto-success-response
- name: PruneOldestFilesResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-prune-oldest-files-response-dto-success-response
- name: PublicToolkitDetailDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-public-toolkit-detail-dto-success-response
- name: SandboxEphemeralDto
  property_count: 4
  slug: flowra-dev-sandbox-ephemeral-dto
- name: SandboxEphemeralResponseDto
  property_count: 6
  slug: flowra-dev-sandbox-ephemeral-response-dto
- name: SandboxEphemeralResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-sandbox-ephemeral-response-dto-success-response
- name: SandboxSessionExecuteDto
  property_count: 4
  slug: flowra-dev-sandbox-session-execute-dto
- name: SandboxSessionResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-sandbox-session-response-dto-success-response
- name: SearchThreadsDto
  property_count: 4
  slug: flowra-dev-search-threads-dto
- name: SimpleSuccessResponseDto
  property_count: 2
  slug: flowra-dev-simple-success-response-dto
- name: SkillResponseDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-skill-response-dto-paginated-response
- name: SkillResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-skill-response-dto-success-response
- name: StreamThreadRunDto
  property_count: 10
  slug: flowra-dev-stream-thread-run-dto
- name: StringSuccessResponse
  property_count: 3
  slug: flowra-dev-string-success-response
- name: ThreadHistoryDto
  property_count: 4
  slug: flowra-dev-thread-history-dto
- name: ThreadReplyModeDto
  property_count: 1
  slug: flowra-dev-thread-reply-mode-dto
- name: ToolDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-tool-dto-paginated-response
- name: ToolResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-tool-response-dto-success-response
- name: ToolkitSuccessResponse
  property_count: 3
  slug: flowra-dev-toolkit-success-response
- name: ToolkitWithToolsItemDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-toolkit-with-tools-item-dto-paginated-response
- name: UpdateMcpServerDto
  property_count: 9
  slug: flowra-dev-update-mcp-server-dto
- name: UpdateSkillDto
  property_count: 9
  slug: flowra-dev-update-skill-dto
- name: WorkflowListItemDtoPaginatedResponse
  property_count: 10
  slug: flowra-dev-workflow-list-item-dto-paginated-response
- name: WorkflowResponseDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-workflow-response-dto-success-response
- name: WorkflowStatisticsDtoSuccessResponse
  property_count: 3
  slug: flowra-dev-workflow-statistics-dto-success-response
jsonld:
- class_count: 120
  name: Flowra Dev Context
  property_count: 347
  slug: flowra-dev-context
layout: provider
modified: '2026-11-08'
name: Flowra
nav: Providers
network: true
overview: 'Flowra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Auth Configs API, Browser API, Chat API, and 15 more. Tagged areas include Artificial Intelligence, Automation, Workflows, Low-Code, and Integration.


  The Flowra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flowra''s developer surface includes getting-started guide, API reference, CLI, authentication, documentation, support, engineering blog, and 32 more developer resources.'
plans:
- name: Flowra Plans Pricing
  plan_count: 3
  slug: flowra-dev-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Flowra API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 9
  slug: flowra-dev-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/flowra-dev/flowra-dev-2026-12-08T210100.png
security:
- kind: authentication
  name: Flowra Authentication
  slug: flowra-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flowra Domain Security
  slug: flowra-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Flowra Vulnerability Disclosure
  slug: flowra-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: flowra-dev-create-and-execute-tool
  slug: flowra-dev-create-and-execute-tool
  url: https://artifacts.apis.io/flowra-dev/skills/flowra-dev-create-and-execute-tool.md
- name: flowra-dev-create-and-list-documents
  slug: flowra-dev-create-and-list-documents
  url: https://artifacts.apis.io/flowra-dev/skills/flowra-dev-create-and-list-documents.md
- name: flowra-dev-manage-and-run-workflow
  slug: flowra-dev-manage-and-run-workflow
  url: https://artifacts.apis.io/flowra-dev/skills/flowra-dev-manage-and-run-workflow.md
- name: flowra-dev-manage-connected-accounts
  slug: flowra-dev-manage-connected-accounts
  url: https://artifacts.apis.io/flowra-dev/skills/flowra-dev-manage-connected-accounts.md
slug: flowra-dev
tags:
- Artificial Intelligence
- Automation
- Workflows
- Low-Code
- Integration
website: https://flowra.dev/
---
