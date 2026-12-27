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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 13
apis:
- description: Cloud-based generator that produces customizable, type-safe SDKs in seven target stacks (TypeScript, Python, Java, .NET, Go, PHP, Terraform) from OpenAPI 2.0/3.0/3.1 or Postman Collections. CLI and CI
  name: Liblab SDK Generator
  slug: liblab
- description: Generates a complete Model Context Protocol (MCP) server from an OpenAPI, Swagger, or Postman spec so AI chat clients (Claude, Cursor, OpenAI) can call the underlying API in natural language. Launched
  name: Liblab MCP Generator
  slug: mcp-generator
- description: Public catalog of pre-generated SDKs (Python, TypeScript, C#, PHP) for popular third-party APIs (Postman, RingCentral, NYT, UPS, NHL, Pinnacle, OpenHue, Skyscanner, Voyado, Booking, etc.) used to demo
  name: Liblab Hub
  slug: hub
- description: Generates a Terraform provider from an OpenAPI specification, enabling Infrastructure-as-Code workflows against any documented API.
  name: Liblab Terraform Provider Generator
  slug: terraform-provider
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Api Docs API from Liblab — 1 operation(s) for api docs.
  name: Liblab Api Docs API
  phrasing_intents:
  - id: get_v3_api_docs
    intent: Get the OpenAPI v3 API description
    question: Where do I get the OpenAPI v3 document for the Liblab API?
  phrasing_ops: 1
  slug: liblab-api-docs-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Api Json API from Liblab — 1 operation(s) for api json.
  name: Liblab Api Json API
  phrasing_intents:
  - id: get_api_json
    intent: Get the API's JSON description
    question: Where is the API's JSON description?
  phrasing_ops: 1
  slug: liblab-api-json-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Collections API from Liblab — 2 operation(s) for collections.
  name: Liblab Collections API
  phrasing_intents:
  - id: get_collections
    intent: List collections
    question: What collections exist in my LibLab account?
  - id: getCollections${{
    intent: List collections with a template
    question: Can I list collections using a template path?
  phrasing_ops: 2
  slug: liblab-collections-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Docs API from Liblab — 1 operation(s) for docs.
  name: Liblab Docs API
  phrasing_intents:
  - id: get_docs_docid
    intent: Get a documentation document
    question: How do I fetch a single documentation document by its ID?
  phrasing_ops: 1
  slug: liblab-docs-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Github Linguist API from Liblab — 1 operation(s) for github linguist.
  name: Liblab Github Linguist API
  phrasing_intents:
  - id: get_github_linguist_linguist_blob_master_lib_linguist_popular_yml
    intent: Read the Linguist popular language list
    question: Which programming languages does Linguist consider popular?
  phrasing_ops: 1
  slug: liblab-github-linguist-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Liblab API API from Liblab — 2 operation(s) for liblab api.
  name: Liblab Liblab API
  phrasing_intents:
  - id: get
    intent: Get the root document
    question: What does the root of the Liblab API return?
  - id: get_api_apiid
    intent: Get an API's OpenAPI document
    question: How do I fetch the OpenAPI document for an API?
  phrasing_ops: 2
  slug: liblab-liblab-api-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Liblaber API from Liblab — 3 operation(s) for liblaber.
  name: Liblab Liblaber API
  phrasing_intents:
  - id: get_liblaber_control_repo_template_main_Jenkinsfile
    intent: Get the main Jenkinsfile template
    question: Where is the Jenkinsfile template for the control repo?
  - id: get_liblaber_control_repo_template_refs_heads_main_github_workflows_liblab_gener
    intent: Get the GitHub Actions workflows
    question: Which GitHub Actions workflows are in the control repo template?
  - id: get_liblaber_control_repo_template_refs_heads_main_gitlab_ci_yml
    intent: Get the GitLab CI template
    question: Where is the GitLab CI template for the control repo?
  phrasing_ops: 3
  slug: liblab-liblaber-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Schema API from Liblab — 1 operation(s) for schema.
  name: Liblab Schema API
  phrasing_intents:
  - id: get_api_schema
    intent: Get the API schema
    question: What does the Liblab API schema look like?
  phrasing_ops: 1
  slug: liblab-schema-api
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Open API API from Liblab — 2 operation(s) for open api.
  name: Liblab Open API
  phrasing_intents:
  - id: get_openapi_json
    intent: Get the root OpenAPI document
    question: Where is the main OpenAPI document for the Liblab API?
  - id: get_openapi_v1_json
    intent: Get the OpenAPI v1 document
    question: Where is the OpenAPI v1 document?
  phrasing_ops: 2
  slug: liblab-open-api-api
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/liblab/finops/liblab-finops.yml
  title: ''
  type: FinOps
  url: finops/liblab-finops.yml
- group: operate
  href: https://artifacts.apis.io/liblab/rate-limits/liblab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liblab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/liblab/plans/liblab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liblab-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/liblab/rules/liblab-rules.yml
  title: ''
  type: Spectral
  url: rules/liblab-rules.yml
- group: design
  href: https://artifacts.apis.io/liblab/json-ld/liblab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liblab-context.jsonld
- group: design
  href: https://artifacts.apis.io/liblab/vocabulary/liblab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liblab-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/liblab/data-model/liblab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liblab-data-model.yml
- group: build
  href: https://artifacts.apis.io/liblab/cli/liblab-cli.yml
  title: ''
  type: CLI
  url: cli/liblab-cli.yml
- group: operate
  href: https://artifacts.apis.io/liblab/changelog/liblab-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/liblab-changelog.yml
- group: auth
  href: https://artifacts.apis.io/liblab/authentication/liblab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liblab-authentication.yml
- group: design
  href: https://artifacts.apis.io/liblab/conformance/liblab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liblab-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liblab/llms/liblab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liblab-llms.txt
- group: other
  href: https://artifacts.apis.io/liblab/hosts/liblab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liblab-hosts.yml
- group: other
  href: https://artifacts.apis.io/liblab/vendors/liblab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liblab-vendors.yml
- group: build
  href: https://artifacts.apis.io/liblab/packages/liblab-packages.yml
  title: ''
  type: Packages
  url: packages/liblab-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://liblab.com/blog/tags/security
- group: build
  title: ''
  type: SDKs
  url: https://liblab.com/blog/tags/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://liblab.com/blog/tags/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://liblab.com/docs/mcp/howto-generate-mcp-with-liblab
- group: other
  href: https://artifacts.apis.io/liblab/vendor-facets/liblab-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/liblab-vendor-facets.yml
- group: auth
  href: https://artifacts.apis.io/liblab/security/liblab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liblab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liblab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://liblab.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://liblab.com/docs/get-started/quickstart-generate-sdk
- group: company
  title: ''
  type: Blog
  url: https://liblab.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://liblab.com/pricing
- group: company
  title: ''
  type: About
  url: https://liblab.com/about
- group: operate
  title: ''
  type: Contact
  url: https://liblab.com/contact
- group: start
  title: ''
  type: Portal
  url: https://app.liblab.com/
- group: start
  title: ''
  type: Signup
  url: https://app.liblab.com/join
- group: other
  title: ''
  type: Developer
  url: https://liblab.com/developer
- group: build
  title: ''
  type: CLI
  url: https://liblab.com/docs/cli/cli-overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liblab.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liblab.com/terms
- group: other
  title: ''
  type: Hub
  url: https://hub.liblab.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liblaber
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LibLaber
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liblaber
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://liblab.com/blog/mcp-generator
- group: build
  title: liblab-sdk-updates
  type: GitHubAction
  url: https://github.com/liblaber/liblab-sdk-updates
- group: other
  title: ''
  type: HomebrewTap
  url: https://github.com/liblaber/homebrew-liblab
- group: docs
  title: ''
  type: SampleOpenAPI
  url: https://github.com/liblaber/simple-petstore-openapi
- group: build
  title: ai-github-agent-example
  type: AgentExample
  url: https://github.com/liblaber/ai-github-agent-example
- group: other
  title: build-a-rag-ai-app-template
  type: RAGTemplate
  url: https://github.com/liblaber/build-a-rag-ai-app-template
- group: other
  title: ai
  type: AgentRepo
  url: https://github.com/liblaber/ai
- group: other
  title: liblab joins Postman
  type: Acquisition
  url: https://liblab.com/blog/liblab-joins-postman-to-complete-the-api-lifecycle
- group: agent
  title: ''
  type: LlmsText
  url: https://liblab.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/liblab/terms/liblab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liblab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liblab/privacy/liblab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liblab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liblab/eligibility/liblab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liblab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liblab/ai-preferences/liblab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liblab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liblab/data-license/liblab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liblab-data-license.yml
coverage:
  checked: '2026-10-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found after probing known hosts.
  evidence:
  - status: 404
    url: https://api.liblab.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-03'
description: liblab generates and publishes type-safe, idiomatic SDKs in TypeScript, Python, Java, .NET, Go, PHP, and Terraform from OpenAPI/Swagger/Postman specs, plus MCP servers that expose those APIs to AI agents. The platform ships a CLI, hosted portal, and CI/CD GitHub Action that publish SDKs to customer repos via pull requests. liblab joined Postman in November 2025 to complete the API lifecycle. It offers a unified developer experience with extensive documentation, pricing transparency, and community support.
finops:
- has_sources: true
  method: derived
  name: Liblab Finops
  primary_unit: 100 mcp calls
  service_category: ''
  slug: liblab-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liblab.png
json_schemas:
- name: GetCollectionsResponse
  property_count: 1
  slug: liblab-get-collections-response
jsonld:
- class_count: 1
  name: Liblab Context
  property_count: 1
  slug: liblab-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-22'
name: Liblab
nav: Providers
network: true
overview: 'Liblab is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Api Docs API, Api Json API, Collections API, and 10 more. Tagged areas include SDK, SDK Generation, Code Generation, OpenAPI, and Developer Tools.


  The Liblab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Liblab''s developer surface includes CLI, changelog, authentication, API reference, documentation, getting-started guide, engineering blog, and 45 more developer resources.'
plans:
- name: Liblab Plans Pricing
  plan_count: 2
  slug: liblab-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Liblab Rate Limits
  slug: liblab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Liblab API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: liblab-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 49.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.32
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.2
    catalog_earned_first_party: 8.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 22.1
    developer_ergonomics: 67.4
    discoverability: 69.6
    operational_transparency: 35.7
  previous_composite: 51.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/liblab/liblab-2026-06-20T184501.png
security:
- kind: authentication
  name: Liblab Authentication
  slug: liblab-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Liblab Domain Security
  slug: liblab-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liblab
tags:
- SDK
- SDK Generation
- Code Generation
- OpenAPI
- Developer Tools
- MCP
- AI Agents
- Postman
- Terraform
- Developer Experience
website: https://liblab.com/
---
