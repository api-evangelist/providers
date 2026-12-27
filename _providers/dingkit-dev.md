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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Zero-dependency local stdio MCP server and CLI (uvx dingcode mcp) that hands AI coding agents screen pins: pixel coordinates, nearby on-device OCR text, window metadata and DOM selectors, with Pro/Tea'
  name: DingCode MCP Server
  slug: dingcode-mcp-server
- description: Local stdio MCP server (uvx dingwatch mcp) over a SQLite WAL/FTS5 hub indexing local folders, SMB shares, Apple Mail, RSS snapshots, IMAP and Feishu/Lark docs, exposing search, item, collection, watch
  name: DingWatch MCP Server
  slug: dingwatch-mcp-server
- description: Read-only local stdio MCP guardrail (uvx dingslim mcp) that lets agents check disk budgets, classify paths, get storage placement advice and plan dry-run cleanups before writing large files.
  name: DingSlim MCP Server
  slug: dingslim-mcp-server
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/dingkit-dev/llms/dingkit-dev-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dingkit-dev-studio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dingkit-dev/plans/dingkit-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dingkit-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dingkit-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dingkit-dev/cli/dingkit-dev-cli.yml
  title: ''
  type: CLI
  url: cli/dingkit-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/dingkit-dev/changelog/dingkit-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dingkit-dev-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/hoverwr-bit/DingCode/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/dingkit-dev/security/dingkit-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dingkit-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dingkit-dev/lifecycle/dingkit-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dingkit-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dingkit-dev/conformance/dingkit-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dingkit-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dingkit-dev/llms/dingkit-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dingkit-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/dingkit-dev/mcp/dingkit-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dingkit-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/dingkit-dev/hosts/dingkit-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dingkit-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/dingkit-dev/integrations/dingkit-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dingkit-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dingkit-dev/vendors/dingkit-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dingkit-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/dingkit-dev/packages/dingkit-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/dingkit-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/dingkit-dev/packages/dingkit-dev-packages.yml
  title: ''
  type: Packages
  url: packages/dingkit-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/dingkit-dev/security/dingkit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dingkit-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dingkit.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://dingcode.dingkit.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://dingcode.dingkit.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hoverwr-bit
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/hoverwr-bit/DingCode/releases
- group: operate
  title: ''
  type: Support
  url: https://dingcode.dingkit.dev/feedback
created: '2026-12-24'
description: 'DingKit (dingkit.dev) is an independent studio shipping small, local-first native desktop tools for developers who work with AI coding agents. Its products are DingCode, a screen-pin tool that hands an agent exact UI coordinates, on-device OCR and DOM selectors; DingWatch, a local SQLite FTS5 knowledge and exposure-watch hub; and DingSlim, an open-source AI disk guardian with multi-agent policy sync. Each ships a zero-dependency Python stdio MCP server on PyPI, listed in the official MCP Registry. There is no hosted web API: the agent surface is local MCP plus CLI. Community editions are MIT open source; DingCode Pro is a one-time license and Team is per builder seat.'
image: https://dingkit.dev/og.svg
layout: provider
mcp_servers:
- description: ''
  name: DingKit MCP servers
  slug: dingkit-mcp-servers
- description: ''
  name: DingKit MCP Server
  slug: latest
- description: ''
  name: DingKit MCP Server
  slug: latest-2
- description: ''
  name: DingKit MCP Server
  slug: latest-3
modified: '2026-12-24'
name: DingKit
nav: Providers
network: true
overview: 'DingKit is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, MCP, AI Coding Agents, and Desktop Apps.


  DingKit''s developer surface includes CLI, changelog, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: DingKit Plans Pricing
  plan_count: 3
  slug: dingkit-dev-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: DingKit Rate Limits
  slug: dingkit-dev-rate-limits
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 26.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 68.3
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
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DingKit Domain Security
  slug: dingkit-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: DingKit Vulnerability Disclosure
  slug: dingkit-dev-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: dingcode
  slug: dingkit-dev-dingcode
  url: https://artifacts.apis.io/dingkit-dev/skills/dingkit-dev-dingcode.md
slug: dingkit-dev
tags:
- Company
- Developer Tools
- MCP
- AI Coding Agents
- Desktop Apps
- Open Source
- Local-First
- Screenshots
- Search
website: https://dingkit.dev/
---
