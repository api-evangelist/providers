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
  try_now: true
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
    openapi_examples: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Apache Tomcat Agentic Access
  operation_count: 19
  slug: apache-tomcat-agentic-access
  summary_line: 19 operations · 1 acting
api_count: 1
apis:
- description: 'The Tomcat Manager application provides an HTTP text protocol API for deploying, undeploying, starting, stopping, and reloading web applications remotely. Key endpoints include: /manager/text/list (li'
  name: Apache Tomcat Manager API
  slug: apache-tomcat-manager-api
- description: The Tomcat JMX API exposes management and monitoring beans for Connectors, Engines, Hosts, Contexts, Sessions, DataSources, thread pools, and memory via Java Management Extensions. JMX can be accessed
  name: Apache Tomcat JMX API
  slug: apache-tomcat-jmx-api
- baseURL_template: http://{host}:{port}/manager/text
  baseurl_source: spec_template
  description: Manage deployed web applications
  name: Apache Tomcat Applications API
  slug: apache-tomcat-applications-api
- baseURL_template: http://{host}:{port}/manager/text
  baseurl_source: spec_template
  description: Server, JVM, and SSL/TLS information
  name: Apache Tomcat Server API
  slug: apache-tomcat-server-api
- baseURL_template: http://{host}:{port}/manager/text
  baseurl_source: spec_template
  description: Inspect and expire HTTP sessions
  name: Apache Tomcat Sessions API
  slug: apache-tomcat-sessions-api
artifact_total: 33
collections:
- collection_type: open
  name: Apache Tomcat Manager Text applications API
  slug: open-apache-tomcat-applications-api
- collection_type: open
  name: Apache Tomcat Manager Text applications server API
  slug: open-apache-tomcat-server-api
- collection_type: open
  name: Apache Tomcat Manager Text applications sessions API
  slug: open-apache-tomcat-sessions-api
- collection_type: open
  name: Apache Tomcat Manager Text API
  slug: open-apache-tomcat
common:
- group: commercial
  href: https://artifacts.apis.io/apache-tomcat/plans/apache-tomcat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-tomcat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-tomcat/rate-limits/apache-tomcat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-tomcat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tomcat/finops/apache-tomcat-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-tomcat-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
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
  href: https://artifacts.apis.io/apache-tomcat/agentic-access/apache-tomcat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-tomcat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-tomcat/security/apache-tomcat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-tomcat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-tomcat/security/apache-tomcat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-tomcat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-tomcat/authentication/apache-tomcat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-tomcat-authentication.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/tomcat
- group: docs
  title: ''
  type: Documentation
  url: https://tomcat.apache.org/tomcat-10.1-doc/
- group: start
  title: ''
  type: Portal
  url: https://tomcat.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://tomcat.apache.org/tomcat-10.1-doc/setup.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://tomcat.apache.org/tomcat-10.1-doc/changelog.html
- group: operate
  title: ''
  type: Support
  url: https://tomcat.apache.org/lists.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: commercial
  href: https://artifacts.apis.io/apache-tomcat/terms/apache-tomcat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-tomcat-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-tomcat/data-license/apache-tomcat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-tomcat-data-license.yml
created: '2024-01-15'
description: Apache Tomcat is an open-source implementation of the Java Servlet, JavaServer Pages (JSP), Java Expression Language, and Java WebSocket technologies. It provides a pure Java HTTP web server and servlet container for hosting Java web applications. Tomcat exposes management APIs via the Manager application (HTTP text protocol), JMX for monitoring, and a Virtual Host Manager for configuration management. It is maintained by the Apache Software Foundation and is one of the most widely deployed Java application servers.
features:
- description: Jakarta Servlet 6.0 (formerly Java EE) compliant servlet container.
  name: Servlet Container
- description: JavaServer Pages compiler and runtime engine for dynamic HTML generation.
  name: JSP Engine
- description: Jakarta WebSocket 2.1 implementation for full-duplex browser-server communication.
  name: WebSocket Support
- description: HTTP/2 multiplexing and server push via APR/Native connector.
  name: HTTP/2 Support
- description: Built-in SSL/TLS support via JSSE or APR/OpenSSL connectors.
  name: SSL/TLS Termination
- description: DBCP2-based database connection pool management via JNDI DataSource.
  name: Connection Pooling
- description: Session replication across Tomcat cluster nodes via DeltaManager or BackupManager.
  name: Clustering
finops:
- has_sources: false
  method: generated
  name: Apache Tomcat Finops
  primary_unit: request
  service_category: API
  slug: apache-tomcat-finops
  template: true
image: https://tomcat.apache.org/res/images/tomcat.png
integrations:
- description: Embedded Tomcat as the default servlet container in Spring Boot applications.
  name: Spring Boot
- description: mod_jk and mod_proxy_ajp for load balancing between Apache httpd and Tomcat.
  name: Apache HTTP Server
- description: Nginx reverse proxy for Tomcat with SSL termination and load balancing.
  name: Nginx
- description: JMX Exporter for exposing Tomcat metrics in Prometheus format.
  name: Prometheus
- description: Official Docker image for containerized Tomcat deployment.
  name: Docker
layout: provider
modified: '2026-04-19'
name: Apache Tomcat
nav: Providers
network: true
overview: 'Apache Tomcat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Applications API, Server API, Sessions API, and 2 more. Tagged areas include Application Server, Java, JSP, Open Source, and Servlet.


  The Apache Tomcat catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Tomcat''s developer surface includes authentication, documentation, developer portal, getting-started guide, release notes, support, and 15 more developer resources.'
plans:
- name: Apache Tomcat Plans Pricing
  plan_count: 3
  slug: apache-tomcat-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Apache Tomcat Rate Limits
  slug: apache-tomcat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Apache Tomcat API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: apache-tomcat-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: base
      contribution: 3.75
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 42.0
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
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-tomcat/apache-tomcat-2026-06-20T172155.png
security:
- kind: authentication
  name: Apache Tomcat Authentication
  slug: apache-tomcat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apache Tomcat Domain Security
  slug: apache-tomcat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Tomcat Vulnerability Disclosure
  slug: apache-tomcat-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-tomcat
tags:
- Application Server
- Java
- JSP
- Open Source
- Servlet
- Web Server
use_cases:
- description: Deploy and host Java Servlet/JSP web applications.
  name: Java Web Application Hosting
- description: Host REST API backends built with Spring MVC, JAX-RS, or plain servlets.
  name: API Gateway Backend
- description: Embedded Tomcat in Spring Boot for microservices deployment.
  name: Microservices Container
- description: Host Java EE applications during cloud migration.
  name: Legacy Application Migration
website: https://www.apache.org/
---
