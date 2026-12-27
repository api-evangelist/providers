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
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Mem0 Agentic Access
  operation_count: 65
  slug: mem0-agentic-access
  summary_line: 65 operations · 35 acting
api_count: 1
apis:
- description: The Mem0 Platform API provides hosted memory services for AI agents, exposing endpoints for adding, searching, retrieving, updating, and deleting memories, plus entities, events, organizations, projec
  name: Mem0 Platform API
  slug: platform-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The agents API from Mem0 — 1 operation(s) for agents.
  name: Mem0 Agents API
  phrasing_intents:
  - id: agents_create
    intent: Create an agent
    question: How do I create a new agent?
  phrasing_ops: 1
  slug: mem0-agents-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The apps API from Mem0 — 1 operation(s) for apps.
  name: Mem0 Apps API
  phrasing_intents:
  - id: apps_create
    intent: Create a new app
    question: How do I create a new app in Mem0?
  phrasing_ops: 1
  slug: mem0-apps-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The entities API from Mem0 — 3 operation(s) for entities.
  name: Mem0 Entities API
  phrasing_intents:
  - id: entities_list
    intent: List knowledge entities
    question: What knowledge entities do I have in a project?
  - id: entities_filters_list
    intent: List entity filters
    question: What filters can I apply to entity lists?
  - id: entities_read
    intent: Get an entity
    question: How do I look up a single agent or app by ID?
  - id: entities_delete
    intent: Delete an entity
    question: Can I delete an agent or app?
  phrasing_ops: 4
  slug: mem0-entities-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The events API from Mem0 — 2 operation(s) for events.
  name: Mem0 Events API
  phrasing_intents:
  - id: events_list
    intent: List events for my organization and project
    question: What events have happened in my organization and project?
  - id: event_read
    intent: Get a single event by ID
    question: How do I look up one event by its ID?
  phrasing_ops: 2
  slug: mem0-events-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The exports API from Mem0 — 2 operation(s) for exports.
  name: Mem0 Exports API
  phrasing_intents:
  - id: exports_create
    intent: Export memories to a structured file
    question: How do I export my memories as a CSV or JSON file?
  - id: exports_list
    intent: Get the latest memory export
    question: Where do I download the memory export I just created?
  phrasing_ops: 2
  slug: mem0-exports-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The feedback API from Mem0 — 1 operation(s) for feedback.
  name: Mem0 Feedback API
  phrasing_intents:
  - id: submit_feedback
    intent: Give feedback on a memory
    question: Can I tell Mem0 whether a memory was helpful?
  phrasing_ops: 1
  slug: mem0-feedback-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The memories API from Mem0 — 12 operation(s) for memories.
  name: Mem0 Memories API
  phrasing_intents:
  - id: memories_list
    intent: List memories (v1)
    question: How do I list all memories stored for a user or agent?
  - id: memories_create
    intent: Add memories to a user or agent
    question: How do I store a conversation as memories for an agent?
  - id: memories_delete_all
    intent: Delete memories by filter
    question: How do I clear all memories for a user?
  - id: memories_list_v2
    intent: List memories with a v2 search body
    question: How do I list memories using the v2 search body format?
  - id: memories_events_list
    intent: List memory events
    question: Where can I see the event history of memory changes?
  - id: memories_search_create
    intent: Search memories with a v1 search body
    question: How do I semantically search memories with the v1 search body?
  - id: memories_search_v2
    intent: Search memories with a v2 search body
    question: How do I search memories with the v2 search body?
  - id: memories_list_v3
    intent: List memories
    question: How do I list memories stored by an agent or app?
  phrasing_ops: 17
  slug: mem0-memories-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The organizations API from Mem0 — 3 operation(s) for organizations.
  name: Mem0 Organizations API
  phrasing_intents:
  - id: organizations_read
    intent: List organizations
    question: Which organizations do I have access to?
  - id: create_organization
    intent: Create an organization
    question: How do I create a new organization?
  - id: get_organization
    intent: Get an organization
    question: What details are stored for one organization?
  - id: delete_organization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: get_organization_members
    intent: List an organization's members
    question: Who are the members of an organization?
  - id: update_organization_member_role
    intent: Change a member's role in an organization
    question: How do I promote or demote an existing member?
  - id: add_organization_member
    intent: Add a member to an organization
    question: How do I invite a new member to an organization?
  - id: remove_organization_member
    intent: Remove a member from an organization
    question: How do I remove a member from an organization?
  phrasing_ops: 8
  slug: mem0-organizations-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The Project API from Mem0 — 1 operation(s) for project.
  name: Mem0 Project API
  phrasing_intents:
  - id: deleteProjectMember
    intent: Remove a member from a project
    question: How do I remove a member from a project?
  phrasing_ops: 1
  slug: mem0-project-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The projects API from Mem0 — 3 operation(s) for projects.
  name: Mem0 Projects API
  phrasing_intents:
  - id: get_projects
    intent: List projects in an organization
    question: What projects exist under my organization?
  - id: create_project
    intent: Create a project in an organization
    question: How do I create a new project under my organization?
  - id: get_project
    intent: Get a project's details
    question: What are the settings of a specific project?
  - id: update_project
    intent: Update a project's settings
    question: Can I rename a project or change its description?
  - id: delete_project
    intent: Delete a project and its data
    question: How do I delete a project and all its related data?
  - id: get_project_members
    intent: List members of a project
    question: Who are the members of a project?
  - id: add_project_member
    intent: Add a member to a project
    question: How do I invite a teammate to a project?
  - id: update_project_member
    intent: Change a member's role in a project
    question: Can I promote or demote someone on a project team?
  phrasing_ops: 8
  slug: mem0-projects-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The runs API from Mem0 — 1 operation(s) for runs.
  name: Mem0 Runs API
  phrasing_intents:
  - id: runs_create
    intent: Create an agent run
    question: How do I start a new agent run?
  phrasing_ops: 1
  slug: mem0-runs-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The stats API from Mem0 — 1 operation(s) for stats.
  name: Mem0 Stats API
  phrasing_intents:
  - id: stats_list
    intent: Get my memory usage statistics
    question: How many memories have I created?
  phrasing_ops: 1
  slug: mem0-stats-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The users API from Mem0 — 1 operation(s) for users.
  name: Mem0 Users API
  phrasing_intents:
  - id: users_create
    intent: Create a user
    question: How do I create a new user account?
  phrasing_ops: 1
  slug: mem0-users-api
