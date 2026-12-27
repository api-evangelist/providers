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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 3
  name: Phala Network Agentic Access
  operation_count: 110
  slug: phala-agentic-access
  summary_line: 110 operations · 52 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: OpenAI-compatible confidential inference API (chat completions, responses, Anthropic-format messages, completions, embeddings, models) served from GPU TEEs, plus attestation report, signed receipt and
  name: Phala Private AI API
  slug: phala-private-ai-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: App template management and CVM deployment from app blueprints
  name: Phala Network Apps API
  phrasing_intents:
  - id: list_dstack_apps_api_v1_apps_get
    intent: List deployed apps
    question: Which apps have I deployed across my regions?
  - id: get_filter_options_api_v1_apps_filter_options_get
    intent: List filter options for apps
    question: What filter values can I pick when searching my apps?
  - id: get_dstack_app_api_v1_apps__app_id__get
    intent: Get an app's details
    question: What is the current CVM configuration of my app?
  - id: handle_get_app_cvms_api_v1_apps__app_id__cvms_get
    intent: List an app's CVM instances
    question: Which CVM instances are running under my app?
  - id: handle_replicate_cvm_api_v1_apps__app_id__cvms__vm_uuid__replicas_post
    intent: Replicate a CVM to a node
    question: How do I clone a CVM onto a target node?
  - id: handle_create_app_instance_api_v1_apps__app_id__instances_post
    intent: Deploy a new instance under an app
    question: How do I deploy a new CVM instance under an existing app?
  - id: get_device_allowlist_api_v1_apps__app_id__device_allowlist_get
    intent: Check an app's device allowlist
    question: Which devices are allowed to run my app's CVMs?
  - id: handle_get_app_attestation_api_v1_apps__app_id__attestations_get
    intent: Get an app's TEE attestation data
    question: What attestation quotes and KMS settings do my running CVMs have?
  phrasing_ops: 18
  slug: phala-apps-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: The apps-kms-info API from Phala Network — 1 operation(s) for apps-kms-info.
  name: Phala Network Apps Kms Info API
  phrasing_intents:
  - id: get_app_kms_info_api_v1_apps__app_id__kms_info_get
    intent: Get an app's on-chain KMS info
    question: Which chain and KMS contract does my app use?
  phrasing_ops: 1
  slug: phala-apps-kms-info-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: The apps-pending-updates API from Phala Network — 2 operation(s) for apps-pending-updates.
  name: Phala Network Apps Pending Updates API
  phrasing_intents:
  - id: get_pending_updates_api_v1_apps__app_id__pending_updates_get
    intent: List pending compose updates for an app
    question: Which compose updates are waiting to be applied to my app's CVMs?
  - id: get_pending_update_preview_api_v1_apps__app_id__pending_updates__vm_uuid___compose_hash__preview_get
    intent: Preview a pending compose update
    question: How do I diff the current and pending compose files before applying an update?
  phrasing_ops: 2
  slug: phala-apps-pending-updates-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  conformant_ops: 1
  description: Remote attestation and TEE verification endpoints
  name: Phala Network Attestations API
  phrasing_intents:
  - id: handle_upload_and_verify_api_v1_attestations_verify_post
    intent: Verify a TEE quote
    question: How do I verify a remote attestation quote from a TEE?
  - id: handle_list_recent_api_v1_attestations_recent_get
    intent: List recently uploaded quotes
    question: What quotes have been uploaded recently?
  - id: handle_view_api_v1_attestations_view__checksum__get
    intent: View a quote's verification status
    question: Has a particular quote been verified yet?
  - id: get_collateral_api_v1_attestations_collateral__checksum__get
    intent: Get TCB collateral for a quote
    question: Where do I get the TCB collateral data to verify a quote?
  - id: handle_get_raw_api_v1_attestations_raw__checksum__get
    intent: Download a raw quote
    question: Can I download the raw bytes of a quote?
  - id: handle_check_raw_file_api_v1_attestations_raw__checksum__head
    intent: Check a raw quote exists
    question: Is a raw quote file already stored for this checksum?
  - id: handle_list_ppids_api_v1_attestations_ppids_get
    intent: List node PPIDs
    question: Which node PPIDs are registered?
  - id: handle_list_device_ids_api_v1_attestations_device_ids_get
    intent: List node device IDs
    question: Which device IDs are in the nodes table?
  phrasing_ops: 9
  slug: phala-attestations-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: Confidential Virtual Machine (CVM) lifecycle management on Phala Network
  name: Phala Network CVMs API
  phrasing_intents:
  - id: handle_provision_cvm_for_eliza_api_v1_cvms_provision_eliza_post
    intent: Provision an Eliza tapp
    question: How do I validate an a16z Eliza characterfile before registering it on-chain?
  - id: handle_provision_cvm_api_v1_cvms_provision_post
    intent: Provision a DStack tapp
    question: How do I validate a Docker Compose file for a DStack tapp?
  - id: handle_create_cvm_for_workload_api_v1_cvms_workload_post
    intent: Create a GPU workload CVM
    question: How do I create a CVM for a large language model workload?
  - id: handle_create_cvm_from_povision_api_v1_cvms_post
    intent: Create a CVM from provisioned data
    question: How do I create a CVM using cached provision data?
  - id: handle_list_cvms_api_v1_cvms_get
    intent: List CVMs in the workspace
    question: Which confidential VMs are running in my workspace?
  - id: handle_create_eliza_from_provision_api_v1_cvms_eliza_post
    intent: Create an Eliza CVM from provision
    question: How do I spin up an Eliza CVM from a cached provision?
  - id: get_cvm_compose_file_api_v1_cvms__cvm_id__compose_file_get
    intent: Get a CVM's raw compose file
    question: What does the full Docker Compose file look like for my CVM?
  - id: trigger_cvm_compose_file_update_api_v1_cvms__cvm_id__compose_file_patch
    intent: Apply a provisioned compose file update
    question: How do I apply a provisioned compose file update to a CVM?
  phrasing_ops: 51
  slug: phala-cvms-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: The cvms-network-config API from Phala Network — 3 operation(s) for cvms-network-config.
  name: Phala Network Cvms Network Config API
  phrasing_intents:
  - id: handle_get_network_config_api_v1_cvms__cvm_id__network_config_get
    intent: Get a CVM's KMS and gateway URLs
    question: What KMS and gateway URLs does a CVM use?
  - id: handle_update_network_config_api_v1_cvms__cvm_id__network_config_patch
    intent: Update a CVM's KMS or gateway URLs
    question: How do I point a CVM at new KMS or gateway URLs?
  - id: handle_get_port_mappings_api_v1_cvms__cvm_id__ports_get
    intent: Get a CVM's port mappings
    question: Which ports are mapped on a CVM?
  - id: handle_set_port_mappings_api_v1_cvms__cvm_id__ports_put
    intent: Replace a CVM's port mappings
    question: How do I bulk-replace all ports exposed by a CVM?
  - id: handle_get_firewall_status_api_v1_cvms__cvm_id__firewall_status_get
    intent: Check firewall availability for a CVM
    question: Is the firewall available on the node hosting a CVM?
  phrasing_ops: 5
  slug: phala-cvms-network-config-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  conformant_ops: 1
  description: Available hardware configurations for CVM deployment
  name: Phala Network Instance Types API
  phrasing_intents:
  - id: list_all_families_api_v1_instance_types_get
    intent: List instance type families
    question: What instance type families are available for CVM deployment?
  - id: list_family_instance_types_api_v1_instance_types__family__get
    intent: List instance types in a family
    question: What instance types does a particular family offer?
  phrasing_ops: 2
  slug: phala-instance-types-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  conformant_ops: 0
  description: Key Management Service — key derivation, on-chain anchoring, and inspection
  name: Phala Network KMS API
  phrasing_intents:
  - id: list_kms_api_v1_kms_get
    intent: List KMS instances
    question: Which KMS instances are available for my team?
  - id: get_kms_info_api_v1_kms__kms_id__get
    intent: Get a KMS instance's details
    question: What are the details of a specific KMS instance?
  - id: get_app_env_encrypt_pubkey_api_v1_kms__kms_id__pubkey__app_id__get
    intent: Get the app encryption public key
    question: How do I encrypt environment variables before deploying an app?
  - id: get_next_app_id_api_v1_kms_phala_next_app_id_get
    intent: Predict the next app IDs
    question: What app IDs will my team get next?
  - id: inspect_kms_api_v1_kms__kms_id__info_get
    intent: Inspect a KMS instance in real time
    question: Is my KMS instance healthy right now?
  - id: get_kms_onchain_detail_api_v1_kms_on_chain__chain__get
    intent: Get on-chain KMS details for a chain
    question: Which KMS contracts exist on a given blockchain?
  phrasing_ops: 6
  slug: phala-kms-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: SSH public key management for CVM access
  name: Phala Network SSH Keys API
  phrasing_intents:
  - id: get_user_ssh_keys_api_v1_user_ssh_keys_get
    intent: List my SSH keys
    question: Which SSH public keys are stored on my account?
  - id: create_user_ssh_key_api_v1_user_ssh_keys_post
    intent: Add an SSH public key
    question: How do I add a new SSH key so I can log in to CVMs?
  - id: delete_user_ssh_key_api_v1_user_ssh_keys__key_id__delete
    intent: Delete an SSH key
    question: How do I remove an SSH key I no longer use?
  - id: import_github_profile_ssh_keys_api_v1_user_ssh_keys_github_profile_post
    intent: Import SSH keys from a GitHub profile
    question: Can I import the SSH keys from someone else's GitHub profile?
  - id: sync_github_ssh_keys_api_v1_user_ssh_keys_github_sync_post
    intent: Sync my GitHub SSH keys
    question: How do I keep my SSH keys in sync with my linked GitHub account?
  phrasing_ops: 5
  slug: phala-ssh-keys-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: Manage webhook endpoints and monitor delivery history
  name: Phala Network Webhooks API
  phrasing_intents:
  - id: list_webhooks_api_v1_workspace_webhooks_get
    intent: List workspace webhooks
    question: Which webhooks are configured in my workspace?
  - id: create_webhook_api_v1_workspace_webhooks_post
    intent: Create a workspace webhook
    question: How do I send Phala events to my own endpoint?
  - id: get_webhook_api_v1_workspace_webhooks__webhook_id__get
    intent: Get a webhook's details
    question: What URL and events does a specific webhook use?
  - id: update_webhook_api_v1_workspace_webhooks__webhook_id__put
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: delete_webhook_api_v1_workspace_webhooks__webhook_id__delete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: reveal_webhook_secret_api_v1_workspace_webhooks__webhook_id__reveal_secret_post
    intent: Reveal a webhook's secret
    question: How do I read the signing secret of a webhook?
  - id: rotate_webhook_secret_api_v1_workspace_webhooks__webhook_id__rotate_secret_post
    intent: Rotate a webhook's secret
    question: How do I rotate a webhook's signing secret?
  - id: test_webhook_api_v1_workspace_webhooks__webhook_id__test_post
    intent: Send a test event to a webhook
    question: Can I send a test event to check my webhook works?
  phrasing_ops: 11
  slug: phala-webhooks-api
