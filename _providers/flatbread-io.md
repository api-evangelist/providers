---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public HTTP endpoint that returns the execution brief of one shared Flatbread run as markdown (what was asked, what the agent did, failures and fixes, files changed), for another agent to read. Public
  name: Flatbread Run Capsule
  slug: run-capsule
- description: 'Local stdio MCP server started by the coding agent from the flatbread-cli package (`flatbread mcp`), registered by `flatbread setup`. It lets an agent share the current session through a local review '
  name: Flatbread MCP Server
  slug: mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/flatbread-io/rate-limits/flatbread-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flatbread-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flatbread-io/plans/flatbread-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flatbread-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/flatbread-io/cli/flatbread-io-cli.yml
  title: ''
  type: CLI
  url: cli/flatbread-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/flatbread-io/changelog/flatbread-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flatbread-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/flatbread-io/conventions/flatbread-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flatbread-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/flatbread-cli/flatbread/security/policy
- group: auth
  href: https://artifacts.apis.io/flatbread-io/security/flatbread-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flatbread-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flatbread-io/authentication/flatbread-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flatbread-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/flatbread-io/lifecycle/flatbread-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flatbread-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/flatbread-io/llms/flatbread-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flatbread-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/flatbread-io/mcp/flatbread-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flatbread-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/flatbread-io/hosts/flatbread-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flatbread-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flatbread-io/integrations/flatbread-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flatbread-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flatbread-io/vendors/flatbread-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flatbread-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flatbread-io/packages/flatbread-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flatbread-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flatbread-io/packages/flatbread-io-packages.yml
  title: ''
  type: Packages
  url: packages/flatbread-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://flatbread.io/
- group: auth
  href: https://artifacts.apis.io/flatbread-io/security/flatbread-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatbread-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://flatbread.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://flatbread.io/install.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flatbread-cli
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/flatbread-cli/flatbread
- group: operate
  title: ''
  type: Support
  url: https://github.com/flatbread-cli/flatbread/issues
- group: commercial
  title: ''
  type: Pricing
  url: https://flatbread.io/teams
- group: start
  title: ''
  type: Login
  url: https://flatbread.io/login?next=%2Flanding
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flatbread.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flatbread.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flatbread.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://flatbread.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://flatbread.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://flatbread.io/privacy
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/flatbread-cli/flatbread/security/policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://flatbread.io/privacy
created: '2026-12-25'
description: 'Flatbread (flatbread.io) turns a coding agent''s session into one shareable link: what was asked, every step and tool call, what broke, what fixed it and the diff, with secrets redacted on the user''s machine before upload. It ships the flatbread-cli npm package, which reads sessions from Claude Code, Codex, Cursor, OpenCode, Google Antigravity, Gemini CLI, Cline and GitHub Copilot CLI and runs a local stdio MCP server listed in the MCP Registry, plus a public markdown endpoint that returns a run''s execution brief so another agent can pull it and pick up where it ended. Run by its founder from India.'
image: https://flatbread.io/opengraph-image
layout: provider
mcp_servers:
- description: Share a coding agent's session as one link, secrets redacted first; pull another run's brief.
  name: Flatbread MCP Server
  slug: io-github-flatbread-cli-flatbread
modified: '2026-12-25'
name: Flatbread
nav: Providers
network: true
overview: 'Flatbread is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Coding Agents, Developer Tools, and MCP.


  Flatbread''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, pricing, and 26 more developer resources.'
plans:
- name: Flatbread Plans Pricing
  plan_count: 2
  slug: flatbread-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Flatbread Rate Limits
  slug: flatbread-io-rate-limits
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 15.1
      score: 49.6
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 71.7
    operational_transparency: 47.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flatbread Authentication
  slug: flatbread-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Flatbread Domain Security
  slug: flatbread-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Flatbread Vulnerability Disclosure
  slug: flatbread-io-vulnerability-disclosure
  summary_line: contact published
slug: flatbread-io
tags:
- Company
- AI Agents
- Coding Agents
- Developer Tools
- MCP
- CLI
- Session Sharing
- Redaction
website: https://flatbread.io/
---
