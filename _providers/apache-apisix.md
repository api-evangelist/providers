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
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Apache APISIX Agentic Access
  operation_count: 76
  slug: apache-apisix-agentic-access
  summary_line: 76 operations · 39 acting
api_count: 2
apis:
- description: Apache APISIX provides rich traffic management features including load balancing, dynamic upstream configuration, canary releases, circuit breaking, authentication, observability plugins, and more. It
  name: Apache APISIX Gateway
  slug: apache-apisix-gateway
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage consumer groups for shared plugin configurations.
  name: Apache APISIX Consumer Groups API
  slug: apache-apisix-consumer-groups-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage API consumers and their credentials.
  name: Apache APISIX Consumers API
  slug: apache-apisix-consumers-api
- baseURL: http://127.0.0.1:9090
  baseurl_source: spec
  description: Runtime diagnostic operations.
  name: Apache APISIX Diagnostics API
  slug: apache-apisix-diagnostics-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage global plugin rules applied to all requests.
  name: Apache APISIX Global Rules API
  slug: apache-apisix-global-rules-api
- baseURL: http://127.0.0.1:9090
  baseurl_source: spec
  description: Monitor the health status of upstream nodes.
  name: Apache APISIX Health Check API
  slug: apache-apisix-health-check-api
- baseURL: http://127.0.0.1:9090
  baseurl_source: spec
  description: Inspect the runtime configuration of the APISIX instance.
  name: Apache APISIX Introspection API
  slug: apache-apisix-introspection-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage reusable plugin configuration sets.
  name: Apache APISIX Plugin Configs API
  slug: apache-apisix-plugin-configs-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage metadata for individual plugins.
  name: Apache APISIX Plugin Metadata API
  slug: apache-apisix-plugin-metadata-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Query available plugins and their schemas.
  name: Apache APISIX Plugins API
  slug: apache-apisix-plugins-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage Protocol Buffer definition resources.
  name: Apache APISIX Protos API
  slug: apache-apisix-protos-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage HTTP routes that define rules for matching client requests.
  name: Apache APISIX Routes API
  slug: apache-apisix-routes-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Validate resource configurations against APISIX schemas.
  name: Apache APISIX Schema API
  slug: apache-apisix-schema-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage secrets from external secret managers.
  name: Apache APISIX Secrets API
  slug: apache-apisix-secrets-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: The Services API from Apache APISIX — 2 operation(s) for services.
  name: Apache APISIX Services API
  slug: apache-apisix-services-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage SSL/TLS certificate resources.
  name: Apache APISIX SSL API
  slug: apache-apisix-ssl-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage Layer 4 TCP/UDP stream routes.
  name: Apache APISIX Stream Routes API
  slug: apache-apisix-stream-routes-api
- baseURL: http://127.0.0.1:9180/apisix/admin
  baseurl_source: spec
  description: Manage upstream backend service definitions with load balancing.
  name: Apache APISIX Upstreams API
  slug: apache-apisix-upstreams-api
artifact_total: 100
collections:
- collection_type: open
  name: Apache APISIX Admin API
  slug: open-apache-apisix-admin-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups API
  slug: open-apache-apisix-consumer-groups-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Consumers API
  slug: open-apache-apisix-consumers-api
- collection_type: open
  name: Apache APISIX Control API
  slug: open-apache-apisix-control-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Diagnostics API
  slug: open-apache-apisix-diagnostics-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Global Rules API
  slug: open-apache-apisix-global-rules-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Health Check API
  slug: open-apache-apisix-health-check-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Introspection API
  slug: open-apache-apisix-introspection-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Plugin Configs API
  slug: open-apache-apisix-plugin-configs-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Plugin Metadata API
  slug: open-apache-apisix-plugin-metadata-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Plugins API
  slug: open-apache-apisix-plugins-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Protos API
  slug: open-apache-apisix-protos-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Routes API
  slug: open-apache-apisix-routes-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Schema API
  slug: open-apache-apisix-schema-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Secrets API
  slug: open-apache-apisix-secrets-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Services API
  slug: open-apache-apisix-services-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups SSL API
  slug: open-apache-apisix-ssl-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Stream Routes API
  slug: open-apache-apisix-stream-routes-api
- collection_type: open
  name: Apache APISIX Admin Consumer Groups Upstreams API
  slug: open-apache-apisix-upstreams-api
common:
- group: other
  href: https://artifacts.apis.io/apache-apisix/capabilities/apache-apisix-capability-edges.yml
  title: Apache APISIX Business Capability Map
  type: CapabilityMap
  url: capabilities/apache-apisix-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apache-apisix/overview
- group: commercial
  href: https://artifacts.apis.io/apache-apisix/plans/apache-apisix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-apisix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-apisix/rate-limits/apache-apisix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-apisix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-apisix/finops/apache-apisix-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-apisix-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/apisix/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/apisix/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/apisix/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/apisix/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/apisix/blob/master/LICENSE
