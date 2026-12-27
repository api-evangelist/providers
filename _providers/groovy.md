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
- description: The core Groovy language API documentation including all built-in classes, methods, and language features.
  name: Groovy Core API
  slug: groovy-core-api
- description: Interactive Groovy shell and scripting console for testing and development.
  name: Groovy Console
  slug: groovy-console
- description: Embedded dependency management system for Groovy scripts.
  name: Groovy Grape
  slug: groovy-grape
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/groovy/plans/groovy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groovy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/groovy/rate-limits/groovy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groovy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/groovy/finops/groovy-finops.yml
  title: ''
  type: FinOps
  url: finops/groovy-finops.yml
- group: auth
  href: https://artifacts.apis.io/groovy/security/groovy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groovy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-groovy
- group: company
  title: ''
  type: Website
  url: https://groovy-lang.org/
- group: other
  title: ''
  type: Download
  url: https://groovy.apache.org/download.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/groovy
- group: start
  title: ''
  type: GettingStarted
  url: https://groovy-lang.org/learn.html
- group: operate
  title: ''
  type: Community
  url: https://groovy-lang.org/mailing-lists.html
- group: company
  title: ''
  type: Blog
  url: https://groovy-lang.org/blog.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
created: '2024'
description: Apache Groovy is a powerful, optionally typed and dynamic language, with static-typing and static compilation capabilities, for the Java platform aimed at improving developer productivity thanks to a concise, familiar and easy to learn syntax. It integrates smoothly with any Java program, and immediately delivers powerful features to your application.
finops:
- has_sources: false
  method: generated
  name: Apache Groovy Finops
  primary_unit: request
  service_category: API
  slug: groovy-finops
  template: true
image: https://groovy-lang.org/img/groovy-logo.svg
layout: provider
modified: '2026-04-28'
name: Apache Groovy
nav: Providers
network: true
overview: 'Apache Groovy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Dynamic Language, JVM, Programming Language, and Scripting.


  Apache Groovy''s developer surface includes getting-started guide, engineering blog, and 10 more developer resources.'
plans:
- name: Apache Groovy Plans Pricing
  plan_count: 3
  slug: groovy-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Apache Groovy Rate Limits
  slug: groovy-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 17.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groovy/groovy-2026-06-20T182413.png
security:
- kind: domain-security
  name: Apache Groovy Domain Security
  slug: groovy-domain-security
  summary_line: TLSv1.3
slug: groovy
tags:
- Apache
- Dynamic Language
- JVM
- Programming Language
- Scripting
website: https://groovy-lang.org/
---
