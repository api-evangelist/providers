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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: EverMind Agentic Access
  operation_count: 59
  slug: evermind-ai-agentic-access
  summary_line: 59 operations · 32 acting
api_count: 3
apis:
- description: Remote MCP connector at everos-mcp.evermind.ai (OAuth sign-in with an EverOS account) and a local stdio server (uvx everos-mcp, API key) that give Claude, ChatGPT, Claude Code, Codex, Cursor and other
  name: EverOS MCP Server
  slug: everos-mcp
- baseURL: https://api.evermind.ai
  baseurl_source: declared
  description: The health API from EverMind, for health.
  name: EverMind Health API
  slug: evermind-ai-health-api
- baseURL: https://api.evermind.ai
  baseurl_source: declared
  description: The metrics API from EverMind, for metrics.
  name: EverMind Metrics API
  slug: evermind-ai-metrics-api
- baseURL: https://api.evermind.ai
  baseurl_source: declared
  description: The ome API from EverMind, for ome.
  name: EverMind Ome API
  slug: evermind-ai-ome-api
- baseURL: https://api.evermind.ai
  baseurl_source: declared
  description: The Storage API from EverMind, for storage.
  name: EverMind Storage API
  slug: evermind-ai-storage-api
- baseURL: https://api.evermind.ai
  baseurl_source: declared
  description: The Tasks API from EverMind, for tasks.
  name: EverMind Tasks API
  slug: evermind-ai-tasks-api
- baseURL: https://api.evermind.ai
  baseurl_source: declared
  description: The Knowledge API from EverMind, for knowledge.
  name: EverMind Knowledge API
  slug: evermind-ai-knowledge-api
- baseURL: https://api.evermind.ai
  baseurl_source: declared
  description: The Memory API from EverMind, for memory.
  name: EverMind Memory API
  slug: evermind-ai-memory-api
artifact_total: 33
common:
- group: auth
  title: ''
  type: Security
  url: https://evermind.ai/security-policy
- group: build
  href: https://artifacts.apis.io/evermind-ai/integrations/evermind-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/evermind-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/evermind-ai/agentic-access/evermind-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evermind-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/evermind-ai/rate-limits/evermind-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evermind-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evermind-ai/plans/evermind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evermind-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evermind-ai/rules/evermind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/evermind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/evermind-ai/json-ld/evermind-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evermind-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/evermind-ai/vocabulary/evermind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evermind-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evermind-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evermind-ai/data-model/evermind-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evermind-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/evermind-ai/cli/evermind-ai-cli.yml
  title: ''
  type: CLI
  url: cli/evermind-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/evermind-ai/changelog/evermind-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/evermind-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/evermind-ai/conventions/evermind-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evermind-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/evermind-ai/security/evermind-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/evermind-ai-trust-center.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.evermind.ai/api-reference/v1-sunset
- group: design
  href: https://artifacts.apis.io/evermind-ai/lifecycle/evermind-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evermind-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evermind-ai/errors/evermind-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evermind-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evermind-ai/conformance/evermind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evermind-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/evermind-ai/overlays/evermind-ai-everos-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evermind-ai-everos-cloud-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/evermind-ai/llms/evermind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evermind-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/evermind-ai/a2a/evermind-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/evermind-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/evermind-ai/mcp/evermind-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/evermind-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/evermind-ai/well-known/evermind-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evermind-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/evermind-ai/well-known/evermind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evermind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/evermind-ai/hosts/evermind-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/evermind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/evermind-ai/vendors/evermind-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/evermind-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/evermind-ai/packages/evermind-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/evermind-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/evermind-ai/packages/evermind-ai-packages.yml
  title: ''
  type: Packages
  url: packages/evermind-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.evermind.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evermind.ai/
- group: auth
  href: https://artifacts.apis.io/evermind-ai/authentication/evermind-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evermind-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evermind-ai/security/evermind-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evermind-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evermind-ai/security/evermind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evermind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evermind.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evermind.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evermind.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evermind.ai/cloud/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.evermind.ai/changelog/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EverMind-AI
