---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ballerina Agentic Access
  operation_count: 6
  slug: ballerina-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.central.ballerina.io
  baseurl_source: declared
  conformant_ops: 1
  description: Public read API for the Ballerina Central package registry — list or search packages by keyword and organization, run a full-text search with suggestions and field highlighting, and list the published
  name: Ballerina Packages API
  phrasing_intents:
  - id: searchPackages
    intent: Search or list packages
    question: How do I find a Ballerina package by name or keyword?
  - id: fullTextSearchPackages
    intent: Full-text search published packages
    question: How do I search published Ballerina packages with full-text matching?
  - id: listPackageVersions
    intent: List published versions of a package
    question: What versions of a package have been published?
  phrasing_ops: 3
  slug: ballerina-packages-api
- baseURL: https://api.central.ballerina.io
  baseurl_source: declared
  conformant_ops: 1
  description: Search the connector clients declared inside packages published to Ballerina Central — the outbound integration half of the registry, covering the 727 WSO2-maintained ballerinax connector packages. Ea
  name: Ballerina Connectors API
  phrasing_intents:
  - id: searchConnectors
    intent: Search connector clients in the registry
    question: Which connector clients are available in Ballerina Central?
  phrasing_ops: 1
  slug: ballerina-connectors-api
- baseURL: https://api.central.ballerina.io
  baseurl_source: declared
  conformant_ops: 1
  description: Search the event triggers and listeners declared inside packages published to Ballerina Central — the inbound, event-driven half of the registry, paired with the connector index. Each hit embeds the f
  name: Ballerina Triggers API
  phrasing_intents:
  - id: searchTriggers
    intent: Search event triggers declared by packages
    question: Which packages declare event triggers I can listen for?
  phrasing_ops: 1
  slug: ballerina-triggers-api
- baseURL: https://api.central.ballerina.io
  baseurl_source: declared
  description: Retrieve the complete generated API documentation model for one published package version — every module, client, function, record, type, constant, error, listener, annotation and enum, in both a nest
  name: Ballerina Docs API
  phrasing_intents:
  - id: getPackageApiDocs
    intent: Get the API docs for a package version
    question: What does the generated API documentation look like for one version of a package?
  phrasing_ops: 1
  slug: ballerina-docs-api
artifact_total: 89
collections:
- collection_type: open
  name: Ballerina Connectors API
  slug: open-ballerina-connectors-api
- collection_type: open
  name: Ballerina Docs API
  slug: open-ballerina-docs-api
- collection_type: open
  name: Ballerina Packages API
  slug: open-ballerina-packages-api
- collection_type: open
  name: Ballerina Triggers API
  slug: open-ballerina-triggers-api
common:
- group: other
  href: https://artifacts.apis.io/ballerina/capabilities/ballerina-capability-edges.yml
  title: Ballerina Business Capability Map
  type: CapabilityMap
  url: capabilities/ballerina-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ballerina/finops/ballerina-finops.yml
  title: ''
  type: FinOps
  url: finops/ballerina-finops.yml
- group: agent
  href: https://artifacts.apis.io/ballerina/agentic-access/ballerina-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ballerina-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ballerina/security/ballerina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ballerina-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ballerina-platform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/ballerinalang
- group: company
  title: The Ballerina programming language
  type: Website
  url: https://ballerina.io/
- group: other
  title: Ballerina case studies - The Ballerina programming language
  type: CaseStudies
  url: https://ballerina.io/case-studies/
- group: learn
  title: Learn - The Ballerina programming language
  type: Learning
  url: https://ballerina.io/learn/
- group: other
  title: Events - The Ballerina programming language
  type: Events
  url: https://ballerina.io/community/events/
- group: company
  title: Community - The Ballerina programming language
  type: Newsletter
  url: https://ballerina.io/community/#subscribe-to-our-newsletter
- group: commercial
  title: Terms of service - The Ballerina programming language
  type: TermsOfService
  url: https://ballerina.io/terms-of-service/
- group: commercial
  title: Privacy policy - The Ballerina programming language
  type: PrivacyPolicy
  url: https://ballerina.io/privacy-policy/
- group: auth
  title: Security policy - The Ballerina programming language
  type: Security
  url: https://ballerina.io/security-policy/
- group: other
  title: Ballerina trademark usage policy - The Ballerina programming language
  type: Trademark
  url: https://ballerina.io/trademark-usage-policy/
- group: company
  title: Blog - The Ballerina programming language
  type: Blog
  url: https://blog.ballerina.io/
- group: build
  title: Ballerina library - Ballerina Central
  type: Libraries
  url: https://central.ballerina.io/ballerina-library
- group: design
  href: https://artifacts.apis.io/ballerina/rules/ballerina-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/ballerina-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ballerina/vocabulary/ballerina-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/ballerina-vocabulary.yaml
