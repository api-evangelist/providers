---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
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
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: SmartBear Agentic Access
  operation_count: 29
  slug: smartbear-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- description: ReadyAPI is SmartBear's API quality platform for functional, security, and performance testing. It supports RESTful, GraphQL, and other API standards, and is used by more than 250,000 users running mo
  name: ReadyAPI
  slug: readyapi
- description: PactFlow is SmartBear's contract testing platform that ensures API changes do not break consumer applications. It integrates with SwaggerHub for bi-directional contract testing and uses REST principle
  name: PactFlow
  slug: pactflow
- baseURL: https://api.swaggerhub.com
  baseurl_source: spec
  description: Manage reusable domain definitions
  name: SmartBear Domains API
  phrasing_intents:
  - id: getOwnerDomains
    intent: List domains owned by an owner
    question: Which SwaggerHub domains does an owner have?
  - id: getDomainDefinition
    intent: Get a domain's definition
    question: What does a specific domain version contain?
  - id: saveDomainDefinition
    intent: Create or update a domain definition
    question: How do I create a new domain definition?
  - id: deleteDomainVersion
    intent: Delete a domain version
    question: Can I delete an old version of a domain?
  phrasing_ops: 4
  slug: smartbear-domains-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: spec
  description: Manage API integrations with third-party services
  name: SmartBear Integrations API
  phrasing_intents:
  - id: getApiIntegrations
    intent: List integrations on an API version
    question: Which integrations are configured for a particular version of my API?
  - id: createApiIntegration
    intent: Create an integration on an API version
    question: How do I add a new integration to an API version?
  - id: getApiIntegration
    intent: Get one integration on an API version
    question: What configuration does a specific integration on an API version have?
  - id: updateApiIntegration
    intent: Update an integration on an API version
    question: How do I change the configuration of an existing API integration?
  - id: deleteApiIntegration
    intent: Delete an integration from an API version
    question: How do I remove an integration from an API version?
  - id: executeApiIntegration
    intent: Trigger an integration on an API version
    question: How do I manually run an API integration?
  phrasing_ops: 6
  slug: smartbear-integrations-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: spec
  description: Manage organizations and members
  name: SmartBear Organizations API
  phrasing_intents:
  - id: getOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my SwaggerHub organization?
  phrasing_ops: 1
  slug: smartbear-organizations-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: spec
  description: Manage SwaggerHub projects
  name: SmartBear Projects API
  phrasing_intents:
  - id: getOwnerProjects
    intent: List projects in an owner
    question: Which projects does an owner have in SwaggerHub?
  - id: createProject
    intent: Create a project
    question: How do I create a new project for an owner?
  - id: getProject
    intent: Get a project
    question: What are the details of one project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: addApiToProject
    intent: Add an API to a project
    question: How do I add an API to a project?
  - id: addDomainToProject
    intent: Add a domain to a project
    question: How do I add a domain to a project?
  phrasing_ops: 6
  slug: smartbear-projects-api
- baseURL: https://api.swaggerhub.com
  baseurl_source: spec
  description: Manage API definitions and versions
  name: SmartBear APIs API
  phrasing_intents:
  - id: getOwnerApis
    intent: List an owner's APIs
    question: Which APIs does a user or organization own in SwaggerHub?
  - id: getApiVersions
    intent: List versions of an API
    question: What versions exist for a given API?
  - id: saveDefinition
    intent: Create or update an API version
    question: How do I create a new API version or update an existing one?
  - id: deleteApi
    intent: Delete an API and all its versions
    question: Can I delete an entire API along with every version?
  - id: getDefinition
    intent: Get an API version's OpenAPI definition
    question: Where can I read the OpenAPI definition of a specific API version?
  - id: deleteApiVersion
    intent: Delete one API version
    question: Can I delete just a single version of an API?
  - id: downloadDefinitionYaml
    intent: Download an API version as YAML
    question: Can I download an API version as YAML?
  - id: downloadDefinitionJson
    intent: Download an API version as JSON
    question: Can I download an API version as JSON?
  phrasing_ops: 12
  slug: smartbear-apis-api
