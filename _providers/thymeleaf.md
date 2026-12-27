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
api_count: 3
apis:
- description: The core Thymeleaf template engine library providing HTML, XML, TEXT, JavaScript, and CSS template mode processing. Includes the Standard Dialect with th:text, th:each, th:if, th:unless, th:switch, th
  name: Thymeleaf Core
  slug: thymeleaf-core
- description: The Thymeleaf Spring integration module (thymeleaf-spring6) providing deep integration with Spring Framework including the SpringStandardDialect using Spring EL, SpringTemplateEngine auto-configuratio
  name: Thymeleaf Spring Integration
  slug: thymeleaf-spring-integration
- description: 'Additional Thymeleaf dialect extensions including the Java 8 Time dialect for date/time formatting, the Spring Security dialect for security tag support, and community-maintained dialects such as the '
  name: Thymeleaf Extras and Dialects
  slug: thymeleaf-extras
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/thymeleaf/plans/thymeleaf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thymeleaf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thymeleaf/rate-limits/thymeleaf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thymeleaf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thymeleaf/finops/thymeleaf-finops.yml
  title: ''
  type: FinOps
  url: finops/thymeleaf-finops.yml
- group: auth
  href: https://artifacts.apis.io/thymeleaf/security/thymeleaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thymeleaf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thymeleaf.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thymeleaf.org/doc/tutorials/3.1/usingthymeleaf.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thymeleaf
- group: other
  title: ''
  type: Maven
  url: https://mvnrepository.com/artifact/org.thymeleaf/thymeleaf
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/thymeleaf/thymeleaf/issues
- group: other
  title: ''
  type: Spring Boot Starter
  url: https://mvnrepository.com/artifact/org.springframework.boot/spring-boot-starter-thymeleaf
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/thymeleaf/refs/heads/main/json-schema/thymeleaf-template-schema.json
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/thymeleaf/refs/heads/main/json-structure/thymeleaf-template-structure.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/thymeleaf/refs/heads/main/json-ld/thymeleaf-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.thymeleaf.org/ecosystem
created: '2026-03-16'
description: Thymeleaf is a modern server-side Java template engine for both web and standalone environments, capable of processing HTML, XML, JavaScript, CSS, and plain text. Its primary goal is to bring elegant natural templates to development workflows — HTML pages that can be correctly displayed in browsers as static prototypes while also working as dynamic server-side templates. With over 3,000 GitHub stars, Thymeleaf 3.1 offers deep Spring Framework integration via the Spring Standard Dialect using Spring EL, extensive tool support for Eclipse and IntelliJ IDEA, and an extensible dialect system. It is widely used in Spring Boot web applications as the standard server-side rendering solution.
examples:
- key_count: 9
  name: Thymeleaf Spring Boot Example
  slug: thymeleaf-spring-boot-example
finops:
- has_sources: false
  method: generated
  name: Thymeleaf Finops
  primary_unit: request
  service_category: API
  slug: thymeleaf-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thymeleaf.png
json_schemas:
- name: Thymeleaf Template Configuration
  property_count: 2
  slug: thymeleaf-template
json_structures:
- name: Thymeleaf Template Structure
  property_count: 0
  slug: thymeleaf-template-structure
jsonld:
- class_count: 23
  name: Thymeleaf Context
  property_count: 18
  slug: thymeleaf-context
layout: provider
modified: '2026-05-03'
name: Thymeleaf
nav: Providers
network: true
overview: 'Thymeleaf is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include HTML, Java, Open Source, Server-Side Rendering, and Spring.


  The Thymeleaf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Thymeleaf''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Thymeleaf Plans Pricing
  plan_count: 3
  slug: thymeleaf-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Thymeleaf Rate Limits
  slug: thymeleaf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Thymeleaf — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: thymeleaf-jsonschema-spectral-rules
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 20.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 12
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 26.2
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thymeleaf/thymeleaf-2026-06-20T195323.png
security:
- kind: domain-security
  name: Thymeleaf Domain Security
  slug: thymeleaf-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: thymeleaf
tags:
- HTML
- Java
- Open Source
- Server-Side Rendering
- Spring
- Spring Boot
- Template Engine
- Thymeleaf
- Web Development
website: https://www.thymeleaf.org/
---
