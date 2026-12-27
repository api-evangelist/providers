---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: gRPC services served by a Zelos agent (desktop app or headless agent) for publishing and subscribing to trace data streams (TracePublish, TraceSubscribe) and for listing, inspecting and executing exte
  name: Zelos Agent gRPC API
  slug: zelos-agent-grpc-api
- description: Model Context Protocol server served by a Zelos agent over the streamable HTTP transport, letting an AI assistant on the same computer search signals, read live and recorded data, work with notebooks,
  name: Zelos MCP Server
  slug: zelos-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/zelos-cloud/plans/zelos-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zelos-cloud-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zelos-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/zelos-cloud/cli/zelos-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/zelos-cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/zelos-cloud/changelog/zelos-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zelos-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/zelos-cloud/conventions/zelos-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zelos-cloud-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zelos-cloud/authentication/zelos-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zelos-cloud-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.zeloscloud.io/latest/reference/release-notes/sdk/
- group: design
  href: https://artifacts.apis.io/zelos-cloud/lifecycle/zelos-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zelos-cloud-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/zelos-cloud/grpc/zelos-cloud-trace.proto
  title: ''
  type: Protobuf
  url: grpc/zelos-cloud-trace.proto
- group: other
  href: https://artifacts.apis.io/zelos-cloud/grpc/zelos-cloud-subscribe.proto
  title: ''
  type: Protobuf
  url: grpc/zelos-cloud-subscribe.proto
- group: other
  href: https://artifacts.apis.io/zelos-cloud/grpc/zelos-cloud-publish.proto
  title: ''
  type: Protobuf
  url: grpc/zelos-cloud-publish.proto
- group: other
  href: https://artifacts.apis.io/zelos-cloud/grpc/zelos-cloud-actions.proto
  title: ''
  type: Protobuf
  url: grpc/zelos-cloud-actions.proto
- group: agent
  href: https://artifacts.apis.io/zelos-cloud/mcp/zelos-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zelos-cloud-mcp.yml
- group: other
  href: https://artifacts.apis.io/zelos-cloud/hosts/zelos-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zelos-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/zelos-cloud/integrations/zelos-cloud-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zelos-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zelos-cloud/vendors/zelos-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zelos-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/zelos-cloud/packages/zelos-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/zelos-cloud-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://docs.zeloscloud.io/latest/getting-started/install-sdk/
- group: auth
  href: https://artifacts.apis.io/zelos-cloud/security/zelos-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zelos-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeloscloud.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zeloscloud.io/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zeloscloud.io/latest/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zeloscloud.io/latest/sdk/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://zeloscloud.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeloscloud
- group: operate
  title: ''
  type: Support
  url: https://zeloscloud.io/support
- group: start
  title: ''
  type: Login
  url: https://console.zeloscloud.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.zeloscloud.io/latest/cloud/storage-and-billing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zeloscloud.io/latest/reference/release-notes/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeloscloud.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeloscloud.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zeloscloud.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://zeloscloud.io/privacy
created: '2026-12-24'
description: 'Zelos (Zelos, Inc., zeloscloud.io) is a data platform for hardware systems: engineering teams use it to observe, control, test and analyze a system in real time, from prototype to production. A local Zelos agent collects live telemetry from devices and test benches through protocol extensions (CAN, Modbus, OPC-UA, MQTT, XCP and more), the desktop app plots and replays it on one timeline, and Zelos Cloud shares traces and published notebooks across an organization. Developers integrate through open-source Python, Rust and Go SDKs that stream data to the agent over gRPC, the zelos CLI, a pytest plugin for hardware tests, and an MCP server the agent serves to AI assistants on the same machine. Backed by Y Combinator.'
image: https://zeloscloud.io/og.png
layout: provider
mcp_servers:
- description: The Zelos agent (desktop app or headless agent) serves its data and tools over the Model Context Protocol using the streamable HTTP transport. The server is off by default, answers only loopback clien
  name: Zelos MCP server
  slug: zelos-mcp-server
modified: '2026-12-24'
name: Zelos
nav: Providers
network: true
overview: 'Zelos is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Telemetry, Observability, and Testing.


  Zelos'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: Zelos Plans Pricing
  plan_count: 5
  slug: zelos-cloud-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Zelos Rate Limits
  slug: zelos-cloud-rate-limits
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 15.1
      score: 21.5
      weight: 0.15
    base: 43.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.32
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 69.8
    discoverability: 65.0
    operational_transparency: 26.2
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zelos Authentication
  slug: zelos-cloud-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Zelos Domain Security
  slug: zelos-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: develop-extension
  slug: zelos-cloud-develop-extension
  url: https://artifacts.apis.io/zelos-cloud/skills/zelos-cloud-develop-extension.md
slug: zelos-cloud
tags:
- Company
- Hardware
- Telemetry
- Observability
- Testing
- IoT
- Data Platform
- MCP
- gRPC
website: https://zeloscloud.io
---