- group: docs
  title: Learn - The Ballerina programming language
  type: Documentation
  url: https://ballerina.io/learn/
- group: start
  title: Get started with Ballerina
  type: GettingStarted
  url: https://ballerina.io/learn/get-started/
- group: docs
  title: Ballerina library API documentation
  type: APIReference
  url: https://lib.ballerina.io/
- group: start
  title: Ballerina Central
  type: DeveloperPortal
  url: https://central.ballerina.io/
- group: start
  title: Sign in to Ballerina Central to obtain a publishing token
  type: SignUp
  url: https://central.ballerina.io/
- group: operate
  title: Ballerina community Discord
  type: Support
  url: https://discord.gg/ballerinalang
- group: build
  href: https://artifacts.apis.io/ballerina/packages/ballerina-packages.yml
  title: ''
  type: Packages
  url: packages/ballerina-packages.yml
- group: build
  href: https://artifacts.apis.io/ballerina/cli/ballerina-cli.yml
  title: ''
  type: CLI
  url: cli/ballerina-cli.yml
- group: agent
  href: https://artifacts.apis.io/ballerina/mcp/ballerina-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ballerina-mcp.yml
- group: build
  href: https://artifacts.apis.io/ballerina/mcp/ballerina-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ballerina-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ballerina/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ballerina/llms/ballerina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ballerina-llms.txt
- group: auth
  href: https://artifacts.apis.io/ballerina/authentication/ballerina-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ballerina-authentication.yml
- group: design
  href: https://artifacts.apis.io/ballerina/conventions/ballerina-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ballerina-conventions.yml
- group: design
  href: https://artifacts.apis.io/ballerina/errors/ballerina-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ballerina-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ballerina/lifecycle/ballerina-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ballerina-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ballerina/changelog/ballerina-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ballerina-changelog.yml
- group: design
  href: https://artifacts.apis.io/ballerina/conformance/ballerina-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ballerina-conformance.yml
- group: design
  href: https://artifacts.apis.io/ballerina/data-model/ballerina-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ballerina-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ballerina/security/ballerina-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ballerina-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ballerina/plans/ballerina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ballerina-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ballerina/rate-limits/ballerina-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ballerina-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/ballerina/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: docs
  href: https://artifacts.apis.io/ballerina/json-schema/central-api-package-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/central-api-package-schema.json
- group: commercial
  href: https://artifacts.apis.io/ballerina/terms/ballerina-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ballerina-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ballerina/privacy/ballerina-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ballerina-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ballerina/eligibility/ballerina-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ballerina-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ballerina/ai-preferences/ballerina-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ballerina-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ballerina/data-license/ballerina-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ballerina-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ballerina-platform/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ballerina-platform/ballerina-vscode
created: '2025-06-05'
description: 'Ballerina is an open-source programming language for the cloud, created and maintained by WSO2, whose type system, syntax and tooling are built around network interaction: services, clients, data transformation and integration are language constructs rather than framework add-ons. It ships first-party generators for OpenAPI, AsyncAPI, GraphQL, gRPC, WSDL, EDI and FHIR, a package registry called Ballerina Central with a public read API, and a first-party MCP server and Agent Skills for coding agents.'
examples:
- key_count: 8
  name: Central Api Connector Example
  slug: central-api-connector-example
- key_count: 4
  name: Central Api Connector Search Response Example
  slug: central-api-connector-search-response-example
- key_count: 5
  name: Central Api Module Example
  slug: central-api-module-example
- key_count: 3
  name: Central Api Package Docs Example
  slug: central-api-package-docs-example
- key_count: 28
  name: Central Api Package Example
  slug: central-api-package-example
- key_count: 6
  name: Central Api Package Fulltext Search Response Example
  slug: central-api-package-fulltext-search-response-example
- key_count: 4
  name: Central Api Package Search Response Example
  slug: central-api-package-search-response-example
- key_count: 8
  name: Central Api Trigger Example
  slug: central-api-trigger-example
- key_count: 4
  name: Central Api Trigger Search Response Example
  slug: central-api-trigger-search-response-example
features:
- name: Web Services
- name: Working With Data
- name: Restful API
- name: gRPC API
- name: GraphQL API
- name: Kafka Consumer
- name: Kafka Producer
- name: Databases
- name: LLMS
- name: WSDL
- name: Sequence Diagrams
- name: Flowcharts
- name: GraphQL CLI
- name: Git-based workflow
- name: VS Code Integration
- name: Diagramming
- name: Declarative data processing
- name: Model optionality
- name: Model choices as discriminate unions
- name: Model data as data
- name: Pattern matching
- name: Data validation at the boundary
- name: Data immutability
- name: XML support
- name: JSON support
- name: Model data streams
- name: Model tabular data
finops:
- has_sources: true
  method: derived
  name: Ballerina Finops
  primary_unit: ''
  service_category: ''
  slug: ballerina-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ballerina.png
