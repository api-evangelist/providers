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
  band: agent-ready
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 2
  name: Oracle Container Engine for Kubernetes Agentic Access
  operation_count: 65
  slug: oracle-container-engine-agentic-access
  summary_line: 65 operations · 34 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://containerengine.us-ashburn-1.oci.oraclecloud.com/20180222
  baseurl_source: declared
  description: Cluster add-on management
  name: Oracle Container Engine for Kubernetes Add-ons API
  slug: oracle-container-engine-add-ons-api
- baseURL: https://containerengine.us-ashburn-1.oci.oraclecloud.com/20180222
  baseurl_source: declared
  description: Kubernetes cluster lifecycle management
  name: Oracle Container Engine for Kubernetes Clusters API
  slug: oracle-container-engine-clusters-api
- baseURL: https://containerengine.us-ashburn-1.oci.oraclecloud.com/20180222
  baseurl_source: declared
  description: Kubeconfig and cluster credentials
  name: Oracle Container Engine for Kubernetes Credentials API
  slug: oracle-container-engine-credentials-api
- baseURL: https://containerengine.us-ashburn-1.oci.oraclecloud.com/20180222
  baseurl_source: declared
  description: Worker node pool management
  name: Oracle Container Engine for Kubernetes Node Pools API
  slug: oracle-container-engine-node-pools-api
- baseURL: https://containerengine.us-ashburn-1.oci.oraclecloud.com/20180222
  baseurl_source: declared
  description: Serverless virtual node pool management
  name: Oracle Container Engine for Kubernetes Virtual Node Pools API
  slug: oracle-container-engine-virtual-node-pools-api
- baseURL: https://containerengine.us-ashburn-1.oci.oraclecloud.com/20180222
  baseurl_source: declared
  description: Asynchronous operation tracking
  name: Oracle Container Engine for Kubernetes Work Requests API
  slug: oracle-container-engine-work-requests-api
- baseURL: https://containerengine.us-ashburn-1.oci.oraclecloud.com/20180222
  baseurl_source: declared
  description: The complete Kubernetes Engine (Container Engine for Kubernetes) REST API, version 20180222, as published by Oracle on its OCI API Reference — 50 operations covering clusters, node pools, virtual node
  name: Oracle Kubernetes Engine API
  slug: oracle-container-engine-kubernetes-engine-api
artifact_total: 35
collections:
- collection_type: open
  name: Oracle Container Engine for Kubernetes (OKE) Add-ons API
  slug: open-oracle-container-engine-add-ons-api
- collection_type: open
  name: Oracle Container Engine for Kubernetes (OKE) Add-ons Clusters API
  slug: open-oracle-container-engine-clusters-api
- collection_type: open
  name: Oracle Container Engine for Kubernetes (OKE) Add-ons Credentials API
  slug: open-oracle-container-engine-credentials-api
- collection_type: open
  name: Oracle Container Engine for Kubernetes (OKE) Add-ons Node Pools API
  slug: open-oracle-container-engine-node-pools-api
- collection_type: open
  name: Oracle Container Engine for Kubernetes (OKE) Add-ons Virtual Node Pools API
  slug: open-oracle-container-engine-virtual-node-pools-api
- collection_type: open
  name: Oracle Container Engine for Kubernetes (OKE) Add-ons Work Requests API
  slug: open-oracle-container-engine-work-requests-api
- collection_type: open
  name: Oracle Container Engine for Kubernetes (OKE) API
  slug: open-oracle-container-engine
common:
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/human-capital-management/taleo/signin/
- group: design
  href: https://artifacts.apis.io/oracle-container-engine/rules/oracle-container-engine-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-container-engine-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-container-engine/json-ld/oracle-container-engine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-container-engine-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-container-engine/vocabulary/oracle-container-engine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-container-engine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-container-engine/data-model/oracle-container-engine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-container-engine-data-model.yml
- group: build
  href: https://artifacts.apis.io/oracle-container-engine/cli/oracle-container-engine-cli.yml
  title: ''
  type: CLI
  url: cli/oracle-container-engine-cli.yml
- group: design
  href: https://artifacts.apis.io/oracle-container-engine/errors/oracle-container-engine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-container-engine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-container-engine/conformance/oracle-container-engine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-container-engine-conformance.yml
- group: build
  href: https://artifacts.apis.io/oracle-container-engine/mcp/oracle-container-engine-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/oracle-container-engine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oracle-container-engine/mcp/oracle-container-engine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oracle-container-engine-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oracle-container-engine/well-known/oracle-container-engine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oracle-container-engine-well-known.yml
- group: other
  href: https://artifacts.apis.io/oracle-container-engine/hosts/oracle-container-engine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-container-engine-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-container-engine/vendors/oracle-container-engine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-container-engine-vendors.yml
