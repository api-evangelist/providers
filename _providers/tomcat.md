---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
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
    agentic_access: derived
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
    openapi_examples: partial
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
- acting_count: 1
  human_in_the_loop: 0
  name: Apache Tomcat Agentic Access
  operation_count: 21
  slug: tomcat-agentic-access
  summary_line: 21 operations · 1 acting
api_count: 1
apis:
- description: The Apache Tomcat JMX Proxy Servlet provides HTTP-based access to JMX MBeans for querying, getting, setting, and invoking operations on server management beans. Useful for server diagnostics, performa
  name: Apache Tomcat JMX Proxy API
  slug: tomcat-jmx-proxy-api
- baseURL: http://localhost:8080/manager
  baseurl_source: declared
  description: Web application deployment and lifecycle management
  name: Apache Tomcat Applications API
  slug: tomcat-applications-api
- baseURL: http://localhost:8080/manager
  baseurl_source: declared
  description: Server configuration management
  name: Apache Tomcat Configuration API
  slug: tomcat-configuration-api
- baseURL: http://localhost:8080/manager
  baseurl_source: declared
  description: Server diagnostics and thread management
  name: Apache Tomcat Diagnostics API
  slug: tomcat-diagnostics-api
- baseURL: http://localhost:8080/manager
  baseurl_source: declared
  description: JMX proxy operations for MBean access
  name: Apache Tomcat JMX API
  slug: tomcat-jmx-api
- baseURL: http://localhost:8080/manager
  baseurl_source: declared
  description: Session management and statistics
  name: Apache Tomcat Sessions API
  slug: tomcat-sessions-api
- baseURL: http://localhost:8080/manager
  baseurl_source: declared
  description: SSL/TLS certificate and cipher management
  name: Apache Tomcat SSL API
  slug: tomcat-ssl-api
- baseURL: http://localhost:8080/manager
  baseurl_source: declared
  description: Server status and metrics
  name: Apache Tomcat Status API
  slug: tomcat-status-api
artifact_total: 28
collections:
- collection_type: open
  name: Apache Tomcat Manager Applications API
  slug: open-tomcat-applications-api
- collection_type: open
  name: Apache Tomcat Manager Applications Configuration API
  slug: open-tomcat-configuration-api
- collection_type: open
  name: Apache Tomcat Manager Applications Diagnostics API
  slug: open-tomcat-diagnostics-api
- collection_type: open
  name: Apache Tomcat Manager Applications JMX API
  slug: open-tomcat-jmx-api
- collection_type: open
  name: Apache Tomcat Manager API
  slug: open-tomcat-manager
- collection_type: open
  name: Apache Tomcat Manager Applications Sessions API
  slug: open-tomcat-sessions-api
- collection_type: open
  name: Apache Tomcat Manager Applications SSL API
  slug: open-tomcat-ssl-api
- collection_type: open
  name: Apache Tomcat Manager Applications Status API
  slug: open-tomcat-status-api
common:
- group: commercial
  href: https://artifacts.apis.io/tomcat/plans/tomcat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tomcat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tomcat/rate-limits/tomcat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tomcat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tomcat/finops/tomcat-finops.yml
  title: ''
  type: FinOps
  url: finops/tomcat-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/tomcat/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/tomcat/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/tomcat/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/tomcat/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/tomcat/agentic-access/tomcat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tomcat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tomcat/security/tomcat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tomcat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tomcat/security/tomcat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomcat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tomcat/authentication/tomcat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tomcat-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tomcat.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://tomcat.apache.org/tomcat-10.1-doc/
- group: docs
  title: ''
  type: Manager API Documentation
  url: https://tomcat.apache.org/tomcat-10.1-doc/manager-howto.html
- group: other
  title: ''
  type: Downloads
  url: https://tomcat.apache.org/download-10.cgi
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/tomcat
- group: other
  title: ''
  type: Apache Software Foundation
  url: https://www.apache.org/
- group: other
  title: ''
  type: Mailing Lists
  url: https://tomcat.apache.org/lists.html
- group: auth
  title: ''
  type: Security
  url: https://tomcat.apache.org/security.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://tomcat.apache.org/tomcat-10.1-doc/changelog.html
created: '2025-01-01'
description: Apache Tomcat is an open-source implementation of the Jakarta Servlet, Jakarta Server Pages, and other Jakarta EE technologies, providing a pure Java HTTP web server environment for running Java code. The Tomcat Manager application exposes an HTTP API for deploying, managing, and monitoring web applications. The JMX Proxy Servlet provides programmatic access to JMX MBeans for server diagnostics and configuration. Governed by the Apache Software Foundation.
examples:
- key_count: 2
  name: Apache Tomcat Deploy Application Example
  slug: tomcat-deploy-application-example
- key_count: 2
  name: Apache Tomcat List Applications Example
  slug: tomcat-list-applications-example
finops:
- has_sources: false
  method: generated
  name: Apache Tomcat Finops
  primary_unit: request
  service_category: API
  slug: tomcat-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tomcat.png
json_structures:
- name: Apache Tomcat Application Structure
  property_count: 0
  slug: tomcat-application-structure
jsonld:
- class_count: 9
  name: Tomcat Context
  property_count: 1
  slug: tomcat-context
layout: provider
modified: '2026-05-19'
name: Apache Tomcat
nav: Providers
network: true
overview: 'Apache Tomcat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Applications API, Configuration API, Diagnostics API, and 5 more. Tagged areas include Application Server, Java, Servlet Container, Web Server, and Open Source.


  The Apache Tomcat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apache Tomcat''s developer surface includes authentication, documentation, changelog, and 18 more developer resources.'
plans:
- name: Apache Tomcat Plans Pricing
  plan_count: 3
  slug: tomcat-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Apache Tomcat Rate Limits
  slug: tomcat-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Apache Tomcat API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: tomcat-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: base
      contribution: 4.18
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 56.4
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tomcat/tomcat-2026-06-20T195439.png
security:
- kind: authentication
  name: Apache Tomcat Authentication
  slug: tomcat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache Tomcat Domain Security
  slug: tomcat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Tomcat Vulnerability Disclosure
  slug: tomcat-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tomcat
tags:
- Application Server
- Java
- Servlet Container
- Web Server
- Open Source
- Apache
website: https://tomcat.apache.org/
---
