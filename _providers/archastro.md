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
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 2
  name: Archastro Agentic Access
  operation_count: 129
  slug: archastro-agentic-access
  summary_line: 129 operations · 66 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Activity Feed API from Archastro — 1 operation(s) for activity feed.
  name: Archastro Activity Feed API
  slug: archastro-activity-feed-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Agents API from Archastro — 17 operation(s) for agents.
  name: Archastro Agents API
  slug: archastro-agents-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The auth API from Archastro — 9 operation(s) for auth.
  name: Archastro Auth API
  slug: archastro-auth-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Files API from Archastro — 2 operation(s) for files.
  name: Archastro Files API
  slug: archastro-files-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The s2s API from Archastro — 2 operation(s) for s2s.
  name: Archastro S2s API
  slug: archastro-s2s-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Slack Channel Bindings API from Archastro — 2 operation(s) for slack channel bindings.
  name: Archastro Slack Channel Bindings API
  slug: archastro-slack-channel-bindings-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Teams API from Archastro — 11 operation(s) for teams.
  name: Archastro Teams API
  slug: archastro-teams-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Threads API from Archastro — 10 operation(s) for threads.
  name: Archastro Threads API
  slug: archastro-threads-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Users API from Archastro — 7 operation(s) for users.
  name: Archastro Users API
  slug: archastro-users-api
- baseURL: https://developers.archastro.ai
  baseurl_source: declared
  description: The Oauth API from Archastro — 5 operation(s) for oauth.
  name: Archastro OAUTH API
  slug: archastro-oauth-api
artifact_total: 27
asyncapis:
- description: ''
  name: Archastro Webhooks
  slug: archastro-webhooks
collections:
- collection_type: open
  name: ArchAstro Platform Activity Feed API
  slug: open-archastro-activity-feed-api
- collection_type: open
  name: ArchAstro Platform Activity Feed Agents API
  slug: open-archastro-agents-api
- collection_type: open
  name: ArchAstro Platform Activity Feed auth API
  slug: open-archastro-auth-api
- collection_type: open
  name: ArchAstro Platform Activity Feed Files API
  slug: open-archastro-files-api
- collection_type: open
  name: ArchAstro Platform Activity Feed Oauth API
  slug: open-archastro-oauth-api
- collection_type: open
  name: ArchAstro Platform Activity Feed s2s API
  slug: open-archastro-s2s-api
- collection_type: open
  name: ArchAstro Platform Activity Feed Slack Channel Bindings API
  slug: open-archastro-slack-channel-bindings-api
- collection_type: open
  name: ArchAstro Platform Activity Feed Teams API
  slug: open-archastro-teams-api
- collection_type: open
  name: ArchAstro Platform Activity Feed Threads API
  slug: open-archastro-threads-api
- collection_type: open
  name: ArchAstro Platform Activity Feed Users API
  slug: open-archastro-users-api
common:
- group: other
  href: https://artifacts.apis.io/archastro/capabilities/archastro-capability-edges.yml
  title: Archastro Business Capability Map
  type: CapabilityMap
  url: capabilities/archastro-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.archastro.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.archastro.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.archastro.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.archastro.ai/docs/start-here/getting-started
- group: auth
  href: https://artifacts.apis.io/archastro/authentication/archastro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archastro-authentication.yml
- group: build
  href: https://artifacts.apis.io/archastro/packages/archastro-packages.yml
  title: ''
  type: SDKs
  url: packages/archastro-packages.yml
- group: build
  href: https://artifacts.apis.io/archastro/packages/archastro-packages.yml
  title: ''
  type: Packages
  url: packages/archastro-packages.yml
- group: build
  href: https://artifacts.apis.io/archastro/cli/archastro-cli.yml
  title: ''
  type: CLI
  url: cli/archastro-cli.yml
- group: agent
  href: https://artifacts.apis.io/archastro/mcp/archastro-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/archastro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/archastro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/archastro/sandbox/archastro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/archastro-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/archastro/well-known/archastro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archastro-well-known.yml
- group: agent
  href: https://artifacts.apis.io/archastro/llms/archastro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archastro-llms.txt
- group: operate
  href: https://artifacts.apis.io/archastro/changelog/archastro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/archastro-changelog.yml
- group: design
  href: https://artifacts.apis.io/archastro/lifecycle/archastro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archastro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/archastro/conventions/archastro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archastro-conventions.yml
- group: design
  href: https://artifacts.apis.io/archastro/conventions/archastro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/archastro-conventions.yml
- group: design
  href: https://artifacts.apis.io/archastro/errors/archastro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/archastro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/archastro/data-model/archastro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/archastro-data-model.yml
- group: design
  href: https://artifacts.apis.io/archastro/conformance/archastro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archastro-conformance.yml
- group: design
  href: https://artifacts.apis.io/archastro/asyncapi/archastro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/archastro-webhooks.yml
- group: other
  href: https://artifacts.apis.io/archastro/overlays/archastro-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/archastro-platform-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/archastro/security/archastro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archastro-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/archastro/agentic-access/archastro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/archastro-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArchAstro
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archastro.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archastro.ai/privacy
- group: company
  title: ''
  type: Website
  url: https://archastro.ai
- group: commercial
  href: https://artifacts.apis.io/archastro/terms/archastro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archastro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archastro/privacy/archastro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archastro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archastro/eligibility/archastro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archastro-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/archagents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/archdev
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/redline
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/archastro
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/astroshots
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/agent-rooms
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/archagents-solution-examples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/beads-harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/diptych
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/gloss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/groundwork
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/archastro/intern
created: '2026-07-17'
description: 'ArchAstro is a Seattle-area startup building a runtime for cross-company AI agents: privacy-aware agents deployed on both sides of a business relationship that collaborate on integrations, migrations, upgrades, onboarding, testing, and bug fixes, with shared test visibility and human approval gates. The ArchAstro Platform API is an agent-first developer control plane covering users, teams, agents, routines, threads, messages, knowledge, tools, installations, workflows, sandboxes, integrations, and inbound webhooks, with first-party TypeScript and Python SDKs and a CLI. Founded in 2026 by engineering veterans from Microsoft, Stripe, Statsig, and Meta; backed by a $6.2M pre-seed.'
image: https://archastro.ai/og-image.png
layout: provider
modified: '2026-07-18'
name: Archastro
nav: Providers
network: true
overview: 'Archastro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Activity Feed API, Agents API, Auth API, and 7 more. Tagged areas include Company, AI Agents, Developer Platform, Automation, and Integration.


  The Archastro catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Archastro''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, sandbox, changelog, and 37 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Archastro API Rules
  rule_count: 52
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 15
  slug: archastro-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 46.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.74
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 62.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/archastro/archastro-2026-07-25T201021.png
security:
- kind: authentication
  name: Archastro Authentication
  slug: archastro-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Archastro Domain Security
  slug: archastro-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: Create and deploy an ArchAstro agent
  slug: archastro-create-and-deploy-agent
  url: https://artifacts.apis.io/archastro/skills/archastro-create-and-deploy-agent.md
- name: Start a thread with an agent and follow the conversation
  slug: archastro-start-thread-with-agent
  url: https://artifacts.apis.io/archastro/skills/archastro-start-thread-with-agent.md
slug: archastro
tags:
- Company
- AI Agents
- Developer Platform
- Automation
- Integration
- MCP
- Workflows
website: https://archastro.ai
---
