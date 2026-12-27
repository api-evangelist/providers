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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 322
  human_in_the_loop: 6
  name: Gcore Agentic Access
  operation_count: 585
  slug: gcore-agentic-access
  summary_line: 585 operations · 322 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  conformant_ops: 1
  description: Content delivery network resources, rules, origin groups, and purge.
  name: Gcore CDN API
  slug: gcore-cdn-api
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  description: Virtual machine instances, networks, and volumes.
  name: Gcore Cloud API
  slug: gcore-cloud-api
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  description: Managed authoritative DNS zones and RRSets.
  name: Gcore DNS API
  slug: gcore-dns-api
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  description: Serverless edge functions and applications.
  name: Gcore FastEdge API
  slug: gcore-fastedge-api
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  description: Everywhere Inference edge AI model deployments.
  name: Gcore Inference API
  slug: gcore-inference-api
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  description: S3-compatible and SFTP object storage.
  name: Gcore Storage API
  slug: gcore-storage-api
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  description: Video hosting (VOD) and live streaming.
  name: Gcore Streaming API
  slug: gcore-streaming-api
- baseURL: https://api.gcore.com/cdn
  baseurl_source: declared
  description: Web Application and API Protection domains.
  name: Gcore WAAP API
  slug: gcore-waap-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Bare Metal API from Gcore — 11 operation(s) for bare metal.
  name: Gcore Bare Metal API
  slug: gcore-bare-metal-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Container as a Service API from Gcore — 10 operation(s) for container as a service.
  name: Gcore Container as a Service API
  slug: gcore-container-as-a-service-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Cost Reports API from Gcore — 6 operation(s) for cost reports.
  name: Gcore Cost Reports API
  slug: gcore-cost-reports-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The DDoS Protection API from Gcore — 7 operation(s) for ddos protection.
  name: Gcore DDoS Protection API
  slug: gcore-ddos-protection-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Everywhere Inference API from Gcore — 18 operation(s) for everywhere inference.
  name: Gcore Everywhere Inference API
  slug: gcore-everywhere-inference-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Everywhere Inference Apps API from Gcore — 5 operation(s) for everywhere inference apps.
  name: Gcore Everywhere Inference Apps API
  slug: gcore-everywhere-inference-apps-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The File Shares API from Gcore — 10 operation(s) for file shares.
  name: Gcore File Shares API
  slug: gcore-file-shares-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Floating IPs API from Gcore — 10 operation(s) for floating ips.
  name: Gcore Floating IPs API
  slug: gcore-floating-ips-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Function as a Service API from Gcore — 10 operation(s) for function as a service.
  name: Gcore Function as a Service API
  slug: gcore-function-as-a-service-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The GPU Bare Metal API from Gcore — 39 operation(s) for gpu bare metal.
  name: Gcore GPU Bare Metal API
  slug: gcore-gpu-bare-metal-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The GPU Virtual API from Gcore — 14 operation(s) for gpu virtual.
  name: Gcore GPU Virtual API
  slug: gcore-gpu-virtual-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Images API from Gcore — 8 operation(s) for images.
  name: Gcore Images API
  slug: gcore-images-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Instances API from Gcore — 38 operation(s) for instances.
  name: Gcore Instances API
  slug: gcore-instances-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The IP Ranges API from Gcore — 1 operation(s) for ip ranges.
  name: Gcore IP Ranges API
  slug: gcore-ip-ranges-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Load Balancers API from Gcore — 31 operation(s) for load balancers.
  name: Gcore Load Balancers API
  slug: gcore-load-balancers-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Logging API from Gcore — 8 operation(s) for logging.
  name: Gcore Logging API
  slug: gcore-logging-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Managed Kubernetes API from Gcore — 19 operation(s) for managed kubernetes.
  name: Gcore Managed Kubernetes API
  slug: gcore-managed-kubernetes-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Managed PostgreSQL API from Gcore — 8 operation(s) for managed postgresql.
  name: Gcore Managed PostgreSQL API
  slug: gcore-managed-postgresql-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Networks API from Gcore — 11 operation(s) for networks.
  name: Gcore Networks API
  slug: gcore-networks-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Placement Groups API from Gcore — 2 operation(s) for placement groups.
  name: Gcore Placement Groups API
  slug: gcore-placement-groups-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Ports API from Gcore — 2 operation(s) for ports.
  name: Gcore Ports API
  slug: gcore-ports-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Pricing API from Gcore — 1 operation(s) for pricing.
  name: Gcore Pricing API
  slug: gcore-pricing-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Projects API from Gcore — 2 operation(s) for projects.
  name: Gcore Projects API
  slug: gcore-projects-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Quotas API from Gcore — 6 operation(s) for quotas.
  name: Gcore Quotas API
  slug: gcore-quotas-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Regions API from Gcore — 2 operation(s) for regions.
  name: Gcore Regions API
  slug: gcore-regions-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Registry API from Gcore — 13 operation(s) for registry.
  name: Gcore Registry API
  slug: gcore-registry-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Reservations API from Gcore — 1 operation(s) for reservations.
  name: Gcore Reservations API
  slug: gcore-reservations-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Reserved IPs API from Gcore — 6 operation(s) for reserved ips.
  name: Gcore Reserved IPs API
  slug: gcore-reserved-ips-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Routers API from Gcore — 6 operation(s) for routers.
  name: Gcore Routers API
  slug: gcore-routers-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Secrets API from Gcore — 3 operation(s) for secrets.
  name: Gcore Secrets API
  slug: gcore-secrets-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Security Groups API from Gcore — 12 operation(s) for security groups.
  name: Gcore Security Groups API
  slug: gcore-security-groups-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Snapshot Schedules API from Gcore — 10 operation(s) for snapshot schedules.
  name: Gcore Snapshot Schedules API
  slug: gcore-snapshot-schedules-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Snapshots API from Gcore — 4 operation(s) for snapshots.
  name: Gcore Snapshots API
  slug: gcore-snapshots-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The SSH Keys API from Gcore — 7 operation(s) for ssh keys.
  name: Gcore SSH Keys API
  slug: gcore-ssh-keys-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Tasks API from Gcore — 6 operation(s) for tasks.
  name: Gcore Tasks API
  slug: gcore-tasks-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The User Actions API from Gcore — 9 operation(s) for user actions.
  name: Gcore User Actions API
  slug: gcore-user-actions-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The User Role Assignments API from Gcore — 4 operation(s) for user role assignments.
  name: Gcore User Role Assignments API
  slug: gcore-user-role-assignments-api
