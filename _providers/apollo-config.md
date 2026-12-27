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
    agent_skills: verified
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Apollo Config Agentic Access
  operation_count: 18
  slug: apollo-config-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: http://localhost:8070
  baseurl_source: declared
  description: Application management
  name: Apollo Config Apps API
  slug: apollo-config-apps-api
- baseURL: http://localhost:8070
  baseurl_source: declared
  description: Cluster management
  name: Apollo Config Clusters API
  slug: apollo-config-clusters-api
- baseURL: http://localhost:8070
  baseurl_source: declared
  description: Configuration item management
  name: Apollo Config Items API
  slug: apollo-config-items-api
- baseURL: http://localhost:8070
  baseurl_source: declared
  description: Namespace management
  name: Apollo Config Namespaces API
  slug: apollo-config-namespaces-api
- baseURL: http://localhost:8070
  baseurl_source: declared
  description: Release and publish management
  name: Apollo Config Releases API
  slug: apollo-config-releases-api
artifact_total: 68
collections:
- collection_type: postman
  name: Apollo Config Open Apps API
  slug: postman-apollo-config-apps-api
- collection_type: postman
  name: Apollo Config Open Apps Clusters API
  slug: postman-apollo-config-clusters-api
- collection_type: postman
  name: Apollo Config Open Apps Items API
  slug: postman-apollo-config-items-api
- collection_type: postman
  name: Apollo Config Open Apps Namespaces API
  slug: postman-apollo-config-namespaces-api
- collection_type: postman
  name: Apollo Config Open Apps Releases API
  slug: postman-apollo-config-releases-api
- collection_type: open
  name: Apollo Config Open Apps API
  slug: open-apollo-config-apps-api
- collection_type: open
  name: Apollo Config Open Apps Clusters API
  slug: open-apollo-config-clusters-api
- collection_type: open
  name: Apollo Config Open Apps Items API
  slug: open-apollo-config-items-api
- collection_type: open
  name: Apollo Config Open Apps Namespaces API
  slug: open-apollo-config-namespaces-api
- collection_type: open
  name: Apollo Config Open Apps Releases API
  slug: open-apollo-config-releases-api
- collection_type: open
  name: Apollo Config Open API
  slug: open-apollo-open-api
common:
- group: commercial
  href: https://artifacts.apis.io/apollo-config/plans/apollo-config-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apollo-config-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apollo-config/rate-limits/apollo-config-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apollo-config-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apollo-config/finops/apollo-config-finops.yml
  title: ''
  type: FinOps
  url: finops/apollo-config-finops.yml
- group: other
  href: https://artifacts.apis.io/apollo-config/capabilities/apollo-config-capability-edges.yml
  title: Apollo Config Business Capability Map
  type: CapabilityMap
  url: capabilities/apollo-config-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apolloconfig.com/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apolloconfig/apollo/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apolloconfig/apollo/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apolloconfig/apollo/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apolloconfig/apollo/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apollo-config/overview
- group: agent
  href: https://artifacts.apis.io/apollo-config/agentic-access/apollo-config-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apollo-config-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apollo-config/security/apollo-config-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apollo-config-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apollo-config/authentication/apollo-config-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apollo-config-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.apolloconfig.com/#/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.apolloconfig.com/#/en/deployment/quick-start
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apolloconfig/apollo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apolloconfig
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apolloconfig/apollo/releases
- group: operate
  title: ''
  type: Support
  url: https://github.com/apolloconfig/apollo/issues
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/apolloconfig/apollo-java
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/apolloconfig/apollo.net
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/apolloconfig/agollo
- group: build
  title: Java Demo
  type: CodeExamples
  url: https://github.com/apolloconfig/apollo-demo-java
- group: build
  title: Use Cases
  type: CodeExamples
  url: https://github.com/apolloconfig/apollo-use-cases
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/apollo-config/refs/heads/main/json-ld/apollo-config-open-api-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apolloconfig/apollo-skills
- group: commercial
  href: https://artifacts.apis.io/apollo-config/terms/apollo-config-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apollo-config-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apollo-config/data-license/apollo-config-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apollo-config-data-license.yml
created: '2026-03-26'
description: Apollo is a reliable, open-source configuration management system suitable for microservice configuration management scenarios, providing centralized configuration management, real-time updates, versioning, and multi-environment support. Originally developed by Ctrip, now maintained by the apolloconfig community under Apache 2.0 license.
examples:
- key_count: 10
  name: Apollo Open Api App Example
  slug: apollo-open-api-app-example
- key_count: 6
  name: Apollo Open Api Cluster Example
  slug: apollo-open-api-cluster-example
- key_count: 10
  name: Apollo Open Api Item Example
  slug: apollo-open-api-item-example
- key_count: 11
  name: Apollo Open Api Namespace Example
  slug: apollo-open-api-namespace-example
- key_count: 12
  name: Apollo Open Api Release Example
  slug: apollo-open-api-release-example
