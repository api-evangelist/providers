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
    cli: quarter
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
    openapi_examples: partial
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
  score: 26.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: VMware Tanzu Agentic Access
  operation_count: 16
  slug: vmware-tanzu-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 2
apis:
- baseURL: https://prod-2.nsxservicemesh.vmware.com
  baseurl_source: spec
  description: Exchange CSP API tokens for Bearer access tokens
  name: VMware Tanzu Authentication API
  slug: vmware-tanzu-authentication-api
- baseURL: https://prod-2.nsxservicemesh.vmware.com
  baseurl_source: spec
  description: Manage Kubernetes clusters onboarded to Tanzu Service Mesh
  name: VMware Tanzu Clusters API
  slug: vmware-tanzu-clusters-api
- baseURL: https://prod-2.nsxservicemesh.vmware.com
  baseurl_source: spec
  description: Manage global namespaces connecting workloads across clusters
  name: VMware Tanzu Global Namespaces API
  slug: vmware-tanzu-global-namespaces-api
- baseURL: https://prod-2.nsxservicemesh.vmware.com
  baseurl_source: spec
  description: Manage resource groups for policy enforcement and monitoring
  name: VMware Tanzu Resource Groups API
  slug: vmware-tanzu-resource-groups-api
- baseURL_template: https://{supervisor-ip}:6443
  baseurl_source: spec_template
  description: Create and manage TanzuKubernetesCluster resources
  name: VMware Tanzu Kubernetes Clusters API
  slug: vmware-tanzu-tanzu-kubernetes-clusters-api
artifact_total: 32
collections:
- collection_type: open
  name: VMware Tanzu Service Mesh Authentication API
  slug: open-vmware-tanzu-authentication-api
- collection_type: open
  name: VMware Tanzu Service Mesh Authentication Clusters API
  slug: open-vmware-tanzu-clusters-api
- collection_type: open
  name: VMware Tanzu Service Mesh Authentication Global Namespaces API
  slug: open-vmware-tanzu-global-namespaces-api
- collection_type: open
  name: VMware Tanzu Service Mesh Authentication Resource Groups API
  slug: open-vmware-tanzu-resource-groups-api
- collection_type: open
  name: VMware Tanzu Service Mesh API
  slug: open-vmware-tanzu-service-mesh
- collection_type: open
  name: VMware Tanzu Kubernetes Grid Tanzu Kubernetes Clusters API
  slug: open-vmware-tanzu-tanzu-kubernetes-clusters-api
common:
- group: design
  href: https://artifacts.apis.io/vmware-tanzu/rules/vmware-tanzu-rules.yml
  title: ''
  type: Spectral
  url: rules/vmware-tanzu-rules.yml
- group: design
  href: https://artifacts.apis.io/vmware-tanzu/rules/vmware-tanzu-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vmware-tanzu-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vmware-tanzu/json-ld/vmware-tanzu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vmware-tanzu-context.jsonld
- group: design
  href: https://artifacts.apis.io/vmware-tanzu/vocabulary/vmware-tanzu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vmware-tanzu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vmware-tanzu/data-model/vmware-tanzu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vmware-tanzu-data-model.yml
- group: build
  href: https://artifacts.apis.io/vmware-tanzu/cli/vmware-tanzu-cli.yml
  title: ''
  type: CLI
  url: cli/vmware-tanzu-cli.yml
- group: design
  href: https://artifacts.apis.io/vmware-tanzu/errors/vmware-tanzu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vmware-tanzu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vmware-tanzu/conformance/vmware-tanzu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vmware-tanzu-conformance.yml
- group: other
  href: https://artifacts.apis.io/vmware-tanzu/hosts/vmware-tanzu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vmware-tanzu-hosts.yml
- group: build
  href: https://artifacts.apis.io/vmware-tanzu/integrations/vmware-tanzu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vmware-tanzu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vmware-tanzu/vendors/vmware-tanzu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vmware-tanzu-vendors.yml
- group: build
  href: https://artifacts.apis.io/vmware-tanzu/packages/vmware-tanzu-packages.yml
  title: ''
  type: SDKs
  url: packages/vmware-tanzu-packages.yml
- group: build
  href: https://artifacts.apis.io/vmware-tanzu/packages/vmware-tanzu-packages.yml
  title: ''
  type: Packages
  url: packages/vmware-tanzu-packages.yml
- group: commercial
  href: https://artifacts.apis.io/vmware-tanzu/plans/vmware-tanzu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vmware-tanzu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vmware-tanzu/rate-limits/vmware-tanzu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vmware-tanzu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vmware-tanzu/finops/vmware-tanzu-finops.yml
  title: ''
  type: FinOps
  url: finops/vmware-tanzu-finops.yml