artifact_total: 53
common:
- group: other
  href: https://artifacts.apis.io/phala/capabilities/phala-capability-edges.yml
  title: Phala Network Business Capability Map
  type: CapabilityMap
  url: capabilities/phala-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/phala/plans/phala-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phala-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/phala/scopes/phala-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/phala-scopes.yml
- group: agent
  href: https://artifacts.apis.io/phala/agentic-access/phala-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phala-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/phala/rules/phala-rules.yml
  title: ''
  type: Spectral
  url: rules/phala-rules.yml
- group: design
  href: https://artifacts.apis.io/phala/json-ld/phala-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phala-context.jsonld
- group: design
  href: https://artifacts.apis.io/phala/vocabulary/phala-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phala-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/phala/data-model/phala-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phala-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://phala.com/trust
- group: design
  href: https://artifacts.apis.io/phala/errors/phala-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phala-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phala/conformance/phala-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phala-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phala/llms/phala-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phala-llms.txt
- group: other
  href: https://artifacts.apis.io/phala/a2a/phala-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/phala-a2a.yml
- group: auth
  href: https://artifacts.apis.io/phala/well-known/phala-explorer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phala-explorer-security.txt
- group: agent
  href: https://artifacts.apis.io/phala/well-known/phala-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phala-well-known.yml
