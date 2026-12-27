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
- description: The logging facade providing a feature-rich Java interface for application logging. Applications code against this stable API while delegating to a backing implementation such as Log4j Core.
  name: Log4j API
  slug: log4j-api
- description: The reference implementation of the Log4j API providing appenders, layouts, filters, lookups and configuration that route log events to consoles, files, databases, network endpoints and more.
  name: Log4j Core
  slug: log4j-core
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/log4j/plans/log4j-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/log4j-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/log4j/rate-limits/log4j-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/log4j-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/log4j/finops/log4j-finops.yml
  title: ''
  type: FinOps
  url: finops/log4j-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/logging-log4j2/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/logging-log4j2/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: auth
  href: https://artifacts.apis.io/log4j/security/log4j-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/log4j-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/log4j/security/log4j-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/log4j-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logging.apache.org/log4j/2.x/
- group: docs
  title: ''
  type: Documentation
  url: https://logging.apache.org/log4j/2.x/manual/
- group: start
  title: ''
  type: GettingStarted
  url: https://logging.apache.org/log4j/2.x/manual/getting-started.html
- group: auth
  title: ''
  type: Security
  url: https://logging.apache.org/security.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://logging.apache.org/log4j/2.x/release-notes.html
- group: other
  title: ''
  type: Performance
  url: https://logging.apache.org/log4j/2.x/performance.html
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/apache/logging-log4j2
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
created: '2024-01-15'
description: Apache Log4j is a versatile, industrial-grade Java logging framework composed of an API, its implementation, and components to assist deployment for various use cases. It is part of the Apache Logging Services project. Log4j is a Java library distributed as Maven artifacts and is consumed via its Java API rather than over the network; no public HTTP/REST surface is published.
finops:
- has_sources: false
  method: generated
  name: Apache Log4j Finops
  primary_unit: request
  service_category: API
  slug: log4j-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/log4j.png
layout: provider
modified: '2026-04-28'
name: Apache Log4j
nav: Providers
network: true
overview: 'Apache Log4j is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Debugging, Java, Library, and Logging.


  Apache Log4j''s developer surface includes documentation, getting-started guide, release notes, and 13 more developer resources.'
plans:
- name: Apache Log4j Plans Pricing
  plan_count: 3
  slug: log4j-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Apache Log4j Rate Limits
  slug: log4j-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 18.4
      score: 15.6
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.79
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/log4j/log4j-2026-06-20T184648.png
security:
- kind: domain-security
  name: Apache Log4j Domain Security
  slug: log4j-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Log4j Vulnerability Disclosure
  slug: log4j-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: log4j
tags:
- Apache
- Debugging
- Java
- Library
- Logging
- Monitoring
- Open Source
website: https://logging.apache.org/log4j/2.x/
---
