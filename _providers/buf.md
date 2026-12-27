---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Buf Schema Registry (BSR) is a centralized repository for managing, distributing, and documenting Protobuf schemas. It provides dependency management, generated SDKs in multiple languages, remote '
  name: Buf Schema Registry (BSR)
  slug: buf-schema-registry
- description: The Buf CLI is a local Protobuf development toolchain providing linting, breaking change detection, code generation, formatting, dependency management, and schema push/pull to the Buf Schema Registry.
  name: Buf CLI
  slug: buf-cli
artifact_total: 23
asyncapis:
- description: ''
  name: Buf Bsr Webhooks
  slug: buf-bsr-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/buf/finops/buf-finops.yml
  title: ''
  type: FinOps
  url: finops/buf-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bufbuild/buf/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bufbuild/buf/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bufbuild/buf/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/buf/security/buf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buf-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bufbuild
- group: company
  title: ''
  type: Website
  url: https://buf.build
- group: docs
  title: ''
  type: Documentation
  url: https://buf.build/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bufbuild
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bufbuild/buf
- group: company
  title: ''
  type: Blog
  url: https://buf.build/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://buf.build/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://buf.build/pricing
- group: start
  title: ''
  type: Signup
  url: https://buf.build/signup
- group: start
  title: ''
  type: Login
  url: https://buf.build/login
- group: operate
  title: ''
  type: Contact
  url: https://buf.build/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buf.build/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buf.build/legal/privacy-policy
- group: operate
  title: ''
  type: Community
  url: https://buf.build/b/slack
- group: start
  title: ''
  type: SchemaRegistry
  url: https://buf.build/registry
- group: start
  title: ''
  type: DeveloperPortal
  url: https://buf.build/docs
- group: docs
  title: ''
  type: APIReference
  url: https://buf.build/docs/bsr/apis/api-access/
- group: start
  title: ''
  type: GettingStarted
  url: https://buf.build/docs/bsr/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://buf.build/docs/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.buf.build
- group: design
  href: https://artifacts.apis.io/buf/lifecycle/buf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buf-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/buf/lifecycle/buf-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/buf-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/buf/changelog/buf-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/buf-changelog.yml
- group: other
  href: https://artifacts.apis.io/buf/grpc/buf-grpc-index.yml
  title: ''
  type: Protobuf
  url: grpc/buf-grpc-index.yml
- group: agent
  href: https://artifacts.apis.io/buf/mcp/buf-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buf-mcp.yml
- group: agent
  href: https://artifacts.apis.io/buf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/buf/llms/buf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buf-llms.txt
- group: build
  href: https://artifacts.apis.io/buf/packages/buf-packages.yml
  title: ''
  type: Packages
  url: packages/buf-packages.yml
- group: build
  href: https://artifacts.apis.io/buf/packages/buf-packages.yml
  title: ''
  type: SDKs
  url: packages/buf-packages.yml
- group: build
  title: ''
  type: Go SDK
  url: https://pkg.go.dev/buf.build/gen/go/bufbuild/registry/connectrpc/go
- group: build
  href: https://artifacts.apis.io/buf/cli/buf-cli.yml
  title: ''
  type: CLI
  url: cli/buf-cli.yml
- group: start
  href: https://artifacts.apis.io/buf/sandbox/buf-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/buf-sandbox.yml
- group: design
  href: https://artifacts.apis.io/buf/conventions/buf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buf-conventions.yml
- group: design
  href: https://artifacts.apis.io/buf/conventions/buf-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/buf-conventions.yml
- group: auth
  href: https://artifacts.apis.io/buf/authentication/buf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buf-authentication.yml
- group: auth
  href: https://artifacts.apis.io/buf/scopes/buf-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/buf-scopes.yml
- group: design
  href: https://artifacts.apis.io/buf/errors/buf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buf/data-model/buf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buf-data-model.yml
- group: operate
  href: https://artifacts.apis.io/buf/rate-limits/buf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buf/plans/buf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buf-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/buf/asyncapi/buf-bsr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/buf-bsr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/buf/conformance/buf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buf-conformance.yml
- group: auth
  href: https://artifacts.apis.io/buf/conformance/buf-conformance.yml
  title: ''
  type: Compliance
  url: conformance/buf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/buf/well-known/buf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buf-well-known.yml
- group: auth
  href: https://artifacts.apis.io/buf/security/buf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buf/security/buf-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/buf-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/buf/terms/buf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buf/privacy/buf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buf/eligibility/buf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buf-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/buf/data-license/buf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buf-data-license.yml
