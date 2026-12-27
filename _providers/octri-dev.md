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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 3
  name: Octri Agentic Access
  operation_count: 156
  slug: octri-dev-agentic-access
  summary_line: 156 operations · 82 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: 'Set up and run Octri from an agent over Streamable HTTP. Its tools are the operations of the Octri API: projects, specs, SDKs, docs, GitHub, webhooks, monitoring, status page and MCP settings. It sign'
  name: Octri MCP Server
  slug: octri-dev-mcp-server
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: See what changed between two versions of a spec.
  name: Octri Changelog API
  slug: octri-dev-changelog-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Read the documentation pages generated from a spec.
  name: Octri Docs API
  slug: octri-dev-docs-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Link a repository as the source of the spec and the docs.
  name: Octri GitHub API
  slug: octri-dev-github-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Manage the project's MCP server and see how agents use it.
  name: Octri MCP API
  slug: octri-dev-mcp-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Describe this API to tools and agents.
  name: Octri Meta API
  slug: octri-dev-meta-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Read production errors, traces and releases, and set alerts, uptime checks and SLOs.
  name: Octri Monitoring API
  slug: octri-dev-monitoring-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Create a project and configure its docs site.
  name: Octri Projects API
  slug: octri-dev-projects-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Build SDKs from the current spec, download them and publish them to registries.
  name: Octri SDK API
  slug: octri-dev-sdk-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Ingest the OpenAPI spec that docs, SDKs and MCP tools are generated from.
  name: Octri Specs API
  slug: octri-dev-specs-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Post incidents and announcements to the public status page.
  name: Octri Status Page API
  slug: octri-dev-status-page-api
- baseURL: https://api.octri.dev
  baseurl_source: declared
  description: Send project events to your own endpoints.
  name: Octri Webhooks API
  slug: octri-dev-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Octri Dev Webhooks
  slug: octri-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/octri-dev/agentic-access/octri-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octri-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/rules/octri-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/octri-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/json-ld/octri-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octri-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/octri-dev/vocabulary/octri-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octri-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/data-model/octri-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octri-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/octri-dev/scopes/octri-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/octri-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/errors/octri-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/octri-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/conformance/octri-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octri-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/octri-dev/well-known/octri-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octri-dev-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/octri-dev/finops/octri-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/octri-dev-finops.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/asyncapi/octri-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/octri-dev-webhooks.yml
- group: build
  href: https://artifacts.apis.io/octri-dev/integrations/octri-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/octri-dev-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/octri-dev/rate-limits/octri-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octri-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/components/octri-dev-components.yml
  title: ''
  type: Components
  url: components/octri-dev-components.yml
- group: build
  href: https://artifacts.apis.io/octri-dev/cli/octri-dev-cli.yml
  title: ''
  type: CLI
  url: cli/octri-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/lifecycle/octri-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/octri-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/octri-dev/mcp/octri-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/octri-dev-mcp.yml
- group: build
  href: https://artifacts.apis.io/octri-dev/packages/octri-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/octri-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/octri-dev/packages/octri-dev-packages.yml
  title: ''
  type: Packages
  url: packages/octri-dev-packages.yml
- group: commercial
  href: https://artifacts.apis.io/octri-dev/plans/octri-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octri-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/octri-dev/conventions/octri-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/octri-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/octri-dev/authentication/octri-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octri-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/octri-dev/llms/octri-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octri-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/octri-dev/hosts/octri-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/octri-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/octri-dev/vendors/octri-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/octri-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://octri.dev/security
- group: company
  title: ''
  type: Newsroom
  url: https://octri.dev/press
- group: start
  title: ''
  type: Login
  url: https://app.octri.dev/login
- group: start
  title: ''
  type: SignUp
  url: https://app.octri.dev/register
- group: auth
  href: https://artifacts.apis.io/octri-dev/security/octri-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octri-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://octri.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://octri.dev/developers
- group: operate
  title: ''
  type: Support
  url: https://octri.dev/support
- group: company
  title: ''
  type: Blog
  url: https://octri.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octridev
- group: commercial
  title: ''
  type: Pricing
  url: https://octri.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octri.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octri.dev/privacy
- group: other
  title: ''
  type: Features
  url: https://octri.dev/api-studio
- group: other
  title: ''
  type: Features
  url: https://octri.dev/sdk-studio
- group: other
  title: ''
  type: Features
  url: https://octri.dev/mcp
- group: other
  title: ''
  type: Features
  url: https://octri.dev/monitoring
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OctriDev/octri-cli
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OctriDev/octri-mcp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/OctriDev/octri-node
- group: build
  title: ''
  type: Packages
  url: https://www.npmjs.com/~octri
- group: operate
  title: ''
  type: ChangeLog
  url: https://octri.dev/developers/changelog
- group: company
  title: ''
  type: BlogRSS
  url: https://octri.dev/blog/rss.xml
- group: other
  title: ''
  type: X
  url: https://x.com/octridev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/octri-dev/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@octridev
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/octri.dev/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://octri.dev/llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://octri.dev/developers/llms.txt
- group: commercial
  href: https://artifacts.apis.io/octri-dev/terms/octri-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/octri-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/octri-dev/privacy/octri-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octri-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/octri-dev/eligibility/octri-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/octri-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/octri-dev/ai-preferences/octri-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/octri-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/octri-dev/data-license/octri-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/octri-dev-data-license.yml
