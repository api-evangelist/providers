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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: API-Fiddle Agentic Access
  operation_count: 19
  slug: api-fiddle-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.api-fiddle.com/v1
  baseurl_source: spec
  description: Export projects and specifications.
  name: API-Fiddle Export API
  slug: api-fiddle-export-api
- baseURL: https://api.api-fiddle.com/v1
  baseurl_source: spec
  description: Manage API design projects.
  name: API-Fiddle Projects API
  slug: api-fiddle-projects-api
- baseURL: https://api.api-fiddle.com/v1
  baseurl_source: spec
  description: Share projects with other users.
  name: API-Fiddle Sharing API
  slug: api-fiddle-sharing-api
- baseURL: https://api.api-fiddle.com/v1
  baseurl_source: spec
  description: Manage API specifications within projects.
  name: API-Fiddle Specifications API
  slug: api-fiddle-specifications-api
- baseURL: https://api.api-fiddle.com/v1
  baseurl_source: spec
  description: Organize projects into workspaces.
  name: API-Fiddle Workspaces API
  slug: api-fiddle-workspaces-api
artifact_total: 38
collections:
- collection_type: open
  name: API-Fiddle API Fiddle API
  slug: open-api-fiddle-api-fiddle
- collection_type: open
  name: API-Fiddle API Fiddle Export API
  slug: open-api-fiddle-export-api
- collection_type: open
  name: API-Fiddle API Fiddle Export Projects API
  slug: open-api-fiddle-projects-api
- collection_type: open
  name: API-Fiddle API Fiddle Export Sharing API
  slug: open-api-fiddle-sharing-api
- collection_type: open
  name: API-Fiddle API Fiddle Export Specifications API
  slug: open-api-fiddle-specifications-api
- collection_type: open
  name: API-Fiddle API Fiddle Export Workspaces API
  slug: open-api-fiddle-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/api-fiddle/rules/api-fiddle-rules.yml
  title: ''
  type: Spectral
  url: rules/api-fiddle-rules.yml
- group: design
  href: https://artifacts.apis.io/api-fiddle/rules/api-fiddle-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/api-fiddle-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/api-fiddle/vocabulary/api-fiddle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api-fiddle-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/api-fiddle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/api-fiddle/data-model/api-fiddle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-fiddle-data-model.yml
- group: design
  href: https://artifacts.apis.io/api-fiddle/errors/api-fiddle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-fiddle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-fiddle/conformance/api-fiddle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-fiddle-conformance.yml
- group: other
  href: https://artifacts.apis.io/api-fiddle/hosts/api-fiddle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/api-fiddle-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-fiddle/vendors/api-fiddle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/api-fiddle-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-fiddle
- group: commercial
  href: https://artifacts.apis.io/api-fiddle/plans/api-fiddle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-fiddle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/api-fiddle/rate-limits/api-fiddle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-fiddle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-fiddle/finops/api-fiddle-finops.yml
  title: ''
  type: FinOps
  url: finops/api-fiddle-finops.yml
- group: other
  href: https://artifacts.apis.io/api-fiddle/capabilities/api-fiddle-capability-edges.yml
  title: API-Fiddle Business Capability Map
  type: X-CapabilityMap
  url: capabilities/api-fiddle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/api-fiddle/agentic-access/api-fiddle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-fiddle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/api-fiddle/security/api-fiddle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-fiddle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/api-fiddle/authentication/api-fiddle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-fiddle-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://api-fiddle.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.api-fiddle.com/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apps/api-fiddle
- group: agent
  title: ''
  type: LlmsText
  url: https://api-fiddle.com/llms.txt
created: '2025-01-08'
description: API-Fiddle is an interactive, collaborative API design platform for creating professional APIs based on OpenAPI. It provides first-class support for OpenAPI 3.x, data transfer objects, API versioning, suggested response codes, parameter serialization, pagination patterns, and response structuring best practices. API-Fiddle enables seamless sharing of API definitions with teams without requiring user accounts, making it accessible for collaboration throughout the API design lifecycle.
features:
- description: Design professional REST APIs directly in the OpenAPI specification format with first-class support for OpenAPI 3.x standards.
  name: OpenAPI-First Design
