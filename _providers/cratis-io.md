---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The language-agnostic gRPC/protobuf boundary of the Chronicle kernel: event stores, namespaces, event types, event sequences and appends, observers, reactors, reducers, projections, read models, jobs,'
  name: Cratis Chronicle gRPC API
  slug: chronicle-grpc-api
- description: A Model Context Protocol server that connects an AI agent to a running Chronicle event store over stdio, shipped as the cratis/chronicle-mcp Docker image. Operate-side tools read events, observers, fa
  name: Chronicle MCP Server
  slug: chronicle-mcp
artifact_total: 8
common:
- group: design
  title: ''
  type: Webhooks
  url: https://blog.cratis.io/tags/webhooks/
- group: auth
  title: ''
  type: Security
  url: https://blog.cratis.io/tags/security/
- group: docs
  title: ''
  type: APIReference
  url: https://www.cratis.io/cli/reference/screenplay/
- group: commercial
  href: https://artifacts.apis.io/cratis-io/plans/cratis-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cratis-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cratis-io/cli/cratis-io-cli.yml
  title: ''
  type: CLI
  url: cli/cratis-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/cratis-io/changelog/cratis-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cratis-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cratis-io/conventions/cratis-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cratis-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cratis-io/conventions/cratis-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cratis-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cratis-io/authentication/cratis-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cratis-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.cratis.io/chronicle-mcp/configuration/
- group: design
  href: https://artifacts.apis.io/cratis-io/lifecycle/cratis-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cratis-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cratis-io/conformance/cratis-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cratis-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cratis-io/llms/cratis-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cratis-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cratis-io/mcp/cratis-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cratis-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/cratis-io/well-known/cratis-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cratis-io-security.txt
- group: auth
  href: https://artifacts.apis.io/cratis-io/well-known/cratis-io-cratis-studio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cratis-io-cratis-studio-security.txt
- group: auth
  href: https://artifacts.apis.io/cratis-io/well-known/cratis-io-cratis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cratis-io-cratis-security.txt
- group: auth
  href: https://artifacts.apis.io/cratis-io/well-known/cratis-io-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cratis-io-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/cratis-io/well-known/cratis-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cratis-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cratis-io/hosts/cratis-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cratis-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cratis-io/integrations/cratis-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cratis-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cratis-io/vendors/cratis-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cratis-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cratis-io/packages/cratis-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cratis-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cratis-io/packages/cratis-io-packages.yml
  title: ''
  type: Packages
  url: packages/cratis-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cratis-io/security/cratis-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cratis-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cratis-io/security/cratis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cratis-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cratis.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cratis.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cratis.io/chronicle/get-started/
- group: company
  title: ''
  type: Blog
  url: https://blog.cratis.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cratis
- group: commercial
  title: ''
  type: Pricing
  url: https://cratis.studio/pricing/
- group: commercial
  title: ''
  type: Pricing
  url: https://cratis.direct/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cratis.studio/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cratis.studio/terms-and-conditions.html
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/kt4AMpV8WV
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CratisStack
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Cratis/Chronicle/releases
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cratis.studio/privacy-policy.html
- group: other
  title: ''
  type: DataResidency
  url: https://cratis.studio/privacy-policy.html
- group: other
  href: https://artifacts.apis.io/cratis-io/grpc/cratis-io-chronicle-eventsequences.proto
  title: ''
  type: Protobuf
  url: grpc/cratis-io-chronicle-eventsequences.proto
created: '2026-12-24'
description: Cratis is a small company that builds and maintains the Cratis Platform, a set of open-source (MIT) tools for event-sourced and CQRS applications plus paid hosted products. Its flagship, Chronicle, is an event-sourcing database and processing runtime that exposes a language-agnostic gRPC/protobuf boundary, with a first-class .NET client and clients for TypeScript, Kotlin/Java, Python, Elixir and Go, storage on MongoDB, PostgreSQL, SQL Server or SQLite, and outbound webhooks signed per the Standard Webhooks framing. Chronicle MCP puts a running event store in reach of AI agents over stdio, and the Cratis CLI inspects and operates it. Other products include Arc (CQRS framework), Components (React), Screenplay and Stage (event modeling), Cratis Studio (paid collaborative event-modeling) and Cratis Direct (a control plane for agentic engineering).
image: https://www.cratis.io/og-image.jpg
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 33 tools listed.
  name: Chronicle MCP Server
  slug: chronicle-mcp-server
modified: '2026-12-24'
name: Cratis
nav: Providers
network: true
overview: 'Cratis is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event Sourcing, CQRS, Event Store, and gRPC.


  Cratis'' developer surface includes API reference, CLI, changelog, authentication, documentation, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: Cratis Plans Pricing
  plan_count: 8
  slug: cratis-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Cratis Rate Limits
  slug: cratis-io-rate-limits
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 43.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.37
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 23.4
    developer_ergonomics: 62.8
    discoverability: 73.3
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cratis Authentication
  slug: cratis-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Cratis Domain Security
  slug: cratis-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cratis Vulnerability Disclosure
  slug: cratis-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cratis-io
tags:
- Company
- Event Sourcing
- CQRS
- Event Store
- gRPC
- MCP
- Open Source
- Developer Tools
- .NET
website: https://cratis.io/
---