- group: docs
  title: Octri developer documentation
  type: Documentation
  url: https://octri.dev/developers
- group: build
  title: Octri CLI documentation
  type: CLI
  url: https://octri.dev/developers/cli/get-started/overview
- group: agent
  title: Octri CLI MCP server
  type: MCPServer
  url: https://octri.dev/developers/cli/mcp/serve
- group: docs
  title: ''
  type: APIReference
  url: https://api.octri.dev/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://octri.dev/developers/platform/get-started/quickstart
- group: operate
  title: ''
  type: StatusPage
  url: https://status.octri.dev
- group: other
  title: ''
  type: Subprocessors
  url: https://octri.dev/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://octri.dev/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://octri.dev/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://octri.dev/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://octri.dev/privacy
- group: design
  title: ''
  type: Webhooks
  url: https://octri.dev/developers/platform/account/webhooks
- group: agent
  title: ''
  type: AgentSkill
  url: https://octri.dev/.well-known/agent-skills/index.json
- group: operate
  title: ''
  type: RateLimits
  url: https://octri.dev/fair-use
- group: commercial
  title: ''
  type: Plans
  url: https://octri.dev/developers/platform/account/plans
created: '2026-10-28'
description: Octri is a platform for generating and maintaining API documentation, SDKs, and MCP servers from OpenAPI specifications, with API and SDK monitoring. API Studio publishes documentation on a custom domain, SDK Studio builds client libraries in ten languages (TypeScript, Python, Go, Java, Kotlin, Ruby, PHP, Rust, Swift and Dart) and publishes them to their registries, MCP Studio hosts an MCP server for each project, and Monitoring reports errors, traces, releases and uptime. Octri can be driven through its REST API, its command line, or its own hosted MCP server.
finops:
- has_sources: true
  method: derived
  name: Octri Finops
  primary_unit: subscription
  service_category: ''
  slug: octri-dev-finops
  template: false
image: https://octri.dev/opengraph-image
json_schemas:
- name: ChangelogEntry
  property_count: 11
  slug: octri-dev-changelog-entry
- name: octri.json
  property_count: 9
  slug: octri-dev-octri-config
- name: ProjectUpdate
  property_count: 10
  slug: octri-dev-project-update
- name: SdkArtifact
  property_count: 13
  slug: octri-dev-sdk-artifact
- name: SdkBuild
  property_count: 7
  slug: octri-dev-sdk-build
- name: SpecStatus
  property_count: 4
  slug: octri-dev-spec-status
- name: TranslationRunRequest
  property_count: 4
  slug: octri-dev-translation-run-request
jsonld:
- class_count: 21
  name: Octri Dev Context
  property_count: 163
  slug: octri-dev-context
layout: provider
mcp_servers:
- description: 'Octri''s own hosted MCP server for managing an Octri account: projects, specs, SDKs, docs, GitHub, webhooks, monitoring, status page and MCP settings. Its tools are the operations of the Octri API. It '
  name: Octri MCP Server
  slug: octri
- description: 'Runs locally over stdio with the command octri mcp serve and exposes the Octri CLI as tools: push specs, build SDKs, read generated source and production errors. Listed in the MCP Registry as dev.octr'
  name: Octri CLI MCP server
  slug: octri-cli-mcp-server
modified: '2026-12-24'
name: Octri
nav: Providers
network: true
overview: 'Octri publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Changelog API, Docs API, GitHub API, and 9 more. Tagged areas include Company, OpenAPI, Documentation, SDK, and Monitoring.


  The Octri catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Octri''s developer surface includes CLI, authentication, signup flow, support, engineering blog, pricing, changelog, and 67 more developer resources.'
plans:
- name: Octri Plans Pricing
  plan_count: 5
  slug: octri-dev-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Octri Rate Limits
  slug: octri-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Octri API Rules
  rule_count: 69
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 8
  slug: octri-dev-rules
scopes:
- name: Octri Scopes
  scope_count: 3
  slug: octri-dev-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 78.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.7
      facet: regulatory
      mean: 15.1
      score: 53.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.88
  coverage:
    artifact_dirs: 44
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.2
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 79.1
    discoverability: 93.3
    operational_transparency: 78.6
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/octri-dev/octri-dev-2026-11-03T140437.png
security:
- kind: authentication
  name: Octri Authentication
  slug: octri-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Octri Domain Security
  slug: octri-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: octri-dev-build-and-publish-sdks
  slug: octri-dev-build-and-publish-sdks
  url: https://artifacts.apis.io/octri-dev/skills/octri-dev-build-and-publish-sdks.md
- name: octri-dev-publish-docs-from-spec
  slug: octri-dev-publish-docs-from-spec
  url: https://artifacts.apis.io/octri-dev/skills/octri-dev-publish-docs-from-spec.md
- name: octri-dev-triage-production-errors
  slug: octri-dev-triage-production-errors
  url: https://artifacts.apis.io/octri-dev/skills/octri-dev-triage-production-errors.md
- name: set-up-octri
  slug: set-up-octri
  url: https://artifacts.apis.io/octri-dev/skills/set-up-octri.md
slug: octri-dev
tags:
- Company
- OpenAPI
- Documentation
- SDK
- Monitoring
- MCP
- API Tooling
- API Documentation
- SDK Generation
- API Monitoring
- SDK Monitoring
website: https://octri.dev
---
