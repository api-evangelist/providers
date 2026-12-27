---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 14.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server over the Radius documentation: search the docs, run read-only filesystem queries against the published pages, and submit documentation feedback. Anonymous, streama'
  name: Radius Documentation MCP Server
  slug: radius-docs-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/radiusbrowser-com/llms/radiusbrowser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radiusbrowser-com-llms.txt
- group: commercial
  href: https://artifacts.apis.io/radiusbrowser-com/plans/radiusbrowser-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/radiusbrowser-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/radiusbrowser-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/radiusbrowser-com/cli/radiusbrowser-com-cli.yml
  title: ''
  type: CLI
  url: cli/radiusbrowser-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/radiusbrowser-com/changelog/radiusbrowser-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/radiusbrowser-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/radiusbrowser-com/errors/radiusbrowser-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/radiusbrowser-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/radiusbrowser-com/mcp/radiusbrowser-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/radiusbrowser-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/radiusbrowser-com/hosts/radiusbrowser-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/radiusbrowser-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/radiusbrowser-com/integrations/radiusbrowser-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/radiusbrowser-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/radiusbrowser-com/vendors/radiusbrowser-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/radiusbrowser-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/radiusbrowser-com/packages/radiusbrowser-com-packages.yml
  title: ''
  type: SDKs
  url: packages/radiusbrowser-com-packages.yml
- group: build
  href: https://artifacts.apis.io/radiusbrowser-com/packages/radiusbrowser-com-packages.yml
  title: ''
  type: Packages
  url: packages/radiusbrowser-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/radiusbrowser-com/security/radiusbrowser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radiusbrowser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.radiusbrowser.com
- group: docs
  title: ''
  type: Documentation
  url: https://radius.computer/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://radius.computer/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://radius.computer/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sandbox-technologies
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sandbox-technologies/radius
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radius.computer/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radius.computer/terms
- group: docs
  title: ''
  type: APIReference
  url: https://radius.computer/docs/radius-cli/commands
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://radius.computer/privacy
created: '2026-12-23'
description: Radius, built by Sandbox Technologies (Y Combinator), is a free macOS app that brings a web browser, AI coding agents, terminals and code diffs into one workspace of tabs, splits, groups and spaces. It bundles runtimes for Codex, Claude, Cursor and Antigravity so agents can run in parallel across git worktrees. Automation is exposed through the bundled radius CLI (tabs, groups, chat turns, other Macs, a JSON event stream, stable error codes) and a hosted documentation MCP server, with an llms.txt index and a published Agent Skill.
image: https://radius.computer/radius-og-landing.png
layout: provider
mcp_servers:
- description: 'Hosted (Mintlify) documentation MCP server for the Radius docs: search, read-only filesystem queries over the published pages, and a docs feedback tool. It does not operate the Radius app; workspace a'
  name: Radius documentation MCP server
  slug: radius
modified: '2026-12-23'
name: Radius
nav: Providers
network: true
overview: 'Radius is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Browser, AI Agents, Developer Tools, and macOS.


  Radius'' developer surface includes CLI, changelog, documentation, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: Radius Plans Pricing
  plan_count: 1
  slug: radiusbrowser-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Radius Rate Limits
  slug: radiusbrowser-com-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 27.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Radius Domain Security
  slug: radiusbrowser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: radius
  slug: radiusbrowser-com-radius
  url: https://artifacts.apis.io/radiusbrowser-com/skills/radiusbrowser-com-radius.md
slug: radiusbrowser-com
tags:
- Company
- Browser
- AI Agents
- Developer Tools
- macOS
- CLI
- Coding Agents
website: https://www.radiusbrowser.com
---
