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
api_count: 1
apis:
- description: The Tapestry Component API provides Java annotations and interfaces for building reusable web components. Components are defined by a Java class and an HTML template file. The API includes @Component,
  name: Apache Tapestry Component API
  slug: apache-tapestry-component-api
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/apache-tapestry/plans/apache-tapestry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-tapestry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-tapestry/rate-limits/apache-tapestry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-tapestry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tapestry/finops/apache-tapestry-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-tapestry-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/tapestry-5/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/tapestry-5/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-tapestry/security/apache-tapestry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-tapestry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-tapestry/security/apache-tapestry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-tapestry-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/tapestry-5
- group: docs
  title: ''
  type: Documentation
  url: https://tapestry.apache.org/documentation.html
- group: start
  title: ''
  type: Portal
  url: https://tapestry.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://tapestry.apache.org/getting-started.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/tapestry-5/releases
- group: operate
  title: ''
  type: Support
  url: https://tapestry.apache.org/community.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
created: '2026-03-16'
description: Apache Tapestry is a component-oriented framework for creating highly scalable web applications in Java. It provides a component-based development model with live class reloading, built-in Ajax support, type-safe URL generation, strong convention-over-configuration principles, and deep IDE integration. Tapestry applications are highly testable and work well with dependency injection via Tapestry IoC. It is maintained by the Apache Software Foundation.
features:
- description: Hot class reloading during development without server restart for faster iteration.
  name: Live Class Reloading
- description: Pure component-based development with isolated component state and event handling.
  name: Component Model
- description: Built-in inversion of control container with service binding and decoration.
  name: Tapestry IoC
- description: Built-in Zone components for partial page updates and Ajax event handling.
  name: Ajax Support
- description: Type-safe URL generation with automatic parameter encoding and SEO-friendly URLs.
  name: Type-Safe URLs
- description: Automatic asset minification, versioning, and CDN support for JavaScript and CSS.
  name: Asset Pipeline
finops:
- has_sources: false
  method: generated
  name: Apache Tapestry Finops
  primary_unit: request
  service_category: API
  slug: apache-tapestry-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-tapestry.png
integrations:
- description: Spring IoC integration for service injection into Tapestry pages and components.
  name: Spring Framework
- description: Hibernate ORM integration for database access from Tapestry pages.
  name: Hibernate
- description: JPA integration module for entity management in Tapestry applications.
  name: JPA
layout: provider
modified: '2026-04-19'
name: Apache Tapestry
nav: Providers
network: true
overview: 'Apache Tapestry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Component-Based, Java, Web Applications, Web Framework, and Open Source.


  Apache Tapestry''s developer surface includes documentation, developer portal, getting-started guide, release notes, support, and 11 more developer resources.'
plans:
- name: Apache Tapestry Plans Pricing
  plan_count: 3
  slug: apache-tapestry-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Apache Tapestry Rate Limits
  slug: apache-tapestry-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 2.83
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 21.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-tapestry/apache-tapestry-2026-06-20T172151.png
security:
- kind: domain-security
  name: Apache Tapestry Domain Security
  slug: apache-tapestry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Tapestry Vulnerability Disclosure
  slug: apache-tapestry-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-tapestry
tags:
- Component-Based
- Java
- Web Applications
- Web Framework
- Open Source
- AJAX
use_cases:
- description: Large-scale enterprise applications with reusable component libraries.
  name: Enterprise Java Web Applications
- description: Complex data entry applications with server-side validation and type coercion.
  name: Form-Heavy Applications
- description: Ajax-driven UIs with partial page updates via Tapestry Zone components.
  name: Single-Page Application Backends
website: https://www.apache.org/
---
