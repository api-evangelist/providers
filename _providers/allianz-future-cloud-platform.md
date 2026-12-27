---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    auth_clarity: negotiable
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Allianz Future Cloud Platform Agentic Access
  operation_count: 8
  slug: allianz-future-cloud-platform-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 5
apis:
- baseURL: https://platform.allianz.com/api/v1
  baseurl_source: declared
  description: Deployment lifecycle management operations
  name: Allianz Future Cloud Platform Deployments API
  slug: allianz-future-cloud-platform-deployments-api
- baseURL: https://platform.allianz.com/api/v1
  baseurl_source: declared
  description: Infrastructure provisioning and management operations
  name: Allianz Future Cloud Platform Infrastructure API
  slug: allianz-future-cloud-platform-infrastructure-api
- baseURL: https://platform.allianz.com/api/v1
  baseurl_source: declared
  description: Kubernetes namespace management operations
  name: Allianz Future Cloud Platform Namespaces API
  slug: allianz-future-cloud-platform-namespaces-api
- baseURL: https://platform.allianz.com/api/v1
  baseurl_source: declared
  description: Monitoring, metrics, and alerting configuration operations
  name: Allianz Future Cloud Platform Observability API
  slug: allianz-future-cloud-platform-observability-api
- baseURL: https://platform.allianz.com/api/v1
  baseurl_source: declared
  description: Service registration and management operations
  name: Allianz Future Cloud Platform Services API
  slug: allianz-future-cloud-platform-services-api
artifact_total: 74
collections:
- collection_type: open
  name: Allianz Future Cloud Platform Services Deployments API
  slug: open-allianz-future-cloud-platform-deployments-api
- collection_type: open
  name: Allianz Future Cloud Platform Services Deployments Infrastructure API
  slug: open-allianz-future-cloud-platform-infrastructure-api
- collection_type: open
  name: Allianz Future Cloud Platform Services Deployments Namespaces API
  slug: open-allianz-future-cloud-platform-namespaces-api
- collection_type: open
  name: Allianz Future Cloud Platform Services Deployments Observability API
  slug: open-allianz-future-cloud-platform-observability-api
- collection_type: open
  name: Allianz Future Cloud Platform Deployments Services API
  slug: open-allianz-future-cloud-platform-services-api
common:
- group: agent
  href: https://artifacts.apis.io/allianz-future-cloud-platform/mcp/allianz-future-cloud-platform-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/allianz-future-cloud-platform-mcp.yml
- group: other
  href: https://artifacts.apis.io/allianz-future-cloud-platform/overlays/allianz-future-cloud-platform-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allianz-future-cloud-platform-services-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/allianz-future-cloud-platform/agentic-access/allianz-future-cloud-platform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allianz-future-cloud-platform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/allianz-future-cloud-platform/security/allianz-future-cloud-platform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allianz-future-cloud-platform-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/allianz-future-cloud-platform/security/allianz-future-cloud-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allianz-future-cloud-platform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/allianz-future-cloud-platform/authentication/allianz-future-cloud-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allianz-future-cloud-platform-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allianz-future-cloud-platform/scopes/allianz-future-cloud-platform-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allianz-future-cloud-platform-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.allianz.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allianz
- group: docs
  title: ''
  type: Documentation
  url: https://architecture.cncf.io/architectures/allianz/
- group: design
  href: https://artifacts.apis.io/allianz-future-cloud-platform/rules/allianz-future-cloud-platform-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/allianz-future-cloud-platform-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/allianz-future-cloud-platform/vocabulary/allianz-future-cloud-platform-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/allianz-future-cloud-platform-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.allianz.com/en/press.html
- group: build
  href: https://artifacts.apis.io/allianz-future-cloud-platform/packages/allianz-future-cloud-platform-packages.yml
  title: ''
  type: Packages
  url: packages/allianz-future-cloud-platform-packages.yml
- group: agent
  href: https://artifacts.apis.io/allianz-future-cloud-platform/well-known/allianz-future-cloud-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allianz-future-cloud-platform-well-known.yml
- group: agent
  href: https://artifacts.apis.io/allianz-future-cloud-platform/llms/allianz-future-cloud-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allianz-future-cloud-platform-llms.txt
