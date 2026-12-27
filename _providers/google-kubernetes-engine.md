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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 126
  human_in_the_loop: 2
  name: Google Kubernetes Engine Agentic Access
  operation_count: 218
  slug: google-kubernetes-engine-agentic-access
  summary_line: 218 operations · 126 acting · 2 human-in-the-loop
api_count: 4
apis:
- baseURL: https://container.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Kubernetes Engine — 169 operation(s) for projects.
  name: Google Kubernetes Engine Projects API
  slug: google-kubernetes-engine-projects-api
artifact_total: 42
asyncapis:
- description: ''
  name: Google Kubernetes Engine Webhooks
  slug: google-kubernetes-engine-webhooks
collections:
- collection_type: open
  name: Google Kubernetes Engine Clusters API
  slug: open-google-kubernetes-engine-clusters-api
- collection_type: open
  name: Google Kubernetes Engine Clusters Google Kubernetes Engine API API
  slug: open-google-kubernetes-engine-google-kubernetes-engine-api-api
- collection_type: open
  name: Google Kubernetes Engine Clusters NodePools API
  slug: open-google-kubernetes-engine-nodepools-api
- collection_type: open
  name: Google Kubernetes Engine Clusters Operations API
  slug: open-google-kubernetes-engine-operations-api
- collection_type: open
  name: Google Kubernetes Engine Clusters ServerConfig API
  slug: open-google-kubernetes-engine-serverconfig-api
- collection_type: open
  name: Google Kubernetes Engine API
  slug: open-google-kubernetes-engine
common:
- group: design
  href: https://artifacts.apis.io/google-kubernetes-engine/rules/google-kubernetes-engine-rules.yml
  title: ''
  type: Spectral
  url: rules/google-kubernetes-engine-rules.yml
- group: design
  href: https://artifacts.apis.io/google-kubernetes-engine/json-ld/google-kubernetes-engine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-kubernetes-engine-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-kubernetes-engine/vocabulary/google-kubernetes-engine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-kubernetes-engine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-kubernetes-engine/asyncapi/google-kubernetes-engine-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/google-kubernetes-engine-webhooks.yml
- group: design
  href: https://artifacts.apis.io/google-kubernetes-engine/data-model/google-kubernetes-engine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-kubernetes-engine-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-kubernetes-engine/cli/google-kubernetes-engine-cli.yml
  title: ''
  type: CLI
  url: cli/google-kubernetes-engine-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-kubernetes-engine/changelog/google-kubernetes-engine-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-kubernetes-engine-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-kubernetes-engine/errors/google-kubernetes-engine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-kubernetes-engine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-kubernetes-engine/conformance/google-kubernetes-engine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-kubernetes-engine-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-kubernetes-engine/llms/google-kubernetes-engine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-kubernetes-engine-llms.txt
- group: build
  href: https://artifacts.apis.io/google-kubernetes-engine/mcp/google-kubernetes-engine-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-kubernetes-engine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-kubernetes-engine/mcp/google-kubernetes-engine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-kubernetes-engine-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-kubernetes-engine/well-known/google-kubernetes-engine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-kubernetes-engine-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-kubernetes-engine/hosts/google-kubernetes-engine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-kubernetes-engine-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-kubernetes-engine/packages/google-kubernetes-engine-packages.yml
  title: ''
  type: SDKs
  url: packages/google-kubernetes-engine-packages.yml
- group: build
  href: https://artifacts.apis.io/google-kubernetes-engine/packages/google-kubernetes-engine-packages.yml
  title: ''
  type: Packages
  url: packages/google-kubernetes-engine-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S2117149062:1794455836020999
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/docs/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/filestore/docs/reference/rest
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloud.google.cn/filestore/docs/reference/rest
- group: commercial
  href: https://artifacts.apis.io/google-kubernetes-engine/plans/google-kubernetes-engine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-kubernetes-engine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-kubernetes-engine/rate-limits/google-kubernetes-engine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-kubernetes-engine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-kubernetes-engine/finops/google-kubernetes-engine-finops.yml
  title: ''
  type: FinOps
  url: finops/google-kubernetes-engine-finops.yml
- group: other
  href: https://artifacts.apis.io/google-kubernetes-engine/capabilities/google-kubernetes-engine-capability-edges.yml
  title: Google Kubernetes Engine Business Capability Map
  type: CapabilityMap
  url: capabilities/google-kubernetes-engine-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-kubernetes-engine/agentic-access/google-kubernetes-engine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-kubernetes-engine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-kubernetes-engine/security/google-kubernetes-engine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-kubernetes-engine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-kubernetes-engine/security/google-kubernetes-engine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-kubernetes-engine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-kubernetes-engine/authentication/google-kubernetes-engine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-kubernetes-engine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-kubernetes-engine/scopes/google-kubernetes-engine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-kubernetes-engine-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/kubernetes-engine
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/kubernetes-engine/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/kubernetes-engine/pricing
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/products/containers-kubernetes
- group: start
  title: ''
  type: Signup
  url: https://console.cloud.google.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
