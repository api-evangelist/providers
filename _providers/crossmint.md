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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 1
  name: Crossmint Agentic Access
  operation_count: 161
  slug: crossmint-agentic-access
  summary_line: 161 operations · 88 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: REST API to create and manage server-side custodial and non-custodial smart wallets across EVM and Solana, sign transactions, manage delegated permissions.
  name: Crossmint Wallets API
  slug: wallets-api
- description: REST API to mint and manage NFTs on multiple chains, including collection creation, batch minting, and metadata management.
  name: Crossmint Minting API
  slug: minting-api
- description: REST API for hosted and headless checkout flows allowing credit-card and crypto purchases of NFTs.
  name: Crossmint Checkout API
  slug: checkout-api
- description: REST API to issue, manage, and verify verifiable credentials anchored on chain.
  name: Crossmint Verifiable Credentials API
  slug: credentials-api
- description: REST Order API for fully headless on-chain commerce flows including fiat and crypto payment intents.
  name: Crossmint Headless Checkout (Order API)
  slug: headless-checkout
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The actions API from Crossmint — 1 operation(s) for actions.
  name: Crossmint Actions API
  slug: crossmint-actions-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Agent Checkout Browser Profiles API from Crossmint — 2 operation(s) for agent checkout browser profiles.
  name: Crossmint Agent Checkout Browser Profiles API
  slug: crossmint-agent-checkout-browser-profiles-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Agent Checkout Buyer Profiles API from Crossmint — 2 operation(s) for agent checkout buyer profiles.
  name: Crossmint Agent Checkout Buyer Profiles API
  slug: crossmint-agent-checkout-buyer-profiles-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Agent Checkouts API from Crossmint — 5 operation(s) for agent checkouts.
  name: Crossmint Agent Checkouts API
  slug: crossmint-agent-checkouts-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Headless Checkout Orders API from Crossmint — 4 operation(s) for headless checkout orders.
  name: Crossmint Headless Checkout Orders API
  slug: crossmint-headless-checkout-orders-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The IP Story Protocol API from Crossmint — 14 operation(s) for ip story protocol.
  name: Crossmint IP Story Protocol API
  slug: crossmint-ip-story-protocol-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Minting API Collections API from Crossmint — 2 operation(s) for minting api collections.
  name: Crossmint Minting API Collections API
  slug: crossmint-minting-api-collections-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Minting API NFTs API from Crossmint — 3 operation(s) for minting api nfts.
  name: Crossmint Minting API NFTs API
  slug: crossmint-minting-api-nfts-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Minting API NFTs V1 Alpha1 API from Crossmint — 1 operation(s) for minting api nfts v1 alpha1.
  name: Crossmint Minting API NFTs V1 Alpha1 API
  slug: crossmint-minting-api-nfts-v1-alpha1-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Minting API SFTs API from Crossmint — 1 operation(s) for minting api sfts.
  name: Crossmint Minting API SFTs API
  slug: crossmint-minting-api-sfts-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Minting API Templates API from Crossmint — 2 operation(s) for minting api templates.
  name: Crossmint Minting API Templates API
  slug: crossmint-minting-api-templates-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Minting API Unstable API from Crossmint — 3 operation(s) for minting api unstable.
  name: Crossmint Minting API Unstable API
  slug: crossmint-minting-api-unstable-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Order Intents API from Crossmint — 3 operation(s) for order intents.
  name: Crossmint Order Intents API
  slug: crossmint-order-intents-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Payment Methods API from Crossmint — 3 operation(s) for payment methods.
  name: Crossmint Payment Methods API
  slug: crossmint-payment-methods-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Tokens API from Crossmint — 2 operation(s) for tokens.
  name: Crossmint Tokens API
  slug: crossmint-tokens-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Tokens by Locator API from Crossmint — 1 operation(s) for tokens by locator.
  name: Crossmint Tokens by Locator API
  slug: crossmint-tokens-by-locator-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Unstable API from Crossmint — 5 operation(s) for unstable.
  name: Crossmint Unstable API
  slug: crossmint-unstable-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Unstable Tokens by Locator API from Crossmint — 1 operation(s) for unstable tokens by locator.
  name: Crossmint Unstable Tokens by Locator API
  slug: crossmint-unstable-tokens-by-locator-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The User Documents API from Crossmint — 2 operation(s) for user documents.
  name: Crossmint User Documents API
  slug: crossmint-user-documents-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Users API from Crossmint — 3 operation(s) for users.
  name: Crossmint Users API
  slug: crossmint-users-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Users - Linked Wallets API from Crossmint — 1 operation(s) for users - linked wallets.
  name: Crossmint Users - Linked Wallets API
  slug: crossmint-users-linked-wallets-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The V1 Alpha1 API from Crossmint — 2 operation(s) for v1 alpha1.
  name: Crossmint V1 Alpha1 API
  slug: crossmint-v1-alpha1-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The V1 Alpha2 API from Crossmint — 3 operation(s) for v1 alpha2.
  name: Crossmint V1 Alpha2 API
  slug: crossmint-v1-alpha2-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Verifiable Credentials API from Crossmint — 2 operation(s) for verifiable credentials.
  name: Crossmint Verifiable Credentials API
  slug: crossmint-verifiable-credentials-api