- group: design
  href: https://artifacts.apis.io/allianz-future-cloud-platform/lifecycle/allianz-future-cloud-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allianz-future-cloud-platform-lifecycle.yml
created: '2024-01-15'
description: The Allianz Future Cloud Platform is an internal developer platform powering cloud-native insurance microservices at Allianz. Built on Kubernetes and AWS, it provides platform engineering capabilities including service deployment, infrastructure management, observability, and GitOps automation across Allianz's global insurance operations.
examples:
- key_count: 3
  name: Platform Services Deploy Service Request Example
  slug: platform-services-deploy-service-request-example
- key_count: 9
  name: Platform Services Deployment Example
  slug: platform-services-deployment-example
- key_count: 2
  name: Platform Services Deployment List Example
  slug: platform-services-deployment-list-example
- key_count: 6
  name: Platform Services Infrastructure Resource Example
  slug: platform-services-infrastructure-resource-example
- key_count: 7
  name: Platform Services Metrics Response Example
  slug: platform-services-metrics-response-example
- key_count: 5
  name: Platform Services Namespace Example
  slug: platform-services-namespace-example
- key_count: 2
  name: Platform Services Namespace List Example
  slug: platform-services-namespace-list-example
- key_count: 4
  name: Platform Services Provision Resource Request Example
  slug: platform-services-provision-resource-request-example
- key_count: 5
  name: Platform Services Register Service Request Example
  slug: platform-services-register-service-request-example
- key_count: 4
  name: Platform Services Resource Requirements Example
  slug: platform-services-resource-requirements-example
- key_count: 10
  name: Platform Services Service Example
  slug: platform-services-service-example
- key_count: 2
  name: Platform Services Service List Example
  slug: platform-services-service-list-example
features:
- description: Internal developer platform built on Kubernetes (EKS) providing standardized deployment, scaling, and orchestration for insurance microservices.
  name: Kubernetes Platform Engineering
- description: ArgoCD and Tekton-based CI/CD pipelines enabling GitOps workflows for continuous delivery of insurance applications.
  name: GitOps Deployment
- description: Terraform and Crossplane-based infrastructure management enabling repeatable, auditable cloud resource provisioning.
  name: Infrastructure as Code
- description: Prometheus, Grafana, and OpenTelemetry based observability platform providing metrics, tracing, and alerting for platform services.
  name: Observability Stack
- description: Namespace-level multi-tenancy supporting multiple insurance product teams on shared Kubernetes infrastructure.
  name: Multi-tenant Architecture
- description: AWS MSK (Managed Kafka) for high-throughput event streaming between insurance microservices and downstream consumers.
  name: Event Streaming
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allianz-future-cloud-platform.png
integrations:
- description: Primary cloud provider with EKS, MSK, ElastiCache Redis, and storage services powering the platform.
  name: Amazon Web Services
- description: GitOps continuous delivery for declarative application deployment and state synchronization.
  name: ArgoCD
- description: Infrastructure as code for cloud resource provisioning and management integrated with Atlantis for PR automation.
  name: Terraform
- description: Multi-cloud resource management extending Kubernetes for cloud-agnostic infrastructure provisioning.
  name: Crossplane
- description: Distributed tracing and metrics collection across microservices for observability and performance analysis.
  name: OpenTelemetry
- description: AWS MSK for event-driven communication between insurance microservices and downstream systems.
  name: Apache Kafka
json_schemas:
- name: InfrastructureResource
  property_count: 6
  slug: allianz-future-cloud-platform-infrastructure-resource
- name: MetricsResponse
  property_count: 7
  slug: allianz-future-cloud-platform-metrics-response
- name: NamespaceList
  property_count: 2
  slug: allianz-future-cloud-platform-namespace-list
- name: ProvisionResourceRequest
  property_count: 4
  slug: allianz-future-cloud-platform-provision-resource-request
- name: DeployServiceRequest
  property_count: 3
  slug: platform-services-deploy-service-request
- name: DeploymentList
  property_count: 2
  slug: platform-services-deployment-list
- name: Deployment
  property_count: 9
  slug: platform-services-deployment
- name: InfrastructureResource
  property_count: 6
  slug: platform-services-infrastructure-resource
- name: MetricsResponse
  property_count: 7
  slug: platform-services-metrics-response
