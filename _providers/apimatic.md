---
access_model:
  confidence: high
  label: Paid · 14-day free trial · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.apimatic.io/pricing
  - plans/apimatic-plans-pricing.yml
  - authentication/apimatic-authentication.yml
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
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
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: APIMatic Agentic Access
  operation_count: 25
  slug: apimatic-agentic-access
  summary_line: 25 operations · 9 acting
api_count: 5
apis:
- description: APIMatic API Transformer converts API definition files between more than 15 supported API specification formats including OpenAPI, RAML, API Blueprint, WSDL, WADL, and Postman Collections.
  name: APIMatic API Transformer API
  slug: apimatic-api-transformer-api
- baseURL: https://api.apimatic.io
  baseurl_source: declared
  description: Generate an APIMatic developer portal from a build input, synchronously (POST /portal) or asynchronously (POST /portal/v2 with status polling and download) — 4 operations, read from the reference data
  name: APIMatic Portals API
  phrasing_intents:
  - id: generateOnPremPortalViaBuildInput
    intent: Generate an on-premise documentation portal
    question: How do I package SDKs, docs and specs into a zip for an on-premise portal?
  phrasing_ops: 1
  slug: apimatic-portals-api
- baseURL: https://api.apimatic.io
  baseurl_source: declared
  description: Generate SDKs from an API definition uploaded as a file or given by URL, list, fetch, download and delete code generations, and run asynchronous SDK generation from a build input — 10 operations, read
  name: APIMatic SDK Generation API
  phrasing_intents:
  - id: generateSdkViaFile
    intent: Generate an SDK from an uploaded API spec
    question: How do I generate an SDK from an API specification file I upload?
  - id: generateSdkViaUrl
    intent: Generate an SDK from a public API spec URL
    question: Can I generate an SDK from an API specification hosted at a public URL?
  - id: downloadSdk
    intent: Download a generated SDK
    question: Where do I download the SDK my code generation produced?
  - id: listAllCodeGenerations
    intent: List all external API code generations
    question: Which SDK generations have I run on external APIs?
  - id: downloadInputFile
    intent: Download the input API spec for a generation
    question: What API specification file did a particular SDK generation use?
  - id: getACodeGeneration
    intent: Get details of an external API code generation
    question: What are the details of one SDK generation for an external API?
  - id: deleteCodeGenerationForExternalApis
    intent: Delete an external API code generation
    question: Can I delete an SDK generation I no longer need?
  phrasing_ops: 7
  slug: apimatic-sdk-generation-api
- baseURL: https://api.apimatic.io
  baseurl_source: declared
  description: Transform an API definition from one specification format to another, by file or by URL, then list, fetch, download and delete transformations — 7 operations, read from the reference data APIMatic ser
  name: APIMatic Transformation API
  phrasing_intents:
  - id: transformViaFile
    intent: Transform an API spec file into another format
    question: How do I convert an uploaded API specification into a different format?
  - id: transformViaUrl
    intent: Transform an API spec from a URL into another format
    question: Can I transform an API specification by pointing to its URL instead of uploading it?
  - id: downloadTransformedFile
    intent: Download a transformed API spec
    question: Where do I download the converted API specification after a transformation?
  - id: downloadInputFile
    intent: Download the original API spec used in a transformation
    question: Can I download the original API specification file that was transformed?
  - id: listAllTransformations
    intent: List all API transformations performed
    question: Which API transformations have I run so far?
  - id: getATransformation
    intent: Get details of one API transformation
    question: What are the details of a specific API transformation?
  - id: deleteTransformation
    intent: Delete an API transformation
    question: Can I delete an API transformation I no longer need?
  phrasing_ops: 7
  slug: apimatic-transformation-api
- baseURL: https://api.apimatic.io
  baseurl_source: declared
  description: Validate an API definition by file or by URL, in the original and V2 validation endpoints — 4 operations, read from the reference data APIMatic serves for its own Platform API portal.
  name: APIMatic Validation API
  phrasing_intents:
  - id: validateApiViaFile
    intent: Validate an API by uploading its spec file
    question: How do I validate an API when I have the spec file on my computer?
  - id: validateApiViaUrl
    intent: Validate an API from a public spec URL
    question: Can I validate an API by pointing to its spec file on a public URL?
  phrasing_ops: 2
  slug: apimatic-validation-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/apimatic/vendor-facets/apimatic-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/apimatic-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/apimatic/agentic-access/apimatic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apimatic-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/apimatic/rules/apimatic-rules.yml
  title: ''
  type: Spectral
  url: rules/apimatic-rules.yml
