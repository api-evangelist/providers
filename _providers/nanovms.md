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
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/nanovms/ops/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/nanovms/ops/blob/master/SECURITY.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/nanovms/ops/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://nanovms.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ops.city/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ops.city/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ops.city/ops/getting_started.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nanovms
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/nanovms/ops
- group: company
  title: ''
  type: Blog
  url: https://nanovms.com/blog
- group: operate
  title: ''
  type: Support
  url: https://forums.nanovms.com
- group: build
  title: ''
  type: PackageRepository
  url: https://repo.ops.city/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/nanovms/ops/releases
- group: operate
  href: https://artifacts.apis.io/nanovms/changelog/nanovms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nanovms-changelog.yml
- group: build
  href: https://artifacts.apis.io/nanovms/cli/nanovms-cli.yml
  title: ''
  type: CLI
  url: cli/nanovms-cli.yml
- group: agent
  href: https://artifacts.apis.io/nanovms/mcp/nanovms-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nanovms-mcp.yml
- group: build
  href: https://artifacts.apis.io/nanovms/packages/nanovms-packages.yml
  title: ''
  type: Packages
  url: packages/nanovms-packages.yml
- group: build
  href: https://artifacts.apis.io/nanovms/packages/nanovms-packages.yml
  title: ''
  type: SDKs
  url: packages/nanovms-packages.yml
- group: design
  href: https://artifacts.apis.io/nanovms/components/nanovms-components.yml
  title: ''
  type: Components
  url: components/nanovms-components.yml
- group: agent
  href: https://artifacts.apis.io/nanovms/llms/nanovms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanovms-llms.txt
- group: design
  href: https://artifacts.apis.io/nanovms/lifecycle/nanovms-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nanovms-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/nanovms/security/nanovms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanovms-domain-security.yml
created: '2026-07-17'
description: NanoVMs builds unikernel infrastructure that lets developers run a single application as its own lightweight, secure virtual machine with no operating system and no devops. Its open-source toolchain centers on OPS (the ops CLI, ops.city) for building and deploying unikernels to any cloud in seconds, and Nanos (nanos.org), a kernel designed to run one and only one application in a virtualized environment. The project ships editor extensions, a Terraform provider, a Homebrew tap, a package repository (repo.ops.city), and an official MCP server (ops-mcp) for driving the toolchain from AI agents. NanoVMs is a Bloomberg Beta and Initialized Capital portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nanovms.png
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for working with unikernels using the nanos/ops toolchain. Lets an MCP client (e.g. Claude Desktop) list and create unikernel instances and images through the lo
  name: NanoVMs MCP Server
  slug: ops-mcp
modified: '2026-07-20'
name: NanoVMs
nav: Providers
network: true
overview: 'NanoVMs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Unikernels, Virtualization, Cloud Infrastructure, and DevOps.


  NanoVMs'' developer surface includes documentation, getting-started guide, engineering blog, support, changelog, CLI, and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 6.51
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 19.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 55.0
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 85.0
  previous_composite: 25.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nanovms/nanovms-2026-08-07T184622.png
security:
- kind: domain-security
  name: NanoVMs Domain Security
  slug: nanovms-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: nanovms
tags:
- Company
- Unikernels
- Virtualization
- Cloud Infrastructure
- DevOps
- Open Source
- Developer Tools
- CLI
website: https://nanovms.com/
---