- baseURL: https://api.___serverHost___/cloud
  baseurl_source: declared
  description: The Volumes API from Gcore — 12 operation(s) for volumes.
  name: Gcore Volumes API
  slug: gcore-volumes-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Advanced Rules API from Gcore, for advanced rules.
  name: Gcore Advanced Rules API
  slug: gcore-advanced-rules-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Analytics API from Gcore, for analytics.
  name: Gcore Analytics API
  slug: gcore-analytics-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The API Discovery API from Gcore, for api discovery.
  name: Gcore API Discovery API
  slug: gcore-api-discovery-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Custom Page Sets API from Gcore, for custom page sets.
  name: Gcore Custom Page Sets API
  slug: gcore-custom-page-sets-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Custom Rules API from Gcore, for custom rules.
  name: Gcore Custom Rules API
  slug: gcore-custom-rules-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Domains API from Gcore, for domains.
  name: Gcore Domains API
  slug: gcore-domains-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Firewall Rules API from Gcore, for firewall rules.
  name: Gcore Firewall Rules API
  slug: gcore-firewall-rules-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The IP Reputation API from Gcore, for ip reputation.
  name: Gcore IP Reputation API
  slug: gcore-ip-reputation-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The IP Spotlight API from Gcore, for ip spotlight.
  name: Gcore IP Spotlight API
  slug: gcore-ip-spotlight-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Network Organizations API from Gcore, for network organizations.
  name: Gcore Network Organizations API
  slug: gcore-network-organizations-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Policies API from Gcore, for policies.
  name: Gcore Policies API
  slug: gcore-policies-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Security Insights API from Gcore, for security insights.
  name: Gcore Security Insights API
  slug: gcore-security-insights-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The Tags API from Gcore, for tags.
  name: Gcore Tags API
  slug: gcore-tags-api
- baseURL: https://api.___serverHost___/waap/
  baseurl_source: declared
  description: The WAAP Service API from Gcore, for waap service.
  name: Gcore WAAP Service API
  slug: gcore-waap-service-api
artifact_total: 276
collections:
- collection_type: open
  name: Gcore CDN API
  slug: open-gcore-cdn-api
- collection_type: open
  name: Gcore CDN Cloud API
  slug: open-gcore-cloud-api
- collection_type: open
  name: Gcore CDN DNS API
  slug: open-gcore-dns-api
- collection_type: open
  name: Gcore CDN FastEdge API
  slug: open-gcore-fastedge-api
