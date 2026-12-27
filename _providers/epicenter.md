---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    cli: three_quarters
    consent_identity: signal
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open-source (AGPL) TypeScript framework, run on Bun, for personal software. Each app defines typed actions with defineAction from @epicenter/core; `epicenter serve` runs every app on the user's own co
  name: Epicenter Framework
  slug: epicenter-framework
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/epicenter/components/epicenter-components.yml
  title: ''
  type: Components
  url: components/epicenter-components.yml
- group: build
  href: https://artifacts.apis.io/epicenter/cli/epicenter-cli.yml
  title: ''
  type: CLI
  url: cli/epicenter-cli.yml
- group: operate
  href: https://artifacts.apis.io/epicenter/changelog/epicenter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/epicenter-changelog.yml
- group: design
  href: https://artifacts.apis.io/epicenter/conventions/epicenter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epicenter-conventions.yml
- group: auth
  href: https://artifacts.apis.io/epicenter/authentication/epicenter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epicenter-authentication.yml
- group: design
  href: https://artifacts.apis.io/epicenter/lifecycle/epicenter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epicenter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/epicenter/errors/epicenter-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/epicenter-error-codes.yml
- group: design
  href: https://artifacts.apis.io/epicenter/conformance/epicenter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epicenter-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epicenter/mcp/epicenter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/epicenter-mcp.yml
- group: other
  href: https://artifacts.apis.io/epicenter/hosts/epicenter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epicenter-hosts.yml
- group: other
  href: https://artifacts.apis.io/epicenter/vendors/epicenter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epicenter-vendors.yml
- group: build
  href: https://artifacts.apis.io/epicenter/packages/epicenter-packages.yml
  title: ''
  type: SDKs
  url: packages/epicenter-packages.yml
- group: build
  href: https://artifacts.apis.io/epicenter/packages/epicenter-packages.yml
  title: ''
  type: Packages
  url: packages/epicenter-packages.yml
- group: auth
  href: https://artifacts.apis.io/epicenter/security/epicenter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epicenter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epicenter.so
- group: start
  title: ''
  type: DeveloperPortal
  url: https://epicenter.md/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EpicenterHQ
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/EpicenterHQ/epicenter
- group: operate
  title: ''
  type: Support
  url: https://go.epicenter.so/discord
coverage:
  checked: '2026-12-15'
  detail: epicenter.md documents a self-hosted framework whose `epicenter serve` exposes user-defined actions as CLI commands and MCP tools on 127.0.0.1:4747, but publishes no OpenAPI/AsyncAPI/GraphQL/gRPC/WSDL contract (epicenter.md/openapi.json and /llms.txt 404; the EpicenterHQ/epicenter repo's 660 files hold none) and runs no hosted API.
  evidence:
  - status: 200
    url: https://epicenter.md/
  - status: 404
    url: https://epicenter.md/openapi.json
  - status: 404
    url: https://epicenter.md/llms.txt
  - status: 200
    url: https://github.com/EpicenterHQ/epicenter
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Epicenter is a San Francisco startup, backed by Y Combinator and founded in 2025, that builds a home for personal software. It lets people build and run apps on a computer they control, keeping their data as local files. Its developer framework, published at epicenter.md, is open source (AGPL), written in TypeScript and runs on Bun; apps define typed actions over local data. The company also ships Whispering, an open-source speech-to-text app.
image: https://epicenter.so/og.jpg
layout: provider
mcp_servers:
- description: Epicenter's open-source TypeScript framework exposes every user-defined action as an MCP tool. `epicenter serve` runs on the user's own computer (Bun, macOS/Linux developer preview) and serves MCP ove
  name: Epicenter MCP Server
  slug: epicenter-mcp-server
modified: '2026-12-15'
name: Epicenter
nav: Providers
network: true
overview: 'Epicenter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Software, Local-First, Open Source, and TypeScript.


  Epicenter''s developer surface includes CLI, changelog, authentication, support, and 15 more developer resources.'
plans:
- name: Epicenter Plans Pricing
  plan_count: 0
  slug: epicenter-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Epicenter Rate Limits
  slug: epicenter-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 20.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.5
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 56.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Epicenter Authentication
  slug: epicenter-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Epicenter Domain Security
  slug: epicenter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: epicenter
tags:
- Company
- Personal Software
- Local-First
- Open Source
- TypeScript
- Developer Framework
- Speech-to-Text
website: https://epicenter.so
---