- group: auth
  title: ''
  type: Security
  url: https://www.apache.org/security/
- group: agent
  href: https://artifacts.apis.io/apache-apisix/agentic-access/apache-apisix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apache-apisix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apache-apisix/security/apache-apisix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-apisix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-apisix/security/apache-apisix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-apisix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apache-apisix/authentication/apache-apisix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apache-apisix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-apisix
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/apisix
- group: docs
  title: ''
  type: Documentation
  url: https://apisix.apache.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://apisix.apache.org/docs/apisix/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://apisix.apache.org/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/apache/apisix/releases
- group: operate
  title: ''
  type: Support
  url: https://apisix.apache.org/docs/general/community/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/apache-apisix
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/route.json
  title: ''
  type: JSONSchema
  url: json-schema/route.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/upstream.json
  title: ''
  type: JSONSchema
  url: json-schema/upstream.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/service.json
  title: ''
  type: JSONSchema
  url: json-schema/service.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/consumer.json
  title: ''
  type: JSONSchema
  url: json-schema/consumer.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/ssl.json
  title: ''
  type: JSONSchema
  url: json-schema/ssl.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/global-rule.json
  title: ''
  type: JSONSchema
  url: json-schema/global-rule.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/plugin-config.json
  title: ''
  type: JSONSchema
  url: json-schema/plugin-config.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/consumer-group.json
  title: ''
  type: JSONSchema
  url: json-schema/consumer-group.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/stream-route.json
  title: ''
  type: JSONSchema
  url: json-schema/stream-route.json
- group: docs
  href: https://artifacts.apis.io/apache-apisix/json-schema/secret.json
  title: ''
  type: JSONSchema
  url: json-schema/secret.json
- group: design
  href: https://artifacts.apis.io/apache-apisix/json-ld/apache-apisix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apache-apisix-context.jsonld
- group: design
  href: https://artifacts.apis.io/apache-apisix/rules/apache-apisix-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apache-apisix-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apache-apisix/vocabulary/apache-apisix-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apache-apisix-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/apache-apisix/terms/apache-apisix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-apisix-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-apisix/data-license/apache-apisix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-apisix-data-license.yml
created: '2026-03-18'
description: Apache APISIX is a dynamic, real-time, high-performance cloud-native API gateway built on NGINX and etcd, developed by the Apache Software Foundation. It supports Lua and multi-language plugins for traffic management, authentication, observability, and security. APISIX provides a RESTful Admin API for dynamic configuration of routes, upstreams, services, consumers, SSL certificates, and plugins, and a Control API for health monitoring and schema introspection.
examples:
- key_count: 5
  name: Consumer Example
  slug: consumer-example
- key_count: 3
  name: Consumer Group Example
  slug: consumer-group-example
- key_count: 1
  name: Global Rule Example
  slug: global-rule-example
- key_count: 3
  name: Plugin Config Example
  slug: plugin-config-example
- key_count: 10
  name: Route Example
  slug: route-example
- key_count: 3
  name: Secret Example
  slug: secret-example
- key_count: 8
  name: Service Example
  slug: service-example
- key_count: 9
  name: Ssl Example
  slug: ssl-example
- key_count: 8
  name: Stream Route Example
  slug: stream-route-example
- key_count: 10
  name: Upstream Example
  slug: upstream-example
features:
- description: Dynamically add, update, and delete routes without restarting via the Admin API and etcd-backed config.
  name: Dynamic Route Configuration
- description: Supports HTTP, HTTPS, HTTP/2, gRPC, TCP, UDP, and WebSocket protocols for diverse API types.
  name: Multi-Protocol Support
- description: Rich plugin ecosystem for authentication (JWT, key-auth, OAuth2), rate limiting, transformations, and observability.
  name: Plugin Ecosystem
- description: Plugins can be written in Lua, Go, Python, Java, and Node.js via the Plugin Runner architecture.
  name: Multi-Language Plugin Support
- description: Supports round-robin, consistent hashing, EWMA, and least connections load balancing strategies.
  name: Load Balancing
- description: Traffic splitting for canary deployments and A/B testing with percentage-based routing.
  name: Canary Releases
- description: Built-in circuit breaker plugin for resilience and fault tolerance in upstream communication.
  name: Circuit Breaking
- description: Native Kubernetes ingress controller (APISIX Ingress) for Kubernetes-native API gateway deployments.
  name: Kubernetes Integration
- description: Native integrations with Prometheus, Zipkin, SkyWalking, Datadog, and OpenTelemetry for metrics and tracing.
  name: Observability
- description: Dynamic service discovery via Kubernetes, Nacos, Consul, Eureka, and DNS for upstream resolution.
  name: Service Discovery