created: '2026-03-26'
description: Google Kubernetes Engine (GKE) is a managed Kubernetes service on Google Cloud that provides a production-ready environment for deploying, managing, and scaling containerized applications. It offers autopilot and standard modes, built-in security, multi-cluster management, and seamless integration with Google Cloud services.
finops:
- has_sources: false
  method: generated
  name: Google Kubernetes Engine Finops
  primary_unit: request
  service_category: API
  slug: google-kubernetes-engine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-kubernetes-engine.png
json_schemas:
- name: Google Kubernetes Engine Cluster
  property_count: 14
  slug: gke-cluster
- name: BackupPlan
  property_count: 20
  slug: google-kubernetes-engine-backup-plan
- name: Backup
  property_count: 33
  slug: google-kubernetes-engine-backup
- name: BareMetalAdminCluster
  property_count: 29
  slug: google-kubernetes-engine-bare-metal-admin-cluster
- name: BareMetalCluster
  property_count: 33
  slug: google-kubernetes-engine-bare-metal-cluster
- name: Cluster
  property_count: 87
  slug: google-kubernetes-engine-cluster
- name: ListLocationsResponse
  property_count: 2
  slug: google-kubernetes-engine-list-locations-response
- name: ListMembershipFeaturesResponse
  property_count: 3
  slug: google-kubernetes-engine-list-membership-features-response
- name: ListOperationsResponse
  property_count: 3
  slug: google-kubernetes-engine-list-operations-response
- name: Location
  property_count: 5
  slug: google-kubernetes-engine-location
- name: MembershipFeature
  property_count: 8
  slug: google-kubernetes-engine-membership-feature
- name: NodePool
  property_count: 25
  slug: google-kubernetes-engine-node-pool
- name: Operation
  property_count: 15
  slug: google-kubernetes-engine-operation
- name: Policy
  property_count: 4
  slug: google-kubernetes-engine-policy
- name: RestorePlan
  property_count: 13
  slug: google-kubernetes-engine-restore-plan
- name: Restore
  property_count: 20
  slug: google-kubernetes-engine-restore
- name: SetLabelsRequest
  property_count: 6
  slug: google-kubernetes-engine-set-labels-request
- name: SetMonitoringServiceRequest
  property_count: 5
  slug: google-kubernetes-engine-set-monitoring-service-request
- name: UpdateNodePoolRequest
  property_count: 42
  slug: google-kubernetes-engine-update-node-pool-request
- name: VmwareAdminCluster
  property_count: 30
  slug: google-kubernetes-engine-vmware-admin-cluster
- name: VmwareCluster
  property_count: 33
  slug: google-kubernetes-engine-vmware-cluster
- name: VmwareNodePool
  property_count: 15
  slug: google-kubernetes-engine-vmware-node-pool
- name: VolumeBackup
  property_count: 15
  slug: google-kubernetes-engine-volume-backup
jsonld:
- class_count: 120
  name: Google Kubernetes Engine Context
  property_count: 422
  slug: google-kubernetes-engine-context
layout: provider
mcp_servers:
- description: Remote MCP server at container.googleapis.com requiring OAuth; 25 tools listed.
  name: Google Kubernetes Engine MCP server
  slug: google-kubernetes-engine-mcp-server
modified: '2026-09-16'
name: Google Kubernetes Engine
nav: Providers
network: true
overview: 'Google Kubernetes Engine publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Projects API. Tagged areas include Cloud-Native, Containers, Google Cloud, Kubernetes, and Managed Service.


  The Google Kubernetes Engine catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Google Kubernetes Engine''s developer surface includes CLI, changelog, sandbox, getting-started guide, API reference, authentication, documentation, and 35 more developer resources.'
plans:
- name: Google Kubernetes Engine Plans Pricing
  plan_count: 3
  slug: google-kubernetes-engine-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Google Kubernetes Engine Rate Limits
  slug: google-kubernetes-engine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Kubernetes Engine API Rules
  rule_count: 64
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 9
  slug: google-kubernetes-engine-rules
scopes:
- name: Google Kubernetes Engine Scopes
  scope_count: 3
  slug: google-kubernetes-engine-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.33
  coverage:
    artifact_dirs: 37
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 79.1
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-kubernetes-engine/google-kubernetes-engine-2026-06-20T182210.png
security:
- kind: authentication
  name: Google Kubernetes Engine Authentication
  slug: google-kubernetes-engine-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Kubernetes Engine Domain Security
  slug: google-kubernetes-engine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Kubernetes Engine Vulnerability Disclosure
  slug: google-kubernetes-engine-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-kubernetes-engine
tags:
- Cloud-Native
- Containers
- Google Cloud
- Kubernetes
- Managed Service
- Container Orchestration
website: https://cloud.google.com/kubernetes-engine
---
