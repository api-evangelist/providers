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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: nexos.ai Agentic Access
  operation_count: 55
  slug: nexosai-agentic-access
  summary_line: 55 operations · 34 acting
api_count: 1
apis:
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Manage agents.
  name: nexos.ai Agent Management API
  slug: nexosai-agent-management-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Manage assistants.
  name: nexos.ai Assistant Management API
  slug: nexosai-assistant-management-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Generate audio or text from audio or text input.
  name: nexos.ai Audio API
  slug: nexosai-audio-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Create and run large groups of requests asynchronously. Batches are only available for OpenAI models.
  name: nexos.ai Batches API
  slug: nexosai-batches-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Manage company budget limits.
  name: nexos.ai Budget Limit Management API
  slug: nexosai-budget-limit-management-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: List company API keys and their usage.
  name: nexos.ai Company Management API
  slug: nexosai-company-management-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Create vector embeddings for input text.
  name: nexos.ai Embeddings API
  slug: nexosai-embeddings-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Upload and manage files used by other endpoints.
  name: nexos.ai Files API
  slug: nexosai-files-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Generate images from image or text input.
  name: nexos.ai Images API
  slug: nexosai-images-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Anthropic-native Messages API for prompt-cache-preserving passthrough.
  name: nexos.ai Messages API
  slug: nexosai-messages-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: List available models.
  name: nexos.ai Models API
  slug: nexosai-models-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Create and manage model responses.
  name: nexos.ai Responses API
  slug: nexosai-responses-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Upload and manage media files.
  name: nexos.ai Storage API
  slug: nexosai-storage-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Manage teams, API keys, and models.
  name: nexos.ai Team Management API
  slug: nexosai-team-management-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Manage user API keys.
  name: nexos.ai User Management API
  slug: nexosai-user-management-api
- baseURL: https://api.nexos.ai
  baseurl_source: declared
  description: Generate a response from conversation messages.
  name: nexos.ai Chat Completions API
  slug: nexosai-chat-completions-api
artifact_total: 40
collections:
- collection_type: open
  name: Nexos AI Public API Production Agent Management API
  slug: open-nexosai-agent-management-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Assistant Management API
  slug: open-nexosai-assistant-management-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Audio API
  slug: open-nexosai-audio-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Batches API
  slug: open-nexosai-batches-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Budget Limit Management API
  slug: open-nexosai-budget-limit-management-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Chat API
  slug: open-nexosai-chat-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Company Management API
  slug: open-nexosai-company-management-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Embeddings API
  slug: open-nexosai-embeddings-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Files API
  slug: open-nexosai-files-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Images API
  slug: open-nexosai-images-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Messages API
  slug: open-nexosai-messages-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Models API
  slug: open-nexosai-models-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Responses API
  slug: open-nexosai-responses-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Storage API
  slug: open-nexosai-storage-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management Team Management API
  slug: open-nexosai-team-management-api
- collection_type: open
  name: Nexos AI Public API Production Agent Management User Management API
  slug: open-nexosai-user-management-api
common:
- group: other
  href: https://artifacts.apis.io/nexosai/capabilities/nexosai-capability-edges.yml
  title: nexos.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/nexosai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://nexos.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nexos.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexos.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexos.ai/gateway-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexos.ai/readme.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nexos.ai/changelog/changelog/latest-updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexos-ai
- group: agent
  href: https://artifacts.apis.io/nexosai/llms/nexosai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexosai-llms.txt
- group: docs
  href: https://artifacts.apis.io/nexosai/openapi/_original/nexosai-gateway-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/nexosai-gateway-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/nexosai/overlays/nexosai-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexosai-gateway-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nexosai/authentication/nexosai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexosai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nexosai/agentic-access/nexosai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexosai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nexosai/conventions/nexosai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexosai-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexosai/errors/nexosai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexosai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexosai/lifecycle/nexosai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexosai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nexosai/data-model/nexosai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexosai-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexosai/conformance/nexosai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexosai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.nexos.ai/
- group: auth
  href: https://artifacts.apis.io/nexosai/security/nexosai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexosai-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/nexosai/mcp/nexosai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nexosai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nexosai/well-known/nexosai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexosai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nexosai/security/nexosai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexosai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nexosai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/nexosai/compliance/nexosai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nexosai-compliance.yml
created: '2026-07-17'
description: nexos.ai is an enterprise AI platform and OpenAI-compatible AI gateway that unifies many large language model providers behind a single API key and governed workspace. Its Gateway API exposes chat completions, responses, messages, embeddings, images, audio (speech, transcription, translation), batches, files, and storage, alongside management surfaces for models and fallbacks, teams, users, agents, assistants, companies, API keys, and per-company/team/user budget limits. Organizations get guardrails, observability, smart routing across models, agents (Agent Builder with human-in-the-loop approvals), and integrations with tools like Slack, Atlassian, GitHub, Google Workspace, and Microsoft 365. Founded by the team behind Nord Security and backed by Index Ventures and Creandum. This profile was enriched from the provider's public docs at docs.nexos.ai.
image: https://nexos.ai/
layout: provider
modified: '2026-07-20'
name: nexos.ai
nav: Providers
network: true
overview: 'nexos.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Agent Management API, Assistant Management API, Audio API, and 13 more. Tagged areas include Company, Artificial Intelligence, LLM, AI Gateway, and Machine Learning.


  The nexos.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  nexos.ai''s developer surface includes documentation, API reference, getting-started guide, changelog, authentication, and 20 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: nexos.ai API Rules
  rule_count: 52
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 9
  slug: nexosai-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.45
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/nexosai/nexosai-2026-08-07T185156.png
security:
- kind: authentication
  name: nexos.ai Authentication
  slug: nexosai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: nexos.ai Domain Security
  slug: nexosai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: nexos.ai Trust Center
  slug: nexosai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: Generate a chat completion via the nexos.ai Gateway
  slug: nexosai-chat-completion
  url: https://artifacts.apis.io/nexosai/skills/nexosai-chat-completion.md
- name: Create text embeddings via the nexos.ai Gateway
  slug: nexosai-embeddings
  url: https://artifacts.apis.io/nexosai/skills/nexosai-embeddings.md
- name: Provision and rotate nexos.ai team API keys
  slug: nexosai-manage-team-api-keys
  url: https://artifacts.apis.io/nexosai/skills/nexosai-manage-team-api-keys.md
slug: nexosai
tags:
- Company
- Artificial Intelligence
- LLM
- AI Gateway
- Machine Learning
- Embeddings
- Agents
- Developer Tools
- OpenAI-Compatible
website: https://nexos.ai/
---
