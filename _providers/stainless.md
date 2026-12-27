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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Stainless Agentic Access
  operation_count: 25
  slug: stainless-agentic-access
  summary_line: 25 operations · 11 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Generate production-ready SDKs in TypeScript, Python, Go, Java, Kotlin, Ruby, C#, PHP, and Terraform from an OpenAPI specification. Stainless handles HTTP requests, retries with exponential backoff, s
  name: Stainless SDK Generator
  slug: stainless
- description: The Stainless Docs Platform combines your API reference, usage examples, and narrative guides into a single, cohesive experience that evolves with your API. Go from an OpenAPI spec to a live, interact
  name: Stainless Docs Platform
  slug: stainless-docs-platform
- description: 'Stainless generates production-ready MCP (Model Context Protocol) servers optimized for agentic coding and context limits directly from an OpenAPI spec. Production-grade capabilities including OAuth, '
  name: Stainless MCP Servers
  slug: stainless-mcp-servers
- description: The Stainless CLI generates production-ready command-line interfaces from an OpenAPI specification. Generated CLIs provide a consistent, typed interface for interacting with any API from the terminal.
  name: Stainless CLI
  slug: stainless-cli
- description: Stainless generates production-ready Terraform providers from an OpenAPI specification, enabling infrastructure-as-code access to any REST API without manual Terraform provider development.
  name: Stainless Terraform Providers
  slug: stainless-terraform
- baseURL: v1
  baseurl_source: spec
  description: The Build Target Outputs API from Stainless — 1 operation(s) for build target outputs.
  name: Stainless Build Target Outputs API
  phrasing_intents:
  - id: getV0BuildTargetOutputs
    intent: Download a build target's output
    question: How do I download the source files for a build target?
  phrasing_ops: 1
  slug: stainless-build-target-outputs-api
- baseURL: v1
  baseurl_source: spec
  description: The Builds API from Stainless — 4 operation(s) for builds.
  name: Stainless Builds API
  phrasing_intents:
  - id: getV0Builds
    intent: List builds for a project
    question: Which builds have been triggered for a project?
  - id: postV0Builds
    intent: Trigger a build on a branch
    question: How do I kick off a new build of a project branch?
  - id: getV0BuildsByBuildId
    intent: Get a build
    question: What is the status of a particular build?
  - id: postV0BuildsCompare
    intent: Create two comparable builds
    question: How do I create two builds whose outputs I can compare?
  - id: getV0BuildsByBuildIdDiagnostics
    intent: Get diagnostics for a build
    question: What diagnostics came back for a build?
  phrasing_ops: 5
  slug: stainless-builds-api
- baseURL: v1
  baseurl_source: spec
  description: The Orgs API from Stainless — 2 operation(s) for orgs.
  name: Stainless Orgs API
  phrasing_intents:
  - id: getV0Orgs
    intent: List organizations
    question: Which organizations can I access?
  - id: getV0OrgsByOrg
    intent: Retrieve an organization
    question: How do I look up an organization by name?
  phrasing_ops: 2
  slug: stainless-orgs-api
- baseURL: v1
  baseurl_source: spec
  description: The Projects API from Stainless — 9 operation(s) for projects.
  name: Stainless Projects API
  phrasing_intents:
  - id: getV0Projects
    intent: List projects in an organization
    question: Which projects exist in my organization?
  - id: postV0Projects
    intent: Create a new project
    question: How do I create a new project from an OpenAPI spec?
  - id: getV0ProjectsByProject
    intent: Retrieve a project
    question: What are the details of a specific project?
  - id: patchV0ProjectsByProject
    intent: Update a project's display name
    question: Can I rename a project's display name?
  - id: postV0ProjectsByProjectGenerateCommitMessage
    intent: Generate an AI commit message for a project
    question: Can AI write a commit message for changes between two refs in a project?
  - id: getV0ProjectsByProjectBranches
    intent: List a project's branches
    question: Which branches exist in a project?
  - id: postV0ProjectsByProjectBranches
    intent: Create a branch in a project
    question: How do I create a new branch in a project?
  - id: deleteV0ProjectsByProjectBranchesByBranch
    intent: Delete a project branch
    question: How do I delete a branch from a project?
  phrasing_ops: 14
  slug: stainless-projects-api
