---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Swagger Codegen Agentic Access
  operation_count: 25
  slug: swagger-codegen-agentic-access
  summary_line: 25 operations · 8 acting
api_count: 3
apis:
- description: The Swagger Codegen command-line interface for generating code artifacts locally. Available as a JAR file and Docker image. Supports the same generators as the online API with additional template cust
  name: Swagger Codegen CLI
  slug: swagger-codegen-cli
- baseURL: https://generator3.swagger.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: The clients API from Swagger Codegen — 9 operation(s) for clients.
  name: Swagger Codegen Clients API
  phrasing_intents:
  - id: downloadFile
    intent: Download a generated client library file
    question: How do I download a pre-generated client library file?
  - id: getClientOptions
    intent: Get client library generation options for a language
    question: What options can I pass when generating a client library in a given language?
  - id: generateClient
    intent: Generate a client library from a spec
    question: How do I generate a client library from an OpenAPI or Swagger spec?
  - id: clientOptions
    intent: List languages the client generator supports
    question: Which programming languages can the client generator produce?
  - id: generateFromURL
    intent: Generate and download code from a URL
    question: Can I generate a client library from a spec URL and download it in one step?
  - id: generate
    intent: Generate and download code from a spec
    question: How do I generate client code for a new API?
  - id: clientLanguages
    intent: List client languages (deprecated)
    question: Which languages can the deprecated client generator return?
  - id: languages
    intent: List languages for a generator type and version
    question: Which languages does a given generator type support at a specific version?
  phrasing_ops: 11
  slug: swagger-codegen-clients-api
- baseURL: https://generator3.swagger.io/api
  baseurl_source: declared
  description: The documentation API from Swagger Codegen — 2 operation(s) for documentation.
  name: Swagger Codegen Documentation API
  phrasing_intents:
  - id: documentationLanguages
    intent: Get documentation for a generator version
    question: Which languages does the codegen generator support for a given version?
  - id: renderTemplate
    intent: Render a template with context
    question: How do I render a template with a context object?
  phrasing_ops: 2
  slug: swagger-codegen-documentation-api
- baseURL: https://generator3.swagger.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: The servers API from Swagger Codegen — 4 operation(s) for servers.
  name: Swagger Codegen Servers API
  phrasing_intents:
  - id: downloadFile
    intent: Download a generated server library file
    question: How do I download a server library file I generated?
  - id: getServerOptions
    intent: List server framework options for a language
    question: What options does the server generator offer for a given framework?
  - id: generateServerForLanguage
    intent: Generate a server library for a framework
    question: How do I generate a server library for a framework from a spec?
  - id: serverOptions
    intent: List languages the server generator supports
    question: Which languages can the server generator produce libraries for?
  - id: serverLanguages
    intent: List server languages (deprecated)
    question: Which server languages did the deprecated server endpoint list?
  phrasing_ops: 5
  slug: swagger-codegen-servers-api
artifact_total: 27
collections:
- collection_type: open
  name: Swagger Generator Generation API
  slug: open-swagger-codegen-generation-api
- collection_type: open
  name: Swagger Generator Generation Languages API
  slug: open-swagger-codegen-languages-api
- collection_type: open
  name: Swagger Generator Generation Options API
  slug: open-swagger-codegen-options-api
- collection_type: open
  name: Swagger Generator Generation Utilities API
  slug: open-swagger-codegen-utilities-api
- collection_type: open
  name: Swagger Generator API
  slug: open-swagger-generator
common:
- group: commercial
  href: https://artifacts.apis.io/swagger-codegen/plans/swagger-codegen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swagger-codegen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swagger-codegen/rate-limits/swagger-codegen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swagger-codegen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swagger-codegen/finops/swagger-codegen-finops.yml
  title: ''
  type: FinOps
  url: finops/swagger-codegen-finops.yml
