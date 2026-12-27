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
    openapi_examples: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The next generation of JUnit for Java 8 and beyond, providing an expressive API for writing tests and extensions.
  name: JUnit 5 Jupiter
  slug: junit5
- description: The legacy version of JUnit still widely used in Java projects.
  name: JUnit 4 Vintage
  slug: junit4
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/junit/plans/junit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/junit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/junit/rate-limits/junit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/junit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/junit/finops/junit-finops.yml
  title: ''
  type: FinOps
  url: finops/junit-finops.yml
- group: auth
  href: https://artifacts.apis.io/junit/security/junit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/junit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://junit.org/junit5/
- group: docs
  title: ''
  type: Documentation
  url: https://junit.org/junit5/docs/current/user-guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/junit-team
- group: commercial
  title: ''
  type: License
  url: https://github.com/junit-team/junit5/blob/main/LICENSE.md
- group: design
  href: https://artifacts.apis.io/junit/json-ld/junit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/junit-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/junit/terms/junit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/junit-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/junit/data-license/junit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/junit-data-license.yml
created: '2024-01-01'
description: 'JUnit is a programmer-friendly testing framework for Java and the JVM. JUnit 5 is the next generation of JUnit, composed of three modules: JUnit Platform, JUnit Jupiter, and JUnit Vintage.'
finops:
- has_sources: false
  method: generated
  name: JUnit Finops
  primary_unit: request
  service_category: API
  slug: junit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/junit.png
json_schemas:
- name: JUnit Test Report
  property_count: 1
  slug: junit-report
jsonld:
- class_count: 13
  name: Junit Context
  property_count: 0
  slug: junit-context
layout: provider
modified: '2026-04-28'
name: JUnit
nav: Providers
network: true
overview: 'JUnit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Java, TDD, Test Automation, Testing, and Unit Testing.


  The JUnit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JUnit''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: JUnit Plans Pricing
  plan_count: 3
  slug: junit-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: JUnit Rate Limits
  slug: junit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: JUnit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: junit-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.7
    catalog_earned_first_party: 0.0
    catalog_gap: 65.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 21.3
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 26.2
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/junit/junit-2026-06-20T183830.png
security:
- kind: domain-security
  name: JUnit Domain Security
  slug: junit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: junit
tags:
- Java
- TDD
- Test Automation
- Testing
- Unit Testing
website: https://junit.org/junit5/
---
