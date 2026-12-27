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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Nacos Agentic Access
  operation_count: 26
  slug: nacos-agentic-access
  summary_line: 26 operations · 16 acting
api_count: 1
apis:
- baseURL: http://localhost:8848/nacos
  baseurl_source: declared
  description: Authentication
  name: Nacos Auth API
  slug: nacos-auth-api
- baseURL: http://localhost:8848/nacos
  baseurl_source: declared
  description: Configuration management operations
  name: Nacos Configuration API
  slug: nacos-configuration-api
- baseURL: http://localhost:8848/nacos
  baseurl_source: declared
  description: Namespace management
  name: Nacos Namespace API
  slug: nacos-namespace-api
- baseURL: http://localhost:8848/nacos
  baseurl_source: declared
  description: Server operations and metrics
  name: Nacos Operator API
  slug: nacos-operator-api
- baseURL: http://localhost:8848/nacos
  baseurl_source: declared
  description: Service instance registration and discovery
  name: Nacos Service Discovery API
  slug: nacos-service-discovery-api
- baseURL: http://localhost:8848/nacos
  baseurl_source: declared
  description: Service definition management
  name: Nacos Service Management API
  slug: nacos-service-management-api
artifact_total: 26
collections:
- collection_type: open
  name: Nacos Open Auth API
  slug: open-nacos-auth-api
- collection_type: open
  name: Nacos Open Auth Configuration API
  slug: open-nacos-configuration-api
- collection_type: open
  name: Nacos Open Auth Namespace API
  slug: open-nacos-namespace-api
- collection_type: open
  name: Nacos Open API
  slug: open-nacos-open-api
- collection_type: open
  name: Nacos Open Auth Operator API
  slug: open-nacos-operator-api
- collection_type: open
  name: Nacos Open Auth Service Discovery API
  slug: open-nacos-service-discovery-api
- collection_type: open
  name: Nacos Open Auth Service Management API
  slug: open-nacos-service-management-api
common:
- group: design
  href: https://artifacts.apis.io/nacos/rules/nacos-rules.yml
  title: ''
  type: Spectral
  url: rules/nacos-rules.yml
- group: design
  href: https://artifacts.apis.io/nacos/json-ld/nacos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nacos-context.jsonld
- group: design
  href: https://artifacts.apis.io/nacos/vocabulary/nacos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nacos-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nacos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nacos/data-model/nacos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nacos-data-model.yml
- group: design
  href: https://artifacts.apis.io/nacos/errors/nacos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nacos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nacos/conformance/nacos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nacos-conformance.yml
- group: other
  href: https://artifacts.apis.io/nacos/hosts/nacos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nacos-hosts.yml
- group: build
  href: https://artifacts.apis.io/nacos/integrations/nacos-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nacos-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/nacos/packages/nacos-packages.yml
  title: ''
  type: SDKs
  url: packages/nacos-packages.yml
- group: build
  href: https://artifacts.apis.io/nacos/packages/nacos-packages.yml
  title: ''
  type: Packages
  url: packages/nacos-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nacos/plans/nacos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nacos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nacos/rate-limits/nacos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nacos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nacos/finops/nacos-finops.yml
  title: ''
  type: FinOps
  url: finops/nacos-finops.yml
- group: other
  href: https://artifacts.apis.io/nacos/capabilities/nacos-capability-edges.yml
  title: Nacos Business Capability Map
  type: X-CapabilityMap
  url: capabilities/nacos-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nacos/agentic-access/nacos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nacos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nacos/security/nacos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nacos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nacos/authentication/nacos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nacos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nacos.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nacos.io/docs/latest/what-is-nacos/
- group: start
  title: ''
  type: GettingStarted
  url: https://nacos.io/docs/latest/quickstart/quick-start/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alibaba/nacos
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/alibaba
- group: company
  title: ''
  type: Blog
  url: https://nacos.io/blog/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/alibaba/nacos/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/alibaba/nacos/issues
created: '2026-03-26'
description: Nacos is an open‑source platform from Alibaba that provides dynamic service discovery, configuration management, and service management for cloud‑native applications. It supports multiple protocols such as Dubbo, gRPC, Spring Cloud RESTful, and Kubernetes, enabling users to build, deploy, and operate micro‑service architectures with high availability and scalability across private, hybrid, and public cloud environments.
finops:
- has_sources: false
  method: generated
  name: Nacos Finops
  primary_unit: request
  service_category: API
  slug: nacos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nacos.png
json_schemas:
- name: ConfigHistoryItem
  property_count: 12
  slug: nacos-config-history-item
- name: Instance
  property_count: 13
  slug: nacos-instance
- name: Namespace
  property_count: 6
  slug: nacos-namespace
- name: ServiceDetail
  property_count: 6
  slug: nacos-service-detail
jsonld:
- class_count: 4
  name: Nacos Context
  property_count: 36
  slug: nacos-context
layout: provider
modified: '2026-05-19'
name: Nacos
nav: Providers
network: true
overview: 'Nacos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Configuration API, Namespace API, and 3 more. Tagged areas include Alibaba, Cloud-Native, Configuration Management, DNS, and Java.


  The Nacos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nacos'' developer surface includes authentication, documentation, getting-started guide, GitHub presence, engineering blog, release notes, and 20 more developer resources.'
plans:
- name: Nacos Plans Pricing
  plan_count: 3
  slug: nacos-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Nacos Rate Limits
  slug: nacos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Nacos API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: nacos-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.71
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.9
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 43.6
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nacos/nacos-2026-06-20T185930.png
security:
- kind: authentication
  name: Nacos Authentication
  slug: nacos-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nacos Domain Security
  slug: nacos-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: nacos-publish-and-retrieve-configuration
  slug: nacos-publish-and-retrieve-configuration
  url: https://artifacts.apis.io/nacos/skills/nacos-publish-and-retrieve-configuration.md
slug: nacos
tags:
- Alibaba
- Cloud-Native
- Configuration Management
- DNS
- Java
- Microservices
- Service Discovery
- Service Management
website: https://nacos.io/
---