- collection_type: open
  name: Gcore CDN Inference API
  slug: open-gcore-inference-api
- collection_type: open
  name: Gcore CDN Storage API
  slug: open-gcore-storage-api
- collection_type: open
  name: Gcore CDN Streaming API
  slug: open-gcore-streaming-api
- collection_type: open
  name: Gcore CDN WAAP API
  slug: open-gcore-waap-api
- collection_type: open
  name: Gcore API
  slug: open-gcore
common:
- group: operate
  href: https://artifacts.apis.io/gcore/changelog/gcore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gcore-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://auth.gcore.com/login/signin?lang=en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.gcore.com
- group: other
  href: https://artifacts.apis.io/gcore/vendors/gcore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gcore-vendors.yml
- group: design
  href: https://artifacts.apis.io/gcore/rules/gcore-rules.yml
  title: ''
  type: Spectral
  url: rules/gcore-rules.yml
- group: design
  href: https://artifacts.apis.io/gcore/json-ld/gcore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gcore-context.jsonld
- group: design
  href: https://artifacts.apis.io/gcore/vocabulary/gcore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gcore-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gcore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gcore/data-model/gcore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gcore-data-model.yml
- group: design
  href: https://artifacts.apis.io/gcore/errors/gcore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gcore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gcore/conformance/gcore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gcore-conformance.yml
- group: other
  href: https://artifacts.apis.io/gcore/overlays/gcore-cdn-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gcore-cdn-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gcore/llms/gcore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gcore-llms.txt
- group: other
  href: https://artifacts.apis.io/gcore/a2a/gcore-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gcore-a2a.yml
- group: auth
  href: https://artifacts.apis.io/gcore/well-known/gcore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gcore-security.txt
- group: agent
  href: https://artifacts.apis.io/gcore/well-known/gcore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gcore-well-known.yml
- group: other
  href: https://artifacts.apis.io/gcore/hosts/gcore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gcore-hosts.yml
- group: build
  href: https://artifacts.apis.io/gcore/integrations/gcore-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gcore-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/gcore/packages/gcore-packages.yml
  title: ''
  type: SDKs
  url: packages/gcore-packages.yml
- group: build
  href: https://artifacts.apis.io/gcore/packages/gcore-packages.yml
  title: ''
  type: Packages
  url: packages/gcore-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.gcore.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://gcore.com/security/waf
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.gcore.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gcore.com/de/datenschutzrichtlinie
- group: company
  title: ''
  type: Newsroom
  url: https://gcore.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://roadmap.gcore.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gcore.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gcore.com/api-reference/dns/secondaryzones/get-secondary-zone-setup
- group: auth
  href: https://artifacts.apis.io/gcore/security/gcore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gcore-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://gcore.com/blog
- group: other
  href: https://artifacts.apis.io/gcore/vendor-facets/gcore-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/gcore-vendor-facets.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://gcore.com/pricing/edge-network
- group: other
  href: https://artifacts.apis.io/gcore/capabilities/gcore-capability-edges.yml
  title: Gcore Business Capability Map
  type: CapabilityMap
  url: capabilities/gcore-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gcore/agentic-access/gcore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gcore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gcore/security/gcore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gcore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gcore/authentication/gcore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gcore-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/G-Core
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gcore
- group: company
  title: ''
  type: Website
  url: https://gcore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gcore.com/docs/api-reference/overview
- group: commercial
  href: https://artifacts.apis.io/gcore/plans/gcore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gcore-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/gcore/finops/gcore-finops.yml
  title: ''
  type: FinOps
  url: finops/gcore-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/g-core/fastedge-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/g-core/gcore-mcp-server
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gcore.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-09'
  detail: Gcore WAAP API docs provide only HTML/markdown pages and no OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://gcore.com/docs/api-reference/waap
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-20'
description: Gcore is a global edge cloud, CDN, streaming, and AI infrastructure provider operating 210+ points of presence. A single REST platform at https://api.gcore.com (APIKey auth) spans content delivery, GPU cloud and bare-metal compute, S3-compatible object storage, managed DNS, video streaming and live, Everywhere Inference (edge AI), WAAP/DDoS security, and FastEdge serverless functions.
finops:
- has_sources: true
  method: generated
  name: Gcore Finops
  primary_unit: ''
  service_category: Compute and Networking
  slug: gcore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gcore.png
json_schemas:
- name: AccessStatusSerializer
  property_count: 3
  slug: gcore-access-status-serializer
- name: ActivateDeactivateProfileSerializer
  property_count: 2
  slug: gcore-activate-deactivate-profile-serializer
