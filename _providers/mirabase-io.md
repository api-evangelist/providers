---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 3
  name: Mirabase Agentic Access
  operation_count: 164
  slug: mirabase-io-agentic-access
  summary_line: 164 operations · 74 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server over Streamable HTTP for Mirabase Cloud, authenticated by OAuth 2.1 sign-in or an API key; its mira.* tools each make /v2 Developer API requests for files, retrieval, branches
  name: Mirabase MCP Server
  slug: mirabase-mcp-server
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Issue, list, revoke, and rotate the keys that authenticate requests.
  name: Mirabase API keys API
  slug: mirabase-io-api-keys-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: The record of governance and access events.
  name: Mirabase Audit API
  slug: mirabase-io-audit-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'Prepaid tokens: the balance, its ledger, buying a pack, the price sheet, the monthly budget, alerts and the usage breakdown. These operations exist only on deployments that sell tokens.'
  name: Mirabase Billing API
  slug: mirabase-io-billing-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Copy-on-write branches of a Space, with checkpoints, diff, and merge.
  name: Mirabase Branches API
  slug: mirabase-io-branches-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: The ordered change feed of a Space, and a summary of recent activity.
  name: Mirabase Changes API
  slug: mirabase-io-changes-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: The two documents that describe this API, served without credentials.
  name: Mirabase Discovery API
  slug: mirabase-io-discovery-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'Entries reached by id: content, versions, processing, the trash, and erasure.'
  name: Mirabase Entries API
  slug: mirabase-io-entries-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'Files reached by path: read, write, edit, delete, and their history.'
  name: Mirabase Files API
  slug: mirabase-io-files-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Who the calling key is and what it can do.
  name: Mirabase Identity API
  slug: mirabase-io-identity-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'Add a source that has no path: a URL, text, or a conversation.'
  name: Mirabase Ingest API
  slug: mirabase-io-ingest-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'Work that outlives a request: read its status and result.'
  name: Mirabase Jobs API
  slug: mirabase-io-jobs-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: What a Space's documents say, read as a map, items with their evidence, table aggregates and source dossiers. These operations exist only on deployments that enable the knowledge layer.
  name: Mirabase Knowledge API
  slug: mirabase-io-knowledge-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: The same API as Model Context Protocol tools, for Agents.
  name: Mirabase MCP API
  slug: mirabase-io-mcp-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'The governed list of memories: write, review, correct, forget, and trace them to their sources.'
  name: Mirabase Memories API
  slug: mirabase-io-memories-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Offline memory consolidation. These operations exist only on deployments that enable it.
  name: Mirabase Memory dreaming API
  slug: mirabase-io-memory-dreaming-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: The people and Agents of an account, and the capabilities each can hold.
  name: Mirabase Principals API
  slug: mirabase-io-principals-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: The Processing API from Mirabase, for processing.
  name: Mirabase Processing API
  slug: mirabase-io-processing-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Changes an Agent proposes to files it does not own, and their review.
  name: Mirabase Proposals API
  slug: mirabase-io-proposals-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: The account's recent API requests and the traces of retrieval calls.
  name: Mirabase Request logs API
  slug: mirabase-io-request-logs-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Search, context packs, and cited answers over what the key can read.
  name: Mirabase Retrieval API
  slug: mirabase-io-retrieval-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Read-only, point-in-time views of a whole Space.
  name: Mirabase Snapshots API
  slug: mirabase-io-snapshots-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Spaces, which keep one end user's or project's data apart, and their members.
  name: Mirabase Spaces API
  slug: mirabase-io-spaces-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'Task records: how an agent got a task done, derived from a structured trace and kept as a versioned file. These operations exist only on deployments that enable them.'
  name: Mirabase Tasks API
  slug: mirabase-io-tasks-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Export a Space's files as an archive, and import an archive into a Space.
  name: Mirabase Transfers API
  slug: mirabase-io-transfers-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: 'The directory tree of a Space: list it, and make, move, copy, delete, and restore paths.'
  name: Mirabase Tree API
  slug: mirabase-io-tree-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Multipart uploads for files over 16 MiB.
  name: Mirabase Uploads API
  slug: mirabase-io-uploads-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Metered usage per Space and the limits this deployment enforces.
  name: Mirabase Usage API
  slug: mirabase-io-usage-api
- baseURL: https://api.mirabase.io
  baseurl_source: declared
  description: Subscriptions that deliver a Space's change feed to a URL you run.
  name: Mirabase Webhooks API
  slug: mirabase-io-webhooks-api
artifact_total: 58
asyncapis:
- description: ''
  name: Mirabase Io Webhooks
  slug: mirabase-io-webhooks
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/mirabase/mirabase/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/mirabase-io/security/mirabase-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mirabase-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/mirabase-io/agentic-access/mirabase-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mirabase-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mirabase-io/rate-limits/mirabase-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mirabase-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mirabase-io/plans/mirabase-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mirabase-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/rules/mirabase-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mirabase-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/json-ld/mirabase-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mirabase-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mirabase-io/vocabulary/mirabase-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mirabase-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mirabase-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/asyncapi/mirabase-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mirabase-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/data-model/mirabase-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mirabase-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mirabase-io/cli/mirabase-io-cli.yml
  title: ''
  type: CLI
  url: cli/mirabase-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mirabase-io/changelog/mirabase-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mirabase-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/conventions/mirabase-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mirabase-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/conventions/mirabase-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mirabase-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://mirabase.io/developers/conventions#deprecation