artifact_total: 37
collections:
- collection_type: open
  name: SmartBear SwaggerHub APIs API
  slug: open-smartbear-apis-api
- collection_type: open
  name: SmartBear SwaggerHub APIs Domains API
  slug: open-smartbear-domains-api
- collection_type: open
  name: SmartBear SwaggerHub APIs Integrations API
  slug: open-smartbear-integrations-api
- collection_type: open
  name: SmartBear SwaggerHub APIs Organizations API
  slug: open-smartbear-organizations-api
- collection_type: open
  name: SmartBear SwaggerHub APIs Projects API
  slug: open-smartbear-projects-api
- collection_type: open
  name: SmartBear SwaggerHub API
  slug: open-smartbear-swaggerhub
common:
- group: other
  href: https://artifacts.apis.io/smartbear/capabilities/smartbear-capability-edges.yml
  title: SmartBear Business Capability Map
  type: CapabilityMap
  url: capabilities/smartbear-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/smartbear/finops/smartbear-finops.yml
  title: ''
  type: FinOps
  url: finops/smartbear-finops.yml
- group: operate
  href: https://artifacts.apis.io/smartbear/rate-limits/smartbear-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartbear-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartbear/plans/smartbear-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartbear-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartbear/rules/smartbear-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/smartbear-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/smartbear/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smartbear/data-model/smartbear-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartbear-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartbear/conventions/smartbear-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartbear-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.smartbear.com/
- group: design
  href: https://artifacts.apis.io/smartbear/errors/smartbear-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartbear-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartbear/conformance/smartbear-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartbear-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartbear/llms/smartbear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartbear-llms.txt
- group: auth
  href: https://artifacts.apis.io/smartbear/well-known/smartbear-alertsite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smartbear-alertsite-security.txt
- group: agent
  href: https://artifacts.apis.io/smartbear/well-known/smartbear-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartbear-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartbear/hosts/smartbear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartbear-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartbear/vendors/smartbear-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartbear-vendors.yml
- group: build
  href: https://artifacts.apis.io/smartbear/packages/smartbear-packages.yml
  title: ''
  type: SDKs
  url: packages/smartbear-packages.yml
- group: build
  href: https://artifacts.apis.io/smartbear/packages/smartbear-packages.yml
  title: ''
  type: Packages
  url: packages/smartbear-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartbear.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://smartbear.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartbear.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://smartbear.com/company/news/
- group: other
  title: ''
  type: Leadership
  url: https://smartbear.com/company/leadership/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SmartBear/swaggerhub-cli/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/SmartBear/swaggerhub-cli/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/SmartBear/swaggerhub-cli/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/SmartBear/swaggerhub-cli/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/smartbear/agentic-access/smartbear-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartbear-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartbear/security/smartbear-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartbear-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartbear/security/smartbear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartbear-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartbear/authentication/smartbear-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartbear-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartbear
- group: company
  title: ''
  type: Website
  url: https://smartbear.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.smartbear.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.smartbear.com/documentation/
- group: operate
  title: ''
  type: Community
  url: https://community.smartbear.com/
- group: company
  title: ''
  type: Blog
  url: https://smartbear.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SmartBear
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SmartBear-DevRel
- group: commercial
  title: ''
  type: Pricing
  url: https://swagger.io/product/pricing/
- group: docs
  href: https://artifacts.apis.io/smartbear/openapi/_original/smartbear-swaggerhub-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/smartbear-swaggerhub-openapi.yml
- group: design
  href: https://artifacts.apis.io/smartbear/rules/smartbear-rules.yml
  title: ''
  type: Spectral
  url: rules/smartbear-rules.yml
- group: docs
  href: https://artifacts.apis.io/smartbear/json-schema/smartbear-api-entry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/smartbear-api-entry-schema.json
- group: docs
  href: https://artifacts.apis.io/smartbear/json-schema/smartbear-integration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/smartbear-integration-schema.json
- group: design
  href: https://artifacts.apis.io/smartbear/json-structure/smartbear-swaggerhub-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/smartbear-swaggerhub-structure.json
