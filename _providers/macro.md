---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Official hosted (remote) Model Context Protocol server for Macro. Connects AI clients over OAuth to search, read and act across a Macro workspace — email, messages, tasks, docs, threads, entities and '
  name: Macro MCP Server
  slug: macro-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.macro.com/
- group: auth
  href: https://artifacts.apis.io/macro/security/macro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macro-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.macro.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.macro.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.macro.com/AI/mcp/tools/index.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.macro.com/getting-started.md
- group: operate
  title: ''
  type: Support
  url: https://docs.macro.com/support.md
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.macro.com/account/billing.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/macro-inc
- group: operate
  href: https://artifacts.apis.io/macro/changelog/macro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/macro-changelog.yml
- group: agent
  href: https://artifacts.apis.io/macro/mcp/macro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/macro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/macro/llms/macro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macro-llms.txt
- group: auth
  href: https://artifacts.apis.io/macro/authentication/macro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macro-authentication.yml
- group: design
  href: https://artifacts.apis.io/macro/conventions/macro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/macro-conventions.yml
- group: design
  href: https://artifacts.apis.io/macro/lifecycle/macro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/macro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/macro/data-model/macro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/macro-data-model.yml
- group: design
  href: https://artifacts.apis.io/macro/conformance/macro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/macro/conformance/macro-conformance.yml
  title: ''
  type: Compliance
  url: conformance/macro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/macro/security/macro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/macro-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/macro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/macro/compliance/macro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/macro-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/macro-inc/macro
created: '2026-07-17'
description: Macro is an all-in-one, keyboard-first work operating system that unifies email, team messages, documents, tasks, calls, agents, GitHub pull requests and CRM into a single fast database, linked together by @mentions and a shared AI memory. Backed by a16z and built in the open (AGPLv3, github.com/macro-inc/macro), Macro runs on AWS, is SOC 2 Type II audited, and exposes an official hosted Model Context Protocol (MCP) server so AI clients can search, read and act across a connected workspace.
image: https://avatars.githubusercontent.com/u/65687018?v=4
layout: provider
mcp_servers:
- description: 'Official hosted (remote) MCP server for Macro, the unified interface for email, messages, tasks, calls, agents, pull requests, docs and CRM linked together with shared AI memory. Lets AI clients read '
  name: Macro MCP Server
  slug: macro-mcp-server
modified: '2026-07-20'
name: Macro
nav: Providers
network: true
overview: 'Macro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Email, Collaboration, and Workspace.


  Macro''s developer surface includes documentation, API reference, getting-started guide, support, pricing, changelog, authentication, and 15 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 28.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/macro/macro-2026-07-25T225820.png
security:
- kind: authentication
  name: Macro Authentication
  slug: macro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Macro Domain Security
  slug: macro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Macro Trust Center
  slug: macro-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: macro-call-transcript-to-tasks
  slug: macro-call-transcript-to-tasks
  url: https://artifacts.apis.io/macro/skills/macro-call-transcript-to-tasks.md
- name: macro-daily-inbox-brief
  slug: macro-daily-inbox-brief
  url: https://artifacts.apis.io/macro/skills/macro-daily-inbox-brief.md
slug: macro
tags:
- Company
- Productivity
- Email
- Collaboration
- Workspace
- CRM
- Task
- AI Agents
- MCP
- Open Source
website: https://www.macro.com/
---
