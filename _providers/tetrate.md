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
    error_semantics: verified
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Tetrate Agentic Access
  operation_count: 39
  slug: tetrate-agentic-access
  summary_line: 39 operations · 22 acting
api_count: 1
apis:
- description: 'The Tetrate Service Bridge (TSB) Platform API provides programmatic management of the TSB control plane, including organizations, tenants, workspaces, and cluster onboarding. It exposes REST and gRPC '
  name: Tetrate Service Bridge Platform API
  slug: tsb-platform-api
- description: The TSB Gateway API manages ingress and egress gateway configuration for services in a Tetrate Service Bridge environment. It provides resources for defining gateway groups, IngressGateway, EgressGate
  name: Tetrate Service Bridge Gateway API
  slug: tsb-gateway-api
- description: The TSB Traffic API provides configuration resources for managing service-to-service traffic within a Tetrate Service Bridge workspace. It supports traffic groups, TrafficSetting, and ServiceRoute obj
  name: Tetrate Service Bridge Traffic API
  slug: tsb-traffic-api
- description: 'The TSB Security API provides configuration resources for enforcing security policies in a Tetrate Service Bridge environment. It includes security groups, SecuritySetting, and ServiceSecuritySetting '
  name: Tetrate Service Bridge Security API
  slug: tsb-security-api
- description: The TSB Observability API exposes metrics, topology, and service observability data for workloads managed by Tetrate Service Bridge. It provides access to service-level metrics, traffic telemetry, and
  name: Tetrate Service Bridge Observability API
  slug: tsb-observability-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage application objects
  name: Tetrate Applications API
  slug: tetrate-applications-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage onboarded Kubernetes clusters
  name: Tetrate Clusters API
  slug: tetrate-clusters-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage gateway groups and ingress/egress gateways
  name: Tetrate Gateway Groups API
  slug: tetrate-gateway-groups-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage TSB organizations
  name: Tetrate Organizations API
  slug: tetrate-organizations-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage roles, bindings, and access policies
  name: Tetrate RBAC API
  slug: tetrate-rbac-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage security settings and policies
  name: Tetrate Security Groups API
  slug: tetrate-security-groups-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage tenants within organizations
  name: Tetrate Tenants API
  slug: tetrate-tenants-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage traffic settings and service routes
  name: Tetrate Traffic Groups API
  slug: tetrate-traffic-groups-api
- baseURL: https://tsbhost:8443/v2
  baseurl_source: declared
  description: Manage workspaces within tenants
  name: Tetrate Workspaces API
  slug: tetrate-workspaces-api
- baseURL: https://docs.tetrate.io/
  baseurl_source: declared
  description: Manage API objects within applications
  name: Tetrate APIs API
  slug: tetrate-apis-api
artifact_total: 66
collections:
- collection_type: open
  name: Tetrate Service Bridge REST APIs API
  slug: open-tetrate-apis-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs Applications API
  slug: open-tetrate-applications-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs Clusters API
  slug: open-tetrate-clusters-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs Gateway Groups API
  slug: open-tetrate-gateway-groups-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs Organizations API
  slug: open-tetrate-organizations-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs RBAC API
  slug: open-tetrate-rbac-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs Security Groups API
  slug: open-tetrate-security-groups-api
- collection_type: open
  name: Tetrate Service Bridge REST API
  slug: open-tetrate-service-bridge
- collection_type: open
  name: Tetrate Service Bridge REST APIs Tenants API
  slug: open-tetrate-tenants-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs Traffic Groups API
  slug: open-tetrate-traffic-groups-api
- collection_type: open
  name: Tetrate Service Bridge REST APIs Workspaces API
  slug: open-tetrate-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/tetrate/plans/tetrate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tetrate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tetrate/rate-limits/tetrate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tetrate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tetrate/finops/tetrate-finops.yml
  title: ''
  type: FinOps
  url: finops/tetrate-finops.yml
- group: other
  href: https://artifacts.apis.io/tetrate/capabilities/tetrate-capability-edges.yml
  title: Tetrate Business Capability Map
  type: CapabilityMap
  url: capabilities/tetrate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tetrate/agentic-access/tetrate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tetrate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tetrate/security/tetrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tetrate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tetrate/authentication/tetrate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tetrate-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tetrate
- group: company
  title: ''
  type: Website
  url: https://tetrate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tetrate.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tetrate.io/service-bridge/latest/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://tetrate.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tetrateio
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tetrateio/tetrate
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tetrate.io/service-bridge/latest/release-notes/
- group: operate
  title: ''
  type: Support
  url: https://tetrate.io/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://tetrate.io/tetrate-service-bridge/
- group: operate
  title: ''
  type: Community
  url: https://tetrate.io/community/
- group: docs
  href: https://artifacts.apis.io/tetrate/openapi/_original/tetrate-service-bridge-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tetrate-service-bridge-openapi.yml
- group: docs
  href: https://artifacts.apis.io/tetrate/json-schema/tsb-resource-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tsb-resource-schema.json