- baseURL: https://api.mem0.ai
  baseurl_source: declared
  description: The webhooks API from Mem0 — 2 operation(s) for webhooks.
  name: Mem0 Webhooks API
  phrasing_intents:
  - id: get_project_webhooks
    intent: List a project's webhooks
    question: Which webhooks are configured for my project?
  - id: create_webhook
    intent: Create a webhook for a project
    question: How do I send project events to my own URL with a webhook?
  - id: update_webhook
    intent: Update an existing webhook
    question: How do I change the URL of a webhook I already have?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing by deleting it?
  phrasing_ops: 4
  slug: mem0-webhooks-api
- baseURL: https://api.mem0.ai/
  baseurl_source: declared
  description: The dream API from Mem0 — 7 operation(s) for dream.
  name: Mem0 Dream API
  phrasing_intents:
  - id: get_dream_config
    intent: Get a project's Dream configuration
    question: Is background synthesis on for my project's Dream?
  - id: update_dream_config
    intent: Turn Dream synthesis on or off
    question: How do I turn background synthesis on for a project?
  - id: get_dream_stats
    intent: Get Dream lifecycle and synthesis counts
    question: How many memories has Dream synthesized for my project?
  - id: get_dream_activity
    intent: List Dream's add and merge activity
    question: What memories has Dream added or merged recently?
  - id: get_dream_runs
    intent: List Dream synthesis runs
    question: When did Dream last synthesize memories for my project?
  - id: get_dream_run_memories
    intent: Page the memories in a Dream run
    question: What memories did a particular Dream run synthesize?
  - id: get_dream_memory_sources
    intent: Show a synthesized memory's source memories
    question: Which memories did a synthesized memory come from?
  - id: dream_preview
    intent: Preview what Dream would synthesize
    question: What scope would Dream analyze for my project without running anything?
  phrasing_ops: 8
  slug: mem0-dream-api
- baseURL: https://api.mem0.ai/
  baseurl_source: declared
  description: The Profiles API from Mem0 — 4 operation(s) for profiles.
  name: Mem0 Profiles API
  phrasing_intents:
  - id: profiles_read
    intent: Get a user's memory profile
    question: How do I read a user's memory profile?
  - id: profiles_settings_read
    intent: Get project profile settings
    question: What profile settings are enabled for my project?
  - id: profiles_settings_update
    intent: Update project profile settings
    question: How do I turn user profile generation on or off for my project?
  - id: profiles_create_job
    intent: Generate user profiles
    question: How do I generate profiles for a batch of users?
  - id: profiles_get_job
    intent: Check a profile generation job
    question: Has my profile generation job finished?
  phrasing_ops: 5
  slug: mem0-profiles-api
artifact_total: 40
collections:
- collection_type: open
  name: Mem0 API Docs agents API
  slug: open-mem0-agents-api
- collection_type: open
  name: Mem0 API Docs agents apps API
  slug: open-mem0-apps-api
- collection_type: open
  name: Mem0 API Docs agents entities API
  slug: open-mem0-entities-api