- name: NamespaceList
  property_count: 2
  slug: platform-services-namespace-list
- name: Namespace
  property_count: 5
  slug: platform-services-namespace
- name: ProvisionResourceRequest
  property_count: 4
  slug: platform-services-provision-resource-request
- name: RegisterServiceRequest
  property_count: 5
  slug: platform-services-register-service-request
- name: ResourceRequirements
  property_count: 4
  slug: platform-services-resource-requirements
- name: ServiceList
  property_count: 2
  slug: platform-services-service-list
- name: Service
  property_count: 10
  slug: platform-services-service
json_structures:
- name: Platform Services Deploy Service Request Structure
  property_count: 3
  slug: platform-services-deploy-service-request-structure
- name: Platform Services Deployment List Structure
  property_count: 2
  slug: platform-services-deployment-list-structure
- name: Platform Services Deployment Structure
  property_count: 9
  slug: platform-services-deployment-structure
- name: Platform Services Infrastructure Resource Structure
  property_count: 6
  slug: platform-services-infrastructure-resource-structure
- name: Platform Services Metrics Response Structure
  property_count: 7
  slug: platform-services-metrics-response-structure
- name: Platform Services Namespace List Structure
  property_count: 2
  slug: platform-services-namespace-list-structure
- name: Platform Services Namespace Structure
  property_count: 5
  slug: platform-services-namespace-structure
- name: Platform Services Provision Resource Request Structure
  property_count: 4
  slug: platform-services-provision-resource-request-structure
- name: Platform Services Register Service Request Structure
  property_count: 5
  slug: platform-services-register-service-request-structure
- name: Platform Services Resource Requirements Structure
  property_count: 4
  slug: platform-services-resource-requirements-structure
- name: Platform Services Service List Structure
  property_count: 2
  slug: platform-services-service-list-structure
- name: Platform Services Service Structure
  property_count: 10
  slug: platform-services-service-structure
jsonld:
- class_count: 12
  name: Allianz Future Cloud Platform Context
  property_count: 35
  slug: allianz-future-cloud-platform-context
layout: provider
modified: '2026-06-20'
name: Allianz Future Cloud Platform
nav: Providers
network: true
overview: 'Allianz Future Cloud Platform is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Deployments API, Infrastructure API, Namespaces API, and 2 more. Tagged areas include Cloud Platform, Enterprise, Financial Services, Insurance, and Platform Engineering.


  The Allianz Future Cloud Platform catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Allianz Future Cloud Platform''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Allianz Future Cloud Platform — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: allianz-future-cloud-platform-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Allianz Future Cloud Platform API Rules
  rule_count: 32
  severity_counts:
    error: 15
    hint: 0
    info: 3
    warn: 14
  slug: allianz-future-cloud-platform-spectral-rules
scopes:
- name: Allianz Future Cloud Platform Scopes
  scope_count: 6
  slug: allianz-future-cloud-platform-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 16.6
      score: 29.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.38
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 34.7
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 14.3
  previous_composite: 27.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allianz-future-cloud-platform/allianz-future-cloud-platform-2026-07-25T195701.png
security:
- kind: authentication
  name: Allianz Future Cloud Platform Authentication
  slug: allianz-future-cloud-platform-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Allianz Future Cloud Platform Domain Security
  slug: allianz-future-cloud-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Allianz Future Cloud Platform Vulnerability Disclosure
  slug: allianz-future-cloud-platform-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: allianz-future-cloud-platform
tags:
- Cloud Platform
- Enterprise
- Financial Services
- Insurance
- Platform Engineering
- Kubernetes
use_cases:
- description: Deploy and manage Kotlin and Java insurance microservices on the platform with standardized CI/CD pipelines and GitOps workflows.
  name: Insurance Microservice Deployment
- description: Onboard new insurance product teams onto the shared Kubernetes platform with pre-configured namespaces and RBAC policies.
  name: Platform Onboarding
- description: Configure monitoring dashboards and alerting for insurance services using the platform's built-in Prometheus and Grafana stack.
  name: Observability and Monitoring
- description: Provision cloud infrastructure resources using Terraform and Crossplane through the platform's infrastructure API.
  name: Infrastructure Provisioning
website: https://www.allianz.com/
---