- group: build
  href: https://artifacts.apis.io/oracle-container-engine/packages/oracle-container-engine-packages.yml
  title: ''
  type: SDKs
  url: packages/oracle-container-engine-packages.yml
- group: build
  href: https://artifacts.apis.io/oracle-container-engine/packages/oracle-container-engine-packages.yml
  title: ''
  type: Packages
  url: packages/oracle-container-engine-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/signin
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oracle.com/health/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oracle.com/health/whats-new/
- group: commercial
  href: https://artifacts.apis.io/oracle-container-engine/plans/oracle-container-engine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-container-engine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-container-engine/rate-limits/oracle-container-engine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-container-engine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-container-engine/finops/oracle-container-engine-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-container-engine-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-container-engine/capabilities/oracle-container-engine-capability-edges.yml
  title: Oracle Container Engine for Kubernetes Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-container-engine-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: agent
  href: https://artifacts.apis.io/oracle-container-engine/agentic-access/oracle-container-engine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-container-engine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-container-engine/security/oracle-container-engine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-container-engine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-container-engine/authentication/oracle-container-engine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-container-engine-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/cloud/cloud-native/container-engine-kubernetes/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en-us/iaas/Content/ContEng/home.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en-us/iaas/Content/ContEng/Concepts/contengoverview.htm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/cloud-native/container-engine-kubernetes/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/cloud-infrastructure/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: start
  title: ''
  type: Signup
  url: https://www.oracle.com/cloud/free/
created: '2026-03-26'
description: Oracle Container Engine for Kubernetes (OKE) is a managed Kubernetes service that simplifies the deployment, management, and scaling of containerized applications on Oracle Cloud Infrastructure with built-in security, high availability, and integration with OCI services.
finops:
- has_sources: false
  method: generated
  name: Oracle Container Engine for Kubernetes Finops
  primary_unit: request
  service_category: API
  slug: oracle-container-engine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-container-engine.png
json_schemas:
- name: Addon
  property_count: 5
  slug: oracle-container-engine-addon
- name: Cluster
  property_count: 10
  slug: oracle-container-engine-cluster
- name: ClusterSummary
  property_count: 6
  slug: oracle-container-engine-cluster-summary
- name: CreateClusterDetails
  property_count: 5
  slug: oracle-container-engine-create-cluster-details
- name: CreateNodePoolDetails
  property_count: 6
  slug: oracle-container-engine-create-node-pool-details
- name: InstallAddonDetails
  property_count: 3
  slug: oracle-container-engine-install-addon-details
- name: NodePool
  property_count: 12
  slug: oracle-container-engine-node-pool
- name: NodePoolSummary
  property_count: 7
  slug: oracle-container-engine-node-pool-summary
- name: UpdateClusterDetails
  property_count: 2
  slug: oracle-container-engine-update-cluster-details
- name: VirtualNodePoolSummary
  property_count: 7
  slug: oracle-container-engine-virtual-node-pool-summary
- name: WorkRequest
  property_count: 8
  slug: oracle-container-engine-work-request
- name: WorkRequestSummary
  property_count: 8
  slug: oracle-container-engine-work-request-summary
jsonld:
- class_count: 10
  name: Oracle Container Engine Context
  property_count: 26
  slug: oracle-container-engine-context
layout: provider
mcp_servers:
- description: MCP server; 2 tools listed. A candidate, not confirmed as published by the provider.
  name: Oracle Container Engine for Kubernetes MCP
  slug: oracle-container-engine-for-kubernetes-mcp
modified: '2026-08-21'
name: Oracle Container Engine for Kubernetes
nav: Providers
network: true
overview: 'Oracle Container Engine for Kubernetes publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Add-ons API, Clusters API, Credentials API, and 4 more. Tagged areas include Cloud, Containers, Kubernetes, Oracle, and Container Orchestration.


  The Oracle Container Engine for Kubernetes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oracle Container Engine for Kubernetes'' developer surface includes CLI, support, changelog, authentication, documentation, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: Oracle Container Engine for Kubernetes Plans Pricing
  plan_count: 3
  slug: oracle-container-engine-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Oracle Container Engine for Kubernetes Rate Limits
  slug: oracle-container-engine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Oracle Container Engine for Kubernetes API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 9
    warn: 6
  slug: oracle-container-engine-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.83
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 72.1
    discoverability: 65.0
    operational_transparency: 54.8
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 85.7
      derived: 0
      marker_coverage: 14.3
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oracle-container-engine/oracle-container-engine-2026-06-20T191124.png
security:
- kind: authentication
  name: Oracle Container Engine for Kubernetes Authentication
  slug: oracle-container-engine-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Oracle Container Engine for Kubernetes Domain Security
  slug: oracle-container-engine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-container-engine
tags:
- Cloud
- Containers
- Kubernetes
- Oracle
- Container Orchestration
website: https://www.oracle.com/cloud/cloud-native/container-engine-kubernetes/
---
