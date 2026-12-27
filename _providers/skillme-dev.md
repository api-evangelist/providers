---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server documented by Skill Me that lets Claude, ChatGPT, Codex, Cursor and other MCP clients search the Skill Me catalog, install skills into a library and read them back when a task needs '
  name: Skill Me MCP Connector
  slug: skill-me-mcp-connector
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/skillme-dev/plans/skillme-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillme-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/skillme-dev/cli/skillme-dev-cli.yml
  title: ''
  type: CLI
  url: cli/skillme-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/skillme-dev/changelog/skillme-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skillme-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/skillme-dev/conventions/skillme-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillme-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillme-dev/authentication/skillme-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillme-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skillme-dev/scopes/skillme-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skillme-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/skillme-dev/lifecycle/skillme-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillme-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillme-dev/conformance/skillme-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillme-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skillme-dev/llms/skillme-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillme-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/skillme-dev/mcp/skillme-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillme-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skillme-dev/well-known/skillme-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillme-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillme-dev/hosts/skillme-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skillme-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillme-dev/integrations/skillme-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skillme-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skillme-dev/vendors/skillme-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skillme-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/skillme-dev/packages/skillme-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/skillme-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/skillme-dev/packages/skillme-dev-packages.yml
  title: ''
  type: Packages
  url: packages/skillme-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/skillme-dev/security/skillme-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillme-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillme.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://skillme.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://skillme.dev/connect
- group: company
  title: ''
  type: About
  url: https://skillme.dev/about
- group: commercial
  title: ''
  type: Pricing
  url: https://skillme.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://skillme.dev/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://skillme.dev/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SkillMedev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillme.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillme.dev/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@skillme.dev
created: '2026-11-30'
description: Skill Me (skillme.dev) is a hosted catalog and connector for agent skills -- reusable SKILL.md instruction sets for Claude, Claude Code, claude.ai, ChatGPT, Codex, Cursor and Gemini in Antigravity. It runs a remote MCP server (https://skillme.dev/api/mcp) that lets MCP clients browse and search the catalog, get recommendations, install skills into a personal library and load them on demand. It offers a free public library, premium specialist packs bought once, and Skill Me Teams, a shared team library with pinned versions and private skills priced per seat.
image: https://skillme.dev/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server (the "Skill Me connector") documented by Skill Me that lets Claude, ChatGPT, Codex, Cursor and other MCP clients search the Skill Me catalog of agent skills, install skills and packs
  name: Skill Me MCP Connector
  slug: skill-me-mcp-connector
modified: '2026-11-30'
name: Skill Me
nav: Providers
network: true
overview: 'Skill Me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agent Skills, MCP, AI Agents, and Developer Tools.


  Skill Me''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 21 more developer resources.'
plans:
- name: Skill Me Plans Pricing
  plan_count: 3
  slug: skillme-dev-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Skill Me Rate Limits
  slug: skillme-dev-rate-limits
scopes:
- name: Skill Me Scopes
  scope_count: 2
  slug: skillme-dev-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 18.4
      score: 30.2
      weight: 0.15
    base: 33.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 19.0
  previous_composite: 35.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skill Me Authentication
  slug: skillme-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skill Me Domain Security
  slug: skillme-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: skillme-dev
tags:
- Company
- Agent Skills
- MCP
- AI Agents
- Developer Tools
- Prompt Library
website: https://skillme.dev/
---
