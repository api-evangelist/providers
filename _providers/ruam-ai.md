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
  - rate-limits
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, Beta) that lets ChatGPT, Claude, Gemini, Grok and other MCP clients read a person's hours, projects and clients, team status, schedules, time off
  name: Ruam MCP Server (AI assistants)
  slug: ruam-mcp-server
- description: Remote MCP endpoint for coding agents (Claude Code, Codex, Cursor, Antigravity) that opens, updates and finishes runs filed under a client, records hand-offs and asks the person when blocked. Installe
  name: Ruam Agent MCP Server (coding agents)
  slug: ruam-agent-mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/ruam-ai/rate-limits/ruam-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ruam-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ruam-ai/plans/ruam-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ruam-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ruam-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ruam-ai/changelog/ruam-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ruam-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ruam.ai/security
- group: auth
  href: https://artifacts.apis.io/ruam-ai/security/ruam-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ruam-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ruam-ai/authentication/ruam-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ruam-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ruam-ai/scopes/ruam-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ruam-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/ruam-ai/lifecycle/ruam-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ruam-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ruam-ai/conformance/ruam-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ruam-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ruam-ai/llms/ruam-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruam-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ruam-ai/llms/ruam-ai-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruam-ai-help-llms.txt
- group: auth
  href: https://artifacts.apis.io/ruam-ai/well-known/ruam-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ruam-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/ruam-ai/well-known/ruam-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ruam-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ruam-ai/hosts/ruam-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ruam-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/ruam-ai/integrations/ruam-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ruam-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ruam-ai/vendors/ruam-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ruam-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/ruam-ai/packages/ruam-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/ruam-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/ruam-ai/packages/ruam-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ruam-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/ruam-ai/security/ruam-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ruam-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ruam-ai/security/ruam-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ruam-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ruam-ai/security/ruam-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruam-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruam.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ruam.ai
- group: company
  title: ''
  type: Blog
  url: https://ruam.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://ruam.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ruam.ai/collections/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://ruam.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruam.ai/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://ruam.ai/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://app.ruam.ai/sign-up
- group: operate
  title: ''
  type: Support
  url: https://help.ruam.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ruam.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ruamai
- group: build
  title: ''
  type: Integrations
  url: https://ruam.ai/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ruam.ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ruam.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://ruam.ai/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://ruam.ai/security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ruam.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ruam.ai/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://ruam.ai/privacy
created: '2026-12-24'
description: 'Ruam AI (Ruam, operated by Kratuva Inc., Newark, Delaware) is automatic time tracking for people, teams and AI agents: hours are counted by project and client without a timer, screenshots or keystroke logging, approved hours become invoices, and coding agents such as Claude Code, Codex, Cursor and Antigravity report their runs onto the same client. Ruam publishes two OAuth-protected remote MCP servers, one for chat assistants (ChatGPT, Claude, Gemini, Grok) to ask about hours, team, time off and approvals, and one for coding agents to log runs. A public REST API is announced in the help center but not yet open.'
image: https://app.ruam.ai/favicon-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ruam.ai over streamable HTTP requiring OAuth; 8 tools listed.
  name: Ruam MCP server
  slug: ruam
modified: '2026-12-24'
name: Ruam AI
nav: Providers
network: true
overview: 'Ruam AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Time Tracking, Timesheets, AI Agents, and MCP.


  Ruam AI''s developer surface includes changelog, authentication, documentation, engineering blog, getting-started guide, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Ruam AI Plans Pricing
  plan_count: 6
  slug: ruam-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Ruam AI Rate Limits
  slug: ruam-ai-rate-limits
scopes:
- name: Ruam AI Scopes
  scope_count: 5
  slug: ruam-ai-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.95
      facet: regulatory
      mean: 15.1
      score: 68.1
      weight: 0.15
    base: 44.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 85.0
    operational_transparency: 66.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 68.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ruam AI Authentication
  slug: ruam-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ruam AI Domain Security
  slug: ruam-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ruam AI Vulnerability Disclosure
  slug: ruam-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ruam AI Trust Center
  slug: ruam-ai-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: log-runs
  slug: ruam-ai-log-runs
  url: https://artifacts.apis.io/ruam-ai/skills/ruam-ai-log-runs.md
- name: ruam-setup
  slug: ruam-ai-ruam-setup
  url: https://artifacts.apis.io/ruam-ai/skills/ruam-ai-ruam-setup.md
slug: ruam-ai
tags:
- Company
- Time Tracking
- Timesheets
- AI Agents
- MCP
- Invoicing
- Workforce Management
- Productivity
website: https://ruam.ai/
---
