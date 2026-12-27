---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 20.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Lit Protocol Agentic Access
  operation_count: 43
  slug: lit-protocol-agentic-access
  summary_line: 43 operations · 24 acting
api_count: 1
apis:
- description: 'Threshold-cryptography network of Lit nodes accessed via the Lit JS SDK for signing, encryption, decryption, and Lit Action execution. Direct REST access is via the Chipotle API; raw node JSON-RPC is '
  name: Lit Network Node JSON-RPC (SDK-mediated)
  slug: network-rpc
- baseURL: https://api.chipotle.litprotocol.com/core/v1
  baseurl_source: declared
  description: The Account Management API from Lit Protocol — 28 operation(s) for account management.
  name: Lit Protocol Account Management API
  slug: lit-protocol-account-management-api
- baseURL: https://api.chipotle.litprotocol.com/core/v1
  baseurl_source: declared
  description: The Actions API from Lit Protocol — 1 operation(s) for actions.
  name: Lit Protocol Actions API
  slug: lit-protocol-actions-api
- baseURL: https://api.chipotle.litprotocol.com/core/v1
  baseurl_source: declared
  description: The Billing API from Lit Protocol — 4 operation(s) for billing.
  name: Lit Protocol Billing API
  slug: lit-protocol-billing-api
- baseURL: https://api.chipotle.litprotocol.com/core/v1
  baseurl_source: declared
  description: The Configuration API from Lit Protocol — 4 operation(s) for configuration.
  name: Lit Protocol Configuration API
  slug: lit-protocol-configuration-api
artifact_total: 57
collections:
- collection_type: open
  name: lit-api-server Account Management API
  slug: open-lit-protocol-account-management-api
- collection_type: open
  name: lit-api-server Account Management Actions API
  slug: open-lit-protocol-actions-api
- collection_type: open
  name: lit-api-server Account Management Billing API
  slug: open-lit-protocol-billing-api
- collection_type: open
  name: lit-api-server Account Management Configuration API
  slug: open-lit-protocol-configuration-api
- collection_type: open
  name: lit-api-server
  slug: open-lit-protocol-core-v1
common:
- group: other
  href: https://artifacts.apis.io/lit-protocol/capabilities/lit-protocol-capability-edges.yml
  title: Lit Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/lit-protocol-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lit-protocol/agentic-access/lit-protocol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lit-protocol-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lit-protocol/security/lit-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lit-protocol-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LIT-Protocol
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lit-protocol
- group: company
  title: ''
  type: Website
  url: https://www.litprotocol.com/
- group: commercial
  href: https://artifacts.apis.io/lit-protocol/plans/lit-protocol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lit-protocol-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lit-protocol/rate-limits/lit-protocol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lit-protocol-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lit-protocol/finops/lit-protocol-finops.yml
  title: ''
  type: FinOps
  url: finops/lit-protocol-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.litprotocol.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://spark.litprotocol.com/rss/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lit-protocol/skills
created: '2026-05-08'
description: Lit Protocol is a decentralized key management network providing Programmable Key Pairs (PKPs), Lit Actions (off-chain JS execution), threshold encryption, and access-control conditions. The Chipotle Express API exposes account, PKP, and Lit Action management as REST endpoints alongside the JavaScript SDK.
finops:
- has_sources: true
  method: generated
  name: Lit Protocol Finops
  primary_unit: ''
  service_category: Web3
  slug: lit-protocol-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lit-protocol.png
json_schemas:
- name: AccountOpResponse
  property_count: 1
  slug: lit-protocol-accountopresponse
- name: AddActionRequest
  property_count: 3
  slug: lit-protocol-addactionrequest
- name: AddActionToGroupRequest
  property_count: 2
  slug: lit-protocol-addactiontogrouprequest
- name: AddGroupRequest
  property_count: 4
  slug: lit-protocol-addgrouprequest
- name: AddGroupResponse
  property_count: 2
  slug: lit-protocol-addgroupresponse
- name: AddPkpToGroupRequest
  property_count: 2
  slug: lit-protocol-addpkptogrouprequest
- name: AddUsageApiKeyRequest
  property_count: 9
  slug: lit-protocol-addusageapikeyrequest
- name: AddUsageApiKeyResponse
  property_count: 2
  slug: lit-protocol-addusageapikeyresponse
- name: AddUsageApiKeyWithSignatureRequest
  property_count: 2
  slug: lit-protocol-addusageapikeywithsignaturerequest