- name: AddRouterInterfaceSerializer
  property_count: 2
  slug: gcore-add-router-interface-serializer
- name: AIAppCatalog
  property_count: 7
  slug: gcore-aiapp-catalog
- name: AIClusterSerializer
  property_count: 20
  slug: gcore-aicluster-serializer
- name: AppDeploymentCreateRequest
  property_count: 5
  slug: gcore-app-deployment-create-request
- name: AppDeploymentPatchRequest
  property_count: 3
  slug: gcore-app-deployment-patch-request
- name: AppDeployment
  property_count: 6
  slug: gcore-app-deployment
- name: AppTemplateSerializer
  property_count: 17
  slug: gcore-app-template-serializer
- name: AssignmentSerializer
  property_count: 1
  slug: gcore-assignment-serializer
- name: Bare metal server
  property_count: 19
  slug: gcore-bare-metal-server-serializer
- name: BillingReservationV2CollectionResponseSerializer
  property_count: 2
  slug: gcore-billing-reservation-v2-collection-response-serializer
- name: BmCapacityResponse
  property_count: 2
  slug: gcore-bm-capacity-response
- name: CaasApiKeyCreateResultSerializer
  property_count: 9
  slug: gcore-caas-api-key-create-result-serializer
- name: CdnResourceCreate
  property_count: 5
  slug: gcore-cdn-resource-create
- name: CdnResource
  property_count: 8
  slug: gcore-cdn-resource
- name: CdnRuleCreate
  property_count: 5
  slug: gcore-cdn-rule-create
- name: CdnRule
  property_count: 6
  slug: gcore-cdn-rule
- name: ChangeFunctionSerializer
  property_count: 11
  slug: gcore-change-function-serializer
- name: CheckQuotaBeforeBMCreationSerializer
  property_count: 4
  slug: gcore-check-quota-before-bmcreation-serializer
- name: ClientProfileTemplateSerializerList
  property_count: 2
  slug: gcore-client-profile-template-serializer-list
- name: ClientUsersCollectionSerializer
  property_count: 2
  slug: gcore-client-users-collection-serializer
- name: ConnectedDevicesVIPCollectionSerializer
  property_count: 2
  slug: gcore-connected-devices-vipcollection-serializer
- name: ContainerCreateSerializer
  property_count: 13
  slug: gcore-container-create-serializer
- name: ContainerPatchSerializer
  property_count: 12
  slug: gcore-container-patch-serializer
- name: ContainerQuotaCheckSerializer
  property_count: 12
  slug: gcore-container-quota-check-serializer
- name: ContainerSerializer
  property_count: 20
  slug: gcore-container-serializer
- name: CostReportResourcesRequestSerializer
  property_count: 14
  slug: gcore-cost-report-resources-request-serializer
- name: CostReportResourcesResponseSerializer
  property_count: 3
  slug: gcore-cost-report-resources-response-serializer
- name: CostReportTotalsRequestSerializer
  property_count: 10
  slug: gcore-cost-report-totals-request-serializer
- name: CreateBareMetalServerSerializer
  property_count: 13
  slug: gcore-create-bare-metal-server-serializer
- name: CreateFloatingIPSerializer
  property_count: 3
  slug: gcore-create-floating-ipserializer
- name: CreateFunctionSerializer
  property_count: 11
  slug: gcore-create-function-serializer
- name: CreateInstanceSerializerV2
  property_count: 14
  slug: gcore-create-instance-serializer-v2
- name: Create Keypair schema (with project_id)
  property_count: 4
  slug: gcore-create-keypair-v2-serializer
- name: CreateLaasKafkaTopicSerializer
  property_count: 4
  slug: gcore-create-laas-kafka-topic-serializer
- name: CreateLbListenerSerializer
  property_count: 14
  slug: gcore-create-lb-listener-serializer
- name: CreateLifecyclePolicySerializer
  property_count: 5
  slug: gcore-create-lifecycle-policy-serializer
- name: CreateProjectSerializer
  property_count: 2
  slug: gcore-create-project-serializer
- name: CreateReservedFixedIpSerializer
  property_count: 0
  slug: gcore-create-reserved-fixed-ip-serializer
- name: CreateRouterSerializer
  property_count: 4
  slug: gcore-create-router-serializer
- name: CreateSecretSerializer
  property_count: 9
  slug: gcore-create-secret-serializer
- name: CreateSecretSerializerV2
  property_count: 3
  slug: gcore-create-secret-serializer-v2