- group: design
  href: https://artifacts.apis.io/apimatic/json-ld/apimatic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apimatic-context.jsonld
- group: design
  href: https://artifacts.apis.io/apimatic/vocabulary/apimatic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apimatic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apimatic/data-model/apimatic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apimatic-data-model.yml
- group: agent
  href: https://artifacts.apis.io/apimatic/llms/apimatic-www-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apimatic-www-llms.txt
- group: other
  href: https://artifacts.apis.io/apimatic/hosts/apimatic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apimatic-hosts.yml
- group: other
  href: https://artifacts.apis.io/apimatic/vendors/apimatic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apimatic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apimatic/security/apimatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apimatic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apimatic/authentication/apimatic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apimatic-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.apimatic.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apimatic.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apimatic.io/getting-started/importing-api-spec/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apimatic.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.apimatic.io/blog
- group: start
  title: ''
  type: Signup
  url: https://app.apimatic.io/account/register
- group: start
  title: ''
  type: Login
  url: https://app.apimatic.io/account/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.apimatic.io/changelog/
- group: operate
  title: ''
  type: Support
  url: https://support.apimatic.io/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apimatic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apimatic-limited/
- group: other
  title: ''
  type: X
  url: https://x.com/APIMatic
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/@apimatic/cli
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apimatic.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apimatic.io/privacy
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/apimatic/apimatic-validator-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apimatic/skills
- group: build
  href: https://artifacts.apis.io/apimatic/packages/apimatic-packages.yml
  title: APIMatic first-party packages
  type: Packages
  url: packages/apimatic-packages.yml
- group: build
  href: https://artifacts.apis.io/apimatic/packages/apimatic-packages.yml
  title: APIMatic SDKs
  type: SDKs
  url: packages/apimatic-packages.yml
- group: build
  title: APIMatic Platform API SDK (TypeScript)
  type: SDKs
  url: https://www.npmjs.com/package/@apimatic/sdk
- group: build
  title: APIMatic Platform API SDK (Java)
  type: SDKs
  url: https://docs.apimatic.io/platform-api/#/java/x-redirect/JTI0aCUyRl9fZ2V0dGluZ19zdGFydGVk
- group: build
  title: APIMatic Platform API SDK (.NET)
  type: SDKs
  url: https://docs.apimatic.io/platform-api/#/net-standard-library/x-redirect/JTI0aCUyRl9fZ2V0dGluZ19zdGFydGVk
- group: build
  title: APIMatic Platform API SDK (PHP)
  type: SDKs
  url: https://docs.apimatic.io/platform-api/#/php/x-redirect/JTI0aCUyRl9fZ2V0dGluZ19zdGFydGVk
- group: build
  title: APIMatic Platform API SDK (Python)
  type: SDKs
  url: https://docs.apimatic.io/platform-api/#/python/x-redirect/JTI0aCUyRl9fZ2V0dGluZ19zdGFydGVk
- group: build
  title: APIMatic Platform API SDK (Ruby)
  type: SDKs
  url: https://docs.apimatic.io/platform-api/#/ruby/x-redirect/JTI0aCUyRl9fZ2V0dGluZ19zdGFydGVk
- group: agent
  href: https://artifacts.apis.io/apimatic/well-known/apimatic-well-known.yml
  title: APIMatic .well-known discovery probe
  type: WellKnown
  url: well-known/apimatic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/apimatic/mcp/apimatic-mcp.yml
  title: APIMatic MCP servers (hosted Integration Agent + local validator)
  type: MCPServer
  url: mcp/apimatic-mcp.yml
- group: build
  href: https://artifacts.apis.io/apimatic/mcp/apimatic-tool-crosswalk.yml
  title: APIMatic MCP tool crosswalk
  type: ToolCrosswalk
  url: mcp/apimatic-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apimatic/llms/apimatic-llms.txt
  title: APIMatic llms.txt
  type: LLMsTxt
  url: llms/apimatic-llms.txt