json_schemas:
- name: ApiDocs
  property_count: 3
  slug: central-api-api-docs
- name: BadRequestError
  property_count: 0
  slug: central-api-bad-request-error
- name: Connector
  property_count: 8
  slug: central-api-connector
- name: ConnectorSearchResponse
  property_count: 4
  slug: central-api-connector-search-response
- name: Module
  property_count: 5
  slug: central-api-module
- name: NotFoundMessage
  property_count: 1
  slug: central-api-not-found-message
- name: PackageFullTextSearchResponse
  property_count: 2
  slug: central-api-package-full-text-search-response
- name: Package
  property_count: 28
  slug: central-api-package
- name: PackageSearchResponse
  property_count: 4
  slug: central-api-package-search-response
- name: Trigger
  property_count: 8
  slug: central-api-trigger
- name: TriggerSearchResponse
  property_count: 4
  slug: central-api-trigger-search-response
json_structures:
- name: Central Api Api Docs Structure
  property_count: 3
  slug: central-api-api-docs-structure
- name: Central Api Bad Request Error Structure
  property_count: 0
  slug: central-api-bad-request-error-structure
- name: Central Api Connector Search Response Structure
  property_count: 4
  slug: central-api-connector-search-response-structure
- name: Central Api Connector Structure
  property_count: 8
  slug: central-api-connector-structure
- name: Central Api Module Structure
  property_count: 5
  slug: central-api-module-structure
- name: Central Api Not Found Message Structure
  property_count: 1
  slug: central-api-not-found-message-structure
- name: Central Api Package Full Text Search Response Structure
  property_count: 0
  slug: central-api-package-full-text-search-response-structure
- name: Central Api Package Search Response Structure
  property_count: 4
  slug: central-api-package-search-response-structure
- name: Central Api Package Structure
  property_count: 28
  slug: central-api-package-structure
- name: Central Api Trigger Search Response Structure
  property_count: 4
  slug: central-api-trigger-search-response-structure
- name: Central Api Trigger Structure
  property_count: 8
  slug: central-api-trigger-structure
jsonld:
- class_count: 11
  name: Ballerina Context
  property_count: 47
  slug: ballerina-context
layout: provider
mcp_servers:
- description: WSO2 ships a first-party MCP server for Ballerina called `ballerina-library`. It runs over stdio as part of the `ballerina` Claude Code plugin (registered from the ballerina-skills marketplace) and ex
  name: Ballerina MCP Server
  slug: ballerina-library
modified: '2026-09-04'
name: Ballerina
nav: Providers
network: true
overview: 'Ballerina publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Packages API, Connectors API, Triggers API, and 1 more. Tagged areas include Integration, Orchestration, Open Source, Programming Language, and Package Registry.


  The Ballerina catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ballerina''s developer surface includes engineering blog, documentation, getting-started guide, API reference, signup flow, support, CLI, and 43 more developer resources.'
plans:
- name: Ballerina Plans Pricing
  plan_count: 0
  slug: ballerina-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Ballerina Rate Limits
  slug: ballerina-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ballerina — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ballerina-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Ballerina API Rules
  rule_count: 19
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 9
  slug: ballerina-spectral-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 43
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 72.1
    discoverability: 65.0
    operational_transparency: 28.6
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ballerina/ballerina-2026-06-20T172929.png
security:
- kind: authentication
  name: Ballerina Authentication
  slug: ballerina-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ballerina Domain Security
  slug: ballerina-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ballerina Vulnerability Disclosure
  slug: ballerina-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: ballerina
  slug: ballerina-ballerina-language
  url: https://artifacts.apis.io/ballerina/skills/ballerina-ballerina-language.md
- name: generate-connector-docs
  slug: ballerina-generate-connector-docs
  url: https://artifacts.apis.io/ballerina/skills/ballerina-generate-connector-docs.md
- name: generating-connectors
  slug: ballerina-generating-connectors
  url: https://artifacts.apis.io/ballerina/skills/ballerina-generating-connectors.md
- name: making-graalvm-compatible
  slug: ballerina-making-graalvm-compatible
  url: https://artifacts.apis.io/ballerina/skills/ballerina-making-graalvm-compatible.md
slug: ballerina
tags:
- Integration
- Orchestration
- Open Source
- Programming Language
- Package Registry
- Developer Tools
- Code Generation
- Agent Skills
use_cases:
- name: Integration
- name: Healthcare
- name: Data-oriented programming
- name: Event-Driven Architecture (EDA)
- name: B2B integrations
- name: ETL
- name: Microservices
- name: Backends for Frontends
website: https://ballerina.io/
---