- group: other
  href: https://artifacts.apis.io/vmware-tanzu/capabilities/vmware-tanzu-capability-edges.yml
  title: VMware Tanzu Business Capability Map
  type: CapabilityMap
  url: capabilities/vmware-tanzu-capability-edges.yml
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
- group: agent
  href: https://artifacts.apis.io/vmware-tanzu/agentic-access/vmware-tanzu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vmware-tanzu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vmware-tanzu/security/vmware-tanzu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vmware-tanzu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vmware-tanzu/authentication/vmware-tanzu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vmware-tanzu-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vmware-tanzu
- group: company
  title: ''
  type: Website
  url: https://www.vmware.com/products/app-platform/tanzu
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vmware.com/en/VMware-Tanzu/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vmware-tanzu
- group: company
  title: ''
  type: Blog
  url: https://blogs.vmware.com/tanzu/
- group: docs
  title: ''
  type: Broadcom TechDocs
  url: https://techdocs.broadcom.com/us/en/vmware-tanzu.html
- group: build
  title: ''
  type: CLI
  url: https://github.com/vmware-tanzu/tanzu-cli
- group: other
  title: ''
  type: Velero
  url: https://github.com/vmware-tanzu/velero
- group: other
  title: ''
  type: Sonobuoy
  url: https://github.com/vmware-tanzu/sonobuoy
- group: other
  title: ''
  type: Cartographer
  url: https://github.com/vmware-tanzu/cartographer
crds:
- name: tanzukubernetescluster crd
  url: https://artifacts.apis.io/vmware-tanzu/crd/tanzukubernetescluster-crd.yaml
created: '2026-03-26'
description: VMware Tanzu (now part of Broadcom) is a portfolio of products for modernizing applications and infrastructure with a common approach to building, running, and managing Kubernetes across multi-cloud environments. Key APIs include the Tanzu Service Mesh REST API for cluster and global namespace management, Kubernetes CRD-based APIs for VM Operator, Projects Operator, and NSX Operator, and the Tanzu CLI plugin runtime.
examples:
- key_count: 5
  name: VMware Tanzu Kubernetes Grid Create Cluster Example
  slug: vmware-tanzu-kubernetes-grid-create-cluster-example
- key_count: 5
  name: VMware Tanzu Service Mesh List Clusters Example
  slug: vmware-tanzu-service-mesh-list-clusters-example
finops:
- has_sources: false
  method: generated
  name: VMware Tanzu Finops
  primary_unit: request
  service_category: API
  slug: vmware-tanzu-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vmware-tanzu.png
json_schemas:
- name: Tanzu Service Mesh Cluster
  property_count: 8
  slug: vmware-tanzu-cluster
- name: CreateGlobalNamespaceRequest
  property_count: 5
  slug: vmware-tanzu-create-global-namespace-request
- name: CreateResourceGroupRequest
  property_count: 4
  slug: vmware-tanzu-create-resource-group-request
- name: Tanzu Service Mesh Global Namespace
  property_count: 9
  slug: vmware-tanzu-global-namespace
- name: OnboardClusterRequest
  property_count: 3
  slug: vmware-tanzu-onboard-cluster-request
- name: ResourceGroup
  property_count: 5
  slug: vmware-tanzu-resource-group
- name: TanzuKubernetesClusterList
  property_count: 3
  slug: vmware-tanzu-tanzu-kubernetes-cluster-list
- name: TanzuKubernetesCluster
  property_count: 5
  slug: vmware-tanzu-tanzu-kubernetes-cluster
- name: TokenResponse
  property_count: 4
  slug: vmware-tanzu-token-response
json_structures:
- name: VMware Tanzu Cluster Structure
  property_count: 0
  slug: vmware-tanzu-cluster-structure
jsonld:
- class_count: 8
  name: Vmware Tanzu Context
  property_count: 25
  slug: vmware-tanzu-context
layout: provider
modified: '2026-09-16'
name: VMware Tanzu
nav: Providers
network: true
overview: 'VMware Tanzu publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Clusters API, Global Namespaces API, and 2 more. Tagged areas include Cloud-Native, Containers, Enterprise, Kubernetes, and Multi-Cloud.


  The VMware Tanzu catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  VMware Tanzu''s developer surface includes CLI, authentication, documentation, engineering blog, and 27 more developer resources.'
plans:
- name: VMware Tanzu Plans Pricing
  plan_count: 3
  slug: vmware-tanzu-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: VMware Tanzu Rate Limits
  slug: vmware-tanzu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VMware Tanzu — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vmware-tanzu-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: VMware Tanzu API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: vmware-tanzu-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.8
  coverage:
    artifact_dirs: 34
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vmware-tanzu/vmware-tanzu-2026-06-20T201119.png
security:
- kind: authentication
  name: VMware Tanzu Authentication
  slug: vmware-tanzu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: VMware Tanzu Domain Security
  slug: vmware-tanzu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vmware-tanzu
tags:
- Cloud-Native
- Containers
- Enterprise
- Kubernetes
- Multi-Cloud
- Service Mesh
- VMware
website: https://www.vmware.com/products/app-platform/tanzu
---