- group: start
  title: ''
  type: SignUp
  url: https://everos.evermind.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://evermind.ai/everos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evermind.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evermind.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://evermind.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://evermind.ai/blogs
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.evermind.ai/llms.txt
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/QHQ2YYp7cH
- group: operate
  title: ''
  type: FAQ
  url: https://docs.evermind.ai/cloud/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://evermind.ai/privacy-policy
created: '2026-12-24'
description: 'EverMind builds EverOS, a memory operating system for agentic AI that gives LLM agents persistent, structured long-term memory: it extracts knowledge from conversations and multimodal data, resolves contradictions and retrieves context across sessions. EverOS runs as a managed Cloud service with a v2 Memory API at api.evermind.ai and as an Apache 2.0 open-source self-hosted server sharing the same contracts, with a Python SDK, a remote and local MCP server, knowledge bases and context retrieval. EverMind also ships EverMe, a consumer AI app built on that memory layer.'
image: https://framerusercontent.com/images/lu1o0rPpqxskGEJrWnDWRxtRhLE.png
json_schemas:
- name: Body_create_document_route_api_v1_knowledge_documents_post
  property_count: 6
  slug: evermind-ai-body-create-document-route-api-v1-knowledge-documents-post
- name: Body_replace_document_route_api_v1_knowledge_documents__doc_id__put
  property_count: 6
  slug: evermind-ai-body-replace-document-route-api-v1-knowledge-documents-doc-id-put
- name: ContextInput
  property_count: 9
  slug: evermind-ai-context-input
- name: FeedbackInput
  property_count: 7
  slug: evermind-ai-feedback-input
- name: GetInput
  property_count: 11
  slug: evermind-ai-get-input
- name: GetRequest
  property_count: 10
  slug: evermind-ai-get-request
- name: KnowledgeSearchRequest
  property_count: 7
  slug: evermind-ai-knowledge-search-request
- name: MemorizeAddRequest
  property_count: 4
  slug: evermind-ai-memorize-add-request
- name: SearchBody
  property_count: 8
  slug: evermind-ai-search-body
- name: SearchInput
  property_count: 13
  slug: evermind-ai-search-input
- name: SearchRequest
  property_count: 12
  slug: evermind-ai-search-request
- name: UpdateInput
  property_count: 7
  slug: evermind-ai-update-input
jsonld:
- class_count: 120
  name: Evermind Ai Context
  property_count: 153
  slug: evermind-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at everos-mcp.evermind.ai requiring OAuth; 8 tools listed.
  name: EverOS MCP server
  slug: everos-mcp-server
modified: '2026-12-24'
name: EverMind
nav: Providers
network: true
overview: 'EverMind publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Health API, Metrics API, Ome API, and 5 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Memory, and Long-Term Memory.


  The EverMind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EverMind''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, signup flow, and 42 more developer resources.'
plans:
- name: EverMind Plans Pricing
  plan_count: 4
  slug: evermind-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: EverMind Rate Limits
  slug: evermind-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: EverMind API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: evermind-ai-rules
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.44
  coverage:
    artifact_dirs: 29
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 73.8
    discoverability: 90.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 71.4
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EverMind Authentication
  slug: evermind-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EverMind Domain Security
  slug: evermind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EverMind Vulnerability Disclosure
  slug: evermind-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: EverMind Trust Center
  slug: evermind-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: evermind-ai-correct-or-forget
  slug: evermind-ai-correct-or-forget
  url: https://artifacts.apis.io/evermind-ai/skills/evermind-ai-correct-or-forget.md
- name: evermind-ai-knowledge-base
  slug: evermind-ai-knowledge-base
  url: https://artifacts.apis.io/evermind-ai/skills/evermind-ai-knowledge-base.md
- name: evermind-ai-remember-and-recall
  slug: evermind-ai-remember-and-recall
  url: https://artifacts.apis.io/evermind-ai/skills/evermind-ai-remember-and-recall.md
slug: evermind-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Memory
- Long-Term Memory
- MCP
- Open Source
- Knowledge Base
website: https://evermind.ai/
---