- group: other
  href: https://artifacts.apis.io/phala/hosts/phala-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phala-hosts.yml
- group: other
  href: https://artifacts.apis.io/phala/vendors/phala-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phala-vendors.yml
- group: build
  href: https://artifacts.apis.io/phala/packages/phala-packages.yml
  title: ''
  type: SDKs
  url: packages/phala-packages.yml
- group: build
  href: https://artifacts.apis.io/phala/packages/phala-packages.yml
  title: ''
  type: Packages
  url: packages/phala-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://phala.com/learn/tags/Security
- group: company
  title: ''
  type: Newsroom
  url: https://phala.com/tags/News
- group: auth
  href: https://artifacts.apis.io/phala/authentication/phala-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phala-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phala/security/phala-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phala-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phala/security/phala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phala.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.phala.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.phala.com/phala-cloud/phala-cloud-api/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://phala.com/tags/Developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.phala.com/phala-cloud/getting-started/attestation
- group: company
  title: ''
  type: Blog
  url: https://phala.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Phala-Network
- group: start
  title: ''
  type: Login
  url: https://cloud.phala.com/login
- group: start
  title: ''
  type: SignUp
  url: https://cloud.phala.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://phala.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phala.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phala.com/terms
- group: commercial
  href: https://artifacts.apis.io/phala/terms/phala-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phala-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phala/privacy/phala-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phala-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phala/compliance/phala-compliance.yml
  title: ''
  type: Attestations
  url: compliance/phala-compliance.yml
