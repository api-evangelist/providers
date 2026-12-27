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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: APIGen Agentic Access
  operation_count: 39
  slug: apigen-agentic-access
  summary_line: 39 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Configure connections to external data sources.
  name: APIGen Connectors API
  slug: apigen-connectors-api
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Deploy APIs to target environments.
  name: APIGen Deployments API
  slug: apigen-deployments-api
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Define and manage API endpoints.
  name: APIGen Endpoints API
  slug: apigen-endpoints-api
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Manage API generation projects.
  name: APIGen Projects API
  slug: apigen-projects-api
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Define data schemas for APIs.
  name: APIGen Schemas API
  slug: apigen-schemas-api
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Create and run automated API tests.
  name: APIGen Tests API
  slug: apigen-tests-api
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Manage API authentication tokens.
  name: APIGen Tokens API
  slug: apigen-tokens-api
- baseURL: https://api.apigen.com/v1
  baseurl_source: declared
  description: Manage user profiles.
  name: APIGen Users API
  slug: apigen-users-api
artifact_total: 50
collections:
- collection_type: open
  name: APIGen API
  slug: open-apigen-apigen
- collection_type: open
  name: APIGen Connectors API
  slug: open-apigen-connectors-api
- collection_type: open
  name: APIGen Connectors Deployments API
  slug: open-apigen-deployments-api
- collection_type: open
  name: APIGen Connectors Endpoints API
  slug: open-apigen-endpoints-api
- collection_type: open
  name: APIGen Connectors Projects API
  slug: open-apigen-projects-api
- collection_type: open
  name: APIGen Connectors Schemas API
  slug: open-apigen-schemas-api
- collection_type: open
  name: APIGen Connectors Tests API
  slug: open-apigen-tests-api
- collection_type: open
  name: APIGen Connectors Tokens API
  slug: open-apigen-tokens-api
- collection_type: open
  name: APIGen Connectors Users API
  slug: open-apigen-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/apigen/plans/apigen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apigen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apigen/rate-limits/apigen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apigen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apigen/finops/apigen-finops.yml
  title: ''
  type: FinOps
  url: finops/apigen-finops.yml
- group: other
  href: https://artifacts.apis.io/apigen/capabilities/apigen-capability-edges.yml
  title: APIGen Business Capability Map
  type: CapabilityMap
  url: capabilities/apigen-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://apigen.com
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ApiGen/ApiGen/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ApiGen/ApiGen/releases
- group: agent
  href: https://artifacts.apis.io/apigen/agentic-access/apigen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apigen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apigen/security/apigen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apigen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apigen/authentication/apigen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apigen-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apigen
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ApiGen/ApiGen
- group: build
  title: ''
  type: SDKs
  url: https://packagist.org/packages/apigen/apigen
- group: other
  title: ''
  type: Docker
  url: https://hub.docker.com/r/apigen/apigen
created: '2025-01-08'
description: ApiGen is an open source PHP API documentation generator that automatically produces smart and simple documentation from PHP source code. It supports PHP 7.1+ including all PHP 8.3 features like enums, union types, readonly classes, and intersection types. ApiGen is maintained by the ApiGen GitHub organization and can be installed via Docker, Phar binary, or Composer.
examples:
- key_count: 4
  name: APIGen Api Example
  slug: apigen-api-example
- key_count: 5
  name: APIGen Deployment Example
  slug: apigen-deployment-example
- key_count: 5
  name: APIGen Endpoint Example
  slug: apigen-endpoint-example
- key_count: 4
  name: APIGen Project Example
  slug: apigen-project-example
features:
- description: Automatically generates API documentation from PHP source code with phpDoc support.
  name: PHP Documentation Generation
- description: Full support for PHP 7.1+ including typed properties, enums, union types, readonly classes, and PHP 8.3 features.
  name: Modern PHP Support
- description: Supports intersection types, disjunctive normal form types, constructor property promotion, and all PHPStan-supported types.
  name: Advanced Type Systems
- description: Available via Docker, Phar binary, or Composer for flexible integration into any PHP project workflow.
  name: Flexible Installation
- description: Uses Latte templating for customizable documentation output with built-in CommonMark support.
  name: Template-Based Output
finops:
- has_sources: false
  method: generated
  name: APIGen Finops
  primary_unit: request
  service_category: API
  slug: apigen-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apigen.png
integrations:
- description: Available as a Composer package for easy installation in PHP projects.
  name: Composer
- description: Official Docker image for containerized documentation generation.
  name: Docker
- description: Can be integrated into GitHub Actions workflows for automated documentation.
  name: GitHub Actions
- description: Built on phpstan/phpdoc-parser for comprehensive type system support.
  name: PHPStan
json_schemas:
- name: APIGen API
  property_count: 14
  slug: apigen-api
- name: APIGen Deployment
  property_count: 13
  slug: apigen-deployment
- name: APIGen Endpoint
  property_count: 13
  slug: apigen-endpoint
- name: APIGen Project
  property_count: 9
  slug: apigen-project
json_structures:
- name: APIGen Api Structure
  property_count: 14
  slug: apigen-api-structure
- name: APIGen Deployment Structure
  property_count: 13
  slug: apigen-deployment-structure
- name: APIGen Endpoint Structure
  property_count: 13
  slug: apigen-endpoint-structure
- name: APIGen Project Structure
  property_count: 9
  slug: apigen-project-structure
jsonld:
- class_count: 29
  name: Apigen Context
  property_count: 10
  slug: apigen-context
layout: provider
modified: '2026-09-16'
name: APIGen
nav: Providers
network: true
overview: 'APIGen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Connectors API, Deployments API, Endpoints API, and 5 more. Tagged areas include Code, Documentation, Generation, Open Source, and PHP.


  The APIGen catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  APIGen''s developer surface includes authentication and 13 more developer resources.'
plans:
- name: APIGen Plans Pricing
  plan_count: 3
  slug: apigen-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: APIGen Rate Limits
  slug: apigen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: APIGen — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apigen-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: APIGen API Rules
  rule_count: 17
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 12
  slug: apigen-spectral-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.62
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.5
    catalog_earned_first_party: 0.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 77.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apigen/apigen-2026-06-20T172236.png
security:
- kind: authentication
  name: APIGen Authentication
  slug: apigen-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: APIGen Domain Security
  slug: apigen-domain-security
  summary_line: TLSv1.3
slug: apigen
tags:
- Code
- Documentation
- Generation
- Open Source
- PHP
use_cases:
- description: Generate comprehensive API reference documentation for PHP libraries and packages.
  name: PHP Library Documentation
- description: Automate API documentation generation as part of continuous integration workflows.
  name: CI/CD Documentation Pipeline
- description: Create and maintain documentation for open source PHP projects.
  name: Open Source Project Docs
website: https://apigen.com
---
