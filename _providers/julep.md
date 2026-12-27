---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Julep Agentic Access
  operation_count: 78
  slug: julep-agentic-access
  summary_line: 78 operations · 52 acting
api_count: 1
apis:
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Agents API from Julep — 13 operation(s) for agents.
  name: Julep Agents API
  slug: julep-agents-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Docs API from Julep — 1 operation(s) for docs.
  name: Julep Docs API
  slug: julep-docs-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Embed API from Julep — 1 operation(s) for embed.
  name: Julep Embed API
  slug: julep-embed-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Executions API from Julep — 5 operation(s) for executions.
  name: Julep Executions API
  slug: julep-executions-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Files API from Julep — 2 operation(s) for files.
  name: Julep Files API
  slug: julep-files-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Jobs API from Julep — 1 operation(s) for jobs.
  name: Julep Jobs API
  slug: julep-jobs-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Projects API from Julep — 2 operation(s) for projects.
  name: Julep Projects API
  slug: julep-projects-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Responses API from Julep — 2 operation(s) for responses.
  name: Julep Responses API
  slug: julep-responses-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Secrets API from Julep — 2 operation(s) for secrets.
  name: Julep Secrets API
  slug: julep-secrets-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Sessions API from Julep — 5 operation(s) for sessions.
  name: Julep Sessions API
  slug: julep-sessions-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Tasks API from Julep — 2 operation(s) for tasks.
  name: Julep Tasks API
  slug: julep-tasks-api
- baseURL: https://api.julep.ai/api
  baseurl_source: declared
  description: The Users API from Julep — 5 operation(s) for users.
  name: Julep Users API
  slug: julep-users-api
artifact_total: 32
collections:
- collection_type: open
  name: Julep Agents API
  slug: open-julep-agents-api
- collection_type: open
  name: Julep Agents Docs API
  slug: open-julep-docs-api
- collection_type: open
  name: Julep Agents Embed API
  slug: open-julep-embed-api
- collection_type: open
  name: Julep Agents Executions API
  slug: open-julep-executions-api
- collection_type: open
  name: Julep Agents Files API
  slug: open-julep-files-api
- collection_type: open
  name: Julep Agents Jobs API
  slug: open-julep-jobs-api
- collection_type: open
  name: Julep Agents Projects API
  slug: open-julep-projects-api
- collection_type: open
  name: Julep Agents Responses API
  slug: open-julep-responses-api
- collection_type: open
  name: Julep Agents Secrets API
  slug: open-julep-secrets-api
- collection_type: open
  name: Julep Agents Sessions API
  slug: open-julep-sessions-api
- collection_type: open
  name: Julep Agents Tasks API
  slug: open-julep-tasks-api
- collection_type: open
  name: Julep Agents Users API
  slug: open-julep-users-api
common:
- group: operate
  href: https://artifacts.apis.io/julep/rate-limits/julep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/julep-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/julep/capabilities/julep-capability-edges.yml
  title: Julep Business Capability Map
  type: CapabilityMap
  url: capabilities/julep-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.julep.ai/
- group: agent
  href: https://artifacts.apis.io/julep/mcp/julep-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/julep-mcp.yml
- group: other
  href: https://artifacts.apis.io/julep/overlays/julep-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/julep-openapi-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/julep-ai/julep/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/julep-ai/julep/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/julep-ai/julep/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/julep/security/julep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/julep-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.julep.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.julep.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.julep.ai/api-reference/agents/list-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.julep.ai/introduction/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/julep-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/julep-ai/julep
- group: build
  href: https://artifacts.apis.io/julep/packages/julep-packages.yml
  title: ''
  type: Packages
  url: packages/julep-packages.yml
- group: build
  href: https://artifacts.apis.io/julep/packages/julep-packages.yml
  title: ''
  type: SDKs
  url: packages/julep-packages.yml
- group: build
  href: https://artifacts.apis.io/julep/cli/julep-cli.yml
  title: ''
  type: CLI
  url: cli/julep-cli.yml
- group: agent
  href: https://artifacts.apis.io/julep/llms/julep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/julep-llms.txt
- group: design
  href: https://artifacts.apis.io/julep/lifecycle/julep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/julep-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/julep/changelog/julep-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/julep-changelog.yml
- group: agent
  href: https://artifacts.apis.io/julep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/julep-ai/mem-plugins
created: '2026-07-17'
description: Julep is an open-source platform for building stateful AI agents that remember past interactions and execute long-running, multi-step tasks. Its cloud API and self-hostable server expose agents, sessions, tasks, executions, documents (RAG), tools, users, projects, secrets, and files, along with a task-workflow engine that supports decisions, loops, parallel branches, and integrations to external tools and APIs. Official Python and TypeScript SDKs and a command-line interface wrap the REST API; authentication is via API key. Julep is Apache-2.0 licensed and backed by Version One Ventures.
image: https://avatars.githubusercontent.com/u/112750682?v=4
layout: provider
modified: '2026-07-19'
name: Julep
nav: Providers
network: true
overview: 'Julep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agents API, Docs API, Embed API, and 9 more. Tagged areas include Company, AI Agents, LLM, Agents, and Workflows.


  The Julep catalog on APIs.io includes 1 Spectral governance ruleset.


  Julep''s developer surface includes documentation, API reference, getting-started guide, CLI, changelog, and 18 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 0
  name: Julep Rate Limits
  slug: julep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Julep API Rules
  rule_count: 69
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 10
  slug: julep-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: base
      contribution: -1.47
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 39.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.18
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/julep/julep-2026-07-25T223304.png
security:
- kind: authentication
  name: Julep Authentication
  slug: julep-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Julep Domain Security
  slug: julep-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Chat with a Julep agent
  slug: julep-chat-with-an-agent
  url: https://artifacts.apis.io/julep/skills/julep-chat-with-an-agent.md
- name: Create and run a Julep task
  slug: julep-create-and-run-task
  url: https://artifacts.apis.io/julep/skills/julep-create-and-run-task.md
- name: Ground a Julep agent with documents (RAG)
  slug: julep-rag-search-docs
  url: https://artifacts.apis.io/julep/skills/julep-rag-search-docs.md
slug: julep
tags:
- Company
- AI Agents
- LLM
- Agents
- Workflows
- RAG
- Memory
- Orchestration
- Developer Tools
- Open Source
website: https://www.julep.ai/
---