- group: design
  href: https://artifacts.apis.io/smartbear/json-ld/smartbear-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartbear-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartbear/vocabulary/smartbear-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartbear-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://smartbear.com/integrations/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/SmartBear/smartbear-mcp
- group: commercial
  href: https://artifacts.apis.io/smartbear/terms/smartbear-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smartbear-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/smartbear/data-license/smartbear-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smartbear-data-license.yml
- group: other
  href: https://artifacts.apis.io/smartbear/privacy/smartbear-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smartbear-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smartbear/eligibility/smartbear-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smartbear-eligibility.yml
coverage:
  checked: '2026-10-11'
  detail: SmartBear provides API documentation but no owned OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://api.swaggerhub.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-08'
description: SmartBear is a software company that provides AI-powered tools for API lifecycle management including design, testing, documentation, and governance. Their product portfolio includes SwaggerHub for API design and documentation, ReadyAPI for API testing, PactFlow for contract testing, and other tools for software quality and performance. SmartBear's developer API enables programmatic access to manage API definitions, automate lifecycle workflows, and integrate SwaggerHub with CI/CD pipelines and third-party services.
examples:
- key_count: 2
  name: SmartBear Create Integration Example
  slug: smartbear-create-integration-example
- key_count: 2
  name: SmartBear Get Owner Apis Example
  slug: smartbear-get-owner-apis-example
finops:
- has_sources: true
  method: derived
  name: SmartBear Finops
  primary_unit: ''
  service_category: ''
  slug: smartbear-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartbear.png
json_schemas:
- name: SmartBear API Entry
  property_count: 10
  slug: smartbear-api-entry
- name: ApisJson
  property_count: 3
  slug: smartbear-apis-json
- name: IntegrationConfig
  property_count: 4
  slug: smartbear-integration-config
- name: SmartBear Integration
  property_count: 5
  slug: smartbear-integration
- name: Member
  property_count: 3
  slug: smartbear-member
- name: ProjectRequest
  property_count: 2
  slug: smartbear-project-request
- name: Project
  property_count: 7
  slug: smartbear-project
json_structures:
- name: SmartBear Swaggerhub Structure
  property_count: 0
  slug: smartbear-swaggerhub-structure
jsonld:
- class_count: 15
  name: Smartbear Context
  property_count: 7
  slug: smartbear-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: SmartBear
nav: Providers
network: true
overview: 'SmartBear publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Domains API, Integrations API, Organizations API, and 4 more. Tagged areas include API Design, API Documentation, API Testing, Contract Testing, and Developer Tools.


  The SmartBear catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SmartBear''s developer surface includes authentication, documentation, engineering blog, pricing, and 49 more developer resources.'
plans:
- name: SmartBear Plans Pricing
  plan_count: 0
  slug: smartbear-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: SmartBear Rate Limits
  slug: smartbear-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SmartBear — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: smartbear-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SmartBear API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: smartbear-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: base
      contribution: 0.39
      facet: open_source
      score: 58.6
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.86
  coverage:
    artifact_dirs: 43
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 51.1
    contract_governance: 45.5
    contract_quality: 65.1
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 58.6
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/smartbear/smartbear-2026-06-20T194038.png
security:
- kind: authentication
  name: SmartBear Authentication
  slug: smartbear-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SmartBear Domain Security
  slug: smartbear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SmartBear Trust Center
  slug: smartbear-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: smartbear-create-and-execute-integration
  slug: smartbear-create-and-execute-integration
  url: https://artifacts.apis.io/smartbear/skills/smartbear-create-and-execute-integration.md
- name: smartbear-get-api-definition
  slug: smartbear-get-api-definition
  url: https://artifacts.apis.io/smartbear/skills/smartbear-get-api-definition.md
- name: smartbear-project-setup
  slug: smartbear-project-setup
  url: https://artifacts.apis.io/smartbear/skills/smartbear-project-setup.md
slug: smartbear
tags:
- API Design
- API Documentation
- API Testing
- Contract Testing
- Developer Tools
- Governance
- Monitoring
- Platform
- Testing
website: https://smartbear.com/
---
