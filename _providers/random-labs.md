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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Slate is the Random Labs terminal coding agent. Developers install it from npm and drive it interactively, as a one-shot non-interactive command with JSON or JSONL output for CI, or as a self-run loca
  name: Slate
  slug: slate
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/random-labs/mcp/random-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/random-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/random-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/random-labs/cli/random-labs-cli.yml
  title: ''
  type: CLI
  url: cli/random-labs-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://randomlabs.ai/security
- group: auth
  href: https://artifacts.apis.io/random-labs/security/random-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/random-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/random-labs/authentication/random-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/random-labs-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://randomlabs.openstatus.dev/
- group: design
  href: https://artifacts.apis.io/random-labs/lifecycle/random-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/random-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/random-labs/llms/random-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/random-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/random-labs/a2a/random-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/random-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/random-labs/well-known/random-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/random-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/random-labs/hosts/random-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/random-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/random-labs/integrations/random-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/random-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/random-labs/vendors/random-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/random-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/random-labs/packages/random-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/random-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/random-labs/packages/random-labs-packages.yml
  title: ''
  type: Packages
  url: packages/random-labs-packages.yml
- group: company
  title: ''
  type: Website
  url: https://randomlabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.randomlabs.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.randomlabs.ai/en/getting-started/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entropy-research
- group: company
  title: ''
  type: Blog
  url: https://randomlabs.ai/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.randomlabs.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://randomlabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://randomlabs.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://randomlabs.ai/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://randomlabs.ai/security
- group: other
  title: ''
  type: DataResidency
  url: https://randomlabs.ai/security
- group: auth
  href: https://artifacts.apis.io/random-labs/security/random-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/random-labs-domain-security.yml
created: '2026-12-23'
description: 'Random Labs, Inc. is a Y Combinator-backed company building LLM-based systems for end-to-end software engineering. Its first product, Slate, is a generalist software agent in open beta that runs in the terminal and is built for massively parallel swarm orchestration: it splits repo-level research, coding and verification into subagents, routes each to a suitable model, and keeps long multi-hour sessions on track with its own context management. Slate is distributed as an npm CLI and documented on docs.randomlabs.ai.'
image: https://randomlabs.ai/favicon.svg
json_schemas:
- name: Slate Configuration
  property_count: 19
  slug: random-labs-slate-config
layout: provider
mcp_servers:
- description: Remote MCP server at docs.randomlabs.ai over streamable HTTP; 3 tools listed.
  name: Slate Docs MCP
  slug: slate-docs-mcp
modified: '2026-12-23'
name: Random Labs
nav: Providers
network: true
overview: 'Random Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Swarm Orchestration, Coding Agents, Developer Tools, and CLI.


  Random Labs'' developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, and 23 more developer resources.'
plans:
- name: Random Labs Plans Pricing
  plan_count: 0
  slug: random-labs-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Random Labs Rate Limits
  slug: random-labs-rate-limits
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 31.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.78
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 58.1
    discoverability: 66.7
    operational_transparency: 28.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Random Labs Authentication
  slug: random-labs-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Random Labs Domain Security
  slug: random-labs-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Random Labs Vulnerability Disclosure
  slug: random-labs-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: random-labs-randomlabs
  slug: random-labs-randomlabs
  url: https://artifacts.apis.io/random-labs/skills/random-labs-randomlabs.md
slug: random-labs
tags:
- AI Agents
- Swarm Orchestration
- Coding Agents
- Developer Tools
- CLI
- Artificial Intelligence
website: https://randomlabs.ai
---
