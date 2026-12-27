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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Actimate's hosted remote MCP server (Streamable HTTP) that lets an AI assistant such as Claude, ChatGPT, Grok, Gemini CLI, Cursor or VS Code read and change the signed-in user's Actimate tasks, habits
  name: Actimate MCP Server
  slug: actimate-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/actimateai-io/plans/actimateai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actimateai-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/actimateai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/actimateai-io/cli/actimateai-io-cli.yml
  title: ''
  type: CLI
  url: cli/actimateai-io-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://www.actimate.io/privacy
- group: auth
  href: https://artifacts.apis.io/actimateai-io/authentication/actimateai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/actimateai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/actimateai-io/scopes/actimateai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/actimateai-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/actimateai-io/llms/actimateai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actimateai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/actimateai-io/mcp/actimateai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/actimateai-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/actimateai-io/well-known/actimateai-io-web-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/actimateai-io-web-security.txt
- group: auth
  href: https://artifacts.apis.io/actimateai-io/well-known/actimateai-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/actimateai-io-security.txt
- group: agent
  href: https://artifacts.apis.io/actimateai-io/well-known/actimateai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/actimateai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/actimateai-io/hosts/actimateai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/actimateai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/actimateai-io/integrations/actimateai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/actimateai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/actimateai-io/vendors/actimateai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/actimateai-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/actimateai-io/packages/actimateai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/actimateai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/actimateai-io/packages/actimateai-io-packages.yml
  title: ''
  type: Packages
  url: packages/actimateai-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/actimateai-io/security/actimateai-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/actimateai-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/actimateai-io/security/actimateai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actimateai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.actimate.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.actimate.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.actimate.io/integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://www.actimate.io/integrations/claude-code
- group: operate
  title: ''
  type: Support
  url: https://www.actimate.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.actimate.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.actimateai.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.actimate.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.actimate.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.actimate.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ActimateAI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ActimateAI/actimate-plugin
- group: other
  title: ''
  type: X
  url: https://x.com/actimateai
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/actimateai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.actimate.io/consumer-health-privacy
created: '2026-12-24'
description: Actimate, from ActimateAI LLC, is an ADHD planner built around Pia, an AI accountability partner that learns what a user is fighting, builds a daily plan and checks in to help them follow through, available on iPhone, Android and the web. For developers and AI assistants it runs a hosted Model Context Protocol server at app.actimateai.io/mcp (Streamable HTTP, OAuth 2.1 sign-in through Clerk, Actimate Pro required) that exposes tasks, habits, goals, notes, reminders, schedules and pomodoro focus sessions, plus an npm command-line tool and a Claude Code / Hermes plugin. No public REST API or OpenAPI contract is published.
image: https://www.actimate.io/connector-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.actimateai.io over streamable HTTP requiring OAuth; 14 tools listed.
  name: Actimate MCP Server
  slug: io-actimate-actimate
modified: '2026-12-24'
name: Actimate
nav: Providers
network: true
overview: 'Actimate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, ADHD, Habit Tracking, and Task Management.


  Actimate''s developer surface includes CLI, authentication, documentation, getting-started guide, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Actimate Plans Pricing
  plan_count: 2
  slug: actimateai-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Actimate Rate Limits
  slug: actimateai-io-rate-limits
scopes:
- name: Actimate Scopes
  scope_count: 3
  slug: actimateai-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 34.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Actimate Authentication
  slug: actimateai-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Actimate Domain Security
  slug: actimateai-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Actimate Vulnerability Disclosure
  slug: actimateai-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: plan-my-day
  slug: actimateai-io-plan-my-day
  url: https://artifacts.apis.io/actimateai-io/skills/actimateai-io-plan-my-day.md
slug: actimateai-io
tags:
- Company
- Productivity
- ADHD
- Habit Tracking
- Task Management
- MCP
- Artificial Intelligence
- CLI
website: https://www.actimate.io/
---
