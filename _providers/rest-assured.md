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
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: REST Assured is a Java DSL library for testing and validating RESTful APIs using a fluent, BDD-style syntax with given-when-then patterns. It supports HTTP methods, JSON/XML validation, authentication
  name: REST Assured
  slug: rest-assured
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/rest-assured/plans/rest-assured-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rest-assured-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rest-assured/rate-limits/rest-assured-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rest-assured-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rest-assured/finops/rest-assured-finops.yml
  title: ''
  type: FinOps
  url: finops/rest-assured-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rest-assured/rest-assured/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/rest-assured/rest-assured/blob/master/SECURITY.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/rest-assured/rest-assured/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/rest-assured/security/rest-assured-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rest-assured-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rest-assured.io
- group: docs
  title: ''
  type: Documentation
  url: https://rest-assured.io/#docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rest-assured
- group: operate
  title: ''
  type: Support
  url: http://groups.google.com/group/rest-assured
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rest-assured/refs/heads/main/vocabulary/rest-assured-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rest-assured/refs/heads/main/json-ld/rest-assured-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/rest-assured/terms/rest-assured-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rest-assured-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/rest-assured/data-license/rest-assured-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rest-assured-data-license.yml
created: '2026-03-25'
description: REST Assured is a Java library for simplifying the testing and validation of RESTful APIs. It provides a fluent domain-specific language (DSL) built on the given-when-then BDD pattern, making it easy to write readable and maintainable API tests. REST Assured supports HTTP methods GET, POST, PUT, DELETE, OPTIONS, PATCH, and HEAD, along with JSON and XML response validation, JSONPath and XmlPath parsing, multiple authentication schemes, Spring MockMvc integration, and full request/response logging. Version 6.0.0 requires Java 17+ and integrates with Groovy 5, Spring 7, and Jackson 3. The library is distributed via Maven Central under the io.rest-assured group ID and is used by tens of thousands of development teams for API automation testing.
examples:
- key_count: 7
  name: REST Assured Get User Example
  slug: rest-assured-get-user-example
- key_count: 7
  name: REST Assured Post User Example
  slug: rest-assured-post-user-example
finops:
- has_sources: false
  method: generated
  name: REST Assured Finops
  primary_unit: request
  service_category: API
  slug: rest-assured-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rest-assured.png
json_schemas:
- name: REST Assured Request Specification
  property_count: 12
  slug: rest-assured-request
- name: REST Assured Response Specification
  property_count: 6
  slug: rest-assured-response
json_structures:
- name: REST Assured Request Structure
  property_count: 0
  slug: rest-assured-request-structure
jsonld:
- class_count: 9
  name: Rest Assured Context
  property_count: 16
  slug: rest-assured-context
layout: provider
modified: '2026-05-02'
name: REST Assured
nav: Providers
network: true
overview: 'REST Assured is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Functional Testing, Testing, Java, API Testing, and Automation.


  The REST Assured catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  REST Assured''s developer surface includes documentation, support, and 13 more developer resources.'
plans:
- name: REST Assured Plans Pricing
  plan_count: 3
  slug: rest-assured-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: REST Assured Rate Limits
  slug: rest-assured-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: REST Assured — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rest-assured-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 0.52
      facet: open_source
      score: 35.0
      weight: 0.1
    base: 29.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 39.5
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 35.0
  previous_composite: 29.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rest-assured/rest-assured-2026-06-20T192958.png
security:
- kind: domain-security
  name: REST Assured Domain Security
  slug: rest-assured-domain-security
  summary_line: TLSv1.3
slug: rest-assured
tags:
- Functional Testing
- Testing
- Java
- API Testing
- Automation
- Developer Tools
website: https://rest-assured.io
---