- baseURL: https://staging.crossmint.com/api/2022-06-09 (staging) | https://www.crossmint.com/api/2022-06-09 (prod)
  baseurl_source: declared
  description: The Verifiable Credentials Types API from Crossmint — 2 operation(s) for verifiable credentials types.
  name: Crossmint Verifiable Credentials Types API
  slug: crossmint-verifiable-credentials-types-api
- baseURL: https://www.crossmint.com/api
  baseurl_source: declared
  description: The Wallets API from Crossmint — 34 operation(s) for wallets.
  name: Crossmint Wallets API
  slug: crossmint-wallets-api
artifact_total: 129
asyncapis:
- description: ''
  name: Crossmint Webhooks
  slug: crossmint-webhooks
collections:
- collection_type: open
  name: Crossmint Wallets Balances API
  slug: open-crossmint-balances-api
- collection_type: open
  name: Crossmint Wallets Balances NFTs API
  slug: open-crossmint-nfts-api
- collection_type: open
  name: Crossmint Wallets Balances Signatures API
  slug: open-crossmint-signatures-api
- collection_type: open
  name: Crossmint Wallets Balances Signers API
  slug: open-crossmint-signers-api
- collection_type: open
  name: Crossmint Wallets Balances Transactions API
  slug: open-crossmint-transactions-api
- collection_type: open
  name: Crossmint Wallets Balances Transfers API
  slug: open-crossmint-transfers-api
- collection_type: open
  name: Crossmint Balances Wallets API
  slug: open-crossmint-wallets-api
- collection_type: open
  name: Crossmint Wallets API
  slug: open-crossmint
common:
- group: design
  href: https://artifacts.apis.io/crossmint/rules/crossmint-rules.yml
  title: ''
  type: Spectral
  url: rules/crossmint-rules.yml
- group: design
  href: https://artifacts.apis.io/crossmint/json-ld/crossmint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crossmint-context.jsonld
- group: design
  href: https://artifacts.apis.io/crossmint/vocabulary/crossmint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crossmint-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crossmint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crossmint/asyncapi/crossmint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crossmint-webhooks.yml
- group: design
  href: https://artifacts.apis.io/crossmint/data-model/crossmint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crossmint-data-model.yml
- group: design
  href: https://artifacts.apis.io/crossmint/conventions/crossmint-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crossmint-conventions.yml
- group: design
  href: https://artifacts.apis.io/crossmint/conventions/crossmint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crossmint-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.crossmint.com/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/crossmint/errors/crossmint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crossmint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crossmint/conformance/crossmint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crossmint-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crossmint/llms/crossmint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crossmint-llms.txt
- group: other
  href: https://artifacts.apis.io/crossmint/a2a/crossmint-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/crossmint-a2a.yml
- group: agent
  href: https://artifacts.apis.io/crossmint/mcp/crossmint-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crossmint-mcp.yml
- group: auth
  href: https://artifacts.apis.io/crossmint/well-known/crossmint-staging-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crossmint-staging-security.txt
- group: auth
  href: https://artifacts.apis.io/crossmint/well-known/crossmint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crossmint-security.txt
- group: auth
  href: https://artifacts.apis.io/crossmint/well-known/crossmint-crossmint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crossmint-crossmint-security.txt
- group: agent
  href: https://artifacts.apis.io/crossmint/well-known/crossmint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crossmint-well-known.yml
- group: other
  href: https://artifacts.apis.io/crossmint/hosts/crossmint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crossmint-hosts.yml
- group: build
  href: https://artifacts.apis.io/crossmint/integrations/crossmint-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crossmint-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crossmint/vendors/crossmint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crossmint-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crossmint.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.crossmint.com/
