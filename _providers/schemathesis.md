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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Schemathesis is a property-based API testing tool that automatically generates test cases from OpenAPI and GraphQL schemas to find bugs and spec violations. It detects server crashes, schema violation
  name: Schemathesis
  slug: schemathesis
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/schemathesis/plans/schemathesis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schemathesis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/schemathesis/rate-limits/schemathesis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schemathesis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/schemathesis/finops/schemathesis-finops.yml
  title: ''
  type: FinOps
  url: finops/schemathesis-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/schemathesis/schemathesis/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/schemathesis/schemathesis/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/schemathesis/schemathesis/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/schemathesis/schemathesis/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/schemathesis/schemathesis/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/schemathesis/security/schemathesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schemathesis-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/schemathesis-io
- group: company
  title: ''
  type: Website
  url: https://schemathesis.io
- group: docs
  title: ''
  type: Documentation
  url: https://schemathesis.readthedocs.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/schemathesis
- group: build
  title: ''
  type: PyPI Package
  url: https://pypi.org/project/schemathesis/
- group: other
  title: ''
  type: Docker Image
  url: https://hub.docker.com/r/schemathesis/schemathesis
- group: company
  title: ''
  type: Blog
  url: https://schemathesis.io/blog
- group: other
  title: ''
  type: Research
  url: https://dl.acm.org/doi/10.1145/3510003.3510097
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/schemathesis/refs/heads/main/vocabulary/schemathesis-vocabulary.yml
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/schemathesis/refs/heads/main/examples/schemathesis-cli-test-example.json
- group: commercial
  href: https://artifacts.apis.io/schemathesis/terms/schemathesis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/schemathesis-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/schemathesis/data-license/schemathesis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/schemathesis-data-license.yml
created: '2026-03-25'
description: Schemathesis is a property-based API testing tool that automatically generates test cases from OpenAPI and GraphQL schemas to find bugs and specification violations. It uses the Hypothesis property-based testing framework to generate diverse, edge-case-covering test inputs from schema constraints, detecting server crashes, response schema violations, validation bypasses, and stateful bugs in multi-step workflows. Used by Netflix, SAP, Red Hat, IBM, and JetBrains.
examples:
- key_count: 7
  name: Schemathesis Cli Test Example
  slug: schemathesis-cli-test-example
finops:
- has_sources: false
  method: generated
  name: Schemathesis Finops
  primary_unit: request
  service_category: API
  slug: schemathesis-finops
  template: true
graphqls:
- description: Schemathesis is a property-based API testing tool that automatically generates test cases from OpenAPI and GraphQL schemas to find bugs and spec violations. It detects server crashes, schema violation
  name: Schemathesis GraphQL API
  slug: schemathesis-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/schemathesis.png
json_schemas:
- name: Schemathesis Configuration
  property_count: 14
  slug: schemathesis-config
json_structures:
- name: Schemathesis Config Structure
  property_count: 0
  slug: schemathesis-config-structure
jsonld:
- class_count: 23
  name: Schemathesis Context
  property_count: 2
  slug: schemathesis-context
layout: provider
modified: '2026-05-02'
name: Schemathesis
nav: Providers
network: true
overview: 'Schemathesis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Testing, Contract Testing, Developer Tools, Fuzzing, and OpenAPI.


  The Schemathesis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Schemathesis'' developer surface includes documentation, engineering blog, code examples, and 18 more developer resources.'
plans:
- name: Schemathesis Plans Pricing
  plan_count: 3
  slug: schemathesis-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Schemathesis Rate Limits
  slug: schemathesis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Schemathesis — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: schemathesis-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 6.95
      facet: open_source
      score: 94.8
      weight: 0.1
    base: 25.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.85
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 29.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 94.8
  previous_composite: 31.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/schemathesis/schemathesis-2026-06-20T193520.png
security:
- kind: domain-security
  name: Schemathesis Domain Security
  slug: schemathesis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: schemathesis
tags:
- API Testing
- Contract Testing
- Developer Tools
- Fuzzing
- OpenAPI
- Property-Based Testing
- Schemathesis
website: https://schemathesis.io
---
