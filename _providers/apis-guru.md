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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: APIs.guru Agentic Access
  operation_count: 7
  slug: apis-guru-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- baseURL: https://api.apis.guru/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Actions relating to APIs in the collection
  name: APIs.guru APIs API
  slug: apis-guru-apis-api
- baseURL: https://docs.googleapis.com/
  baseurl_source: declared
  description: The documents API from APIs.guru, for documents.
  name: APIs.guru Documents API
  slug: apis-guru-documents-api
artifact_total: 49
collections:
- collection_type: open
  name: .guru APIs API
  slug: open-apis-guru-apis-api
common:
- group: agent
  href: https://artifacts.apis.io/apis-guru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/apis-guru/scopes/apis-guru-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apis-guru-scopes.yml
- group: auth
  href: https://artifacts.apis.io/apis-guru/authentication/apis-guru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apis-guru-authentication.yml
- group: design
  href: https://artifacts.apis.io/apis-guru/rules/apis-guru-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apis-guru-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apis-guru/rules/apis-guru-rules.yml
  title: ''
  type: Spectral
  url: rules/apis-guru-rules.yml
- group: design
  href: https://artifacts.apis.io/apis-guru/rules/apis-guru-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apis-guru-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apis-guru/json-ld/apis-guru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apis-guru-context.jsonld
- group: design
  href: https://artifacts.apis.io/apis-guru/vocabulary/apis-guru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apis-guru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apis-guru/data-model/apis-guru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apis-guru-data-model.yml
- group: design
  href: https://artifacts.apis.io/apis-guru/conformance/apis-guru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apis-guru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apis-guru/well-known/apis-guru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apis-guru-well-known.yml
- group: other
  href: https://artifacts.apis.io/apis-guru/hosts/apis-guru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apis-guru-hosts.yml
- group: build
  href: https://artifacts.apis.io/apis-guru/integrations/apis-guru-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apis-guru-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apis-guru/vendors/apis-guru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apis-guru-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://apis.guru/apis/apideck.com/webhook
- group: auth
  title: ''
  type: Security
  url: https://apis.guru/apis/azure.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://apis.guru/apis/nexmo.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://apis.guru/apis/gov.bc.ca/news
- group: commercial
  href: https://artifacts.apis.io/apis-guru/plans/apis-guru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apis-guru-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apis-guru/rate-limits/apis-guru-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apis-guru-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apis-guru/finops/apis-guru-finops.yml
  title: ''
  type: FinOps
  url: finops/apis-guru-finops.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/APIs-guru/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/APIs-guru/openapi-directory/blob/main/CONTRIBUTING.md
- group: commercial
  title: CC0-1.0
  type: License
  url: https://github.com/APIs-guru/openapi-directory/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/apis-guru/agentic-access/apis-guru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apis-guru-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apis-guru/security/apis-guru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apis-guru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apis.guru
- group: company
  title: ''
  type: About
  url: https://apis.guru/about
- group: docs
  title: ''
  type: Documentation
  url: https://apis.guru/api-doc
- group: company
  title: ''
  type: Blog
  url: https://apis.guru/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/APIs-guru
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/APIs-guru/openapi-directory
- group: build
  title: AsyncAPI Directory
  type: GitHubRepository
  url: https://github.com/APIs-guru/asyncapi-directory
- group: build
  title: GraphQL Voyager
  type: GitHubRepository
  url: https://github.com/APIs-guru/graphql-voyager
- group: build
  title: Awesome OpenAPI 3
  type: GitHubRepository
  url: https://github.com/APIs-guru/awesome-openapi3
- group: build
  title: AWS to OpenAPI Converter
  type: GitHubRepository
  url: https://github.com/APIs-guru/aws2openapi
- group: build
  title: Google Discovery to OpenAPI Converter
  type: GitHubRepository
  url: https://github.com/APIs-guru/google-discovery-to-swagger
- group: build
  title: GraphQL Faker
  type: GitHubRepository
  url: https://github.com/APIs-guru/graphql-faker
- group: build
  title: Public GraphQL APIs Directory
  type: GitHubRepository
  url: https://github.com/APIs-guru/graphql-apis
- group: other
  title: ''
  type: X
  url: https://x.com/APIs_guru
- group: operate
  title: ''
  type: Support
  url: https://github.com/APIs-guru/openapi-directory/issues
coverage:
  checked: '2026-12-07'
  detail: Provider documentation pages are rendered via JavaScript and no OpenAPI, GraphQL SDL, or other contract could be fetched.
  evidence:
  - status: 200
    url: https://apis.guru/api-doc
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-25'
description: APIs.guru is an open source, community-driven directory of public REST API definitions in OpenAPI 2.0/3.x format, described as the Wikipedia for Web APIs. The project searches for public API definitions, converts various formats to OpenAPI 3.0, corrects errors in approximately 80% of definitions, and enriches entries with logos, categories, and metadata. It catalogs over 2,500 API descriptions with 100,000+ endpoints, updating definitions weekly from original sources. The platform is licensed under CC0-1.0 for contributed definitions and welcomes community contributions through GitHub.
examples:
- key_count: 0
  name: APIs.guru Ap Is Example
  slug: apis-guru-ap-is-example
- key_count: 3
  name: APIs.guru Api Example
  slug: apis-guru-api-example
- key_count: 8
  name: APIs.guru Api Version Example
  slug: apis-guru-api-version-example
- key_count: 14
  name: APIs.guru Metrics Example
  slug: apis-guru-metrics-example