- group: start
  title: ''
  type: Sandbox
  url: https://www.crossmint.com/signin?callbackUrl=/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crossmint.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crossmint.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.crossmint.com/signin
- group: other
  title: ''
  type: Leadership
  url: https://www.crossmint.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.crossmint.com/introduction/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crossmint.com/
- group: other
  href: https://artifacts.apis.io/crossmint/capabilities/crossmint-capability-edges.yml
  title: Crossmint Business Capability Map
  type: CapabilityMap
  url: capabilities/crossmint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crossmint/agentic-access/crossmint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crossmint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crossmint/security/crossmint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crossmint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crossmint/security/crossmint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crossmint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crossmint/authentication/crossmint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crossmint-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crossmint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crossmint-io
- group: company
  title: ''
  type: Website
  url: https://www.crossmint.com/
- group: commercial
  href: https://artifacts.apis.io/crossmint/plans/crossmint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crossmint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crossmint/rate-limits/crossmint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crossmint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crossmint/finops/crossmint-finops.yml
  title: ''
  type: FinOps
  url: finops/crossmint-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.crossmint.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crossmint/agent-checkouts-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crossmint/lobstercash-cli-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crossmint/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crossmint/agent-commerce-sample-app
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crossmint/menta
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crossmint/m2m-payments-sample-app
coverage:
  checked: '2026-12-08'
  detail: Documentation is public markdown but no machine‑readable OpenAPI/GraphQL spec is provided.
  evidence:
  - status: 200
    url: https://docs.crossmint.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Crossmint is a Web3 platform that provides a comprehensive suite of APIs enabling developers to integrate custodial and non-custodial wallets, mint NFTs across multiple blockchains, process payments with both fiat and crypto, and issue verifiable credentials. The platform supports server‑managed wallets on EVM and Solana, offers on‑ramp and off‑ramp services, and includes tools for embedded checkout, stablecoin orchestration, and agentic commerce plugins, empowering enterprises to build programmable money solutions.
finops:
- has_sources: true
  method: generated
  name: Crossmint Finops
  primary_unit: ''
  service_category: Web3
  slug: crossmint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crossmint.png
json_schemas:
- name: AcceptLegalDocumentRequestDto
  property_count: 3
  slug: crossmint-accept-legal-document-request-dto
- name: AcceptLegalDocumentResponseDto
  property_count: 1
  slug: crossmint-accept-legal-document-response-dto
- name: AddRecoveryMethodsResponseV2025DTOClass
  property_count: 2
  slug: crossmint-add-recovery-methods-response-v2025-dtoclass
- name: AgentCheckoutBrowserProfileListResponseDTO
  property_count: 2
  slug: crossmint-agent-checkout-browser-profile-list-response-dto
- name: AgentCheckoutBrowserProfileResponseDTO
  property_count: 4
  slug: crossmint-agent-checkout-browser-profile-response-dto
- name: AgentCheckoutBuyerProfileListResponseDTO
  property_count: 2
  slug: crossmint-agent-checkout-buyer-profile-list-response-dto
- name: AgentCheckoutBuyerProfileResponseDTO
  property_count: 7
  slug: crossmint-agent-checkout-buyer-profile-response-dto
- name: AgentCheckoutListResponseDTO
  property_count: 2
  slug: crossmint-agent-checkout-list-response-dto
- name: AgentCheckoutMessageAcceptedDTO
  property_count: 2
  slug: crossmint-agent-checkout-message-accepted-dto
- name: AgentCheckoutMessageListResponseDTO
  property_count: 3
  slug: crossmint-agent-checkout-message-list-response-dto
- name: AgentCheckoutResponseDTO
  property_count: 0
  slug: crossmint-agent-checkout-response-dto
- name: Card List
  property_count: 1
  slug: crossmint-card-list-v2025-response-dto
- name: Card
  property_count: 4
  slug: crossmint-card-v2025-response-dto
- name: CreateAgentCheckoutBrowserProfileDTO
  property_count: 1
  slug: crossmint-create-agent-checkout-browser-profile-dto
- name: CreateAgentCheckoutBuyerProfileDTO
  property_count: 4
  slug: crossmint-create-agent-checkout-buyer-profile-dto
- name: CreateAgentCheckoutDTO
  property_count: 5
  slug: crossmint-create-agent-checkout-dto
- name: CreateCollectionDto
  property_count: 13
  slug: crossmint-create-collection-dto
- name: CreateOrderInputDTO
  property_count: 6
  slug: crossmint-create-order-input-dto
