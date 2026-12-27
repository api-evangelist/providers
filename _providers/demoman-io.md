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
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Demoman''s documented programmatic surface is a local, open source CLI (npx demoman, with commands setup, signin, studio, add, remove, join-flow, refresh, deliver, mcp and hook) and a stdio MCP server '
  name: Demoman CLI and MCP Server
  slug: demoman-cli-and-mcp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/demoman-io/cli/demoman-io-cli.yml
  title: ''
  type: CLI
  url: cli/demoman-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/demoman-io/changelog/demoman-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/demoman-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/demoman-io/conventions/demoman-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/demoman-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/demoman-io/conventions/demoman-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demoman-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/demoman-io/lifecycle/demoman-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/demoman-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/demoman-io/lifecycle/demoman-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demoman-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/demoman-io/errors/demoman-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/demoman-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/demoman-io/conformance/demoman-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demoman-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/demoman-io/mcp/demoman-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/demoman-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/demoman-io/hosts/demoman-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/demoman-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/demoman-io/integrations/demoman-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/demoman-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/demoman-io/vendors/demoman-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/demoman-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/demoman-io/packages/demoman-io-packages.yml
  title: ''
  type: SDKs
  url: packages/demoman-io-packages.yml
- group: build
  href: https://artifacts.apis.io/demoman-io/packages/demoman-io-packages.yml
  title: ''
  type: Packages
  url: packages/demoman-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/demoman-io/security/demoman-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demoman-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://demoman.io/
- group: docs
  title: ''
  type: Documentation
  url: https://demoman.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://demoman.io/docs/get-started/install
- group: docs
  title: ''
  type: APIReference
  url: https://demoman.io/docs/reference/cli
- group: operate
  title: ''
  type: ChangeLog
  url: https://demoman.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/demoman-io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/demoman-io/demoman
- group: operate
  title: ''
  type: Support
  url: mailto:support@demoman.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://demoman.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/demoman_io
created: '2026-12-24'
description: Demoman is a browser recorder for coding agents. Agents such as Claude Code, Codex, Cursor and OpenCode script a web app flow (click, type, press, drag), and Demoman runs it in a background browser, creating its own demo accounts and seed data, and returns polished MP4, GIF or still captures with camera zoom, smooth cursor and brand kit. Videos can be edited from the terminal, attached to pull requests and refreshed whenever the app changes. It is installed with npx demoman setup, which loads its tools into the agent, and ships as an open source CLI. Demoman is operated by Yohana Tesfazgi.
image: https://demoman.io/og.png?v=d8ce4135c022
layout: provider
mcp_servers:
- description: 'Demoman''s tools served to a coding agent on stdio by the open source Demoman CLI (`demoman mcp`). The agent runs a DemoScript in a background browser on the local machine and Demoman renders MP4, GIF '
  name: Demoman MCP Server
  slug: demoman
modified: '2026-12-24'
name: Demoman
nav: Providers
network: true
overview: 'Demoman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Demo Videos, Browser Automation, Coding Agents, and Screen Recording.


  Demoman''s developer surface includes CLI, changelog, documentation, getting-started guide, API reference, support, and 19 more developer resources.'
plans:
- name: Demoman Plans Pricing
  plan_count: 0
  slug: demoman-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Demoman Rate Limits
  slug: demoman-io-rate-limits
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 22.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 56.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Demoman Authentication
  slug: demoman-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Demoman Domain Security
  slug: demoman-io-domain-security
  summary_line: TLSv1.3
slug: demoman-io
tags:
- Company
- Demo Videos
- Browser Automation
- Coding Agents
- Screen Recording
- Developer Tools
- CLI
- MCP
website: https://demoman.io/
---
