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
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-11-28'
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
  slug: phala-apps-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: The apps-kms-info API from Phala Network — 1 operation(s) for apps-kms-info.
  name: Phala Network Apps Kms Info API
  slug: phala-apps-kms-info-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: The apps-pending-updates API from Phala Network — 2 operation(s) for apps-pending-updates.
  name: Phala Network Apps Pending Updates API
  slug: phala-apps-pending-updates-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  conformant_ops: 1
  description: Remote attestation and TEE verification endpoints
  name: Phala Network Attestations API
  slug: phala-attestations-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: Confidential Virtual Machine (CVM) lifecycle management on Phala Network
  name: Phala Network CVMs API
  slug: phala-cvms-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: The cvms-network-config API from Phala Network — 3 operation(s) for cvms-network-config.
  name: Phala Network Cvms Network Config API
  slug: phala-cvms-network-config-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  conformant_ops: 1
  description: Available hardware configurations for CVM deployment
  name: Phala Network Instance Types API
  slug: phala-instance-types-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  conformant_ops: 0
  description: Key Management Service — key derivation, on-chain anchoring, and inspection
  name: Phala Network KMS API
  slug: phala-kms-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: SSH public key management for CVM access
  name: Phala Network SSH Keys API
  slug: phala-ssh-keys-api
- baseURL: https://cloud-api.phala.com
  baseurl_source: declared
  description: Manage webhook endpoints and monitor delivery history
  name: Phala Network Webhooks API
  slug: phala-webhooks-api
artifact_total: 53
common:
- group: other
  href: https://artifacts.apis.io/phala/capabilities/phala-capability-edges.yml
  title: ''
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


  Phala Network''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, and 34 more developer resources.'
plans:
- name: Phala Network Plans Pricing
  plan_count: 10
  slug: phala-plans-pricing
random_paper: 24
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
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.5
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
    contract_quality: 69.4
    developer_ergonomics: 59.5
    discoverability: 85.7
    operational_transparency: 14.3
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