- collection_type: open
  name: Mem0 API Docs agents events API
  slug: open-mem0-events-api
- collection_type: open
  name: Mem0 API Docs agents exports API
  slug: open-mem0-exports-api
- collection_type: open
  name: Mem0 API Docs agents feedback API
  slug: open-mem0-feedback-api
- collection_type: open
  name: Mem0 API Docs agents memories API
  slug: open-mem0-memories-api
- collection_type: open
  name: Mem0 API Docs agents organizations API
  slug: open-mem0-organizations-api
- collection_type: open
  name: Mem0 API Docs agents Project API
  slug: open-mem0-project-api
- collection_type: open
  name: Mem0 API Docs agents projects API
  slug: open-mem0-projects-api
- collection_type: open
  name: Mem0 API Docs agents runs API
  slug: open-mem0-runs-api
- collection_type: open
  name: Mem0 API Docs agents stats API
  slug: open-mem0-stats-api
- collection_type: open
  name: Mem0 API Docs agents users API
  slug: open-mem0-users-api
- collection_type: open
  name: Mem0 API Docs agents webhooks API
  slug: open-mem0-webhooks-api
- collection_type: open
  name: Mem0 API Docs
  slug: open-mem0
common:
- group: commercial
  href: https://artifacts.apis.io/mem0/plans/mem0-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mem0-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mem0/rate-limits/mem0-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mem0-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mem0/finops/mem0-finops.yml
  title: ''
  type: FinOps
  url: finops/mem0-finops.yml
- group: other
  href: https://artifacts.apis.io/mem0/capabilities/mem0-capability-edges.yml
  title: Mem0 Business Capability Map
  type: CapabilityMap
  url: capabilities/mem0-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mem0ai/mem0/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mem0ai/mem0/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/mem0ai/mem0/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/mem0ai/mem0/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/mem0ai/mem0/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/mem0/agentic-access/mem0-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mem0-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mem0/security/mem0-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mem0-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mem0/authentication/mem0-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mem0-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mem0.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mem0.ai
- group: company
  title: ''
  type: Blog
  url: https://mem0.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mem0ai
- group: commercial
  title: ''
  type: Pricing
  url: https://mem0.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mem0.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mem0.ai/privacy
- group: operate
  title: ''
  type: Discord
  url: https://mem0.dev/DiD
- group: other
  title: ''
  type: X
  url: https://x.com/mem0ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mem0
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.mem0.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/mem0/terms/mem0-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mem0-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mem0/privacy/mem0-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mem0-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mem0/eligibility/mem0-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mem0-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mem0/ai-preferences/mem0-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mem0-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mem0/data-license/mem0-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mem0-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mem0ai/openmemory
created: '2026-05-23'
description: Mem0 is a memory infrastructure layer that gives AI agents and applications persistent context across sessions. The platform automatically condenses chat history into compact memories that reduce tokens and latency while preserving the right context for retrieval. Mem0 offers both a managed cloud platform and a permissively licensed open source project, with multi-tenant organizations, projects, users, and webhooks. It integrates with most popular agent frameworks including LangChain, LangGraph, CrewAI, AutoGen, LlamaIndex, the OpenAI Agents SDK, and the Vercel AI SDK. Enterprise features cover SOC 2, HIPAA, BYOK, auditable logging, and observability for production agent deployments.
finops:
- has_sources: true
  method: derived
  name: Mem0 Finops
  primary_unit: ''
  service_category: ''
  slug: mem0-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mem0.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.mem0.ai over HTTP.
  name: Mem0 MCP Server
  slug: mem0
modified: '2026-05-23'
name: Mem0
nav: Providers
network: true
overview: 'Mem0 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents API, Apps API, Entities API, and 14 more. Tagged areas include Memory, AI Agents, Agent Memory, Context, and LLM.


  The Mem0 catalog on APIs.io includes 1 Spectral governance ruleset.


  Mem0''s developer surface includes authentication, documentation, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Mem0 Plans Pricing
  plan_count: 2
  slug: mem0-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Mem0 Rate Limits
  slug: mem0-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Mem0 API Rules
  rule_count: 61
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 13
  slug: mem0-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: base
      contribution: 4.68
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.65
  coverage:
    artifact_dirs: 29
    catalog_earned: 51.5
    catalog_earned_first_party: 8.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 13.6
    contract_quality: 56.6
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 100.0
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 16
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mem0/mem0-2026-06-20T185233.png
security:
- kind: authentication
  name: Mem0 Authentication
  slug: mem0-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mem0 Domain Security
  slug: mem0-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mem0
tags:
- Memory
- AI Agents
- Agent Memory
- Context
- LLM
- Retrieval
- Vectors
- LangChain
- CrewAI
- AutoGen
- LlamaIndex
- Open Source
- Infrastructure
website: https://mem0.ai
---