- group: design
  href: https://artifacts.apis.io/mirabase-io/lifecycle/mirabase-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mirabase-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/errors/mirabase-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mirabase-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/errors/mirabase-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mirabase-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mirabase-io/conformance/mirabase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mirabase-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mirabase-io/llms/mirabase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mirabase-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mirabase-io/mcp/mirabase-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mirabase-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mirabase-io/mcp/mirabase-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mirabase-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mirabase-io/well-known/mirabase-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mirabase-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mirabase-io/hosts/mirabase-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mirabase-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mirabase-io/integrations/mirabase-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mirabase-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mirabase-io/vendors/mirabase-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mirabase-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mirabase-io/packages/mirabase-io-packages.yml
  title: ''
  type: Packages
  url: packages/mirabase-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@mirabase/sdk
- group: auth
  href: https://artifacts.apis.io/mirabase-io/authentication/mirabase-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mirabase-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mirabase.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mirabase.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mirabase.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://mirabase.io/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mirabase.io/developers/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mirabase.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mirabase
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mirabase/mirabase
- group: operate
  title: ''
  type: Roadmap
  url: https://mirabase.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://mirabase.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mirabase.io/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mirabase.io/developers/privacy
- group: operate
  title: ''
  type: Support
  url: https://mirabase.io/developers/contact
- group: start
  title: ''
  type: SignUp
  url: https://console.mirabase.io/
- group: auth
  href: https://artifacts.apis.io/mirabase-io/security/mirabase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirabase-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mirabase.io/developers/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://mirabase.io/developers/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://mirabase.io/developers/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://mirabase.io/developers/privacy
created: '2026-12-25'
description: 'Mirabase is context infrastructure for AI agents: one REST API and MCP server for versioned files (Entries with immutable Versions, copy-on-write branches and proposals), the knowledge extracted from them, hybrid search and cited answers, token-budgeted context packs, and long-term memory. The engine is open source under Apache-2.0 and self-hostable; Mirabase Cloud is the hosted service, provided by Miramira (Shanghai) Co., Ltd. with data stored in Singapore.'
image: https://mirabase.io/seo/mirabase-io-card.jpg?v=20261123
json_schemas:
- name: DevAnswerRequest
  property_count: 19
  slug: mirabase-io-dev-answer-request
- name: DevContextRequest
  property_count: 18
  slug: mirabase-io-dev-context-request
- name: DevContextResponse
  property_count: 17
  slug: mirabase-io-dev-context-response
- name: DevEntry
  property_count: 18
  slug: mirabase-io-dev-entry
- name: DevMemory
  property_count: 24
  slug: mirabase-io-dev-memory
- name: DevSearchRequest
  property_count: 17
  slug: mirabase-io-dev-search-request
jsonld:
- class_count: 120
  name: Mirabase Io Context
  property_count: 357
  slug: mirabase-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.mirabase.io over streamable HTTP requiring OAuth; 40 tools listed.
  name: Mirabase MCP Server
  slug: mirabase-mcp-server
modified: '2026-12-25'
name: Mirabase
nav: Providers
network: true
overview: 'Mirabase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including API keys API, Audit API, Billing API, and 26 more. Tagged areas include Company, AI Agents, Agent Memory, Context Engineering, and Retrieval.


  The Mirabase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mirabase''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: Mirabase Plans Pricing
  plan_count: 3
  slug: mirabase-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 12
  name: Mirabase Rate Limits
  slug: mirabase-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Mirabase API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 17
  slug: mirabase-io-rules
score:
  band: exemplar
  composite: 80.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.77
      facet: regulatory
      mean: 15.1
      score: 46.9
      weight: 0.15
    - against: peer mean
      contribution: 7.07
      facet: upsert
      mean: 7.06
      score: 77.8
      weight: 0.1
    base: 69.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.9
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 83.4
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 77.8
security:
- kind: authentication
  name: Mirabase Authentication
  slug: mirabase-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mirabase Domain Security
  slug: mirabase-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mirabase Vulnerability Disclosure
  slug: mirabase-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 13
skills:
- name: mirabase-access
  slug: mirabase-io-access
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-access.md
- name: mirabase-branches
  slug: mirabase-io-branches
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-branches.md
- name: mirabase-files
  slug: mirabase-io-files
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-files.md
- name: inkos-with-mirabase
  slug: mirabase-io-inkos-with-mirabase
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-inkos-with-mirabase.md
- name: mirabase-knowledge-base
  slug: mirabase-io-knowledge-base
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-knowledge-base.md
- name: mirabase-memories
  slug: mirabase-io-memories
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-memories.md
- name: mirabase-project-memory
  slug: mirabase-io-project-memory
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-project-memory.md
- name: mirabase-recall
  slug: mirabase-io-recall
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-recall.md
- name: mirabase-recover
  slug: mirabase-io-recover
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-recover.md
- name: mirabase
  slug: mirabase-io-router
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-router.md
- name: mirabase-setup
  slug: mirabase-io-setup
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-setup.md
- name: mirabase-sync
  slug: mirabase-io-sync
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-sync.md
- name: mirabase-team
  slug: mirabase-io-team
  url: https://artifacts.apis.io/mirabase-io/skills/mirabase-io-team.md
slug: mirabase-io
tags:
- Company
- AI Agents
- Agent Memory
- Context Engineering
- Retrieval
- RAG
- MCP
- Knowledge Base
- Open Source
- Search
website: https://mirabase.io/
---