- name: CreateSecurityGroupRuleSerializer
  property_count: 8
  slug: gcore-create-security-group-rule-serializer
- name: CreateSecurityGroupRuleSerializerV2
  property_count: 8
  slug: gcore-create-security-group-rule-serializer-v2
- name: Create placement group schema
  property_count: 2
  slug: gcore-create-server-group-serializer
- name: CreateSnapshotSerializer
  property_count: 4
  slug: gcore-create-snapshot-serializer
- name: CreateSubnetSerializer
  property_count: 11
  slug: gcore-create-subnet-serializer
- name: CreateTagsSerializer
  property_count: 0
  slug: gcore-create-tags-serializer
- name: Scheme for creating a subscription to user_action on RabbitMQ
  property_count: 4
  slug: gcore-create-user-action-subscription-mq-serializer
- name: Scheme for creating a subscription to user_action on webhook
  property_count: 3
  slug: gcore-create-user-action-subscription-serializer
- name: CreateVolumeSerializer
  property_count: 0
  slug: gcore-create-volume-serializer
- name: CreatedApiKeySerializer
  property_count: 7
  slug: gcore-created-api-key-serializer
- name: Created SSH key response object
  property_count: 9
  slug: gcore-created-sshkey-serializer
- name: DBAASPGConfiguration
  property_count: 3
  slug: gcore-dbaaspgconfiguration
- name: DDosPricingPreviewResponseSerializer
  property_count: 4
  slug: gcore-ddos-pricing-preview-response-serializer
- name: DeprecatedTasksAcknowledgeBodySerializer
  property_count: 1
  slug: gcore-deprecated-tasks-acknowledge-body-serializer
- name: DeprecatedUpdateFileShareSerializer
  property_count: 3
  slug: gcore-deprecated-update-file-share-serializer
- name: DetailedLbPoolMemberSerializer
  property_count: 11
  slug: gcore-detailed-lb-pool-member-serializer
- name: FastEdgeAppCreate
  property_count: 3
  slug: gcore-fast-edge-app-create
- name: FastEdgeApp
  property_count: 5
  slug: gcore-fast-edge-app
- name: FileShareSerializer
  property_count: 22
  slug: gcore-file-share-serializer
- name: FloatingIPSerializer
  property_count: 14
  slug: gcore-floating-ipserializer
- name: FunctionSerializer
  property_count: 18
  slug: gcore-function-serializer
- name: GlobalQuotas object
  property_count: 16
  slug: gcore-global-quotas-serializer
- name: GpuClusterRequiredQuotaSerializer
  property_count: 21
  slug: gcore-gpu-cluster-required-quota-serializer
- name: GpuImageSerializer
  property_count: 22
  slug: gcore-gpu-image-serializer
- name: GpuPricingCatalogSerializer
  property_count: 3
  slug: gcore-gpu-pricing-catalog-serializer
- name: GPUClusterServerSerializer
  property_count: 21
  slug: gcore-gpucluster-server-serializer
- name: ImageCreateFromVolumeSerializer
  property_count: 10
  slug: gcore-image-create-from-volume-serializer
- name: ImageDownloadSerializer
  property_count: 12
  slug: gcore-image-download-serializer
- name: Image schema
  property_count: 33
  slug: gcore-image-serializer
- name: InferenceApplicationPricingRequestSerializer
  property_count: 2
  slug: gcore-inference-application-pricing-request-serializer
- name: InferenceDeploymentCreate
  property_count: 6
  slug: gcore-inference-deployment-create
- name: InferenceDeployment
  property_count: 6
  slug: gcore-inference-deployment
- name: InferenceInstanceInSerializerV3
  property_count: 15
  slug: gcore-inference-instance-in-serializer-v3
- name: InferenceInstanceInUpdateSerializerV3
  property_count: 14
  slug: gcore-inference-instance-in-update-serializer-v3
- name: InferenceInstanceOutSerializerV3
  property_count: 20
  slug: gcore-inference-instance-out-serializer-v3
- name: InferenceRequiredQuotaSerializer
  property_count: 15
  slug: gcore-inference-required-quota-serializer
- name: InstanceCreate
  property_count: 5
  slug: gcore-instance-create
- name: InstancePricingPreviewV2RequestSerializer
  property_count: 5
  slug: gcore-instance-pricing-preview-v2-request-serializer
- name: InstancePricingPreviewV2ResponseSerializer
  property_count: 12
  slug: gcore-instance-pricing-preview-v2-response-serializer
- name: Instance
  property_count: 6
  slug: gcore-instance
