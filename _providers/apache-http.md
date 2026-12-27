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
- acting_count: 3
  human_in_the_loop: 0
  name: Apache HttpComponents Agentic Access
  operation_count: 3
  slug: apache-http-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Maven artifact for Apache HttpComponents HttpClient 5.x providing full HTTP client functionality including fluent API, async client, and reactive streams support.
  name: Apache HttpComponents Java SDK
  slug: apache-http-java-sdk
- baseURL: https://api.example.com
  baseurl_source: spec
  description: Client configuration operations
  name: Apache HttpComponents Configuration API
  slug: apache-http-configuration-api
- baseURL: https://api.example.com
  baseurl_source: spec
  description: HTTP request execution operations
  name: Apache HttpComponents Requests API
  slug: apache-http-requests-api
artifact_total: 46
collections:
- collection_type: open
  name: Apache HttpComponents Client API
  slug: open-apache-http-client
- collection_type: open
  name: Apache HttpComponents Client Configuration API
  slug: open-apache-http-configuration-api
- collection_type: open
  name: Apache HttpComponents Client Configuration Requests API
  slug: open-apache-http-requests-api
common:
- group: commercial
  href: https://artifacts.apis.io/apache-http/plans/apache-http-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-http-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-http/rate-limits/apache-http-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-http-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-http/finops/apache-http-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-http-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/httpcomponents-client/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/httpcomponents-client/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/httpcomponents-client/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/apache-http/agentic-access/apache-http-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-http-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-http/security/apache-http-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-http-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-http/security/apache-http-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-http-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://hc.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://hc.apache.org/httpcomponents-client-5.3.x/quickstart.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/httpcomponents-client
- group: design
  href: https://artifacts.apis.io/apache-http/rules/apache-http-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-http-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-http/vocabulary/apache-http-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-http-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://hc.apache.org/news.html
created: '2026-03-16'
description: Apache HttpComponents is a set of Java HTTP components, including a feature-rich HTTP client (HttpClient 5.x) and HTTP server components. It provides connection pooling, async I/O, TLS/SSL support, authentication, cookie management, and content negotiation for Java applications making HTTP requests.
examples:
- key_count: 5
  name: Http Client Connectionconfig Example
  slug: http-client-connectionconfig-example
- key_count: 5
  name: Http Client Httprequest Example
  slug: http-client-httprequest-example
- key_count: 5
  name: Http Client Httpresponse Example
  slug: http-client-httpresponse-example
- key_count: 5
  name: Http Client Proxyconfig Example
  slug: http-client-proxyconfig-example
features:
- description: Configurable connection pool with per-route and total connection limits for efficient HTTP connection reuse.
  name: Connection Pooling
- description: Non-blocking async HTTP client based on Java NIO for high-concurrency request execution.
  name: Async HTTP Client
- description: Full TLS/SSL support with customizable trust stores, client certificates, and hostname verification.
  name: TLS/SSL Support
- description: Pluggable authentication framework supporting Basic, Digest, NTLM, and Bearer token schemes.
  name: Authentication Framework
- description: RFC-compliant cookie management with customizable cookie stores and policies.
  name: Cookie Management
- description: HTTP, HTTPS, and SOCKS proxy support with proxy authentication.
  name: Proxy Support
- description: Built-in content encoding, compression (gzip/deflate), and charset negotiation.
  name: Content Negotiation
- description: High-level fluent API for simplified one-liner HTTP request execution.
  name: Fluent API
finops:
- has_sources: false
  method: generated
  name: Apache HttpComponents Finops
  primary_unit: request
  service_category: API
  slug: apache-http-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-http.png
integrations:
- description: Spring RestTemplate and WebClient use Apache HttpComponents as a configurable HTTP backend.
  name: Spring Framework
- description: Apache CXF JAX-RS client uses HttpComponents for HTTP transport in web service calls.
  name: Apache CXF
- description: Elasticsearch Java client uses HttpComponents for transport-layer HTTP communication.
  name: Elasticsearch Java Client
- description: Apache Solr Java client (SolrJ) uses HttpComponents for Solr HTTP API calls.
  name: Apache Solr
json_schemas:
- name: ConnectionConfig
  property_count: 5
  slug: apache-http-connection-config
- name: ProxyConfig
  property_count: 5
  slug: apache-http-proxy-config
- name: ConnectionConfig
  property_count: 5
  slug: http-client-connectionconfig
- name: HttpRequest
  property_count: 5
  slug: http-client-httprequest
- name: HttpResponse
  property_count: 5
  slug: http-client-httpresponse
- name: ProxyConfig
  property_count: 5
  slug: http-client-proxyconfig
json_structures:
- name: Http Client Connectionconfig Structure
  property_count: 5
  slug: http-client-connectionconfig-structure
- name: Http Client Httprequest Structure
  property_count: 5
  slug: http-client-httprequest-structure
- name: Http Client Httpresponse Structure
  property_count: 5
  slug: http-client-httpresponse-structure
- name: Http Client Proxyconfig Structure
  property_count: 5
  slug: http-client-proxyconfig-structure
jsonld:
- class_count: 17
  name: Apache Http Client Context
  property_count: 0
  slug: apache-http-client-context
layout: provider
modified: '2026-05-19'
name: Apache HttpComponents
nav: Providers
network: true
overview: 'Apache HttpComponents publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Configuration API, Requests API, and 1 more. Tagged areas include Apache, HTTP Client, Java, Open Source, and SDK.


  The Apache HttpComponents catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache HttpComponents'' developer surface includes documentation, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: Apache HttpComponents Plans Pricing
  plan_count: 3
  slug: apache-http-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Apache HttpComponents Rate Limits
  slug: apache-http-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache HttpComponents — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apache-http-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Apache HttpComponents API Rules
  rule_count: 13
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 8
  slug: apache-http-spectral-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: base
      contribution: 1.61
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 59.3
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 50.0
  previous_composite: 35.6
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
screenshot: https://apis.io/screenshots/apache-http/apache-http-2026-06-20T172105.png
security:
- kind: domain-security
  name: Apache HttpComponents Domain Security
  slug: apache-http-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache HttpComponents Vulnerability Disclosure
  slug: apache-http-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-http
tags:
- Apache
- HTTP Client
- Java
- Open Source
- SDK
use_cases:
- description: Consume REST APIs from Java applications with connection pooling and retry logic.
  name: REST API Client Integration
- description: Crawl and fetch web content with cookie handling and redirect following.
  name: Web Scraping
- description: Make service-to-service HTTP calls with connection reuse and timeout configuration.
  name: Microservices HTTP Communication
- description: Implement OAuth2 token refresh flows using the authentication interceptor framework.
  name: Authentication Token Refresh
- description: Stream large file uploads and downloads via multipart or chunked transfer encoding.
  name: File Upload and Download
website: https://www.apache.org/
---
