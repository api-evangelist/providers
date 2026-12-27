---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that exposes a Workers IO account''s projects, issues, runs, branch logs, checkpoints, promises, faults and setups to coding agents such as Claude Code, Claude and '
  name: Workers IO MCP Server
  slug: workers-io-mcp-server
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/workers-io/integrations/workers-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workers-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/workers-io/rate-limits/workers-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workers-io-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/workers-io/cli/workers-io-cli.yml
  title: ''
  type: CLI
  url: cli/workers-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/workers-io/changelog/workers-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workers-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/workers-io/conventions/workers-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/workers-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/workers-io/conventions/workers-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workers-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.workers.io/
- group: auth
  href: https://artifacts.apis.io/workers-io/security/workers-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workers-io-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://workers.io/security/#disclosure
- group: auth
  href: https://artifacts.apis.io/workers-io/authentication/workers-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workers-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workers.io/
- group: design
  href: https://artifacts.apis.io/workers-io/lifecycle/workers-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workers-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workers-io/conformance/workers-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workers-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workers-io/llms/workers-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workers-io-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/workers-io/llms/workers-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workers-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/workers-io/mcp/workers-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workers-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/workers-io/well-known/workers-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workers-io-security.txt
- group: auth
  href: https://artifacts.apis.io/workers-io/well-known/workers-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workers-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/workers-io/well-known/workers-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workers-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/workers-io/hosts/workers-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workers-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/workers-io/vendors/workers-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workers-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/workers-io/packages/workers-io-packages.yml
  title: ''
  type: SDKs
  url: packages/workers-io-packages.yml
- group: build
  href: https://artifacts.apis.io/workers-io/packages/workers-io-packages.yml
  title: ''
  type: Packages
  url: packages/workers-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://workers.io/
- group: docs
  title: ''
  type: Documentation
  url: https://workers.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://workers.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://workers.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workersio
- group: start
  title: ''
  type: Login
  url: https://app.workers.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workers.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workers.io/privacy/
- group: other
  title: ''
  type: X
  url: https://x.com/workersio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workersio/
- group: operate
  title: ''
  type: ChangeLog
  url: https://workers.io/docs/changelog/cli
- group: auth
  href: https://artifacts.apis.io/workers-io/security/workers-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/workers-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/workers-io/security/workers-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workers-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://workers.io/privacy/#rights
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.workers.io/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://workers.io/security/
created: '2026-12-24'
description: Workers IO (10XU Inc.) builds deterministic simulation environments that verify mission-critical systems. It runs unmodified services and their dependencies inside a deterministic hypervisor, explores the state space across many parallel timelines, injects network, disk, process, system call and clock faults, and replays any failure from its seed. Teams define flows, resources and promises with a Python SDK, and read issues, runs, logs and checkpoints through the wio CLI and a remote MCP server for coding agents. Backed by Y Combinator.
layout: provider
mcp_servers:
- description: Remote MCP server at api.workers.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: Workers IO MCP Server
  slug: workers-io
modified: '2026-12-24'
name: Workers IO
nav: Providers
network: true
overview: 'Workers IO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deterministic Simulation Testing, Chaos Engineering, Reliability, and Testing.


  Workers IO''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Workers IO Plans Pricing
  plan_count: 0
  slug: workers-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Workers IO Rate Limits
  slug: workers-io-rate-limits
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.74
      facet: regulatory
      mean: 15.1
      score: 46.7
      weight: 0.15
    base: 37.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 81.7
    operational_transparency: 71.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Workers IO Authentication
  slug: workers-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Workers IO Domain Security
  slug: workers-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Workers IO Vulnerability Disclosure
  slug: workers-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Workers IO Trust Center
  slug: workers-io-trust-center
  summary_line: SOC 2 Type II
slug: workers-io
tags:
- Company
- Deterministic Simulation Testing
- Chaos Engineering
- Reliability
- Testing
- Distributed Systems
- MCP
- CLI
website: https://workers.io/
---