- name: InstanceSerializer
  property_count: 22
  slug: gcore-instance-serializer
- name: IPRangesSerializer
  property_count: 1
  slug: gcore-ipranges-serializer
- name: ItemPriceResponseSerializer
  property_count: 7
  slug: gcore-item-price-response-serializer
- name: K8sClusterCreateV2Serializer
  property_count: 18
  slug: gcore-k8s-cluster-create-v2-serializer
- name: K8sClusterPoolCreateV2Serializer
  property_count: 14
  slug: gcore-k8s-cluster-pool-create-v2-serializer
- name: K8sClusterPoolV2Serializer
  property_count: 20
  slug: gcore-k8s-cluster-pool-v2-serializer
- name: K8sClusterQuotaResponseSerializer
  property_count: 66
  slug: gcore-k8s-cluster-quota-response-serializer
- name: K8sClusterUpdateV2Serializer
  property_count: 6
  slug: gcore-k8s-cluster-update-v2-serializer
- name: K8sClusterV2Serializer
  property_count: 24
  slug: gcore-k8s-cluster-v2-serializer
- name: Keypair response object
  property_count: 9
  slug: gcore-keypair-serializer
- name: L7PolicySerializer
  property_count: 17
  slug: gcore-l7-policy-serializer
- name: LaasHostsSerializer
  property_count: 3
  slug: gcore-laas-hosts-serializer
- name: LaasKafkaTopicSerializer
  property_count: 4
  slug: gcore-laas-kafka-topic-serializer
- name: LaasUserSerializer
  property_count: 2
  slug: gcore-laas-user-serializer
- name: LbListenerSerializer
  property_count: 21
  slug: gcore-lb-listener-serializer
- name: LbPoolInstanceSerializer
  property_count: 20
  slug: gcore-lb-pool-instance-serializer
- name: LifeCyclePolicyV2ResponseSerializer
  property_count: 9
  slug: gcore-life-cycle-policy-v2-response-serializer
- name: LifecyclePolicySerializer
  property_count: 9
  slug: gcore-lifecycle-policy-serializer
- name: LifecyclePolicyUsageSerializer
  property_count: 4
  slug: gcore-lifecycle-policy-usage-serializer
- name: Request to create LimitsRequest.
  property_count: 2
  slug: gcore-limits-request-create-serializer
- name: LimitsRequest object
  property_count: 7
  slug: gcore-limits-request-serializer
- name: ListProjectsSerializer
  property_count: 2
  slug: gcore-list-projects-serializer
- name: LoadbalancerSerializer
  property_count: 26
  slug: gcore-loadbalancer-serializer
- name: MLCatalogModelCardSerializerV3
  property_count: 18
  slug: gcore-mlcatalog-model-card-serializer-v3
- name: MutateClientProfileSerializer
  property_count: 3
  slug: gcore-mutate-client-profile-serializer
- name: NamespaceSerializer
  property_count: 7
  slug: gcore-namespace-serializer
- name: Network
  property_count: 5
  slug: gcore-network
- name: NetworkSerializer
  property_count: 18
  slug: gcore-network-serializer
- name: PatchFloatingIPSerializer
  property_count: 1
  slug: gcore-patch-floating-ipserializer
- name: PatchFloatingIPV2Serializer
  property_count: 3
  slug: gcore-patch-floating-ipv2-serializer
- name: PatchLaasStatusSerializer
  property_count: 2
  slug: gcore-patch-laas-status-serializer
- name: PatchPGClusterSerializer
  property_count: 7
  slug: gcore-patch-pgcluster-serializer
- name: PatchPortSerializer
  property_count: 5
  slug: gcore-patch-port-serializer
- name: PatchRouterSerializer
  property_count: 3
  slug: gcore-patch-router-serializer
- name: PatchRouterSerializerV2
  property_count: 3
  slug: gcore-patch-router-serializer-v2
- name: PatchScheduleSerializer
  property_count: 15
  slug: gcore-patch-schedule-serializer
- name: PGClusterCreateSerializer
  property_count: 8
  slug: gcore-pgcluster-create-serializer
- name: PortDetailSerializer
  property_count: 14
  slug: gcore-port-detail-serializer
- name: PortListSerializer
  property_count: 2
  slug: gcore-port-list-serializer
- name: PostgresClusterOverviewSerializer
  property_count: 10
  slug: gcore-postgres-cluster-overview-serializer
- name: ProjectSerializer
  property_count: 9
  slug: gcore-project-serializer