- group: other
  href: https://artifacts.apis.io/swagger-codegen/capabilities/swagger-codegen-capability-edges.yml
  title: Swagger Codegen Business Capability Map
  type: CapabilityMap
  url: capabilities/swagger-codegen-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/swagger-codegen/overlays/swagger-codegen-generation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swagger-codegen-generation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/swagger-codegen/overlays/swagger-codegen-languages-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swagger-codegen-languages-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/swagger-codegen/overlays/swagger-codegen-options-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swagger-codegen-options-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/swagger-codegen/overlays/swagger-codegen-utilities-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swagger-codegen-utilities-api-overlay.yaml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/swagger-api/swagger-codegen/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/swagger-api/swagger-codegen/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/swagger-codegen/mcp/swagger-codegen-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/swagger-codegen-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swagger-codegen/agentic-access/swagger-codegen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swagger-codegen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/swagger-codegen/security/swagger-codegen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swagger-codegen-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://swagger.io/tools/swagger-codegen/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/swagger-api/swagger-codegen/wiki
- group: company
  title: ''
  type: Website
  url: https://swagger.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swagger-api
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/swagger-api/swagger-codegen
- group: operate
  title: ''
  type: Issues
  url: https://github.com/swagger-api/swagger-codegen/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/swagger-api/swagger-codegen/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/swagger-api/swagger-codegen/blob/master/LICENSE
- group: other
  title: ''
  type: Docker
  url: https://hub.docker.com/r/swaggerapi/swagger-codegen-cli-v3
- group: build
  title: ''
  type: Maven Plugin
  url: https://mvnrepository.com/artifact/io.swagger.codegen.v3/swagger-codegen-maven-plugin
- group: build
  title: ''
  type: Gradle Plugin
  url: https://plugins.gradle.org/plugin/org.hidetake.swagger.generator
- group: build
  href: https://artifacts.apis.io/swagger-codegen/packages/swagger-codegen-packages.yml
  title: ''
  type: Packages
  url: packages/swagger-codegen-packages.yml
- group: build
  href: https://artifacts.apis.io/swagger-codegen/packages/swagger-codegen-packages.yml
  title: ''
  type: SDKs
  url: packages/swagger-codegen-packages.yml
- group: build
  href: https://artifacts.apis.io/swagger-codegen/cli/swagger-codegen-cli.yml
  title: ''
  type: CLI
  url: cli/swagger-codegen-cli.yml
- group: auth
  href: https://artifacts.apis.io/swagger-codegen/authentication/swagger-codegen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swagger-codegen-authentication.yml
- group: design
  href: https://artifacts.apis.io/swagger-codegen/conventions/swagger-codegen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swagger-codegen-conventions.yml
- group: design
  href: https://artifacts.apis.io/swagger-codegen/errors/swagger-codegen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swagger-codegen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swagger-codegen/lifecycle/swagger-codegen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swagger-codegen-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/swagger-codegen/lifecycle/swagger-codegen-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/swagger-codegen-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smartbear.com/
- group: operate
  href: https://artifacts.apis.io/swagger-codegen/changelog/swagger-codegen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swagger-codegen-changelog.yml
- group: design
  href: https://artifacts.apis.io/swagger-codegen/data-model/swagger-codegen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swagger-codegen-data-model.yml
- group: design
  href: https://artifacts.apis.io/swagger-codegen/conformance/swagger-codegen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swagger-codegen-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.smartbear.com/
- group: auth
  href: https://artifacts.apis.io/swagger-codegen/security/swagger-codegen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/swagger-codegen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/swagger-codegen/security/swagger-codegen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swagger-codegen-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://smartbear.com/security/
- group: start
  href: https://artifacts.apis.io/swagger-codegen/sandbox/swagger-codegen-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/swagger-codegen-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/swagger-codegen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/swagger-codegen/llms/swagger-codegen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swagger-codegen-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://generator3.swagger.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/swagger-api/swagger-codegen#getting-started
