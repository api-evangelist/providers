---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, no authentication) that returns package versions and known OSV vulnerabilities, with CVSS scores and severities, across Python, npm, Cargo, GitHu
  name: Fetter MCP
  slug: fetter-mcp
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/fetter-io/cli/fetter-io-cli.yml
  title: ''
  type: CLI
  url: cli/fetter-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/fetter-io/changelog/fetter-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fetter-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/fetter-io/authentication/fetter-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fetter-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fetter-io/conformance/fetter-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetter-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetter-io/mcp/fetter-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fetter-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/fetter-io/hosts/fetter-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fetter-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fetter-io/integrations/fetter-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fetter-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fetter-io/vendors/fetter-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fetter-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fetter-io/packages/fetter-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fetter-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fetter-io/packages/fetter-io-packages.yml
  title: ''
  type: Packages
  url: packages/fetter-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fetter-io/security/fetter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetter-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetter.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fetter.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fetter-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fetter.io/docs
created: '2026-12-25'
description: Fetter builds supply-chain visibility tooling for every package ecosystem (Python, npm, Cargo, Go, Ruby, PHP, Swift, NuGet, Dart, Elixir, pre-commit, GitHub Actions, VS Code and browser extensions). Its open-source fetter CLI discovers installed packages, audits them against the OSV database and validates them against allow lists; Fetter MCP is a free remote Model Context Protocol server that gives AI coding agents the newest non-vulnerable package versions; Fetter Lookup, Fetter Scope and the Fetter Orb console extend this to the browser, a single system over time, and an entire organization.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fetter.io over streamable HTTP; 4 tools listed.
  name: Fetter MCP
  slug: fetter-mcp
modified: '2026-12-25'
name: Fetter
nav: Providers
network: true
overview: 'Fetter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Supply Chain, Vulnerability Scanning, MCP, and Open Source.


  Fetter''s developer surface includes CLI, changelog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Fetter Plans Pricing
  plan_count: 0
  slug: fetter-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Fetter Rate Limits
  slug: fetter-io-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 18.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.74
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
    developer_ergonomics: 37.2
    discoverability: 65.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fetter Authentication
  slug: fetter-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fetter Domain Security
  slug: fetter-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fetter-io
tags:
- Company
- Software Supply Chain
- Vulnerability Scanning
- MCP
- Open Source
- Security
- Dependency Management
- SBOM
website: https://fetter.io/
---