- baseURL: v1
  baseurl_source: spec
  description: The User API from Stainless — 1 operation(s) for user.
  name: Stainless User API
  phrasing_intents:
  - id: getV0User
    intent: Get the current user
    question: Who is the user I'm authenticated as?
  phrasing_ops: 1
  slug: stainless-user-api
- baseURL: v1
  baseurl_source: spec
  description: The Spec API from Stainless — 1 operation(s) for spec.
  name: Stainless Spec API
  phrasing_intents:
  - id: getV0SpecApplicationByClientIdByProjectName
    intent: Get an application's decorated spec
    question: What does the decorated spec look like for my application?
  phrasing_ops: 1
  slug: stainless-spec-api
- baseURL: v1
  baseurl_source: spec
  description: The Open API API from Stainless — 1 operation(s) for open api.
  name: Stainless Open API
  phrasing_intents:
  - id: getV0Openapi
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for the v0 API?
  phrasing_ops: 1
  slug: stainless-open-api-api
artifact_total: 39
collections:
- collection_type: open
  name: Stainless Platform Build Target Outputs API
  slug: open-stainless-build-target-outputs-api
- collection_type: open
  name: Stainless Platform Build Target Outputs Builds API
  slug: open-stainless-builds-api
- collection_type: open
  name: Stainless Platform Build Target Outputs Orgs API
  slug: open-stainless-orgs-api
- collection_type: open
  name: Stainless Platform Build Target Outputs Projects API
  slug: open-stainless-projects-api
- collection_type: open
  name: Stainless Platform Build Target Outputs User API
  slug: open-stainless-user-api
- collection_type: open
  name: Stainless Platform API
  slug: open-stainless
common:
- group: commercial
  href: https://artifacts.apis.io/stainless/finops/stainless-finops.yml
  title: ''
  type: FinOps
  url: finops/stainless-finops.yml
- group: operate
  href: https://artifacts.apis.io/stainless/rate-limits/stainless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stainless-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stainless/plans/stainless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stainless-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stainless/rules/stainless-rules.yml
  title: ''
  type: Spectral
  url: rules/stainless-rules.yml
- group: design
  href: https://artifacts.apis.io/stainless/json-ld/stainless-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stainless-context.jsonld
- group: design
  href: https://artifacts.apis.io/stainless/vocabulary/stainless-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stainless-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stainless/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stainless/data-model/stainless-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stainless-data-model.yml
- group: build
  href: https://artifacts.apis.io/stainless/cli/stainless-cli.yml
  title: ''
  type: CLI
  url: cli/stainless-cli.yml
- group: design
  href: https://artifacts.apis.io/stainless/conventions/stainless-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stainless-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stainless/security/stainless-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stainless-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/stainless/conformance/stainless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stainless-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stainless/llms/stainless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stainless-llms.txt
- group: auth
  href: https://artifacts.apis.io/stainless/well-known/stainless-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stainless-security.txt
- group: auth
  href: https://artifacts.apis.io/stainless/well-known/stainless-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stainless-app-security.txt
- group: auth
  href: https://artifacts.apis.io/stainless/well-known/stainless-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stainless-api-security.txt
- group: agent
  href: https://artifacts.apis.io/stainless/well-known/stainless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stainless-well-known.yml
- group: other
  href: https://artifacts.apis.io/stainless/hosts/stainless-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stainless-hosts.yml
- group: other
  href: https://artifacts.apis.io/stainless/vendors/stainless-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stainless-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.stainless.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.stainless.com/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stainless.com/docs/quickstart-studio
- group: other
  href: https://artifacts.apis.io/stainless/capabilities/stainless-capability-edges.yml
  title: Stainless Business Capability Map
  type: CapabilityMap
  url: capabilities/stainless-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/stainless/vendor-facets/stainless-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/stainless-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://www.stainless.com/
- group: agent
  href: https://artifacts.apis.io/stainless/agentic-access/stainless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stainless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stainless/security/stainless-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stainless-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stainless/security/stainless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stainless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stainless/authentication/stainless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stainless-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stainless-api