- group: operate
  title: ''
  type: Support
  url: https://swagger.io/support/
- group: company
  title: ''
  type: Blog
  url: https://swagger.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartbear.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartbear.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/swagger-codegen/terms/swagger-codegen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swagger-codegen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swagger-codegen/privacy/swagger-codegen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swagger-codegen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swagger-codegen/eligibility/swagger-codegen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swagger-codegen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/swagger-codegen/data-license/swagger-codegen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swagger-codegen-data-license.yml
created: '2026-03-16'
description: Swagger Codegen is an open-source template-driven code generation tool that automatically generates client libraries, server stubs, and API documentation from OpenAPI Specification definitions. It supports 40+ client languages and 20+ server frameworks. Available as a CLI, Docker image, Maven/Gradle plugin, and online REST API at generator3.swagger.io.
examples:
- key_count: 3
  name: Swagger Codegen Generate Python Client Example
  slug: swagger-codegen-generate-python-client-example
- key_count: 3
  name: Swagger Codegen List Languages Example
  slug: swagger-codegen-list-languages-example
finops:
- has_sources: false
  method: generated
  name: Swagger Codegen Finops
  primary_unit: request
  service_category: API
  slug: swagger-codegen-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swagger-codegen.png
json_schemas:
- name: Swagger Codegen Generation Request
  property_count: 6
  slug: swagger-codegen-generation-request
json_structures:
- name: Swagger Codegen Structure
  property_count: 0
  slug: swagger-codegen-structure
jsonld:
- class_count: 0
  name: Swagger Codegen Context
  property_count: 27
  slug: swagger-codegen-context
layout: provider
modified: '2026-08-06'
name: Swagger Codegen
nav: Providers
network: true
overview: 'Swagger Codegen publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Clients API, Documentation API, Servers API, and 1 more. Tagged areas include Client Library, Code Generation, Open Source, OpenAPI, and SDK.


  The Swagger Codegen catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Swagger Codegen''s developer surface includes developer portal, documentation, release notes, CLI, authentication, changelog, sandbox, and 46 more developer resources.'
plans:
- name: Swagger Codegen Plans Pricing
  plan_count: 3
  slug: swagger-codegen-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Swagger Codegen Rate Limits
  slug: swagger-codegen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Swagger Codegen — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: swagger-codegen-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Swagger Codegen API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: swagger-codegen-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 18.4
      score: 34.4
      weight: 0.15
    - against: base
      contribution: 1.02
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.52
  coverage:
    artifact_dirs: 41
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 49.2
    developer_ergonomics: 80.8
    discoverability: 62.5
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 33.3
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/swagger-codegen/swagger-codegen-2026-06-20T194753.png
security:
- kind: authentication
  name: Swagger Codegen Authentication
  slug: swagger-codegen-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Swagger Codegen Domain Security
  slug: swagger-codegen-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Swagger Codegen Vulnerability Disclosure
  slug: swagger-codegen-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Swagger Codegen Trust Center
  slug: swagger-codegen-trust-center
  summary_line: SOC 2, ISO/IEC 27001, GDPR, CCPA, NIST CSF
skill_count: 3
skills:
- name: Debug a custom generator template
  slug: swagger-codegen-debug-templates
  url: https://artifacts.apis.io/swagger-codegen/skills/swagger-codegen-debug-templates.md
- name: Generate a client SDK from an OpenAPI definition
  slug: swagger-codegen-generate-client-sdk
  url: https://artifacts.apis.io/swagger-codegen/skills/swagger-codegen-generate-client-sdk.md
- name: Generate a server stub or documentation package
  slug: swagger-codegen-generate-server-stub
  url: https://artifacts.apis.io/swagger-codegen/skills/swagger-codegen-generate-server-stub.md
slug: swagger-codegen
tags:
- Client Library
- Code Generation
- Open Source
- OpenAPI
- SDK
- SDK Generation
website: https://swagger.io/
---
