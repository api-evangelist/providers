---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: DataCrunch Agentic Access
  operation_count: 126
  slug: datacrunch-agentic-access
  summary_line: 126 operations · 57 acting
api_count: 1
apis:
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Balance API from DataCrunch — 1 operation(s) for balance.
  name: DataCrunch Balance API
  slug: datacrunch-balance-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Images API from DataCrunch — 2 operation(s) for images.
  name: DataCrunch Images API
  slug: datacrunch-images-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Instance Availability API from DataCrunch — 2 operation(s) for instance availability.
  name: DataCrunch Instance Availability API
  slug: datacrunch-instance-availability-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Instance Types API from DataCrunch — 1 operation(s) for instance types.
  name: DataCrunch Instance Types API
  slug: datacrunch-instance-types-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Instances API from DataCrunch — 2 operation(s) for instances.
  name: DataCrunch Instances API
  slug: datacrunch-instances-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Locations API from DataCrunch — 1 operation(s) for locations.
  name: DataCrunch Locations API
  slug: datacrunch-locations-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Serverless Containers API from DataCrunch — 8 operation(s) for serverless containers.
  name: DataCrunch Serverless Containers API
  slug: datacrunch-serverless-containers-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The SSH Keys API from DataCrunch — 2 operation(s) for ssh keys.
  name: DataCrunch SSH Keys API
  slug: datacrunch-ssh-keys-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Startup Scripts API from DataCrunch — 2 operation(s) for startup scripts.
  name: DataCrunch Startup Scripts API
  slug: datacrunch-startup-scripts-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Volumes API from DataCrunch — 4 operation(s) for volumes.
  name: DataCrunch Volumes API
  slug: datacrunch-volumes-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Authentication API from DataCrunch — 1 operation(s) for authentication.
  name: DataCrunch Authentication API
  slug: datacrunch-authentication-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Deploy and manage clusters. **Beta:** Clusters API is under active development and may change without notice.
  name: DataCrunch Clusters API
  slug: datacrunch-clusters-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Container Registry API from DataCrunch — 1 operation(s) for container registry.
  name: DataCrunch Container Registry API
  slug: datacrunch-container-registry-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Container Types API from DataCrunch — 1 operation(s) for container types.
  name: DataCrunch Container Types API
  slug: datacrunch-container-types-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Instance groups API from DataCrunch — 2 operation(s) for instance groups.
  name: DataCrunch Instance groups API
  slug: datacrunch-instance-groups-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: Operations related to activity journal and audit log for cloud resources. **Beta:** Journal and audit log API is under active development and may change without notice. Shows history of actions perfor
  name: DataCrunch Journal API
  slug: datacrunch-journal-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  conformant_ops: 3
  description: The Long Term API from DataCrunch — 3 operation(s) for long term.
  name: DataCrunch Long Term API
  slug: datacrunch-long-term-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Managed Endpoints API from DataCrunch — 1 operation(s) for managed endpoints.
  name: DataCrunch Managed Endpoints API
  slug: datacrunch-managed-endpoints-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: S3-compatible object storage. Manage access keys, and buckets. Read more about our object storage support [here](https://docs.verda.com/storage/object-storage). **Beta:** Object Storage API is under a
  name: DataCrunch Object Storage API
  slug: datacrunch-object-storage-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Private Networks (internal) API from DataCrunch — 4 operation(s) for private networks (internal).
  name: DataCrunch Private Networks (internal) API
  slug: datacrunch-private-networks-internal-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  description: The Serverless Jobs API from DataCrunch — 9 operation(s) for serverless jobs.
  name: DataCrunch Serverless Jobs API
  slug: datacrunch-serverless-jobs-api
- baseURL: https://api.datacrunch.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Volume Types API from DataCrunch — 1 operation(s) for volume types.
  name: DataCrunch Volume Types API
  slug: datacrunch-volume-types-api
artifact_total: 108
collections:
- collection_type: open
  name: DataCrunch Public Balance API
  slug: open-datacrunch-balance-api
- collection_type: open
  name: DataCrunch Public Balance Images API
  slug: open-datacrunch-images-api
- collection_type: open
  name: DataCrunch Public Balance Instance Availability API
  slug: open-datacrunch-instance-availability-api
- collection_type: open
  name: DataCrunch Public Balance Instance Types API
  slug: open-datacrunch-instance-types-api
- collection_type: open
  name: DataCrunch Public Balance Instances API
  slug: open-datacrunch-instances-api
- collection_type: open
  name: DataCrunch Public Balance Locations API
  slug: open-datacrunch-locations-api
- collection_type: open
  name: DataCrunch Public Balance OAuth API
  slug: open-datacrunch-oauth-api
- collection_type: open
  name: DataCrunch Public Balance Serverless Containers API
  slug: open-datacrunch-serverless-containers-api
- collection_type: open
  name: DataCrunch Public Balance SSH Keys API
  slug: open-datacrunch-ssh-keys-api
- collection_type: open
  name: DataCrunch Public Balance Startup Scripts API
  slug: open-datacrunch-startup-scripts-api
- collection_type: open
  name: DataCrunch Public Balance Volumes API
  slug: open-datacrunch-volumes-api
- collection_type: open
  name: DataCrunch Public API
  slug: open-datacrunch
common:
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-console-security.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-datacrunch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-datacrunch-security.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-api-datacrunch-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-api-datacrunch-io-security.txt
- group: start
  title: ''
  type: Login
  url: https://console.verda.com/signin
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-trust-security.txt
- group: design
  href: https://artifacts.apis.io/datacrunch/rules/datacrunch-rules.yml
  title: ''
  type: Spectral
  url: rules/datacrunch-rules.yml
- group: design
  href: https://artifacts.apis.io/datacrunch/json-ld/datacrunch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datacrunch-context.jsonld
- group: design
  href: https://artifacts.apis.io/datacrunch/vocabulary/datacrunch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datacrunch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datacrunch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datacrunch/data-model/datacrunch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datacrunch-data-model.yml
- group: build
  href: https://artifacts.apis.io/datacrunch/cli/datacrunch-cli.yml
  title: ''
  type: CLI
  url: cli/datacrunch-cli.yml
- group: operate
  href: https://artifacts.apis.io/datacrunch/changelog/datacrunch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datacrunch-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.datacrunch.io
- group: design
  href: https://artifacts.apis.io/datacrunch/errors/datacrunch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datacrunch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datacrunch/conformance/datacrunch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datacrunch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datacrunch/llms/datacrunch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datacrunch-llms.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-verda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-verda-security.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-security.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-docs-verda-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-docs-verda-com-security.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-api-verda-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-api-verda-com-security.txt
- group: auth
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/datacrunch-api-security.txt
- group: agent
  href: https://artifacts.apis.io/datacrunch/well-known/datacrunch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datacrunch-well-known.yml
- group: other
  href: https://artifacts.apis.io/datacrunch/hosts/datacrunch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datacrunch-hosts.yml
- group: build
  href: https://artifacts.apis.io/datacrunch/integrations/datacrunch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datacrunch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/datacrunch/vendors/datacrunch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datacrunch-vendors.yml
- group: build
  href: https://artifacts.apis.io/datacrunch/packages/datacrunch-packages.yml
  title: ''
  type: SDKs
  url: packages/datacrunch-packages.yml
- group: build
  href: https://artifacts.apis.io/datacrunch/packages/datacrunch-packages.yml
  title: ''
  type: Packages
  url: packages/datacrunch-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.verda.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verda.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verda.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://verda.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://verda.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.verda.com/welcome-to-verda/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verda.com/start-here/user-guides/quickstart/index
- group: docs
  title: ''
  type: APIReference
  url: https://api.verda.com/v1/docs
- group: other
  href: https://artifacts.apis.io/datacrunch/capabilities/datacrunch-capability-edges.yml
  title: DataCrunch Business Capability Map
  type: CapabilityMap
  url: capabilities/datacrunch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datacrunch/agentic-access/datacrunch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datacrunch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datacrunch/security/datacrunch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datacrunch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datacrunch/security/datacrunch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datacrunch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datacrunch/authentication/datacrunch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datacrunch-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DataCrunch-io
- group: company
  title: ''
  type: Website
  url: https://verda.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datacrunch.io/
- group: commercial
  href: https://artifacts.apis.io/datacrunch/plans/datacrunch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datacrunch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datacrunch/rate-limits/datacrunch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datacrunch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datacrunch/finops/datacrunch-finops.yml
  title: ''
  type: FinOps
  url: finops/datacrunch-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://verda.com/blog
coverage:
  checked: '2026-12-08'
  detail: Documentation redirects to a Gitbook site that returns 404 for API reference pages, providing no machine‑readable spec.
  evidence:
  - status: 307
    url: https://docs.datacrunch.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-21'
description: DataCrunch is a European (Finland-based) GPU cloud offering on-demand and reserved NVIDIA GPU instances (H200, H100, B200, A100, L40S, V100) plus a serverless inference and container deployment platform. Its REST API at https://api.datacrunch.io/v1 uses OAuth2 client-credentials to issue Bearer tokens and exposes instances, instance types, availability, images, SSH keys, startup scripts, volumes, balance, and serverless containers, with an OpenAI-compatible inference endpoint for deployed models.
finops:
- has_sources: true
  method: generated
  name: DataCrunch Finops
  primary_unit: ''
  service_category: Compute
  slug: datacrunch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datacrunch.png
json_schemas:
- name: AccessKeyPublicResponseDto
  property_count: 4
  slug: datacrunch-access-key-public-response-dto
- name: AddKeyDto
  property_count: 2
  slug: datacrunch-add-key-dto
- name: AddScriptDto
  property_count: 2
  slug: datacrunch-add-script-dto
- name: BalanceResponseDto
  property_count: 2
  slug: datacrunch-balance-response-dto
- name: BucketNameAvailabilityResponseDto
  property_count: 1
  slug: datacrunch-bucket-name-availability-response-dto
- name: BucketNameRequestDto
  property_count: 2
  slug: datacrunch-bucket-name-request-dto
- name: ClusterAvailabilityResponseDto
  property_count: 2
  slug: datacrunch-cluster-availability-response-dto
- name: ClusterType
  property_count: 13
  slug: datacrunch-cluster-type
- name: ContainerDeploymentTemplateDetailPublicApiDto
  property_count: 17
  slug: datacrunch-container-deployment-template-detail-public-api-dto
- name: ContainerDeploymentTemplatePublicApiDto
  property_count: 14
  slug: datacrunch-container-deployment-template-public-api-dto
- name: ContainerRegistryPricingResponseDto
  property_count: 2
  slug: datacrunch-container-registry-pricing-response-dto
- name: ContainerType
  property_count: 12
  slug: datacrunch-container-type
- name: CreateAccessKeyPublicDto
  property_count: 1
  slug: datacrunch-create-access-key-public-dto
- name: CreateAccessKeyPublicResponseDto
  property_count: 5
  slug: datacrunch-create-access-key-public-response-dto
- name: CreateDeploymentPublicApiDto
  property_count: 7
  slug: datacrunch-create-deployment-public-api-dto
- name: CreateInstanceGroupDto
  property_count: 5
  slug: datacrunch-create-instance-group-dto
- name: CreateRegistryCredentialsPublicApiDto
  property_count: 12
  slug: datacrunch-create-registry-credentials-public-api-dto
- name: CreateScaledJobDto
  property_count: 5
  slug: datacrunch-create-scaled-job-dto
- name: CreateVolumePublicDto
  property_count: 7
  slug: datacrunch-create-volume-public-dto
- name: DeleteKeysPublicDto
  property_count: 1
  slug: datacrunch-delete-keys-public-dto
- name: DeleteScriptsDto
  property_count: 1
  slug: datacrunch-delete-scripts-dto
- name: DeployClusterPublicDto
  property_count: 14
  slug: datacrunch-deploy-cluster-public-dto
- name: DeployContainerDeploymentTemplatePublicApiDto
  property_count: 7
  slug: datacrunch-deploy-container-deployment-template-public-api-dto
- name: DeployInstancePublicDto
  property_count: 16
  slug: datacrunch-deploy-instance-public-dto
- name: DeploymentLogEntryPublicApiResponseDto
  property_count: 4
  slug: datacrunch-deployment-log-entry-public-api-response-dto
- name: DownloadAuditLogParamsDto
  property_count: 4
  slug: datacrunch-download-audit-log-params-dto
- name: DownloadAuditLogResponseDto
  property_count: 2
  slug: datacrunch-download-audit-log-response-dto
- name: GetAccessTokenDto
  property_count: 3
  slug: datacrunch-get-access-token-dto
- name: GetAccessTokenResponseDto
  property_count: 5
  slug: datacrunch-get-access-token-response-dto
- name: GetActivityJournalResponseDto
  property_count: 26
  slug: datacrunch-get-activity-journal-response-dto
- name: GetAuditLogResponseListDto
  property_count: 2
  slug: datacrunch-get-audit-log-response-list-dto
- name: GetBucketResponseDto
  property_count: 5
  slug: datacrunch-get-bucket-response-dto
- name: GetClusterResponsePublicApiDto
  property_count: 26
  slug: datacrunch-get-cluster-response-public-api-dto
- name: GetInstanceResponsePublicApiDto
  property_count: 26
  slug: datacrunch-get-instance-response-public-api-dto
- name: GetKeysResponseDto
  property_count: 5
  slug: datacrunch-get-keys-response-dto
- name: GetScriptResponseDto
  property_count: 4
  slug: datacrunch-get-script-response-dto
- name: GetVolumeInTrashPublicResponseDto
  property_count: 19
  slug: datacrunch-get-volume-in-trash-public-response-dto
- name: GetVolumePublicResponseDto
  property_count: 23
  slug: datacrunch-get-volume-public-response-dto
- name: InstanceActionResultDto
  property_count: 5
  slug: datacrunch-instance-action-result-dto
- name: InstanceAvailabilityResponseDto
  property_count: 2
  slug: datacrunch-instance-availability-response-dto
- name: InstanceGroupResponseDto
  property_count: 12
  slug: datacrunch-instance-group-response-dto
- name: InstanceType
  property_count: 23
  slug: datacrunch-instance-type
- name: Location
  property_count: 3
  slug: datacrunch-location
- name: LongTermPeriodResponseDto
  property_count: 6
  slug: datacrunch-long-term-period-response-dto
- name: ManagedEndpointPrice
  property_count: 5
  slug: datacrunch-managed-endpoint-price
- name: Os
  property_count: 7
  slug: datacrunch-os
- name: PatchScaledJobDto
  property_count: 4
  slug: datacrunch-patch-scaled-job-dto
- name: PerformClusterActionsBulkDto
  property_count: 1
  slug: datacrunch-perform-cluster-actions-bulk-dto
- name: PerformInstanceActionPublicDto
  property_count: 4
  slug: datacrunch-perform-instance-action-public-dto
- name: PerformVolumeActionPublicDto
  property_count: 9
  slug: datacrunch-perform-volume-action-public-dto
- name: PrivateNetworkResponseDto
  property_count: 6
  slug: datacrunch-private-network-response-dto
- name: RefreshAccessTokenPublicApiDto
  property_count: 2
  slug: datacrunch-refresh-access-token-public-api-dto
- name: ScaledJobResponseDto
  property_count: 7
  slug: datacrunch-scaled-job-response-dto
- name: ScaledJobShortInfoResponseDto
  property_count: 4
  slug: datacrunch-scaled-job-short-info-response-dto
- name: ScalingOptionsPublicApiDto
  property_count: 7
  slug: datacrunch-scaling-options-public-api-dto
- name: SubnetResponseDto
  property_count: 10
  slug: datacrunch-subnet-response-dto
- name: SystemLogEntryPublicApiResponseDto
  property_count: 5
  slug: datacrunch-system-log-entry-public-api-response-dto
- name: TagDto
  property_count: 2
  slug: datacrunch-tag-dto
- name: TagResponseDto
  property_count: 3
  slug: datacrunch-tag-response-dto
- name: UpdateInstanceGroupDto
  property_count: 3
  slug: datacrunch-update-instance-group-dto
- name: VolumeType
  property_count: 8
  slug: datacrunch-volume-type
jsonld:
- class_count: 120
  name: Datacrunch Context
  property_count: 229
  slug: datacrunch-context
layout: provider
modified: '2026-06-21'
name: DataCrunch
nav: Providers
network: true
overview: 'DataCrunch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Balance API, Images API, Instance Availability API, and 19 more. Tagged areas include GPU Cloud, Infrastructure, Compute, Inference, and Serverless.


  The DataCrunch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DataCrunch''s developer surface includes CLI, changelog, pricing, getting-started guide, API reference, authentication, documentation, and 41 more developer resources.'
plans:
- name: DataCrunch Plans Pricing
  plan_count: 4
  slug: datacrunch-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: DataCrunch Rate Limits
  slug: datacrunch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: DataCrunch API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 5
  slug: datacrunch-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.31
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 79.4
    developer_ergonomics: 61.0
    discoverability: 85.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datacrunch/datacrunch-2026-07-25T211313.png
security:
- kind: authentication
  name: DataCrunch Authentication
  slug: datacrunch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DataCrunch Domain Security
  slug: datacrunch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DataCrunch Vulnerability Disclosure
  slug: datacrunch-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: datacrunch-create-and-monitor-scaled-job
  slug: datacrunch-create-and-monitor-scaled-job
  url: https://artifacts.apis.io/datacrunch/skills/datacrunch-create-and-monitor-scaled-job.md
- name: datacrunch-deploy-and-manage-cluster
  slug: datacrunch-deploy-and-manage-cluster
  url: https://artifacts.apis.io/datacrunch/skills/datacrunch-deploy-and-manage-cluster.md
- name: datacrunch-deploy-and-tag-instance
  slug: datacrunch-deploy-and-tag-instance
  url: https://artifacts.apis.io/datacrunch/skills/datacrunch-deploy-and-tag-instance.md
- name: datacrunch-object-storage-create-bucket
  slug: datacrunch-object-storage-create-bucket
  url: https://artifacts.apis.io/datacrunch/skills/datacrunch-object-storage-create-bucket.md
slug: datacrunch
tags:
- GPU Cloud
- Infrastructure
- Compute
- Inference
- Serverless
- Europe
website: https://verda.com
---