created: '2026-03-25'
description: 'Buf Technologies builds the modern toolchain for Protocol Buffers and gRPC: the buf CLI, the Buf Schema Registry (BSR), Protovalidate, Protobuf-ES and Protobuf-Py, and the Connect protocol, which is now a CNCF project. It replaces protoc-based workflows with linting, breaking-change detection, code generation, remote plugins, policy checks and centralized schema distribution. Buf''s own public API is published as Protobuf rather than OpenAPI — 33 services and 85 RPCs served over Connect, gRPC and gRPC-Web at the root of buf.build, Apache-2.0 licensed at github.com/bufbuild/registry-proto — and the same surface is exposed to agents as a remote MCP server at https://buf.build/mcp. Used by enterprises including EA, Intel, IBM, OpenAI and Okta. Bufstream, Buf''s Kafka-compatible streaming platform, was acquired by CoreWeave in May 2026 and is no longer a Buf product.'
features:
- features:
  - Style Guide Enforcement
  - Default and Custom Rules
  - CI/CD Compatible
  - Per-File Ignore Rules
  name: buf lint
  url: https://buf.build/docs/lint/
- features:
  - Breaking Change Detection
  - Wire Compatibility Checks
  - Source Compatibility Checks
  - Git-Based Comparison
  name: buf breaking
  url: https://buf.build/docs/breaking/
- features:
  - Multi-Language Code Generation
  - Remote Plugin Support
  - Managed Mode
  - Template Configuration
  name: buf generate
  url: https://buf.build/docs/generate/
- features:
  - Schema Publishing
  - Dependency Resolution
  - Module Locking
  - Version Tagging
  name: buf push / buf dep
  url: https://buf.build/docs/bsr/
- features:
  - Runtime Schema Discovery
  - gRPC Server Reflection
  - Prototransform Integration
  name: Reflection API
  url: https://buf.build/docs/bsr/reflection/
- features:
  - IDE Integration
  - Inline Linting
  - Autocomplete Support
  - VS Code Compatible
  name: Language Server Protocol
  url: https://buf.build/docs/cli/
finops:
- has_sources: true
  method: derived
  name: Buf Finops
  primary_unit: type
  service_category: ''
  slug: buf-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buf.png
layout: provider
mcp_servers:
- description: The Buf Schema Registry exposes its public v1 Registry API as MCP tools so an agent can find a module, fetch its schema, and inspect commits and labels without a generated client. Buf's own docs state
  name: Buf MCP Server
  slug: bsr
modified: '2026-09-13'
name: Buf
nav: Providers
network: true
overview: 'Buf is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Code Generation, gRPC, Kafka, Open Source, and Protocol Buffers.


  The Buf catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Buf''s developer surface includes documentation, engineering blog, pricing, signup flow, API reference, getting-started guide, support, and 48 more developer resources.'
plans:
- name: Buf Plans Pricing
  plan_count: 4
  slug: buf-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Buf Rate Limits
  slug: buf-rate-limits
scopes:
- name: Buf Scopes
  scope_count: 1
  slug: buf-scopes
  summary_line: 1 scope · authorization_code
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: base
      contribution: -1.13
      facet: open_source
      score: 53.1
      weight: 0.1
    base: 64.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.88
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 86.0
    discoverability: 66.7
    operational_transparency: 85.7
  open_source:
    applies: true
    score: 53.1
  previous_composite: 67.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buf/buf-2026-06-20T173740.png
security:
- kind: authentication
  name: Buf Authentication
  slug: buf-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Buf Domain Security
  slug: buf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Buf Vulnerability Disclosure
  slug: buf-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 2
skills:
- name: buf-bsr-api
  slug: buf-bsr-api
  url: https://artifacts.apis.io/buf/skills/buf-bsr-api.md
- name: protobuf
  slug: buf-protobuf
  url: https://artifacts.apis.io/buf/skills/buf-protobuf.md
slug: buf
tags:
- Code Generation
- gRPC
- Kafka
- Open Source
- Protocol Buffers
- Schema Registry
- SDK
- Streaming
use_cases:
- features:
  - Centralized Schema Registry
  - Module Versioning
  - Dependency Management
  - Schema Discovery
  - API Documentation Generation
  - Breaking Change Prevention
  name: Protobuf Schema Management
  url: https://buf.build/product/bsr
- features:
  - Multi-Language SDK Generation
  - Remote Plugin Execution
  - Go SDK Generation
  - Python SDK Generation
  - TypeScript/npm SDK Generation
  - Java/Maven SDK Generation
  - Rust/Cargo SDK Generation
  - Swift SDK Generation
  - .NET/NuGet SDK Generation
  name: Code Generation
  url: https://buf.build/docs/generate/
- features:
  - Protobuf Style Enforcement
  - Breaking Change Detection
  - CI/CD Integration
  - Custom Policy Rules
  - Field Deprecation Tracking
  name: API Linting and Governance
  url: https://buf.build/docs/lint/
- features:
  - gRPC Server Support
  - Connect Protocol
  - Browser-Compatible RPC
  - Mobile Client Support
  - Protovalidate Semantic Validation
  name: gRPC and ConnectRPC Development
  url: https://connectrpc.com/
website: https://buf.build
---