- group: design
  href: https://artifacts.apis.io/tetrate/json-structure/tsb-resource-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tsb-resource-structure.json
- group: design
  href: https://artifacts.apis.io/tetrate/json-ld/tetrate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tetrate-context.jsonld
- group: design
  href: https://artifacts.apis.io/tetrate/vocabulary/tetrate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tetrate-vocabulary.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tetrateio/agent-router-models
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tetrateio/tetrate-model-provider-cursor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tetrateio/tetrate-model-provider
created: '2026-03-16'
description: Tetrate is an enterprise service mesh company that provides Tetrate Service Bridge (TSB), a multi-cluster, multi-cloud service mesh management platform built on Istio and Envoy Proxy. Tetrate offers management APIs for traffic, security, and observability across distributed microservice environments, as well as Tetrate Istio Distro (TID), a vetted upstream Istio distribution with FIPS-verified builds. TSB exposes a REST management plane API for programmatic control of organizations, tenants, workspaces, clusters, applications, gateways, traffic routing, and security policies.
examples:
- key_count: 2
  name: Tetrate Service Bridge Create Api Example
  slug: tetrate-service-bridge-create-api-example
- key_count: 2
  name: Tetrate Service Bridge Create Workspace Example
  slug: tetrate-service-bridge-create-workspace-example
- key_count: 2
  name: Tetrate Service Bridge List Tenants Example
  slug: tetrate-service-bridge-list-tenants-example
finops:
- has_sources: true
  method: generated
  name: Tetrate Finops
  primary_unit: ''
  service_category: AI Gateway / Governance
  slug: tetrate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tetrate.png
json_schemas:
- name: API
  property_count: 1
  slug: tetrate-api
- name: APIList
  property_count: 1
  slug: tetrate-apilist
- name: Application
  property_count: 1
  slug: tetrate-application
- name: ApplicationList
  property_count: 1
  slug: tetrate-applicationlist
- name: Cluster
  property_count: 1
  slug: tetrate-cluster
- name: ClusterList
  property_count: 1
  slug: tetrate-clusterlist
- name: Error
  property_count: 3
  slug: tetrate-error
- name: GatewayGroup
  property_count: 1
  slug: tetrate-gatewaygroup
- name: GatewayGroupList
  property_count: 1
  slug: tetrate-gatewaygrouplist
- name: HTTPEndpoint
  property_count: 3
  slug: tetrate-httpendpoint
- name: Organization
  property_count: 1
  slug: tetrate-organization
- name: OrganizationList
  property_count: 1
  slug: tetrate-organizationlist
- name: ResourceMeta
  property_count: 7
  slug: tetrate-resourcemeta
- name: Role
  property_count: 5
  slug: tetrate-role
- name: RoleList
  property_count: 1
  slug: tetrate-rolelist
- name: SecurityGroup
  property_count: 1
  slug: tetrate-securitygroup
- name: SecurityGroupList
  property_count: 1
  slug: tetrate-securitygrouplist
- name: Tenant
  property_count: 1
  slug: tetrate-tenant
- name: TenantList
  property_count: 1
  slug: tetrate-tenantlist
- name: TrafficGroup
  property_count: 1
  slug: tetrate-trafficgroup
- name: TrafficGroupList
  property_count: 1
  slug: tetrate-trafficgrouplist
- name: User
  property_count: 4
  slug: tetrate-user
- name: UserList
  property_count: 1
  slug: tetrate-userlist
- name: Workspace
  property_count: 1
  slug: tetrate-workspace
- name: WorkspaceList
  property_count: 1
  slug: tetrate-workspacelist
- name: TSB Resource
  property_count: 7
  slug: tsb-resource
json_structures:
- name: Tetrate Structure
  property_count: 0
  slug: tetrate-structure
- name: Tsb Resource Structure
  property_count: 0
  slug: tsb-resource-structure
jsonld:
- class_count: 10
  name: Tetrate Context
  property_count: 12
  slug: tetrate-context
layout: provider
modified: '2026-05-19'
name: Tetrate
nav: Providers
network: true
overview: 'Tetrate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Applications API, Clusters API, Gateway Groups API, and 12 more. Tagged areas include Enterprise, Envoy, Istio, Kubernetes, and Service Mesh.


  The Tetrate catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tetrate''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, support, pricing, and 19 more developer resources.'
plans:
- name: Tetrate Plans Pricing
  plan_count: 2
  slug: tetrate-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Tetrate Rate Limits
  slug: tetrate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Tetrate — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: tetrate-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Tetrate — service bridge rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: tetrate-service-bridge-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.4
    catalog_earned_first_party: 0.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 64.8
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tetrate/tetrate-2026-06-20T195201.png
security:
- kind: authentication
  name: Tetrate Authentication
  slug: tetrate-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Tetrate Domain Security
  slug: tetrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tetrate
tags:
- Enterprise
- Envoy
- Istio
- Kubernetes
- Service Mesh
website: https://tetrate.io/
---
