---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MCP server built into the Actvt macOS app. Coding agents on the same Mac can read live CPU, GPU, memory, network and thermal metrics and their history, list and free listening ports, check Claude and '
  name: Actvt MCP Server
  slug: actvt-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/actvt-io/plans/actvt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actvt-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/actvt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/actvt-io/cli/actvt-io-cli.yml
  title: ''
  type: CLI
  url: cli/actvt-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/actvt-io/changelog/actvt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/actvt-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/actvt-io/llms/actvt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actvt-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/actvt-io/mcp/actvt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/actvt-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/actvt-io/hosts/actvt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/actvt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/actvt-io/integrations/actvt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/actvt-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/actvt-io/vendors/actvt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/actvt-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/actvt-io/packages/actvt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/actvt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/actvt-io/packages/actvt-io-packages.yml
  title: ''
  type: Packages
  url: packages/actvt-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://actvt.io/tutorials/claude-code-setup-per-project
- group: auth
  href: https://artifacts.apis.io/actvt-io/security/actvt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actvt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://actvt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://actvt.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://actvt.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://actvt.io/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://actvt.io/press
- group: commercial
  title: ''
  type: Pricing
  url: https://actvt.io/#pricing
- group: learn
  title: ''
  type: Tutorials
  url: https://actvt.io/tutorials
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oye-collective
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oyecollective.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oyecollective.com/terms
- group: company
  title: ''
  type: Twitter
  url: https://x.com/actvt_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oyecollective.com/privacy
created: '2026-12-24'
description: 'Actvt, made by Oye Collective, is a native macOS menu bar app for Apple Silicon that tracks AI coding agent sessions (Claude Code, Codex CLI and pi) alongside live Mac hardware metrics: token usage, estimated spend, plan usage limits, tool errors and transcripts next to CPU, GPU, memory, network and listening ports. It ships a built-in MCP server on the local machine so agents can query system metrics, ports and their own session history, a companion actvt-cli for Remote Sessions over SSH, and a Claude Code plugin.'
image: https://actvt.io/actvt-og.jpg
layout: provider
mcp_servers:
- description: MCP server built into the Actvt macOS app. It exposes live Mac system metrics, listening ports, plan usage limits and the Claude Code, Codex and pi session history Actvt records, so coding agents runn
  name: Actvt MCP Server
  slug: actvt-mcp-server
modified: '2026-12-24'
name: Actvt
nav: Providers
network: true
overview: 'Actvt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Developer Tools, MCP, and macOS.


  Actvt''s developer surface includes CLI, changelog, getting-started guide, documentation, pricing, and 20 more developer resources.'
plans:
- name: Actvt Plans Pricing
  plan_count: 3
  slug: actvt-io-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 28.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 65.0
    operational_transparency: 23.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Actvt Domain Security
  slug: actvt-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: actvt-setup
  slug: actvt-io-actvt-setup
  url: https://artifacts.apis.io/actvt-io/skills/actvt-io-actvt-setup.md
- name: actvt
  slug: actvt-io-actvt
  url: https://artifacts.apis.io/actvt-io/skills/actvt-io-actvt.md
slug: actvt-io
tags:
- Company
- AI Agents
- Developer Tools
- MCP
- macOS
- Monitoring
- Observability
- Cost Tracking
website: https://actvt.io/
---