- name: PurgeRequest
  property_count: 2
  slug: gcore-purge-request
- name: QuotaNotificationThresholdSerializer
  property_count: 4
  slug: gcore-quota-notification-threshold-serializer
- name: QuotaThresholdSerializer
  property_count: 3
  slug: gcore-quota-threshold-serializer
- name: RegionCollectionSerializer
  property_count: 2
  slug: gcore-region-collection-serializer
- name: RegionRequestedQuotasSerializer
  property_count: 153
  slug: gcore-region-requested-quotas-serializer
- name: Region object
  property_count: 29
  slug: gcore-region-serializer
- name: RegionalQuotas object
  property_count: 105
  slug: gcore-regional-quotas-serializer
- name: RegistryQuotaCheckSerializer
  property_count: 6
  slug: gcore-registry-quota-check-serializer
- name: RegistrySerializer
  property_count: 8
  slug: gcore-registry-serializer
- name: RegistryUserCreateResponseSerializer
  property_count: 7
  slug: gcore-registry-user-create-response-serializer
- name: RegistryUserCreateSerializer
  property_count: 4
  slug: gcore-registry-user-create-serializer
- name: RegistryUserSerializer
  property_count: 6
  slug: gcore-registry-user-serializer
- name: RegistryUserUpdateResponseSerializer
  property_count: 7
  slug: gcore-registry-user-update-response-serializer
- name: AssignRoleRequestSchema schema
  property_count: 4
  slug: gcore-request-assignment-serializer
- name: ReservationCostReportTotalsRequestSerializer
  property_count: 9
  slug: gcore-reservation-cost-report-totals-request-serializer
- name: ReservedFixedIPSerializer
  property_count: 21
  slug: gcore-reserved-fixed-ipserializer
- name: RoleAssignmentCollectionSerializer
  property_count: 2
  slug: gcore-role-assignment-collection-serializer
- name: Role assignments schema
  property_count: 8
  slug: gcore-role-assignment-serializer
- name: RoleCollectionSerializer
  property_count: 2
  slug: gcore-role-collection-serializer
- name: RouterSerializer
  property_count: 14
  slug: gcore-router-serializer
- name: RRSetCreate
  property_count: 2
  slug: gcore-rrset-create
- name: RRSet
  property_count: 2
  slug: gcore-rrset
- name: SecretCollectionSerializer
  property_count: 2
  slug: gcore-secret-collection-serializer
- name: SecretSerializer
  property_count: 10
  slug: gcore-secret-serializer
- name: SecurityGroupRuleSerializer
  property_count: 13
  slug: gcore-security-group-rule-serializer
- name: SecurityGroupSerializer
  property_count: 11
  slug: gcore-security-group-serializer
- name: ServerGroupCollectionSerializer
  property_count: 2
  slug: gcore-server-group-collection-serializer
- name: Placement group schema
  property_count: 7
  slug: gcore-server-group-serializer
- name: SnapshotSerializer
  property_count: 14
  slug: gcore-snapshot-serializer
- name: SSH key response object
  property_count: 8
  slug: gcore-sshkey-serializer
- name: StorageCreate
  property_count: 3
  slug: gcore-storage-create
- name: Storage
  property_count: 5
  slug: gcore-storage
- name: StreamCreate
  property_count: 4
  slug: gcore-stream-create
- name: Stream
  property_count: 6
  slug: gcore-stream
- name: SubnetSerializer
  property_count: 20
  slug: gcore-subnet-serializer
- name: TagSerializer
  property_count: 3
  slug: gcore-tag-serializer
- name: TaskCollectionSerializer
  property_count: 2
  slug: gcore-task-collection-serializer
- name: TaskIDsSerializer
  property_count: 1
  slug: gcore-task-ids-serializer
- name: TaskResponse
  property_count: 1
  slug: gcore-task-response
- name: TaskSerializer
  property_count: 21
  slug: gcore-task-serializer
- name: Scheme for sending a test message to MQ
  property_count: 3
  slug: gcore-test-message-mqbody-serializer
- name: UpdateBareMetalServerSerializer
  property_count: 2
  slug: gcore-update-bare-metal-server-serializer
- name: UpdateFileShareSerializer
  property_count: 3
  slug: gcore-update-file-share-serializer
- name: UpdateGpuImageSerializer
  property_count: 4
  slug: gcore-update-gpu-image-serializer
- name: UpdateImageSerializer
  property_count: 7
  slug: gcore-update-image-serializer
- name: UpdateProjectSerializer
  property_count: 2
  slug: gcore-update-project-serializer
