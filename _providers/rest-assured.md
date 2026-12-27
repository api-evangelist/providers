---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST Assured is a Java DSL library for testing and validating RESTful APIs using a fluent, BDD-style syntax with given-when-then patterns. It supports HTTP methods, JSON/XML validation, authentication
  name: REST Assured
  slug: rest-assured
- description: REST Assured API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: REST Assured API
  slug: rest-assured-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/rest-assured/rules/rest-assured-rules.yml
  title: ''
  type: Spectral
  url: rules/rest-assured-rules.yml
- group: design
  href: https://artifacts.apis.io/rest-assured/rules/rest-assured-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rest-assured-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rest-assured/json-ld/rest-assured-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rest-assured-context.jsonld
- group: design
  href: https://artifacts.apis.io/rest-assured/vocabulary/rest-assured-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rest-assured-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rest-assured/data-model/rest-assured-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rest-assured-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rest-assured/authentication/rest-assured-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rest-assured-authentication.yml
- group: design
  href: https://artifacts.apis.io/rest-assured/conformance/rest-assured-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rest-assured-conformance.yml
- group: other
  href: https://artifacts.apis.io/rest-assured/hosts/rest-assured-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rest-assured-hosts.yml
- group: other
  href: https://artifacts.apis.io/rest-assured/vendors/rest-assured-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rest-assured-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://rest-assured.io/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://rest-assured.io/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://rest-assured.io/docs/getting-started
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
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://rest-assured.io
  reason: no-machine-readable-spec
  state: unreadable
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
- name: GetLotto5Response
  property_count: 6
  slug: rest-assured-get-lotto5-response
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
overview: 'REST Assured is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Functional Testing, Testing, Java, API Testing, and Automation.


  The REST Assured catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  REST Assured''s developer surface includes authentication, changelog, getting-started guide, documentation, support, and 20 more developer resources.'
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
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: REST Assured API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: rest-assured-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: base
      contribution: 0.41
      facet: open_source
      score: 35.0
      weight: 0.1
    base: 30.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 30.0
    developer_ergonomics: 32.6
    discoverability: 58.9
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 35.0
  previous_composite: 29.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rest-assured/rest-assured-2026-06-20T192958.png
security:
- kind: authentication
  name: REST Assured Authentication
  slug: rest-assured-authentication
  summary_line: 5 schemes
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