features:
- description: Centralize configuration for all microservices in one place with real-time push updates.
  name: Centralized Configuration Management
- description: Push configuration changes to all clients instantly without application restarts.
  name: Real-Time Configuration Updates
- description: Manage configurations across DEV, FAT, UAT, and PRO environments independently.
  name: Multi-Environment Support
- description: Track configuration changes with full version history and rollback capability.
  name: Versioning and History
- description: Gradually roll out configuration changes to a subset of instances.
  name: Gray Release Support
- description: Organize configurations into namespaces supporting properties, JSON, YAML, XML, and text formats.
  name: Namespace Management
- description: Manage configuration at the cluster level for multi-cluster deployments.
  name: Cluster Management
- description: REST API for programmatic configuration management and automation.
  name: Open API
- description: Kubernetes Operator for automated Apollo deployment in container environments.
  name: Kubernetes Operator
- description: Official Helm chart for Kubernetes deployments.
  name: Helm Chart Deployment
finops:
- has_sources: false
  method: generated
  name: Apollo Config Finops
  primary_unit: request
  service_category: API
  slug: apollo-config-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apollo-config.png
integrations:
- description: Official Java client library via apollo-java SDK.
  name: Java
- description: Official .NET client library via apollo.net SDK.
  name: .NET
- description: Go client library via agollo SDK.
  name: Go
- description: Apollo Operator and Helm chart for Kubernetes deployment.
  name: Kubernetes
- description: Spring Boot integration via Java SDK for auto-configuration refresh.
  name: Spring Boot
json_schemas:
- name: App
  property_count: 10
  slug: apollo-open-api-app
- name: Cluster
  property_count: 6
  slug: apollo-open-api-cluster
- name: Item
  property_count: 10
  slug: apollo-open-api-item
- name: Namespace
  property_count: 11
  slug: apollo-open-api-namespace
- name: Release
  property_count: 12
  slug: apollo-open-api-release
json_structures:
- name: Apollo Open Api App Structure
  property_count: 10
  slug: apollo-open-api-app-structure
- name: Apollo Open Api Cluster Structure
  property_count: 6
  slug: apollo-open-api-cluster-structure
- name: Apollo Open Api Item Structure
  property_count: 10
  slug: apollo-open-api-item-structure
- name: Apollo Open Api Namespace Structure
  property_count: 11
  slug: apollo-open-api-namespace-structure
- name: Apollo Open Api Release Structure
  property_count: 12
  slug: apollo-open-api-release-structure
jsonld:
- class_count: 6
  name: Apollo Config Open Api Context
  property_count: 22
  slug: apollo-config-open-api-context
layout: provider
modified: '2026-05-19'
name: Apollo Config
nav: Providers
network: true
overview: 'Apollo Config publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Apps API, Clusters API, Items API, and 2 more. Tagged areas include Apache 2.0, Configuration Management, Ctrip, Distributed Systems, and Java.


  The Apollo Config catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Apollo Config''s developer surface includes authentication, documentation, getting-started guide, release notes, support, code examples, and 22 more developer resources.'
plans:
- name: Apollo Config Plans Pricing
  plan_count: 3
  slug: apollo-config-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Apollo Config Rate Limits
  slug: apollo-config-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apollo Config — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apollo-config-jsonschema-spectral-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: base
      contribution: 5.88
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.68
  coverage:
    artifact_dirs: 26
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 68.2
    developer_ergonomics: 50.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apollo-config/apollo-config-2026-06-20T172307.png
security:
- kind: authentication
  name: Apollo Config Authentication
  slug: apollo-config-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apollo Config Domain Security
  slug: apollo-config-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 9
skills:
- name: apollo-community-review
  slug: apollo-community-review
- name: apollo-contributor-promotion-review
  slug: apollo-contributor-promotion-review
- name: apollo-helm-chart-release
  slug: apollo-helm-chart-release
- name: apollo-issue-review
  slug: apollo-issue-review
- name: apollo-issue-to-pr
  slug: apollo-issue-to-pr
- name: apollo-java-release
  slug: apollo-java-release
- name: apollo-pr-review
  slug: apollo-pr-review
- name: apollo-quick-start-release
  slug: apollo-quick-start-release
- name: apollo-release
  slug: apollo-release
slug: apollo-config
tags:
- Apache 2.0
- Configuration Management
- Ctrip
- Distributed Systems
- Java
- Microservices
- Open Source
- Real-Time Configuration
use_cases:
- description: Manage centralized configuration for distributed microservice architectures.
  name: Microservice Configuration
- description: Maintain separate configurations for development, testing, staging, and production.
  name: Multi-Environment Configuration
- description: Update application configuration at runtime without redeployment.
  name: Dynamic Configuration Updates
- description: Track who changed what configuration and when with full audit trail.
  name: Configuration Audit
- description: Manage configuration for containerized applications deployed on Kubernetes.
  name: Kubernetes Configuration Management
website: https://www.apolloconfig.com/
---