- name: AddUsageApiKeyWithSignatureResponse
  property_count: 3
  slug: lit-protocol-addusageapikeywithsignatureresponse
- name: ApiKeyItem
  property_count: 13
  slug: lit-protocol-apikeyitem
- name: BillingBalanceResponse
  property_count: 2
  slug: lit-protocol-billingbalanceresponse
- name: ChainConfigKeysResponse
  property_count: 1
  slug: lit-protocol-chainconfigkeysresponse
- name: ConfirmPaymentRequest
  property_count: 1
  slug: lit-protocol-confirmpaymentrequest
- name: ConvertToChainSecuredAccountRequest
  property_count: 3
  slug: lit-protocol-converttochainsecuredaccountrequest
- name: CreatePaymentIntentRequest
  property_count: 1
  slug: lit-protocol-createpaymentintentrequest
- name: CreatePaymentIntentResponse
  property_count: 2
  slug: lit-protocol-createpaymentintentresponse
- name: CreateWalletResponse
  property_count: 1
  slug: lit-protocol-createwalletresponse
- name: CreateWalletWithSignatureRequest
  property_count: 2
  slug: lit-protocol-createwalletwithsignaturerequest
- name: CreateWalletWithSignatureResponse
  property_count: 2
  slug: lit-protocol-createwalletwithsignatureresponse
- name: DeleteActionRequest
  property_count: 1
  slug: lit-protocol-deleteactionrequest
- name: ErrMessage
  property_count: 0
  slug: lit-protocol-errmessage
- name: ListMetadataItem
  property_count: 3
  slug: lit-protocol-listmetadataitem
- name: LitActionClientConfigResponse
  property_count: 10
  slug: lit-protocol-litactionclientconfigresponse
- name: LitActionRequest
  property_count: 3
  slug: lit-protocol-litactionrequest
- name: LitActionResponse
  property_count: 3
  slug: lit-protocol-litactionresponse
- name: NewAccountRequest
  property_count: 3
  slug: lit-protocol-newaccountrequest
- name: NewAccountResponse
  property_count: 2
  slug: lit-protocol-newaccountresponse
- name: NodeChainConfigResponse
  property_count: 6
  slug: lit-protocol-nodechainconfigresponse
- name: RemoveActionFromGroupRequest
  property_count: 2
  slug: lit-protocol-removeactionfromgrouprequest
- name: RemoveGroupRequest
  property_count: 1
  slug: lit-protocol-removegrouprequest
- name: RemovePkpFromGroupRequest
  property_count: 2
  slug: lit-protocol-removepkpfromgrouprequest
- name: RemoveUsageApiKeyRequest
  property_count: 1
  slug: lit-protocol-removeusageapikeyrequest
- name: StripeConfigResponse
  property_count: 1
  slug: lit-protocol-stripeconfigresponse
- name: UpdateActionMetadataRequest
  property_count: 3
  slug: lit-protocol-updateactionmetadatarequest
- name: UpdateGroupRequest
  property_count: 5
  slug: lit-protocol-updategrouprequest
- name: UpdateUsageApiKeyMetadataRequest
  property_count: 3
  slug: lit-protocol-updateusageapikeymetadatarequest
- name: UpdateUsageApiKeyRequest
  property_count: 10
  slug: lit-protocol-updateusageapikeyrequest
- name: VersionResponse
  property_count: 4
  slug: lit-protocol-versionresponse
- name: WalletItem
  property_count: 4
  slug: lit-protocol-walletitem
json_structures:
- name: Lit Protocol Structure
  property_count: 0
  slug: lit-protocol-structure
layout: provider
modified: '2026-05-08'
name: Lit Protocol
nav: Providers
network: true
overview: 'Lit Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account Management API, Actions API, Billing API, and 2 more. Tagged areas include Web3, Key Management, MPC, Programmable Keys, and Lit Actions.


  The Lit Protocol catalog on APIs.io includes 1 Spectral governance ruleset.


  Lit Protocol''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Lit Protocol Plans Pricing
  plan_count: 2
  slug: lit-protocol-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Lit Protocol Rate Limits
  slug: lit-protocol-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lit Protocol — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lit-protocol-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 41.3
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 21.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lit-protocol/lit-protocol-2026-06-20T184559.png
security:
- kind: domain-security
  name: Lit Protocol Domain Security
  slug: lit-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lit-protocol
tags:
- Web3
- Key Management
- MPC
- Programmable Keys
- Lit Actions
website: https://www.litprotocol.com/
---