- name: CreateOrderIntentCredentialInputDto
  property_count: 0
  slug: crossmint-create-order-intent-credential-input-dto
- name: CreateOrderIntentInputDto
  property_count: 5
  slug: crossmint-create-order-intent-input-dto
- name: CreatePaymentMethodVaultRequestDto
  property_count: 0
  slug: crossmint-create-payment-method-vault-request-dto
- name: CreatePaymentMethodVaultResponseDto
  property_count: 0
  slug: crossmint-create-payment-method-vault-response-dto
- name: CreateUserDocumentDto
  property_count: 4
  slug: crossmint-create-user-document-dto
- name: Credential type
  property_count: 2
  slug: crossmint-created-type-response-dto
- name: CredentialCreationDTO
  property_count: 11
  slug: crossmint-credential-creation-dto
- name: Delete Card Response
  property_count: 1
  slug: crossmint-delete-card-v2025-response-dto
- name: FundWalletAmountDTO
  property_count: 3
  slug: crossmint-fund-wallet-amount-dto
- name: Paginated list of supported tokens
  property_count: 3
  slug: crossmint-get-all-tokens-response-dto
- name: IdentityVerificationResponseDto
  property_count: 1
  slug: crossmint-identity-verification-response-dto
- name: IPAssetCreationInputDto
  property_count: 8
  slug: crossmint-ipasset-creation-input-dto
- name: IPAssetResponseDto
  property_count: 7
  slug: crossmint-ipasset-response-dto
- name: IPAssetUpdateInputDto
  property_count: 3
  slug: crossmint-ipasset-update-input-dto
- name: IPAssetUpdateResponseDto
  property_count: 8
  slug: crossmint-ipasset-update-response-dto
- name: LinkWalletBodyDto
  property_count: 2
  slug: crossmint-link-wallet-body-dto
- name: LinkedWalletResponseDto
  property_count: 4
  slug: crossmint-linked-wallet-response-dto
- name: ListOrdersResponseDTO
  property_count: 3
  slug: crossmint-list-orders-response-dto
- name: ListPaymentMethodsResponseDto
  property_count: 3
  slug: crossmint-list-payment-methods-response-dto
- name: MultipleIPAssetResponseDto
  property_count: 0
  slug: crossmint-multiple-ipasset-response-dto
- name: MultiplePILTermsResponseDto
  property_count: 0
  slug: crossmint-multiple-pilterms-response-dto
- name: NFTCreationDTO
  property_count: 0
  slug: crossmint-nftcreation-dto
- name: NFTUpdateDTO
  property_count: 2
  slug: crossmint-nftupdate-dto
- name: OrderDTO
  property_count: 8
  slug: crossmint-order-dto
- name: OrderIntentCredentialResponseDto
  property_count: 0
  slug: crossmint-order-intent-credential-response-dto
- name: OrderIntentRegistrationInputDto
  property_count: 3
  slug: crossmint-order-intent-registration-input-dto
- name: OrderIntentRegistrationResponseDto
  property_count: 2
  slug: crossmint-order-intent-registration-response-dto
- name: OrderIntentResponseDto
  property_count: 9
  slug: crossmint-order-intent-response-dto
- name: OrderWithClientSecretDTO
  property_count: 2
  slug: crossmint-order-with-client-secret-dto
- name: ProcessPaymentInputDTO
  property_count: 0
  slug: crossmint-process-payment-input-dto
- name: SendAgentCheckoutMessageDTO
  property_count: 2
  slug: crossmint-send-agent-checkout-message-dto
- name: SendNFTBodyDTO
  property_count: 3
  slug: crossmint-send-nftbody-dto
- name: SendTokenDTO
  property_count: 4
  slug: crossmint-send-token-dto
- name: SFTCreationDTO
  property_count: 6
  slug: crossmint-sftcreation-dto
- name: The requested token and its availability
  property_count: 3
  slug: crossmint-supported-token-response-dto
- name: TemplateCreationDTO
  property_count: 4
  slug: crossmint-template-creation-dto
- name: TemplateUpdateDTO
  property_count: 3
  slug: crossmint-template-update-dto
- name: TypeDto
  property_count: 0
  slug: crossmint-type-dto
- name: UpdateAgentCheckoutBrowserProfileDTO
  property_count: 1
  slug: crossmint-update-agent-checkout-browser-profile-dto
- name: UpdateAgentCheckoutBuyerProfileDTO
  property_count: 4
  slug: crossmint-update-agent-checkout-buyer-profile-dto
