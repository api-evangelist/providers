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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Osmosis Agentic Access
  operation_count: 5
  slug: osmosis-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.osmosis.ai
  baseurl_source: declared
  description: Operations for enhancing agent interactions and decisions
  name: Osmosis Agent API
  phrasing_intents:
  - id: process_agent_input_enhance_task_post
    intent: Enhance an agent's input with past knowledge
    question: How does an agent get recommendations for its input?
  phrasing_ops: 1
  slug: osmosis-agent-api
- baseURL: https://api.osmosis.ai
  baseurl_source: declared
  description: Operations for managing the knowledge base
  name: Osmosis Knowledge API
  phrasing_intents:
  - id: store_knowledge_store_knowledge_post
    intent: Store agent interaction knowledge for later analysis
    question: How does the agent learn from past user interactions?
  - id: delete_by_intent_delete_by_intent_post
    intent: Delete documents by intent similarity
    question: How do I remove knowledge documents that match a given intent?
  - id: knowledge_status_knowledge_status__job_id__get
    intent: Check a knowledge upload job
    question: Has my knowledge upload finished?
  phrasing_ops: 3
  slug: osmosis-knowledge-api
- baseURL: https://api.osmosis.ai
  baseurl_source: declared
  description: The Osmosis Agent Improvement API API from Osmosis — 1 operation(s) for osmosis agent improvement api.
  name: Osmosis Agent Improvement API
  phrasing_intents:
  - id: health_check__get
    intent: Check the agent improvement service health
    question: Is the agent improvement service up and responding?
  phrasing_ops: 1
  slug: osmosis-osmosis-agent-improvement-api-api
artifact_total: 14
asyncapis:
- description: ''
  name: Osmosis Webhooks
  slug: osmosis-webhooks
collections:
- collection_type: open
  name: Osmosis Improvement agent API
  slug: open-osmosis-agent-api
- collection_type: open
  name: Osmosis Improvement agent knowledge API
  slug: open-osmosis-knowledge-api
- collection_type: open
  name: Osmosis Improvement agent Osmosis Agent Improvement API API
  slug: open-osmosis-osmosis-agent-improvement-api-api
common:
- group: other
  href: https://artifacts.apis.io/osmosis/capabilities/osmosis-capability-edges.yml
  title: Osmosis Business Capability Map
  type: CapabilityMap
  url: capabilities/osmosis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/osmosis/overlays/osmosis-agent-improvement-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/osmosis-agent-improvement-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://osmosis.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.osmosis.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.osmosis.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.osmosis.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.osmosis.ai/platform/quickstart
- group: company
  title: ''
  type: Blog
  url: https://osmosis.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://osmosis.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Osmosis-AI
- group: start
  title: ''
  type: SignUp
  url: https://platform.osmosis.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osmosis.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://osmosis.ai/legal/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.osmosis.ai
- group: build
  href: https://artifacts.apis.io/osmosis/packages/osmosis-packages.yml
  title: ''
  type: Packages
  url: packages/osmosis-packages.yml
- group: build
  href: https://artifacts.apis.io/osmosis/packages/osmosis-packages.yml
  title: ''
  type: SDKs
  url: packages/osmosis-packages.yml
- group: build
  href: https://artifacts.apis.io/osmosis/cli/osmosis-cli.yml
  title: ''
  type: CLI
  url: cli/osmosis-cli.yml
- group: agent
  href: https://artifacts.apis.io/osmosis/mcp/osmosis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/osmosis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/osmosis/llms/osmosis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osmosis-llms.txt
- group: agent
  href: https://artifacts.apis.io/osmosis/well-known/osmosis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osmosis-well-known.yml
- group: design
  href: https://artifacts.apis.io/osmosis/conformance/osmosis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osmosis-conformance.yml
- group: design
  href: https://artifacts.apis.io/osmosis/errors/osmosis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osmosis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/osmosis/lifecycle/osmosis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/osmosis-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/osmosis/changelog/osmosis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/osmosis-changelog.yml
- group: design
  href: https://artifacts.apis.io/osmosis/conventions/osmosis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osmosis-conventions.yml
- group: design
  href: https://artifacts.apis.io/osmosis/data-model/osmosis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osmosis-data-model.yml
- group: design
  href: https://artifacts.apis.io/osmosis/asyncapi/osmosis-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/osmosis-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/osmosis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/osmosis/security/osmosis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osmosis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/osmosis/agentic-access/osmosis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osmosis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/osmosis/authentication/osmosis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osmosis-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/osmosis/terms/osmosis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/osmosis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/osmosis/privacy/osmosis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/osmosis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/osmosis/compliance/osmosis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/osmosis-compliance.yml
- group: other
  href: https://artifacts.apis.io/osmosis/eligibility/osmosis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/osmosis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/osmosis/ai-preferences/osmosis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/osmosis-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/osmosis-ai/osmosis-sdk-python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/osmosis-ai/osmosis-plugin
created: '2026-07-17'
description: Osmosis (Gulp AI Inc.) is a forward-deployed reinforcement-learning platform for post-training large language models. Teams implement an AgentWorkflow and a Grader in Python, then use the Osmosis CLI and web platform to submit evaluation and training runs (GRPO/DAPO, multi-turn tool training) that produce task-specific LoRA models which beat foundation models at a fraction of the cost. Osmosis also ships an Agent Improvement REST API for storing agent interaction knowledge and enhancing agent tasks from past interactions, an open-source Python SDK/CLI (osmosis-ai), a TypeScript logging SDK, an open-source MCP server (Osmosis-Apply), webhooks, and hosted documentation. Backed by CRV, Felicis, and Paradigm.
image: https://raw.githubusercontent.com/Osmosis-AI/osmosis-sdk-python/main/.github/osmosis-logo-light.svg
layout: provider
mcp_servers:
- description: 'An open-source Model Context Protocol server that uses the Osmosis-Apply-1.7B model (served locally via Ollama) to merge code edits into files. Integrates into AI IDE / MCP-client workflows. Requires '
  name: Osmosis MCP Server
  slug: codemerge
modified: '2026-09-16'
name: Osmosis
nav: Providers
network: true
overview: 'Osmosis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent API, Knowledge API, and Agent Improvement API. Tagged areas include Company, Artificial Intelligence, Reinforcement Learning, LLM, and Post-Training.


  The Osmosis catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Osmosis'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, CLI, and 31 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Osmosis API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: osmosis-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.78
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 58.7
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/osmosis/osmosis-2026-08-07T191013.png
security:
- kind: authentication
  name: Osmosis Authentication
  slug: osmosis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Osmosis Domain Security
  slug: osmosis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Enhance an agent task with Osmosis memory
  slug: osmosis-enhance-agent-task
  url: https://artifacts.apis.io/osmosis/skills/osmosis-enhance-agent-task.md
- name: Store and manage agent interaction knowledge
  slug: osmosis-store-and-manage-knowledge
  url: https://artifacts.apis.io/osmosis/skills/osmosis-store-and-manage-knowledge.md
slug: osmosis
tags:
- Company
- Artificial Intelligence
- Reinforcement Learning
- LLM
- Post-Training
- Model Training
- Agents
- Machine Learning
- Developer Tools
website: https://osmosis.ai/
---
