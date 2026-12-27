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
api_count: 6
apis:
- description: The core specification for the Parquet columnar storage format.
  name: Apache Parquet Format Specification
  slug: format-specification
- description: Python library for reading and writing Parquet files, distributed as part of Apache Arrow.
  name: PyArrow Parquet Python API
  slug: pyarrow
- description: Java implementation for reading and writing Parquet files.
  name: Parquet Java API
  slug: java
- description: C++ implementation as part of Apache Arrow.
  name: Parquet C++ API
  slug: cpp
- description: R package for reading and writing Parquet files via Apache Arrow.
  name: Parquet R API
  slug: r
- description: Alternative Python implementation for Parquet files.
  name: FastParquet Python API
  slug: fastparquet
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/parquet/plans/parquet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parquet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parquet/rate-limits/parquet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parquet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parquet/finops/parquet-finops.yml
  title: ''
  type: FinOps
  url: finops/parquet-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/parquet-format/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/parquet-format/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/parquet-format/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/parquet/security/parquet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parquet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parquet/security/parquet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parquet-domain-security.yml
- group: other
  title: ''
  type: Mailing Lists
  url: https://parquet.apache.org/community/
- group: operate
  title: ''
  type: Issue Tracker
  url: https://issues.apache.org/jira/projects/PARQUET
- group: company
  title: ''
  type: Blog
  url: https://parquet.apache.org/blog/
- group: commercial
  title: ''
  type: License
  url: https://github.com/apache/parquet-format/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/parquet/terms/parquet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parquet-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/parquet/data-license/parquet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parquet-data-license.yml
created: '2024-01-01'
description: APIs and tools for working with Apache Parquet, the open source columnar storage format for efficient analytics workloads. This index covers the format specification along with the major language implementations.
finops:
- has_sources: false
  method: generated
  name: Apache Parquet Finops
  primary_unit: request
  service_category: API
  slug: parquet-finops
  template: true
image: https://parquet.apache.org/assets/img/parquet-logo.png
layout: provider
modified: '2026-04-28'
name: Apache Parquet
nav: Providers
network: true
overview: 'Apache Parquet is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Apache, Big Data, Columnar Storage, Data Format, and Parquet.


  Apache Parquet''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Apache Parquet Plans Pricing
  plan_count: 3
  slug: parquet-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Apache Parquet Rate Limits
  slug: parquet-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 18.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 35.7
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parquet/parquet-2026-06-20T191417.png
security:
- kind: domain-security
  name: Apache Parquet Domain Security
  slug: parquet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Parquet Vulnerability Disclosure
  slug: parquet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: parquet
tags:
- Apache
- Big Data
- Columnar Storage
- Data Format
- Parquet
website: https://www.apache.org/
---