- name: UpdateCollectionDto
  property_count: 3
  slug: crossmint-update-collection-dto
- name: UpdateOrderInputDTO
  property_count: 3
  slug: crossmint-update-order-input-dto
- name: UpdatePaymentMethodInputDto
  property_count: 1
  slug: crossmint-update-payment-method-input-dto
- name: UpsertUserDto
  property_count: 4
  slug: crossmint-upsert-user-dto
- name: UserDocumentResponseDto
  property_count: 4
  slug: crossmint-user-document-response-dto
- name: UserResponseDto
  property_count: 8
  slug: crossmint-user-response-dto
- name: VerifyCredentialDto
  property_count: 1
  slug: crossmint-verify-credential-dto
- name: Verification result
  property_count: 2
  slug: crossmint-verify-credential-response-dto
- name: WalletBalanceResponseDTO
  property_count: 0
  slug: crossmint-wallet-balance-response-dto
- name: WalletBalanceUnstableResponseDTO
  property_count: 0
  slug: crossmint-wallet-balance-unstable-response-dto
- name: WalletNFTsResponseDto
  property_count: 0
  slug: crossmint-wallet-nfts-response-dto
- name: WalletV2025ResponseDTOClass
  property_count: 0
  slug: crossmint-wallet-v2025-response-dtoclass
- name: WalletsActivityResponseUnstableDTO
  property_count: 3
  slug: crossmint-wallets-activity-response-unstable-dto
- name: Transactions Response
  property_count: 1
  slug: crossmint-wallets-multiple-transaction-v2025-response-dto
- name: WalletsV1Alpha2TransactionResponseDTOClass
  property_count: 0
  slug: crossmint-wallets-v1-alpha2-transaction-response-dtoclass
- name: WalletsV1Alpha2TransactionResponseWithSendParamsDTOClass
  property_count: 0
  slug: crossmint-wallets-v1-alpha2-transaction-response-with-send-params-dtoclass
jsonld:
- class_count: 76
  name: Crossmint Context
  property_count: 124
  slug: crossmint-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.crossmint.com over HTTP; 3 tools listed.
  name: Crossmint MCP Server
  slug: crossmint
modified: '2026-05-08'
name: Crossmint
nav: Providers
network: true
overview: 'Crossmint publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Actions API, Agent Checkout Browser Profiles API, Agent Checkout Buyer Profiles API, and 28 more. Tagged areas include Web3, Wallets, NFT, Payments, and Checkout.


  The Crossmint catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Crossmint''s developer surface includes support, sandbox, pricing, getting-started guide, documentation, authentication, and 42 more developer resources.'
plans:
- name: Crossmint Plans Pricing
  plan_count: 3
  slug: crossmint-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Crossmint Rate Limits
  slug: crossmint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Crossmint API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 10
  slug: crossmint-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.78
      facet: regulatory
      mean: 19.5
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 82.7
    developer_ergonomics: 45.9
    discoverability: 86.7
    operational_transparency: 26.2
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/crossmint/crossmint-2026-06-20T175244.png
security:
- kind: authentication
  name: Crossmint Authentication
  slug: crossmint-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Crossmint Domain Security
  slug: crossmint-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Crossmint Vulnerability Disclosure
  slug: crossmint-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: crossmint-agent-checkout-buyer-profiles
  slug: crossmint-agent-checkout-buyer-profiles
  url: https://artifacts.apis.io/crossmint/skills/crossmint-agent-checkout-buyer-profiles.md
- name: crossmint-create-and-configure-payment-method
  slug: crossmint-create-and-configure-payment-method
  url: https://artifacts.apis.io/crossmint/skills/crossmint-create-and-configure-payment-method.md
- name: crossmint-create-and-pay-order
  slug: crossmint-create-and-pay-order
  url: https://artifacts.apis.io/crossmint/skills/crossmint-create-and-pay-order.md
- name: crossmint-create-wallet-and-get-balance
  slug: crossmint-create-wallet-and-get-balance
  url: https://artifacts.apis.io/crossmint/skills/crossmint-create-wallet-and-get-balance.md
- name: crossmint-order-intent-create-and-retrieve
  slug: crossmint-order-intent-create-and-retrieve
  url: https://artifacts.apis.io/crossmint/skills/crossmint-order-intent-create-and-retrieve.md
slug: crossmint
tags:
- Web3
- Wallets
- NFT
- Payments
- Checkout
website: https://www.crossmint.com/
---
