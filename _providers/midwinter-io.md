---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 11.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Local stdio MCP server (katra-mcp) that lets coding agents read and write a katra: dev log entries, tasks, task specs, blockers, epics, decisions and articles committed as markdown in the git reposito'
  name: Katra MCP Server
  slug: katra-mcp
- description: 'Local stdio MCP server that gives an AI agent its own read-only mailbox: filtered IMAP and Gmail messages archived to disk as .eml and markdown, with tools to list rules, list, search and read message'
  name: Mail Muncher MCP Server
  slug: mail-muncher-mcp
- description: Command-line raster-to-vector tracer that converts PNG, JPEG or BMP into SVG, EPS, DXF, PDF or PNG offline, with every app setting exposed as a flag and JSON statistics on stdout for scripts and agent
  name: GetVect CLI
  slug: getvect-cli
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/midwinter-io/cli/midwinter-io-cli.yml
  title: ''
  type: CLI
  url: cli/midwinter-io-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/craigjmidwinter/katra/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/midwinter-io/security/midwinter-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/midwinter-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/midwinter-io/lifecycle/midwinter-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/midwinter-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/midwinter-io/conformance/midwinter-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/midwinter-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/midwinter-io/mcp/midwinter-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/midwinter-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/midwinter-io/hosts/midwinter-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/midwinter-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/midwinter-io/integrations/midwinter-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/midwinter-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/midwinter-io/vendors/midwinter-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/midwinter-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/midwinter-io/packages/midwinter-io-packages.yml
  title: ''
  type: SDKs
  url: packages/midwinter-io-packages.yml
- group: build
  href: https://artifacts.apis.io/midwinter-io/packages/midwinter-io-packages.yml
  title: ''
  type: Packages
  url: packages/midwinter-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/midwinter-io/security/midwinter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midwinter-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://midwinter.io/
- group: company
  title: ''
  type: Blog
  url: https://midwinter.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://midwinter.io/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/craigjmidwinter
- group: operate
  title: ''
  type: SupportLifetime
  url: https://github.com/craigjmidwinter/katra/blob/main/SECURITY.md
created: '2026-12-25'
description: midwinter.io is the personal site of Craig Midwinter, a Winnipeg-based software engineering leader, and the home of the open-source developer tools he publishes for AI agents. Katra, harvested from the official MCP Registry as io.github.craigjmidwinter/katra, is a committed, markdown-native dev log, project wiki and task graph for spec-driven agentic development that agents read and write through a local stdio MCP server (katra-mcp) or the katra CLI. Mail Muncher is a read-only email client for AI agents that archives filtered IMAP and Gmail mail to disk and serves it over stdio MCP, and GetVect is an offline image vectorizer with a scriptable command line. All are MIT-licensed tools installed and run locally; none is a hosted network API.
image: https://midwinter.io/og-default.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 17 tools listed.
  name: Craig Midwinter MCP Server
  slug: io-github-craigjmidwinter-katra
modified: '2026-12-25'
name: Craig Midwinter
nav: Providers
network: true
overview: 'Craig Midwinter is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, AI Agents, Developer Tools, Open Source, and Command Line.


  Craig Midwinter''s developer surface includes CLI, engineering blog, and 15 more developer resources.'
plans:
- name: Craig Midwinter Plans Pricing
  plan_count: 0
  slug: midwinter-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Craig Midwinter Rate Limits
  slug: midwinter-io-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 15.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 61.7
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Craig Midwinter Domain Security
  slug: midwinter-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Craig Midwinter Vulnerability Disclosure
  slug: midwinter-io-vulnerability-disclosure
  summary_line: contact published
slug: midwinter-io
tags:
- MCP
- AI Agents
- Developer Tools
- Open Source
- Command Line
- Spec-Driven Development
- Go
- Email
website: https://midwinter.io/
---
