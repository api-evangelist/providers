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
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Argus (io.github.chriswu727/argus, version 0.13.2 per its server.json) is a Model Context Protocol server described as "Testing MCP for coding agents: exercise real user journeys, find bugs, verify th'
  name: Argus MCP Server
  slug: argus-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/yichenwu-dev/integrations/yichenwu-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/yichenwu-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/yichenwu-dev/cli/yichenwu-dev-cli.yml
  title: ''
  type: CLI
  url: cli/yichenwu-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/yichenwu-dev/changelog/yichenwu-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yichenwu-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/yichenwu-dev/security/yichenwu-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yichenwu-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/yichenwu-dev/lifecycle/yichenwu-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yichenwu-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/yichenwu-dev/llms/yichenwu-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yichenwu-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/yichenwu-dev/mcp/yichenwu-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yichenwu-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/yichenwu-dev/hosts/yichenwu-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yichenwu-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/yichenwu-dev/vendors/yichenwu-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yichenwu-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/yichenwu-dev/packages/yichenwu-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/yichenwu-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/yichenwu-dev/packages/yichenwu-dev-packages.yml
  title: ''
  type: Packages
  url: packages/yichenwu-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/yichenwu-dev/security/yichenwu-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yichenwu-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yichenwu.dev/projects/argus
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/chriswu727/argus
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chriswu727
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/chriswu727/argus/tree/main/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/chriswu727/argus#quick-start
- group: operate
  title: ''
  type: Support
  url: https://github.com/chriswu727/argus/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/chriswu727/argus/blob/main/CHANGELOG.md
- group: auth
  title: ''
  type: Security
  url: https://github.com/chriswu727/argus/blob/main/SECURITY.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/chriswu727/argus/blob/main/PRIVACY.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/chriswu727/argus/blob/main/LICENSE
created: '2026-12-24'
description: 'Argus is an open-source (MIT) Model Context Protocol (MCP) testing server for Claude Code, Codex, Cursor and other MCP-capable coding agents, built by independent developer Yichen (Adrien) Wu (yichenwu.dev, Vancouver). It gives an existing coding agent browser tools to test a web app the way a testing engineer would: exploring user journeys, checking state after each action, trying edge cases, re-verifying suspected failures on a fresh page load, tracking coverage and producing reproducible bug reports with screenshots and evidence. It is distributed as the argus-testing Python package and run locally with uvx (argus-mcp); it is not a hosted company API. The record was originally harvested from the MCP registry as io.github.chriswu727/argus.'
image: https://raw.githubusercontent.com/chriswu727/argus/main/assets/argus-icon.png
layout: provider
mcp_servers:
- description: Argus (io.github.chriswu727/argus) is an open-source (MIT) Model Context Protocol server that gives MCP-capable coding agents (Claude Code, Codex, Cursor) browser and native-macOS testing tools. It sh
  name: Argus MCP Server
  slug: argus-mcp-server
modified: '2026-12-24'
name: Argus
nav: Providers
network: true
overview: 'Argus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Testing, Browser Testing, and Coding Agents.


  Argus'' developer surface includes CLI, changelog, documentation, getting-started guide, support, and 17 more developer resources.'
plans:
- name: Argus Plans Pricing
  plan_count: 0
  slug: yichenwu-dev-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Argus Rate Limits
  slug: yichenwu-dev-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 63.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Argus Domain Security
  slug: yichenwu-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Argus Vulnerability Disclosure
  slug: yichenwu-dev-vulnerability-disclosure
  summary_line: no policy recorded
slug: yichenwu-dev
tags:
- Company
- MCP
- Testing
- Browser Testing
- Coding Agents
- Open Source
- Python
website: https://yichenwu.dev/projects/argus
---