- description: Share API definitions with teams without requiring user accounts, enabling frictionless collaboration across the API design process.
  name: Collaborative Playground
- description: First-class support for data transfer objects, enabling well-structured API schemas and reusable component definitions.
  name: Data Transfer Object Support
- description: Built-in guidance and support for API versioning strategies to help teams manage API evolution over time.
  name: API Versioning
- description: Provides extensive guidance on parameter serialization, pagination patterns, response structuring, and suggested response codes.
  name: Best Practice Guidance
- description: Specifications are optimized for automation and code generation, enabling integration into CI/CD pipelines and developer toolchains.
  name: Automation-Optimized
finops:
- has_sources: false
  method: generated
  name: API-Fiddle Finops
  primary_unit: request
  service_category: API
  slug: api-fiddle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-fiddle.png
integrations:
- description: GitHub App integration for connecting API Fiddle projects to GitHub repositories for version control and CI/CD workflows.
  name: GitHub
- description: Exports standard OpenAPI 3.x specifications compatible with the full OpenAPI tooling ecosystem including generators, validators, and documentation tools.
  name: OpenAPI Ecosystem
json_schemas:
- name: API Fiddle Project
  property_count: 9
  slug: api-fiddle-project
- name: API Fiddle Specification
  property_count: 10
  slug: api-fiddle-specification
- name: API Fiddle Workspace
  property_count: 8
  slug: api-fiddle-workspace
jsonld:
- class_count: 13
  name: Api Fiddle Context
  property_count: 6
  slug: api-fiddle-context
layout: provider
modified: '2026-05-19'
name: API-Fiddle
nav: Providers
network: true
overview: 'API-Fiddle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Export API, Projects API, Sharing API, and 2 more. Tagged areas include API Design, OpenAPI, Collaboration, Documentation, and Platform.


  The API-Fiddle catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  API-Fiddle''s developer surface includes authentication, engineering blog, and 19 more developer resources.'
plans:
- name: API-Fiddle Plans Pricing
  plan_count: 3
  slug: api-fiddle-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: API-Fiddle Rate Limits
  slug: api-fiddle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: API-Fiddle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: api-fiddle-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: API-Fiddle API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: api-fiddle-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.26
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 14.5
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 29.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/api-fiddle/api-fiddle-2026-06-20T172209.png
security:
- kind: authentication
  name: API-Fiddle Authentication
  slug: api-fiddle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: API-Fiddle Domain Security
  slug: api-fiddle-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: api-fiddle-create-and-get-project
  slug: api-fiddle-create-and-get-project
  url: https://artifacts.apis.io/api-fiddle/skills/api-fiddle-create-and-get-project.md
- name: api-fiddle-create-and-get-workspace
  slug: api-fiddle-create-and-get-workspace
  url: https://artifacts.apis.io/api-fiddle/skills/api-fiddle-create-and-get-workspace.md
- name: api-fiddle-create-specification
  slug: api-fiddle-create-specification
  url: https://artifacts.apis.io/api-fiddle/skills/api-fiddle-create-specification.md
- name: api-fiddle-sharing-management
  slug: api-fiddle-sharing-management
  url: https://artifacts.apis.io/api-fiddle/skills/api-fiddle-sharing-management.md
slug: api-fiddle
tags:
- API Design
- OpenAPI
- Collaboration
- Documentation
- Platform
- Developer Tools
use_cases:
- description: Design and prototype REST APIs using OpenAPI before implementation, enabling API-first development workflows.
  name: API Design and Prototyping
- description: Collaborate with distributed teams on OpenAPI specifications without requiring accounts, reducing friction in the review process.
  name: Team Collaboration on API Specs
- description: Generate and publish professional API documentation from OpenAPI specifications with integrated tooling.
  name: API Documentation
website: https://api-fiddle.com/
---