- group: other
  href: https://artifacts.apis.io/phala/eligibility/phala-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phala-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/phala/ai-preferences/phala-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/phala-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/phala-network/phala-cloud
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.phala.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.phala.com/.well-known/skills/index.json
created: '2026-10-13'
description: Phala Network (Phala Cloud) runs confidential computing infrastructure built on Trusted Execution Environments (Intel TDX, NVIDIA GPU TEE) and the open-source dstack framework. Developers deploy Docker workloads as confidential VMs (CVMs) through the Phala Cloud API, CLI and SDKs, verify them with remote attestation and on-chain KMS, and call attested Private AI models through an OpenAI-compatible inference API at inference.phala.com.
finops:
- has_sources: true
  method: derived
  name: Phala Network Finops
  primary_unit: hour
  service_category: ''
  slug: phala-finops
  template: false
image: https://phala.com/favicon.ico
json_schemas:
- name: AllFamiliesResponse
  property_count: 1
  slug: phala-all-families-response
- name: AppKmsInfoResponse
  property_count: 8
  slug: phala-app-kms-info-response
- name: Body_handle_upload_and_verify_api_v1_attestations_verify_post
  property_count: 2
  slug: phala-body-handle-upload-and-verify-api-v1-attestations-verify-post
- name: CVMInfoDetail
  property_count: 33
  slug: phala-cvminfo-detail
- name: FamilyInstanceTypesResponse
  property_count: 3
  slug: phala-family-instance-types-response
- name: FirewallStatusResponse
  property_count: 2
  slug: phala-firewall-status-response
