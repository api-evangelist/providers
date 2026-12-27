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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Local Model Context Protocol server that lets AI agents (Claude Code, Claude Desktop, Cursor, Copilot, Codex) list the user's saved DBCode connections, read schemas and run queries, with per-connectio
  name: DBCode MCP Server
  slug: dbcode-mcp-server
- description: The dbcode command line runs SQL against connections saved in DBCode or given as a connection URL, with JSON, JSONL, CSV, TSV and Markdown output, documented exit codes and non-interactive approvals f
  name: DBCode CLI
  slug: dbcode-cli
- description: A TypeScript API exported by the DBCode VS Code extension that lets other extensions programmatically add database connections and reveal them in the DBCode explorer, with types published as @dbcode/v
  name: DBCode VS Code Extension API
  slug: dbcode-vscode-extension-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/dbcode-io/plans/dbcode-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dbcode-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dbcode-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dbcode-io/changelog/dbcode-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dbcode-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/dbcode-io/conventions/dbcode-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dbcode-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://dbcode.io/docs/security#reporting-a-vulnerability
- group: auth
  href: https://artifacts.apis.io/dbcode-io/authentication/dbcode-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dbcode-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/dbcode-io/conformance/dbcode-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dbcode-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dbcode-io/llms/dbcode-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dbcode-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/dbcode-io/well-known/dbcode-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dbcode-io-security.txt
- group: agent
  href: https://artifacts.apis.io/dbcode-io/well-known/dbcode-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dbcode-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dbcode-io/hosts/dbcode-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dbcode-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/dbcode-io/integrations/dbcode-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dbcode-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dbcode-io/vendors/dbcode-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dbcode-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/dbcode-io/packages/dbcode-io-packages.yml
  title: ''
  type: SDKs
  url: packages/dbcode-io-packages.yml
- group: build
  href: https://artifacts.apis.io/dbcode-io/packages/dbcode-io-packages.yml
  title: ''
  type: Packages
  url: packages/dbcode-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://dbcode.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dbcode.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://dbcode.io/docs/get-started/install
- group: operate
  title: ''
  type: ChangeLog
  url: https://dbcode.io/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://dbcode.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://dbcode.io/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dbcodeio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dbcode.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dbcode.io/legal/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/FvAzEAHb9w
- group: other
  title: ''
  type: SBOM
  url: https://dbcode.io/docs/security/sbom
- group: other
  title: ''
  type: Subprocessors
  url: https://dbcode.io/docs/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dbcode.io/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dbcode-io/security/dbcode-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dbcode-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dbcode-io/security/dbcode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dbcode-io-domain-security.yml
created: '2026-12-24'
description: 'DBCode is a database client for 100+ databases (PostgreSQL, MySQL, SQLite, MongoDB, SQL Server, Oracle, Snowflake and more) that runs as a standalone desktop app on macOS, Windows and Linux, as an extension for VS Code and its forks (Cursor, Windsurf, Kiro, Antigravity, Positron, VSCodium), and for AI agents through a local MCP server and the dbcode command line. It is local-first: connections, queries and results stay on the user''s machine. Built by Recut LLC; the Core edition is free and Pro and Team editions add AI, data tooling, sync and sharing.'
image: https://dbcode.io/favicons/android-chrome-512x512.png
layout: provider
mcp_servers:
- description: Query and explore 100+ databases through your DBCode connections.
  name: DBCode MCP Server
  slug: dbcode
modified: '2026-12-24'
name: DBCode
nav: Providers
network: true
overview: 'DBCode is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, Database Client, SQL, and Developer Tools.


  DBCode''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, and 24 more developer resources.'
plans:
- name: DBCode Plans Pricing
  plan_count: 6
  slug: dbcode-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: DBCode Rate Limits
  slug: dbcode-io-rate-limits
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    base: 36.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 78.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DBCode Authentication
  slug: dbcode-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: DBCode Domain Security
  slug: dbcode-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DBCode Vulnerability Disclosure
  slug: dbcode-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dbcode-cli
  slug: dbcode-io-dbcode-cli
  url: https://artifacts.apis.io/dbcode-io/skills/dbcode-io-dbcode-cli.md
slug: dbcode-io
tags:
- Company
- Database
- Database Client
- SQL
- Developer Tools
- VS Code Extension
- MCP
- CLI
- AI Agents
website: https://dbcode.io/
---
