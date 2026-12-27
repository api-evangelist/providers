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
- acting_count: 1
  human_in_the_loop: 0
  name: Apache HTTP Server Agentic Access
  operation_count: 4
  slug: apache-httpd-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Configuration directive reference for Apache HTTP Server covering VirtualHost, mod_ssl, mod_rewrite, mod_proxy, and all core directives for web server, proxy, and SSL configuration.
  name: Apache HTTP Server Configuration Reference
  slug: apache-httpd-config-api
- baseURL: http://localhost:80
  baseurl_source: declared
  description: Load balancer management
  name: Apache HTTP Server Balancer API
  slug: apache-httpd-balancer-api
- baseURL: http://localhost:80
  baseurl_source: declared
  description: Server status and metrics
  name: Apache HTTP Server Status API
  slug: apache-httpd-status-api
artifact_total: 46
collections:
- collection_type: open
  name: Apache HTTP Server Status Balancer API
  slug: open-apache-httpd-balancer-api
- collection_type: open
  name: Apache HTTP Server Balancer Status API
  slug: open-apache-httpd-status-api
- collection_type: open
  name: Apache HTTP Server Status API
  slug: open-apache-httpd-status
common:
- group: commercial
  href: https://artifacts.apis.io/apache-httpd/plans/apache-httpd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-httpd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-httpd/rate-limits/apache-httpd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-httpd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-httpd/finops/apache-httpd-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-httpd-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/httpd/blob/trunk/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/httpd/blob/trunk/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-httpd/agentic-access/apache-httpd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-httpd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-httpd/security/apache-httpd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-httpd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-httpd/security/apache-httpd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-httpd-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://httpd.apache.org/docs/current/
- group: start
  title: ''
  type: GettingStarted
  url: https://httpd.apache.org/docs/current/getting-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/httpd
- group: design
  href: https://artifacts.apis.io/apache-httpd/rules/apache-httpd-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-httpd-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-httpd/vocabulary/apache-httpd-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-httpd-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-httpd/data-license/apache-httpd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-httpd-data-license.yml
created: '2026-03-16'
description: Apache HTTP Server (httpd) is the world's most widely used web server software. It serves static and dynamic content, acts as a reverse proxy and load balancer, and exposes a mod_status monitoring API and balancer-manager management interface for operational visibility.
examples:
- key_count: 6
  name: Httpd Balancermember Example
  slug: httpd-balancermember-example
- key_count: 4
  name: Httpd Proxybalancer Example
  slug: httpd-proxybalancer-example
- key_count: 11
  name: Httpd Serverstatus Example
  slug: httpd-serverstatus-example
- key_count: 7
  name: Httpd Virtualhost Example
  slug: httpd-virtualhost-example
features:
- description: Real-time server status endpoint providing request rates, worker states, and CPU usage.
  name: mod_status Monitoring
- description: Full-featured reverse proxy with HTTP, HTTPS, WebSocket, and AJP protocol support.
  name: mod_proxy Reverse Proxy
- description: Load balancing across backend servers with byrequests, bytraffic, and bybusyness algorithms.
  name: mod_proxy_balancer Load Balancing
- description: TLS/SSL termination with client certificate authentication and OCSP stapling support.
  name: mod_ssl TLS Termination
- description: Powerful rule-based URL rewriting engine for redirects, proxying, and access control.
  name: mod_rewrite URL Rewriting
- description: Name-based and IP-based virtual hosting for serving multiple domains from a single server.
  name: Virtual Hosting
- description: CGI and FastCGI support for dynamic content generation with external applications.
  name: CGI and FastCGI
- description: Per-directory configuration files for decentralized access control and configuration.
  name: .htaccess Per-Directory Config
finops:
- has_sources: false
  method: generated
  name: Apache HTTP Server Finops
  primary_unit: request
  service_category: API
  slug: apache-httpd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-httpd.png
integrations:
- description: Embeds PHP interpreter directly in the Apache process for PHP application hosting.
  name: mod_php
- description: AJP protocol integration with Apache Tomcat for Java web application proxying.
  name: Tomcat AJP Connector
- description: Automated TLS certificate provisioning with Certbot and the mod_md module.
  name: Let's Encrypt / Certbot
- description: Often deployed alongside Nginx, with Nginx handling static files and Apache handling dynamic content.
  name: Nginx
- description: ModSecurity web application firewall module for OWASP rule-based request filtering.
  name: ModSecurity WAF
json_schemas:
- name: ProxyBalancer
  property_count: 4
  slug: apache-httpd-proxy-balancer
- name: BalancerMember
  property_count: 6
  slug: httpd-balancermember
- name: ProxyBalancer
  property_count: 4
  slug: httpd-proxybalancer
- name: ServerStatus
  property_count: 11
  slug: httpd-serverstatus
- name: VirtualHost
  property_count: 7
  slug: httpd-virtualhost
json_structures:
- name: Httpd Balancermember Structure
  property_count: 6
  slug: httpd-balancermember-structure
- name: Httpd Proxybalancer Structure
  property_count: 4
  slug: httpd-proxybalancer-structure
- name: Httpd Serverstatus Structure
  property_count: 11
  slug: httpd-serverstatus-structure
- name: Httpd Virtualhost Structure
  property_count: 7
  slug: httpd-virtualhost-structure
jsonld:
- class_count: 26
  name: Apache Httpd Status Context
  property_count: 0
  slug: apache-httpd-status-context
layout: provider
modified: '2026-05-19'
name: Apache HTTP Server
nav: Providers
network: true
overview: 'Apache HTTP Server publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Balancer API, Status API, and 1 more. Tagged areas include Apache, Load Balancer, Open Source, Proxy, and Reverse Proxy.


  The Apache HTTP Server catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache HTTP Server''s developer surface includes documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Apache HTTP Server Plans Pricing
  plan_count: 3
  slug: apache-httpd-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Apache HTTP Server Rate Limits
  slug: apache-httpd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache HTTP Server — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-httpd-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Apache HTTP Server API Rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 7
  slug: apache-httpd-spectral-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 1.9
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 27.3
    contract_quality: 53.3
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 50.0
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apache-httpd/apache-httpd-2026-06-20T172105.png
security:
- kind: domain-security
  name: Apache HTTP Server Domain Security
  slug: apache-httpd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache HTTP Server Vulnerability Disclosure
  slug: apache-httpd-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-httpd
tags:
- Apache
- Load Balancer
- Open Source
- Proxy
- Reverse Proxy
- Web Server
use_cases:
- description: Serve HTML, CSS, JavaScript, and media files with high performance and caching headers.
  name: Static Web Hosting
- description: Proxy requests to application servers (Node.js, Python, Java) with SSL termination.
  name: Reverse Proxy for Applications
- description: Distribute traffic across multiple backend application instances with health checking.
  name: Load Balancing
- description: Route and transform API requests using mod_rewrite and mod_proxy rules.
  name: API Gateway
- description: Run legacy CGI or PHP applications via mod_cgi, mod_fcgid, or mod_php.
  name: Legacy CGI Application Hosting
website: https://www.apache.org/
---
