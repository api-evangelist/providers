---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 37.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The Tailor Platform control plane. A single tailor.v1.OperatorService with 254 RPCs covering organizations, folders, teams, access grants, IP restrictions, workspaces, applications and every platform '
  name: Tailor Platform Operator API
  slug: tailor-platform-operator-api
- description: The Tailor data plane. TailorDB generates a full GraphQL API from each application's schema — queries, mutations, filtering, sorting, Relay-style cursor pagination and aggregation — extended by custom
  name: Tailor Application GraphQL API
  slug: tailor-application-graphql-api
- description: HTTP endpoints Tailor provisions for external systems to trigger executor operations inside a workspace. Accepts application/json and application/x-www-form-urlencoded, is rate limited to 100 requests
  name: Tailor Executor Incoming Webhook API
  slug: tailor-executor-incoming-webhook-api
artifact_total: 17
asyncapis:
- description: ''
  name: Tailor Webhooks
  slug: tailor-webhooks
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/tailor-inc/proto/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.tailor.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tailor.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tailor.tech
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tailor.tech/reference/api/api-references
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tailor.tech/sdk/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.tailor.tech/administration/support
- group: company
  title: ''
  type: Blog
  url: https://www.tailor.tech/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tailor-platform
- group: start
  title: ''
  type: SignUp
  url: https://console.tailor.tech
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tailor.tech/privacy
- group: other
  href: https://artifacts.apis.io/tailor/grpc/tailor-grpc.yml
  title: ''
  type: Protobuf
  url: grpc/tailor-grpc.yml
- group: build
  href: https://artifacts.apis.io/tailor/packages/tailor-packages.yml
  title: ''
  type: Packages
  url: packages/tailor-packages.yml
- group: build
  href: https://artifacts.apis.io/tailor/packages/tailor-packages.yml
  title: ''
  type: SDKs
  url: packages/tailor-packages.yml
- group: build
  href: https://artifacts.apis.io/tailor/cli/tailor-cli.yml
  title: ''
  type: CLI
  url: cli/tailor-cli.yml
- group: agent
  href: https://artifacts.apis.io/tailor/mcp/tailor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tailor-mcp.yml
- group: build
  href: https://artifacts.apis.io/tailor/mcp/tailor-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tailor-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tailor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tailor/llms/tailor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tailor-llms.txt
- group: agent
  href: https://artifacts.apis.io/tailor/well-known/tailor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tailor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tailor/authentication/tailor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tailor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tailor/scopes/tailor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tailor-scopes.yml
- group: design
  href: https://artifacts.apis.io/tailor/conformance/tailor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tailor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tailor/conformance/tailor-conformance.yml
  title: ''
  type: Compliance
  url: conformance/tailor-conformance.yml
- group: design
  href: https://artifacts.apis.io/tailor/errors/tailor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tailor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tailor/lifecycle/tailor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tailor-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tailor/lifecycle/tailor-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tailor-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tailor/changelog/tailor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tailor-changelog.yml
- group: design
  href: https://artifacts.apis.io/tailor/conventions/tailor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tailor-conventions.yml
- group: start
  href: https://artifacts.apis.io/tailor/sandbox/tailor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tailor-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tailor/components/tailor-components.yml
  title: ''
  type: Components
  url: components/tailor-components.yml
- group: design
  href: https://artifacts.apis.io/tailor/data-model/tailor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tailor-data-model.yml
- group: design
  href: https://artifacts.apis.io/tailor/asyncapi/tailor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tailor-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/tailor/rate-limits/tailor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tailor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tailor/plans/tailor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tailor-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tailor/security/tailor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tailor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tailor/security/tailor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tailor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tailor/security/tailor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tailor-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tailor/terms/tailor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tailor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tailor/privacy/tailor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tailor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tailor/compliance/tailor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tailor-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/tailor/data-license/tailor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tailor-data-license.yml
created: '2026-08-29'
description: Tailor Technologies builds Tailor Platform, a headless, API-first ERP for retail, e-commerce and manufacturing operators. Its control plane is exposed as a single 254-RPC ConnectRPC service published as Protocol Buffers, and every application built on it gets an automatically generated GraphQL API over TailorDB with resolvers, pipelines, executors, workflows, an auth service and an OpenAI-compatible AI Gateway. The company ships a TypeScript SDK, a CLI, a Terraform provider, a React application framework (AppShell) and a first-party MCP server, and publishes llms.txt on both its marketing and documentation hosts. Tailor is a Y Combinator (S22) company and has raised $37M through Series A.
finops:
- has_sources: true
  method: derived
  name: Tailor Finops
  primary_unit: ''
  service_category: ''
  slug: tailor-finops
  template: true
image: https://www.tailor.tech/og.jpg
layout: provider
mcp_servers:
- description: Tailor ships a first-party MCP server inside the tailorctl CLI. It is distributed as the npm installer @tailor-platform/tailor-mcp, which downloads the platform-appropriate tailorctl binary and runs i
  name: Tailor Platform MCP Server
  slug: tailor-platform-mcp-server
modified: '2026-08-29'
name: Tailor
nav: Providers
network: true
overview: 'Tailor is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Headless ERP, Retail, and E-Commerce.


  The Tailor catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tailor''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 35 more developer resources.'
plans:
- name: Tailor Plans Pricing
  plan_count: 0
  slug: tailor-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Tailor Rate Limits
  slug: tailor-rate-limits
scopes:
- name: Tailor Scopes
  scope_count: 2
  slug: tailor-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 53.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.47
  coverage:
    artifact_dirs: 34
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 86.0
    discoverability: 76.7
    operational_transparency: 61.9
  previous_composite: 56.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tailor/tailor-2026-10-11T130613.png
security:
- kind: authentication
  name: Tailor Authentication
  slug: tailor-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Tailor Domain Security
  slug: tailor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tailor Vulnerability Disclosure
  slug: tailor-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Tailor Trust Center
  slug: tailor-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP
skill_count: 4
skills:
- name: tailor-executor-webhook-integration
  slug: tailor-executor-webhook-integration
  url: https://artifacts.apis.io/tailor/skills/tailor-executor-webhook-integration.md
- name: tailor-provision-workspace
  slug: tailor-provision-workspace
  url: https://artifacts.apis.io/tailor/skills/tailor-provision-workspace.md
- name: tailor-safe-schema-migration
  slug: tailor-safe-schema-migration
  url: https://artifacts.apis.io/tailor/skills/tailor-safe-schema-migration.md
- name: tailor
  slug: tailor-sdk-skill
  url: https://artifacts.apis.io/tailor/skills/tailor-sdk-skill.md
slug: tailor
tags:
- Company
- ERP
- Headless ERP
- Retail
- E-Commerce
- Supply Chain
- Inventory
- GraphQL
- gRPC
- Low-Code
- Composable Commerce
- Manufacturing
website: https://www.tailor.tech
---