- name: UpdateSecurityGroupSerializer
  property_count: 3
  slug: gcore-update-security-group-serializer
- name: UpdateSecurityGroupSerializerV2
  property_count: 4
  slug: gcore-update-security-group-serializer-v2
- name: UpdateSnapshotSerializer
  property_count: 2
  slug: gcore-update-snapshot-serializer
- name: UpdateTagsSerializer
  property_count: 0
  slug: gcore-update-tags-serializer
- name: UpdateVolumeSerializer
  property_count: 2
  slug: gcore-update-volume-serializer
- name: UploadVirtualGpuImageSerializer
  property_count: 10
  slug: gcore-upload-virtual-gpu-image-serializer
- name: UsageReportRequestSerializer
  property_count: 12
  slug: gcore-usage-report-request-serializer
- name: UsageReportResponseSerializer
  property_count: 3
  slug: gcore-usage-report-response-serializer
- name: UserAction RabbitMQ subscription scheme
  property_count: 5
  slug: gcore-user-action-subscription-mq-response-serializer
- name: UserActionSubscriptionUpdateSerializer
  property_count: 4
  slug: gcore-user-action-subscription-update-serializer
- name: UserActionsSubscriptionMqCollectionSerializer
  property_count: 2
  slug: gcore-user-actions-subscription-mq-collection-serializer
- name: VideoCreate
  property_count: 2
  slug: gcore-video-create
- name: Video
  property_count: 5
  slug: gcore-video
- name: VIPAttachCandidateCollectionSerializer
  property_count: 2
  slug: gcore-vipattach-candidate-collection-serializer
- name: VirtualClusterSerializer
  property_count: 12
  slug: gcore-virtual-cluster-serializer
- name: VirtualGpuRequiredQuotaSerializer
  property_count: 27
  slug: gcore-virtual-gpu-required-quota-serializer
- name: VirtualGPUClusterPricingPreviewResponseSerializer
  property_count: 11
  slug: gcore-virtual-gpucluster-pricing-preview-response-serializer
- name: VolumeCreate
  property_count: 4
  slug: gcore-volume-create
- name: Volume
  property_count: 5
  slug: gcore-volume
- name: VolumeSerializer
  property_count: 19
  slug: gcore-volume-serializer
- name: WaapDomain
  property_count: 4
  slug: gcore-waap-domain
- name: ZoneCreate
  property_count: 1
  slug: gcore-zone-create
- name: Zone
  property_count: 4
  slug: gcore-zone
jsonld:
- class_count: 120
  name: Gcore Context
  property_count: 340
  slug: gcore-context
layout: provider
modified: '2026-10-06'
name: Gcore
nav: Providers
network: true
overview: 'Gcore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including CDN API, Cloud API, DNS API, and 57 more. Tagged areas include Edge Cloud, CDN, Streaming, Edge AI, and Infrastructure.


  The Gcore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gcore''s developer surface includes changelog, support, API reference, getting-started guide, engineering blog, pricing, authentication, and 38 more developer resources.'
plans:
- name: Gcore Plans Pricing
  plan_count: 10
  slug: gcore-plans-pricing
- name: Gcore Price Estimates
  plan_count: 0
  slug: gcore-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Gcore Rate Limits
  slug: gcore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Gcore API Rules
  rule_count: 61
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 15
  slug: gcore-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.06
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 65.7
    discoverability: 85.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 13.3
      derived: 0
      marker_coverage: 13.3
      total: 60
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/gcore/gcore-2026-06-20T181710.png
security:
- kind: authentication
  name: Gcore Authentication
  slug: gcore-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gcore Domain Security
  slug: gcore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gcore Vulnerability Disclosure
  slug: gcore-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: gcore-acknowledge-tasks
  slug: gcore-acknowledge-tasks
  url: https://artifacts.apis.io/gcore/skills/gcore-acknowledge-tasks.md
- name: gcore-assign-user-role
  slug: gcore-assign-user-role
  url: https://artifacts.apis.io/gcore/skills/gcore-assign-user-role.md
- name: gcore-create-project
  slug: gcore-create-project
  url: https://artifacts.apis.io/gcore/skills/gcore-create-project.md
- name: gcore-manage-logging-topics
  slug: gcore-manage-logging-topics
  url: https://artifacts.apis.io/gcore/skills/gcore-manage-logging-topics.md
slug: gcore
tags:
- Edge Cloud
- CDN
- Streaming
- Edge AI
- Infrastructure
website: https://gcore.com/
---