- group: docs
  title: ''
  type: OpenAPI
  url: https://storage.googleapis.com/stainless-sdk-openapi-specs/stainless/stainless-v0-4ec3b12ce6b2e1e2eb800fab7dea5fc272c8c7aaf364a5305af5f4eda95e07b3.yml
- group: start
  title: ''
  type: Portal
  url: https://www.stainless.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stainless.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stainless.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.stainless.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.stainless.com/changelog
- group: start
  title: ''
  type: Login
  url: https://app.stainless.com/login
- group: company
  title: ''
  type: About
  url: https://www.stainless.com/company
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stainless-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stainless.com/legal/terms-conditions
- group: other
  title: ''
  type: Customers
  url: https://www.stainless.com/customers
coverage:
  checked: '2026-10-10'
  detail: The OpenAPI file at the requested URL does not appear to belong to Stainless, lacking company-specific info.
  evidence:
  - status: 200
    url: https://storage.googleapis.com/stainless-sdk-openapi-specs/stainless/stainless-v0-4ec3b12ce6b2e1e2eb800fab7dea5fc272c8c7aaf364a5305af5f4eda95e07b3.yml
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-08'
description: Stainless is an API developer experience platform that generates best-in-class SDKs, interactive documentation, production-ready CLI tools, MCP servers, and Terraform providers directly from an OpenAPI specification. Trusted by Anthropic, Cloudflare, Google, and OpenAI, Stainless automates the boilerplate of client library development including HTTP requests, retries with exponential backoff, streaming, and pagination. The platform supports TypeScript, Python, Go, Java, Kotlin, Ruby, C#, PHP, and Terraform, with Rust and Swift in development.
examples:
- key_count: 4
  name: Stainless Sdk Generation Example
  slug: stainless-sdk-generation-example
finops:
- has_sources: true
  method: derived
  name: Stainless Finops
  primary_unit: generator
  service_category: ''
  slug: stainless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stainless.png
json_schemas:
- name: BuildDiagnostic
  property_count: 7
  slug: stainless-build-diagnostic
- name: Build
  property_count: 9
  slug: stainless-build
- name: FileInput
  property_count: 0
  slug: stainless-file-input
- name: Org
  property_count: 4
  slug: stainless-org
- name: ProjectBranchMinimal
  property_count: 6
  slug: stainless-project-branch-minimal
- name: ProjectBranch
  property_count: 6
  slug: stainless-project-branch
- name: Project
  property_count: 6
  slug: stainless-project
- name: Target
  property_count: 0
  slug: stainless-target
- name: User
  property_count: 5
  slug: stainless-user
jsonld:
- class_count: 18
  name: Stainless Context
  property_count: 4
  slug: stainless-context
layout: provider
modified: '2026-05-02'
name: Stainless
nav: Providers
network: true
overview: 'Stainless publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Build Target Outputs API, Builds API, Orgs API, and 9 more. Tagged areas include Code Generation, Documentation, Developer Experience, MCP, and Platform.


  The Stainless catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stainless'' developer surface includes CLI, support, API reference, getting-started guide, authentication, developer portal, documentation, and 34 more developer resources.'
plans:
- name: Stainless Plans Pricing
  plan_count: 4
  slug: stainless-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Stainless Rate Limits
  slug: stainless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Stainless API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: stainless-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.74
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stainless/stainless-2026-06-20T194453.png
security:
- kind: authentication
  name: Stainless Authentication
  slug: stainless-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stainless Domain Security
  slug: stainless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stainless Vulnerability Disclosure
  slug: stainless-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: stainless-builds-diagnostics
  slug: stainless-builds-diagnostics
  url: https://artifacts.apis.io/stainless/skills/stainless-builds-diagnostics.md
- name: stainless-create-and-list-projects
  slug: stainless-create-and-list-projects
  url: https://artifacts.apis.io/stainless/skills/stainless-create-and-list-projects.md
slug: stainless
tags:
- Code Generation
- Documentation
- Developer Experience
- MCP
- Platform
- SDK
- Terraform
- SDK Generation
- OpenAPI
website: https://www.stainless.com/
---