- group: design
  href: https://artifacts.apis.io/apimatic/conformance/apimatic-conformance.yml
  title: APIMatic standards conformance
  type: Conformance
  url: conformance/apimatic-conformance.yml
- group: design
  href: https://artifacts.apis.io/apimatic/errors/apimatic-problem-types.yml
  title: APIMatic problem types (RFC 9457)
  type: ErrorCatalog
  url: errors/apimatic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apimatic/lifecycle/apimatic-lifecycle.yml
  title: APIMatic lifecycle
  type: Lifecycle
  url: lifecycle/apimatic-lifecycle.yml
- group: operate
  title: Web Dashboard retirement notice
  type: Deprecation
  url: https://docs.apimatic.io/web-dashboard-retired/
- group: auth
  href: https://artifacts.apis.io/apimatic/scopes/apimatic-scopes.yml
  title: APIMatic OAuth scopes (MCP resource server)
  type: OAuthScopes
  url: scopes/apimatic-scopes.yml
- group: auth
  href: https://artifacts.apis.io/apimatic/authentication/apimatic-authentication.yml
  title: APIMatic authentication profile
  type: Authentication
  url: authentication/apimatic-authentication.yml
- group: design
  href: https://artifacts.apis.io/apimatic/conventions/apimatic-conventions.yml
  title: APIMatic API conventions
  type: Conventions
  url: conventions/apimatic-conventions.yml
- group: operate
  href: https://artifacts.apis.io/apimatic/changelog/apimatic-changelog.yml
  title: APIMatic changelog (structured)
  type: ChangeLog
  url: changelog/apimatic-changelog.yml
- group: build
  href: https://artifacts.apis.io/apimatic/cli/apimatic-cli.yml
  title: APIMatic CLI command surface
  type: CLI
  url: cli/apimatic-cli.yml
- group: design
  href: https://artifacts.apis.io/apimatic/components/apimatic-components.yml
  title: APIMatic embeddable components
  type: Components
  url: components/apimatic-components.yml
- group: start
  href: https://artifacts.apis.io/apimatic/sandbox/apimatic-sandbox.yml
  title: APIMatic sandbox, console and free tools
  type: Sandbox
  url: sandbox/apimatic-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/apimatic/plans/apimatic-plans-pricing.yml
  title: APIMatic plans and pricing
  type: Plans
  url: plans/apimatic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apimatic/rate-limits/apimatic-rate-limits.yml
  title: APIMatic published limits
  type: RateLimits
  url: rate-limits/apimatic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apimatic/finops/apimatic-finops.yml
  title: APIMatic FinOps framework
  type: FinOps
  url: finops/apimatic-finops.yml
- group: agent
  href: https://artifacts.apis.io/apimatic/skills/_index.yml
  title: APIMatic Agent Skills (provider-authored)
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: APIMatic developer documentation
  type: DeveloperPortal
  url: https://docs.apimatic.io/
- group: docs
  title: APIMatic Platform API reference
  type: APIReference
  url: https://docs.apimatic.io/platform-api/
- group: commercial
  href: https://artifacts.apis.io/apimatic/terms/apimatic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apimatic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apimatic/privacy/apimatic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apimatic-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/apimatic/deprecation/apimatic-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/apimatic-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/apimatic/eligibility/apimatic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apimatic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apimatic/ai-preferences/apimatic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apimatic-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apimatic/plugin-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apimatic/context-plugins-installer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apimatic/areach-plugin
created: '2025-01-08'
description: APIMatic is a developer experience platform for APIs that specializes in automated SDK generation, API documentation portal creation, specification validation and linting, and API format transformation. It supports 15+ API specification formats and generates idiomatic SDKs in 7+ programming languages with CI/CD integration for automating the developer experience suite.
features:
- description: Generate production-ready SDKs in Python, Java, C# .NET, TypeScript, PHP, Ruby, and Go from any API specification.
  name: Idiomatic SDK Generation
- description: Generate interactive developer documentation portals with code samples, guided walkthroughs, and code playground.
  name: API Documentation Portals
- description: Validate and lint API specifications with detailed error reports and best practice recommendations.
  name: API Specification Validation
- description: Convert API definitions between 15+ formats including OpenAPI 3.0, Swagger 2.0, RAML, API Blueprint, and Postman Collections.
  name: API Format Transformation
