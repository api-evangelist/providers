---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: APIs.guru Agentic Access
  operation_count: 7
  slug: apis-guru-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.apis.guru/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Actions relating to APIs in the collection
  name: APIs.guru APIs API
  slug: apis-guru-apis-api
artifact_total: 41
collections:
- collection_type: open
  name: .guru APIs API
  slug: open-apis-guru-apis-api
common:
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
  title: ''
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
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/apis-guru/refs/heads/main/rules/apis-guru-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/apis-guru/refs/heads/main/vocabulary/apis-guru-vocabulary.yaml
- group: operate
  title: ''
  type: Support
  url: https://github.com/APIs-guru/openapi-directory/issues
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
overview: 'APIs.guru publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: APIs API. Tagged areas include API Catalog, API Directory, API Discovery, Community, and GraphQL.


  The APIs.guru catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  APIs.guru''s developer surface includes documentation, engineering blog, support, and 22 more developer resources.'
plans:
- name: APIs.guru Plans Pricing
  plan_count: 3
  slug: apis-guru-plans-pricing
random_paper: 15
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
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 34.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 70.4
    developer_ergonomics: 21.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apis-guru/apis-guru-2026-06-20T172300.png
security:
- kind: domain-security
  name: APIs.guru Domain Security
  slug: apis-guru-domain-security
  summary_line: TLSv1.3 · DMARC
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