features:
- description: Comprehensive directory of over 2,500 public API definitions in OpenAPI 2.0 and 3.x format, updated weekly from original sources.
  name: OpenAPI Directory
- description: Converts various API description formats (RAML, Google Discovery, AWS, etc.) to OpenAPI 3.0 standard for consistency and compatibility.
  name: Format Conversion
- description: Corrects errors in approximately 80% of API definitions and validates all specifications before inclusion in the directory.
  name: Quality Control
- description: Companion directory of asynchronous API specifications in AsyncAPI format for event-driven and message-based APIs.
  name: AsyncAPI Directory
- description: Visual tool that represents any GraphQL API as an interactive graph, making schema exploration intuitive and visual.
  name: GraphQL Voyager
- description: Public REST API at api.apis.guru/v2 for programmatic access to the directory, metrics, provider lists, and individual API specs.
  name: REST API Access
- description: RSS feeds for both newly added and recently updated API definitions, allowing developers to stay current with directory changes.
  name: RSS Feeds
- description: Enriches API definitions with logos, categories, provider names, and other metadata to improve discoverability and browsability.
  name: Metadata Enrichment
finops:
- has_sources: false
  method: generated
  name: APIs.guru Finops
  primary_unit: request
  service_category: API
  slug: apis-guru-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apis-guru.png
integrations:
- description: HTTP debugging and testing platform that integrates with API definitions from the APIs.guru directory for request interception.
  name: HTTP Toolkit
- description: Microsoft's API client generator that uses OpenAPI specs from APIs.guru to generate typed API clients in multiple languages.
  name: Microsoft Kiota
- description: SDK generation platform that pulls OpenAPI definitions from the directory to generate production-ready SDKs for API providers.
  name: Speakeasy
- description: API documentation generation tool that uses OpenAPI specs from APIs.guru to create beautiful, customizable documentation sites.
  name: ReDoc
- description: Community funding platform where APIs.guru receives financial support from sponsors who benefit from the open directory.
  name: Open Collective
json_schemas:
- name: APIs
  property_count: 0
  slug: apis-guru-ap-is
- name: API
  property_count: 3
  slug: apis-guru-api
- name: ApiVersion
  property_count: 8
  slug: apis-guru-api-version
- name: BatchUpdateDocumentRequest
  property_count: 2
  slug: apis-guru-batch-update-document-request
- name: BatchUpdateDocumentResponse
  property_count: 3
  slug: apis-guru-batch-update-document-response
- name: Document
  property_count: 16
  slug: apis-guru-document
- name: Metrics
  property_count: 14
  slug: apis-guru-metrics
json_structures:
- name: APIs.guru Ap Is Structure
  property_count: 0
  slug: apis-guru-ap-is-structure
- name: APIs.guru Api Structure
  property_count: 3
  slug: apis-guru-api-structure
- name: APIs.guru Api Version Structure
  property_count: 8
  slug: apis-guru-api-version-structure
- name: APIs.guru Metrics Structure
  property_count: 14
  slug: apis-guru-metrics-structure
jsonld:
- class_count: 5
  name: Apis Guru Context
  property_count: 23
  slug: apis-guru-context
layout: provider
modified: '2026-05-19'
name: APIs.guru
nav: Providers
network: true
overview: 'APIs.guru publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: APIs API and Documents API. Tagged areas include API Catalog, API Directory, API Discovery, Community, and GraphQL.


  The APIs.guru catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  APIs.guru''s developer surface includes authentication, pricing, documentation, engineering blog, support, and 36 more developer resources.'
plans:
- name: APIs.guru Plans Pricing
  plan_count: 3
  slug: apis-guru-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: APIs.guru Rate Limits
  slug: apis-guru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: APIs.guru — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apis-guru-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: APIs.guru API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: apis-guru-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: APIs.guru API Rules
  rule_count: 34
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 16
  slug: apis-guru-spectral-rules
scopes:
- name: APIs.guru Scopes
  scope_count: 5
  slug: apis-guru-scopes
  summary_line: 5 scopes · implicit/authorizationCode
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.63
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.5
    catalog_earned_first_party: 0.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 60.6
    developer_ergonomics: 34.3
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apis-guru/apis-guru-2026-06-20T172300.png
security:
- kind: authentication
  name: APIs.guru Authentication
  slug: apis-guru-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: APIs.guru Domain Security
  slug: apis-guru-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: apis-guru-docs-create-update-retrieve
  slug: apis-guru-docs-create-update-retrieve
  url: https://artifacts.apis.io/apis-guru/skills/apis-guru-docs-create-update-retrieve.md
slug: apis-guru
tags:
- API Catalog
- API Directory
- API Discovery
- Community
- GraphQL
- Open Source
- OpenAPI
use_cases:
- description: Developers can search and browse the directory to discover public APIs across thousands of providers by category, provider, or keyword.
  name: API Discovery
- description: OpenAPI specs from the directory can be used with tools like Microsoft Kiota and Speakeasy to generate API client SDKs.
  name: SDK Generation
- description: ReDoc and other documentation tools use the directory specs to generate beautiful, interactive API documentation automatically.
  name: API Documentation
- description: HTTP Toolkit and other testing tools leverage the directory for debugging and mocking API requests against standardized specs.
  name: API Testing
- description: GraphQL Voyager allows teams to visually explore GraphQL schema relationships to understand API structure quickly.
  name: Schema Exploration
- description: Organizations can use the directory as a foundation for building their own internal API catalogs and governance programs.
  name: API Catalog Building
website: https://apis.guru
---
