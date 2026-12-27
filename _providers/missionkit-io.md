---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote Model Context Protocol server (Streamable HTTP, stateless) that lets a chat assistant search Mission Kit skills and packs, fetch a skill's SKILL.md playbook, and draft Mission Kit plan f
  name: Mission Kit MCP Server
  slug: mission-kit-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/missionkit-io/cli/missionkit-io-cli.yml
  title: ''
  type: CLI
  url: cli/missionkit-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/missionkit-io/changelog/missionkit-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/missionkit-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/missionkit-io/conventions/missionkit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/missionkit-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/mission-kit/agent-kit/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/missionkit-io/security/missionkit-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/missionkit-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/missionkit-io/authentication/missionkit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/missionkit-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/missionkit-io/lifecycle/missionkit-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/missionkit-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/missionkit-io/lifecycle/missionkit-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/missionkit-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/missionkit-io/llms/missionkit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/missionkit-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/missionkit-io/mcp/missionkit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/missionkit-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/missionkit-io/hosts/missionkit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/missionkit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/missionkit-io/integrations/missionkit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/missionkit-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/missionkit-io/vendors/missionkit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/missionkit-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/missionkit-io/packages/missionkit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/missionkit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/missionkit-io/packages/missionkit-io-packages.yml
  title: ''
  type: Packages
  url: packages/missionkit-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/missionkit-io/security/missionkit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/missionkit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://missionkit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/mission-kit/agent-kit/tree/main/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/mission-kit/agent-kit/blob/main/docs/getting-started.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mission-kit
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/mission-kit/agent-kit/blob/main/CHANGELOG.md
- group: operate
  title: ''
  type: Support
  url: https://github.com/mission-kit/agent-kit/issues
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/mission-kit/agent-kit/blob/main/PRIVACY.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/mission-kit/agent-kit/blob/main/TERMS.md
created: '2026-12-25'
description: Mission Kit is an open-source (Apache-2.0) suite for developing and maintaining long-term software projects with your own coding agents. It ships the Agent Kit CLI (npx missionkit) with its Mission Control dashboard for Claude Code, Codex, Cursor and Grok Build, Colony IDE (a Linux desktop development environment built on Rust and Tauri 2), Mission Recipes (Night Shift, Mini Runner, Local Recipes) and the Oligarchy productivity game, plus a public read-only remote MCP server that searches the kit's skills and drafts plan and HANDOFF files with no account or API key.
image: https://missionkit.io/assets/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.missionkit.io; 4 tools listed.
  name: Mission Kit MCP server
  slug: mission-kit
modified: '2026-12-25'
name: Mission Kit
nav: Providers
network: true
overview: 'Mission Kit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Coding Agents, Developer Tools, and MCP.


  Mission Kit''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, and 18 more developer resources.'
plans:
- name: Mission Kit Plans Pricing
  plan_count: 0
  slug: missionkit-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Mission Kit Rate Limits
  slug: missionkit-io-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 26.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mission Kit Authentication
  slug: missionkit-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mission Kit Domain Security
  slug: missionkit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mission Kit Vulnerability Disclosure
  slug: missionkit-io-vulnerability-disclosure
  summary_line: contact published
slug: missionkit-io
tags:
- Company
- AI Agents
- Coding Agents
- Developer Tools
- MCP
- Open Source
- CLI
- IDE
website: https://missionkit.io/
---
