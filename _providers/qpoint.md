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
    auth_clarity: bearer
    cli: quarter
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Connect RPC / gRPC services backing Qpoint''s control plane: an event store service and the qscan scheduler service, with shared protobuf types for connections, requests, issues, PII, and tags.'
  name: Qpoint Data Plane (Connect/gRPC)
  slug: qpoint-data-plane-connectgrpc
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.qpoint.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qpoint.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qpoint.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qpoint.io/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.qpoint.io/guides/qtap-guides/getting-started/qtap-starter-configuration-stdout-only.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qpoint-io
- group: company
  title: ''
  type: Blog
  url: https://www.qpoint.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qpoint.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.qpoint.io/
- group: agent
  href: https://artifacts.apis.io/qpoint/mcp/qpoint-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qpoint-mcp.yml
- group: build
  href: https://artifacts.apis.io/qpoint/cli/qpoint-cli.yml
  title: ''
  type: CLI
  url: cli/qpoint-cli.yml
- group: build
  href: https://artifacts.apis.io/qpoint/packages/qpoint-packages.yml
  title: ''
  type: SDKs
  url: packages/qpoint-packages.yml
- group: build
  href: https://artifacts.apis.io/qpoint/packages/qpoint-packages.yml
  title: ''
  type: Packages
  url: packages/qpoint-packages.yml
- group: auth
  href: https://artifacts.apis.io/qpoint/authentication/qpoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qpoint-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qpoint/security/qpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qpoint-domain-security.yml
- group: design
  href: https://artifacts.apis.io/qpoint/conformance/qpoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qpoint-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.qpoint.io/security-and-compliance.md
- group: design
  href: https://artifacts.apis.io/qpoint/lifecycle/qpoint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qpoint-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qpoint/changelog/qpoint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qpoint-changelog.yml
- group: agent
  href: https://artifacts.apis.io/qpoint/llms/qpoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qpoint-llms.txt
created: '2026-07-17'
description: Qpoint is a security and observability company that uses eBPF to give teams full visibility and control over egress and service-to-service traffic without proxies, sidecars, or code changes. Its product line includes qtap (a lightweight eBPF sensor that captures pre-encrypted HTTPS traffic and the originating process context), Qplane (a cloud-managed control plane and dashboard), qscan (an artifact/PII scanner), and qcontrol (agentic-AI security controls, in beta). Qpoint exposes its telemetry through a Connect RPC / gRPC data plane, a hosted Model Context Protocol (MCP) server for AI agents, plugin SDKs in Rust, C, and Zig, and OpenTelemetry/Prometheus integrations. Backed by Bloomberg Beta and Uncork Capital.
image: https://www.qpoint.io/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at pulse.qpoint.io over HTTP.
  name: Qpoint MCP Server
  slug: qpoint
modified: '2026-07-20'
name: Qpoint
nav: Providers
network: true
overview: 'Qpoint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Observability, eBPF, and Network Traffic.


  Qpoint''s developer surface includes documentation, getting-started guide, quickstart, engineering blog, pricing, signup flow, CLI, and 13 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 35.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 35.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qpoint/qpoint-2026-09-02T152540.png
security:
- kind: authentication
  name: Qpoint Authentication
  slug: qpoint-authentication
  summary_line: http-bearer/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Qpoint Domain Security
  slug: qpoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qpoint
tags:
- Company
- Security
- Observability
- eBPF
- Network Traffic
- Egress Control
- AI Agents
- MCP
- gRPC
website: https://www.qpoint.io/
---
