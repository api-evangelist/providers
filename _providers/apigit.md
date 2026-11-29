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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: APIGit Agentic Access
  operation_count: 5
  slug: apigit-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 4
apis:
- baseURL: https://api.apigit.com/v1
  baseurl_source: declared
  description: Manage dynamic mock servers.
  name: APIGit Mocks API
  slug: apigit-mocks-api
- baseURL: https://api.apigit.com/v1
  baseurl_source: declared
  description: Manage API Git repositories.
  name: APIGit Repositories API
  slug: apigit-repositories-api
- baseURL: https://api.apigit.com/v1
  baseurl_source: declared
  description: Manage API tests.
  name: APIGit Tests API
  slug: apigit-tests-api
- baseURL: https://api.apigit.com/v1
  baseurl_source: declared
  description: Manage API definitions and designs.
  name: APIGit APIs API
  slug: apigit-apis-api
artifact_total: 38
collections:
- collection_type: open
  name: APIGit APIs API
  slug: open-apigit-apis-api
- collection_type: open
  name: APIGit APIs Mocks API
  slug: open-apigit-mocks-api
- collection_type: open
  name: APIGit APIs Repositories API
  slug: open-apigit-repositories-api
- collection_type: open
  name: APIGit APIs Tests API
  slug: open-apigit-tests-api
common:
- group: commercial
  href: https://artifacts.apis.io/apigit/plans/apigit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apigit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apigit/rate-limits/apigit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apigit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apigit/finops/apigit-finops.yml
  title: ''
  type: FinOps
  url: finops/apigit-finops.yml
- group: agent
  href: https://artifacts.apis.io/apigit/agentic-access/apigit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apigit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apigit/security/apigit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apigit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apigit/authentication/apigit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apigit-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apigit
- group: company
  title: ''
  type: Website
  url: https://apigit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apigit.com/doc
- group: commercial
  title: ''
  type: Pricing
  url: https://apigit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://apigit.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apigitlabs
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@apigit
created: '2025-01-08'
description: APIGit is a Git-native platform for full lifecycle API development that combines version control, API design, documentation generation, governance, testing, and dynamic mock servers in a single integrated environment. Teams can build, publish, share, and secure APIs through Git-based workflows.
examples:
- key_count: 4
  name: APIGit Mock Server Example
  slug: apigit-mock-server-example
- key_count: 4
  name: APIGit Repository Example
  slug: apigit-repository-example
features:
- description: Version-controlled API repositories with Git-native workflows for teams.
  name: Native Git Repository
- description: Visual OpenAPI designer for designing APIs without writing YAML manually.
  name: API Design
- description: Automatic documentation generation and publishing with custom domains.
  name: API Documentation
- description: Policy management and compliance controls for API standards enforcement.
  name: API Governance
- description: Built-in automated API testing with test case management.
  name: API Testing
- description: Zero-configuration dynamic mock servers generated from API definitions.
  name: Dynamic Mock Server
finops:
- has_sources: false
  method: generated
  name: APIGit Finops
  primary_unit: request
  service_category: API
  slug: apigit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apigit.png
integrations:
- description: Native OpenAPI specification support for API design and documentation.
  name: OpenAPI
- description: Native Git version control for all API definitions and changes.
  name: Git
json_schemas:
- name: MockServer
  property_count: 4
  slug: apigit-mock-server
- name: Repository
  property_count: 4
  slug: apigit-repository
- name: TestList
  property_count: 2
  slug: apigit-test-list
json_structures:
- name: APIGit Mock Server Structure
  property_count: 4
  slug: apigit-mock-server-structure
- name: APIGit Repository Structure
  property_count: 4
  slug: apigit-repository-structure
jsonld:
- class_count: 4
  name: Apigit Context
  property_count: 3
  slug: apigit-context
layout: provider
modified: '2026-05-19'
name: APIGit
nav: Providers
network: true
overview: 'APIGit is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Mocks API, Repositories API, Tests API, and 1 more. Tagged areas include API Design, API Lifecycle, Developer Tools, Documentation, and Version Control.


  The APIGit catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  APIGit''s developer surface includes authentication, documentation, pricing, engineering blog, YouTube channel, and 8 more developer resources.'
plans:
- name: APIGit Plans Pricing
  plan_count: 3
  slug: apigit-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: APIGit Rate Limits
  slug: apigit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: APIGit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apigit-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: APIGit API Rules
  rule_count: 15
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 11
  slug: apigit-spectral-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.9
    catalog_earned_first_party: 0.0
    catalog_gap: 54.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 24.6
    developer_ergonomics: 23.8
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apigit/apigit-2026-06-20T172238.png
security:
- kind: authentication
  name: APIGit Authentication
  slug: apigit-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: APIGit Domain Security
  slug: apigit-domain-security
  summary_line: TLSv1.3 · HSTS
slug: apigit
solutions:
- description: 1 API repository, mock server, and document publication with up to 1,000 mock calls/month.
  name: Free Plan
- description: $8/user/month with 5 seats, 5 organizations, and 2,000 mock calls/month/seat.
  name: Team Plan
- description: $18/user/month with 20 organizations, custom domains, SSO, webhooks, and 4,000 mock calls/month/seat.
  name: Enterprise Plan
tags:
- API Design
- API Lifecycle
- Developer Tools
- Documentation
- Version Control
- Governance
- Mocking
- Platform
- Testing
use_cases:
- description: Design APIs visually before implementation using Git-tracked OpenAPI definitions.
  name: Design-First API Development
- description: Enable frontend teams to develop against mock servers while backends are being built.
  name: Parallel Frontend-Backend Development
- description: Enforce API standards and policies across teams with built-in governance tools.
  name: Team API Governance
website: https://apigit.com/
---