- name: GithubProfileImportRequest
  property_count: 1
  slug: phala-github-profile-import-request
- name: GithubProfileImportResponse
  property_count: 4
  slug: phala-github-profile-import-response
- name: GithubSyncResponse
  property_count: 5
  slug: phala-github-sync-response
- name: KmsInspectResponse
  property_count: 11
  slug: phala-kms-inspect-response
- name: KmsListResponse
  property_count: 5
  slug: phala-kms-list-response
- name: KMSInfo
  property_count: 7
  slug: phala-kmsinfo
- name: NetworkConfigResponse
  property_count: 3
  slug: phala-network-config-response
- name: NodeRef
  property_count: 9
  slug: phala-node-ref
- name: OnChainKmsResponse
  property_count: 3
  slug: phala-on-chain-kms-response
- name: PendingUpdatePreview
  property_count: 4
  slug: phala-pending-update-preview
- name: PendingUpdatesResponse
  property_count: 1
  slug: phala-pending-updates-response
- name: PortMappingResponse
  property_count: 5
  slug: phala-port-mapping-response
- name: ProvisionComposeFileUpdateRequest
  property_count: 22
  slug: phala-provision-compose-file-update-request
- name: ProvisionDstackAppRequestV2
  property_count: 25
  slug: phala-provision-dstack-app-request-v2
- name: SshKeyCreateRequest
  property_count: 2
  slug: phala-ssh-key-create-request
- name: SshKeyResponse
  property_count: 11
  slug: phala-ssh-key-response
- name: CvmBasicInfo
  property_count: 28
  slug: phala-teehouse-api-routes-cvms-management-cvm-basic-info
- name: CVMInfo
  property_count: 32
  slug: phala-teehouse-api-routes-cvms-v20260121-schemas-cvminfo
- name: UpdateCvmRequest
  property_count: 15
  slug: phala-update-cvm-request
- name: UpdateNetworkConfigRequest
  property_count: 3
  slug: phala-update-network-config-request
- name: UpdatePortMappingsRequest
  property_count: 1
  slug: phala-update-port-mappings-request
- name: VerificationResponse
  property_count: 10
  slug: phala-verification-response
- name: WebhookCreateRequest
  property_count: 4
  slug: phala-webhook-create-request
- name: WebhookDeliveryResponse
  property_count: 12
  slug: phala-webhook-delivery-response
- name: WebhookResponse
  property_count: 8
  slug: phala-webhook-response
- name: WebhookStatsResponse
  property_count: 7
  slug: phala-webhook-stats-response
- name: WebhookUpdateRequest
  property_count: 4
  slug: phala-webhook-update-request
jsonld:
- class_count: 120
  name: Phala Context
  property_count: 355
  slug: phala-context
layout: provider
modified: '2026-10-13'
name: Phala Network
nav: Providers
network: true
overview: 'Phala Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Apps API, Apps Kms Info API, Apps Pending Updates API, and 8 more. Tagged areas include Company, Confidential Computing, Trusted Execution Environments, Inference, and Cloud Infrastructure.


  The Phala Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Phala Network''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, and 37 more developer resources.'
plans:
- name: Phala Network Plans Pricing
  plan_count: 10
  slug: phala-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Phala Network API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 1
  slug: phala-rules
scopes:
- name: Phala Network Scopes
  scope_count: 0
  slug: phala-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.23
      facet: regulatory
      mean: 15.1
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.06
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 64.4
    discoverability: 85.7
    operational_transparency: 14.3
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/phala/phala-2026-11-03T141144.png
security:
- kind: authentication
  name: Phala Network Authentication
  slug: phala-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Phala Network Domain Security
  slug: phala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Phala Network Trust Center
  slug: phala-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: phala
tags:
- Company
- Confidential Computing
- Trusted Execution Environments
- Inference
- Cloud Infrastructure
- Attestation
- LLM Router
website: https://phala.com
---