- description: Generate Model Context Protocol (MCP) servers from API specifications for AI agent integration.
  name: MCP Server Generation
- description: Define and automate your entire developer experience pipeline as code with CI/CD integration.
  name: DX as Code
- description: Automatically validate OpenAPI specifications in GitHub pull requests via the APIMatic linter GitHub App.
  name: OpenAPI Linter GitHub App
finops:
- has_sources: true
  method: derived
  name: APIMatic Finops
  primary_unit: language
  service_category: ''
  slug: apimatic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apimatic.png
integrations:
- description: APIMatic integration for generating SDKs from MuleSoft API definitions.
  name: MuleSoft
- description: Integration for enhanced API documentation workflows.
  name: Redocly
- description: CI/CD integration for automated SDK generation and API validation in GitHub workflows.
  name: GitHub Actions
json_schemas:
- name: ApiValidationSummary
  property_count: 4
  slug: apimatic-api-validation-summary
- name: ExportFormats
  property_count: 0
  slug: apimatic-export-formats
- name: GenerateSdkViaUrlRequest
  property_count: 2
  slug: apimatic-generate-sdk-via-url-request
- name: Platforms
  property_count: 0
  slug: apimatic-platforms
- name: TransformViaUrlRequest
  property_count: 2
  slug: apimatic-transform-via-url-request
- name: Transformation
  property_count: 12
  slug: apimatic-transformation
- name: UserCodeGeneration
  property_count: 10
  slug: apimatic-user-code-generation
jsonld:
- class_count: 22
  name: Apimatic Context
  property_count: 45
  slug: apimatic-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at chatbotapi.apimatic.io; 5 tools listed.
  name: APIMatic MCP servers (hosted Integration Agent + local validator)
  slug: apimatic-mcp-servers-hosted-integration-agent-local-validator
modified: '2026-09-23'
name: APIMatic
nav: Providers
network: true
overview: 'APIMatic is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Portals API, SDK Generation API, Transformation API, and 2 more. Tagged areas include API Transformation, Code Generation, Developer Experience, Developer Tools, and Documentation.


  The APIMatic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APIMatic''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, changelog, and 58 more developer resources.'
plans:
- name: APIMatic Plans Pricing
  plan_count: 3
  slug: apimatic-plans-pricing
- name: APIMatic Price Estimates
  plan_count: 0
  slug: apimatic-price-estimates
random_paper: 0
rate_limits:
- limit_count: 7
  name: APIMatic Rate Limits
  slug: apimatic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: APIMatic API Rules
  rule_count: 15
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 0
  slug: apimatic-rules
scopes:
- name: APIMatic Scopes
  scope_count: 1
  slug: apimatic-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.42
  coverage:
    artifact_dirs: 46
    catalog_earned: 92.0
    catalog_earned_first_party: 24.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 33.3
    contract_quality: 32.2
    developer_ergonomics: 95.3
    discoverability: 80.0
    operational_transparency: 59.5
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apimatic/apimatic-2026-07-25T200631.png
security:
- kind: authentication
  name: APIMatic Authentication
  slug: apimatic-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: APIMatic Domain Security
  slug: apimatic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: apimatic-portal
  slug: apimatic-portal
- name: apimatic-sdk
  slug: apimatic-sdk
slug: apimatic
solutions:
- description: Basic SDK generation and API validation for individual developers.
  name: Free Plan
- description: Advanced SDK generation, portal publishing, and team collaboration features.
  name: Team Plan
- description: Full developer experience automation, custom branding, SLA, and dedicated support.
  name: Enterprise Plan
tags:
- API Transformation
- Code Generation
- Developer Experience
- Developer Tools
- Documentation
- SDK Generation
- OpenAPI
use_cases:
- description: Automatically generate and publish SDKs to npm, PyPI, Maven, and other package registries on every API change.
  name: Automated SDK Publishing
- description: Generate and host comprehensive API documentation portals with interactive examples and code playground.
  name: Developer Portal Generation
- description: Transform legacy Swagger 2.0 or RAML specs to OpenAPI 3.0 for modern tooling compatibility.
  name: API Specification Migration
- description: Integrate API validation and linting into CI/CD pipelines to enforce quality gates on API changes.
  name: CI/CD API Governance
website: https://www.apimatic.io/
---