finops:
- has_sources: false
  method: generated
  name: Apache APISIX Finops
  primary_unit: request
  service_category: API
  slug: apache-apisix-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-apisix.png
integrations:
- description: Native Kubernetes Ingress controller (APISIX Ingress Controller) for cloud-native deployments.
  name: Kubernetes
- description: Native Prometheus metrics exporter for monitoring route, consumer, and upstream metrics.
  name: Prometheus
- description: Distributed tracing integration for request flow analysis across microservices.
  name: Zipkin and Jaeger
- description: OpenTelemetry plugin for standardized telemetry data export.
  name: OpenTelemetry
- description: etcd backend for distributed configuration storage and cluster synchronization.
  name: etcd
- description: Dynamic service discovery integrations for automatic upstream resolution.
  name: Nacos and Consul
- description: Secret management integration for storing API credentials and TLS certificates.
  name: HashiCorp Vault
json_schemas:
- name: Apache APISIX Consumer Group
  property_count: 3
  slug: consumer-group
- name: Apache APISIX Consumer
  property_count: 5
  slug: consumer
- name: Apache APISIX Global Rule
  property_count: 1
  slug: global-rule
- name: Apache APISIX Plugin Config
  property_count: 3
  slug: plugin-config
- name: Apache APISIX Route
  property_count: 21
  slug: route
- name: Apache APISIX Secret
  property_count: 3
  slug: secret
- name: Apache APISIX Service
  property_count: 8
  slug: service
- name: Apache APISIX SSL
  property_count: 9
  slug: ssl
- name: Apache APISIX Stream Route
  property_count: 8
  slug: stream-route
- name: Apache APISIX Upstream
  property_count: 18
  slug: upstream
json_structures:
- name: Consumer Group Structure
  property_count: 3
  slug: consumer-group-structure
- name: Consumer Structure
  property_count: 5
  slug: consumer-structure
- name: Global Rule Structure
  property_count: 1
  slug: global-rule-structure
- name: Plugin Config Structure
  property_count: 3
  slug: plugin-config-structure
- name: Route Structure
  property_count: 21
  slug: route-structure
- name: Secret Structure
  property_count: 3
  slug: secret-structure
- name: Service Structure
  property_count: 8
  slug: service-structure
- name: Ssl Structure
  property_count: 9
  slug: ssl-structure
- name: Stream Route Structure
  property_count: 8
  slug: stream-route-structure
- name: Upstream Structure
  property_count: 18
  slug: upstream-structure
jsonld:
- class_count: 0
  name: Apache Apisix Context
  property_count: 10
  slug: apache-apisix-context
layout: provider
modified: '2026-05-19'
name: Apache APISIX
nav: Providers
network: true
overview: 'Apache APISIX publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Consumer Groups API, Consumers API, Diagnostics API, and 15 more. Tagged areas include Apache, API Gateway, Cloud-Native, Kubernetes, and Lua.


  The Apache APISIX catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apache APISIX''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, support, Stack Overflow tag, and 33 more developer resources.'
plans:
- name: Apache APISIX Plans Pricing
  plan_count: 3
  slug: apache-apisix-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Apache APISIX Rate Limits
  slug: apache-apisix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apache APISIX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: apache-apisix-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Apache APISIX API Rules
  rule_count: 24
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 14
  slug: apache-apisix-spectral-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: base
      contribution: 5.92
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.82
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 63.0
    developer_ergonomics: 40.7
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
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
    score: 22.2
screenshot: https://apis.io/screenshots/apache-apisix/apache-apisix-2026-06-20T172044.png
security:
- kind: authentication
  name: Apache APISIX Authentication
  slug: apache-apisix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apache APISIX Domain Security
  slug: apache-apisix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache APISIX Vulnerability Disclosure
  slug: apache-apisix-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-apisix
tags:
- Apache
- API Gateway
- Cloud-Native
- Kubernetes
- Lua
- NGINX
- Open Source
- Traffic Management
use_cases:
- description: Route and manage traffic to microservices with dynamic configuration and plugin-based policies.
  name: API Gateway for Microservices
- description: Apply JWT, key-auth, LDAP, OIDC, and OAuth2 plugins to protect APIs without changing upstream services.
  name: Authentication and Authorization
- description: Apply global or per-consumer rate limits to protect upstream services from traffic spikes.
  name: Rate Limiting and Throttling
- description: Use traffic splitting to gradually roll out new API versions with percentage-based routing.
  name: Canary and Blue-Green Deployments
- description: Replace traditional ingress controllers with APISIX for rich API gateway features in Kubernetes.
  name: Kubernetes Ingress Controller
- description: Collect metrics, traces, and logs via native integrations with Prometheus, Zipkin, and SkyWalking.
  name: API Observability
website: https://www.apache.org/
---
