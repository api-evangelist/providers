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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Apache JMeter Agentic Access
  operation_count: 4
  slug: apache-jmeter-agentic-access
  summary_line: 4 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: JMeter command-line interface for running load tests in non-GUI mode for CI/CD integration, including options for test plan execution, result reporting, and distributed testing.
  name: Apache JMeter CLI
  slug: cli
- baseURL: http://localhost:4445
  baseurl_source: spec
  description: Test results access
  name: Apache JMeter Results API
  slug: apache-jmeter-results-api
- baseURL: http://localhost:4445
  baseurl_source: spec
  description: Test status and monitoring
  name: Apache JMeter Status API
  slug: apache-jmeter-status-api
- baseURL: http://localhost:4445
  baseurl_source: spec
  description: Test execution management
  name: Apache JMeter Tests API
  slug: apache-jmeter-tests-api
artifact_total: 43
collections:
- collection_type: open
  name: Apache JMeter REST Results API
  slug: open-apache-jmeter-results-api
- collection_type: open
  name: Apache JMeter REST Results Status API
  slug: open-apache-jmeter-status-api
- collection_type: open
  name: Apache JMeter REST Results Tests API
  slug: open-apache-jmeter-tests-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-jmeter/plans/apache-jmeter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-jmeter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-jmeter/rate-limits/apache-jmeter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-jmeter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-jmeter/finops/apache-jmeter-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-jmeter-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/jmeter/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/jmeter/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/jmeter/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/jmeter/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/jmeter/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/jmeter/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-jmeter/agentic-access/apache-jmeter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-jmeter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-jmeter/security/apache-jmeter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-jmeter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-jmeter/security/apache-jmeter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-jmeter-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/jmeter
- group: docs
  title: ''
  type: Documentation
  url: https://jmeter.apache.org/usermanual/
- group: start
  title: ''
  type: GettingStarted
  url: https://jmeter.apache.org/usermanual/get-started.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: company
  title: ''
  type: Blog
  url: https://blogs.apache.org/jmeter/
- group: design
  title: ''
  type: Versioning
  url: https://jmeter.apache.org/changes.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://jmeter.apache.org/changes.html
- group: design
  href: https://artifacts.apis.io/apache-jmeter/rules/apache-jmeter-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-jmeter-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-jmeter/vocabulary/apache-jmeter-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-jmeter-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-jmeter/terms/apache-jmeter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-jmeter-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-jmeter/data-license/apache-jmeter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-jmeter-data-license.yml
created: '2026-03-16'
description: Apache JMeter is an open-source Java application designed for load testing functional behavior and measuring performance. It supports web applications, REST APIs, databases, LDAP, FTP, and other protocols. Licensed under Apache 2.0 and governed by the Apache Software Foundation.
examples:
- key_count: 8
  name: Rest Api Test Results Example
  slug: rest-api-test-results-example
- key_count: 2
  name: Rest Api Test Run Request Example
  slug: rest-api-test-run-request-example
- key_count: 3
  name: Rest Api Test Run Response Example
  slug: rest-api-test-run-response-example
- key_count: 6
  name: Rest Api Test Status Example
  slug: rest-api-test-status-example
features:
- description: Test web applications and REST APIs with configurable thread groups and ramp-up.
  name: HTTP Load Testing
- description: Support for HTTP, HTTPS, FTP, JDBC, LDAP, SMTP, TCP, and JMS.
  name: Protocol Support
- description: Distributed load generation using JMeter remote testing architecture.
  name: Distributed Testing
- description: Built-in listeners and HTML dashboard reporting for test results.
  name: Rich Reporting
- description: Extensive plugin marketplace for additional samplers, listeners, and functions.
  name: Plugin Ecosystem
- description: Non-GUI mode and REST API for integration with Jenkins, GitHub Actions, and more.
  name: CI/CD Integration
- description: Response assertion engine for functional validation during load tests.
  name: Assertions
finops:
- has_sources: false
  method: generated
  name: Apache JMeter Finops
  primary_unit: request
  service_category: API
  slug: apache-jmeter-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-jmeter.png
integrations:
- description: JMeter Performance Plugin for integrating load tests in Jenkins pipelines.
  name: Jenkins
- description: Run JMeter tests via CLI in GitHub Actions workflows.
  name: GitHub Actions
- description: Stream JMeter results to InfluxDB for real-time Grafana dashboards.
  name: Grafana and InfluxDB
- description: JMeter Maven Plugin for running tests as part of Maven builds.
  name: Maven
json_schemas:
- name: TestResults
  property_count: 8
  slug: rest-api-test-results
- name: TestRunRequest
  property_count: 2
  slug: rest-api-test-run-request
- name: TestRunResponse
  property_count: 3
  slug: rest-api-test-run-response
- name: TestStatus
  property_count: 6
  slug: rest-api-test-status
json_structures:
- name: Rest Api Test Results Structure
  property_count: 8
  slug: rest-api-test-results-structure
- name: Rest Api Test Run Request Structure
  property_count: 2
  slug: rest-api-test-run-request-structure
- name: Rest Api Test Run Response Structure
  property_count: 3
  slug: rest-api-test-run-response-structure
- name: Rest Api Test Status Structure
  property_count: 6
  slug: rest-api-test-status-structure
jsonld:
- class_count: 4
  name: Apache Jmeter Rest Api Context
  property_count: 15
  slug: apache-jmeter-rest-api-context
layout: provider
modified: '2026-05-19'
name: Apache JMeter
nav: Providers
network: true
overview: 'Apache JMeter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Results API, Status API, Tests API, and 1 more. Tagged areas include API Testing, Java, Load Testing, Open Source, and Performance Testing.


  The Apache JMeter catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache JMeter''s developer surface includes documentation, getting-started guide, engineering blog, release notes, and 21 more developer resources.'
plans:
- name: Apache JMeter Plans Pricing
  plan_count: 3
  slug: apache-jmeter-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Apache JMeter Rate Limits
  slug: apache-jmeter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache JMeter — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-jmeter-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Apache JMeter API Rules
  rule_count: 15
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 4
  slug: apache-jmeter-spectral-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: base
      contribution: 6.54
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 50.1
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-jmeter/apache-jmeter-2026-06-20T172112.png
security:
- kind: domain-security
  name: Apache JMeter Domain Security
  slug: apache-jmeter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache JMeter Vulnerability Disclosure
  slug: apache-jmeter-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-jmeter
tags:
- API Testing
- Java
- Load Testing
- Open Source
- Performance Testing
- Stress Testing
use_cases:
- description: Measure REST API response times and throughput under load.
  name: API Performance Testing
- description: Simulate concurrent users on web applications to find performance bottlenecks.
  name: Web Application Load Testing
- description: Integrate performance testing into CI/CD pipelines with automated pass/fail criteria.
  name: CI/CD Performance Gates
- description: Determine system breaking points through progressive load increase.
  name: Stress Testing
website: https://www.apache.org/
---
