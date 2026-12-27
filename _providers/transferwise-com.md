---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 279
  human_in_the_loop: 10
  name: Wise Agentic Access
  operation_count: 470
  slug: transferwise-com-agentic-access
  summary_line: 470 operations · 279 acting · 10 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted remote MCP server (streamable HTTP, OAuth) that lets ChatGPT, Codex CLI and Claude Code read a Wise account on the user''s behalf: profiles, balances, recipients, transfer history, exchange rate'
  name: Wise MCP
  slug: wise-mcp
- description: Public remote MCP server over the Wise Platform guides and API reference, for planning integrations, looking up endpoints and generating code. No Wise account or sign-in required.
  name: Wise Docs MCP
  slug: wise-docs-mcp
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Activity represents a snapshot of a performed action for a profile.
  name: Wise Activity API
  slug: transferwise-com-activity-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Manage physical addresses associated with user profiles. Address requirements vary by country — use the address requirements endpoints to dynamically discover which fields are needed before creating a
  name: Wise Address API
  slug: transferwise-com-address-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: 'Create and manage balance accounts within a multi-currency account. Each profile can hold multiple balance accounts in different currencies. A `STANDARD` balance is limited to one per currency, while '
  name: Wise Balance API
  slug: transferwise-com-balance-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Balance statements contain transactional activities on a Wise Multi-Currency Account, including deposits, withdrawals, conversions, card transactions, and fees. Statements can be retrieved in multiple
  name: Wise Balance Statement API
  slug: transferwise-com-balance-statement-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: 'Bank account details allow users to receive money into their Wise Multi-Currency Account. Each currency balance can have local bank details (for domestic payments) and international bank details (for '
  name: Wise Bank Account Details API
  slug: transferwise-com-bank-account-details-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: A batch group is a named collection of up to 1000 transfers that can be managed as a single unit. Batch groups are primarily used for funding multiple transfers with a single payment. **Workflow:** 1.
  name: Wise Batch Group API
  slug: transferwise-com-batch-group-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Bulk settlement allows partners to settle multiple transfers in a single bank transfer at the end of a settlement period. This model splits transfer creation/funding from final settlement, allowing Wi
  name: Wise Bulk Settlement API
  slug: transferwise-com-bulk-settlement-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Manage your customers' cards programmatically. These APIs allow you to list cards, retrieve card details, control card status, and manage spending permissions. **Key capabilities:** - List and retriev
  name: Wise Card API
  slug: transferwise-com-card-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: These APIs are designed to allow you to print and encrypt your card directly from a kiosk machine. The card information will be sent to our card manufacturer to configure and print the card on-site on
  name: Wise Card Kiosk Collection API
  slug: transferwise-com-card-kiosk-collection-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: With this set of APIs, you will be able to create cards for your customers. You can also retrieve and view the status of your current card orders, as well as the list of available card programs for th
  name: Wise Card Order API
  slug: transferwise-com-card-order-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Wise is a PCI DSS compliant provider and stores all card data securely. The scope for PCI compliance depends on your use case and will impact how you integrate. For all sensitive card details endpoint
  name: Wise Card Sensitive Details API
  slug: transferwise-com-card-sensitive-details-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: 'Retrieve information on transactions made on your users'' cards. Transaction types {% #card-transaction-type .title-3 .m-t-5 %} The possible `type` values are: - `ACCOUNT_CREDIT` - Receiving money on t'
  name: Wise Card Transaction API
  slug: transferwise-com-card-transaction-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: 'Cases enable you to open, retrieve, and respond to support and operations queries through direct API. The Cases API allows you to integrate your back-end tooling, enabling: - Faster responses through '
  name: Wise Case API
  slug: transferwise-com-case-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Securely upload supporting documentation to Wise and list your uploaded files with their metadata. Each upload returns a file ID, which you can pass to any endpoint that documents support for it. File
  name: Wise Case Files API
  slug: transferwise-com-case-files-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Allow a customer to take ownership of an account [created on their behalf](/api-reference/user/usercreate). Generate a short-lived `claim_account_code` and use it when [redirecting the customer to Wis
  name: Wise Claim Account API
  slug: transferwise-com-claim-account-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: The comparison API can be used to request price and speed information about various money transfer providers. This includes not only Wise but other providers in the market. {% admonition type="warning
  name: Wise Comparison API
  slug: transferwise-com-comparison-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Find discoverable Wise profiles and add them to your recipient list using an identifier — such as a Wisetag, email, or phone number — without needing bank details. Creating a transfer with a contact {
  name: Wise Contact API
  slug: transferwise-com-contact-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Retrieve the list of currencies supported for transfers, including currency codes and display names.
  name: Wise Currencies API
  slug: transferwise-com-currencies-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Get the estimated delivery time for a transfer, showing when funds are expected to arrive in the recipient's bank account.
  name: Wise Delivery Estimate API
  slug: transferwise-com-delivery-estimate-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: These APIs provide encrypted cardholder information needed to implement push provisioning (Apple Pay, Google Pay) in your own mobile app.
  name: Wise Digital Wallet API
  slug: transferwise-com-digital-wallet-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Register and retrieve external bank accounts used to fund batch transfers via ACH (USD) or EFT (CAD) direct debit.
  name: Wise Direct Debit Account API
  slug: transferwise-com-direct-debit-account-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: 'Raise and manage card transaction disputes, including submission through an embedded flow or direct API, file uploads, and dispute lifecycle tracking. For implementation details, see: - [Raise dispute'
  name: Wise Disputes API
  slug: transferwise-com-disputes-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Wise leverages [FaceTec's](https://www.facetec.com/) facial biometric technology for authentication. Use this endpoint to retrieve the public key needed for exporting 3D FaceMaps.
  name: Wise Facetec API
  slug: transferwise-com-facetec-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Look up SWIFT gpi tracking data by UETR or Wise transfer ID. Each match returns the payment's current status and status reason, the timeline of gpi events reported by the banks in the chain, the agent
  name: Wise Gpi Tracking API
  slug: transferwise-com-gpi-tracking-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: An incoming transfer represents a payment received into a Wise balance via a supported payment rail (SWIFT, SEPA, Faster Payments, ACH, or the Wise network). {% admonition type="info" %} Incoming tran
  name: Wise Incoming Transfer API
  slug: transferwise-com-incoming-transfer-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Wise uses the [JOSE framework](https://jose.readthedocs.io/en/latest/) to accept and respond with signed and encrypted payloads. These endpoints allow you to manage keys and test your signing and encr
  name: Wise Jose API
  slug: transferwise-com-jose-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: 'KYC Review API provides endpoints to view, update and submit information related to the KYC flow. There are two ways to collect KYC requirements from your customers: - **Hosted KYC** — redirect your c'
  name: Wise Kyc Review API
  slug: transferwise-com-kyc-review-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Embedded Flows are Wise-hosted flows that partners can open for their users or embed inside their own product with an iframe or mobile WebView. Use the embedded link request endpoints to create a shor
  name: Wise Link Requests API
  slug: transferwise-com-link-requests-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: The Wise multi-currency account (MCA) enables users to hold, convert, and fund transfers (single or batches) with balances in up to 56 currencies. Of the 50+ currency balances supported, 10+ come with
  name: Wise Multi Currency Account API
  slug: transferwise-com-multi-currency-account-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: 'Exchange client credentials or authorisation grants for OAuth 2.0 access tokens. All grant types use `POST /oauth/token` with basic authentication (your `client_id` and `client_secret`). Depending on '
  name: Wise OAUTH Token API
  slug: transferwise-com-oauth-token-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: The payin deposit details API allows you to get the bank details for the account that the customer should send funds to when paying for a Wise transfer via a bank transfer. These details will be provi
  name: Wise Payin Deposit Detail API
  slug: transferwise-com-payin-deposit-detail-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: The payin APIs allow you to fund the MCA or transfers with local payment rails, by retrieving or creating the relevant details to send to for funding a payment. These details will be provided in the l
  name: Wise Payins API
  slug: transferwise-com-payins-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: These operations allow you to create payment instruments and use them for direct debit funding.
  name: Wise Payment Instruments API
  slug: transferwise-com-payment-instruments-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: A profile represents an identity that can send and receive money through Wise — either a personal profile (an individual) or a business profile (a company). Most API endpoints require a `profileId` pa
  name: Wise Profile API
  slug: transferwise-com-profile-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: The quote resource defines the currencies involved in a transfer, the amount to send, and the profile sending the money. The quote resource is one of the resources required when creating a transfer, a
  name: Wise Quote API
  slug: transferwise-com-quote-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Current and historical exchange rates by currency routes.
  name: Wise Rate API
  slug: transferwise-com-rate-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: The recipient is the person receiving the funds. Sometimes called the beneficiary. {% admonition type="info" %} If using the pre-global versioned APIs (legacy), be sure to check the endpoint version p
  name: Wise Recipient API
  slug: transferwise-com-recipient-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Sign in to Wise using single sign-on (SSO) with your SAML 2.0 identity provider. Wise acts as the SAML service provider. These endpoints follow the [SAML 2.0 Web Browser SSO Profile](https://docs.oasi
  name: Wise SAML API
  slug: transferwise-com-saml-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Device fingerprints are possession-based SCA challenge factors. They allow you to verify that a user is accessing the API from a recognized device. A profile can have up to 3 device fingerprints regis
  name: Wise Sca Device Fingerprints API
  slug: transferwise-com-sca-device-fingerprints-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Facemaps are inherence-based (biometric) SCA challenge factors that use FaceTec's 3D face recognition technology. Facemaps should be exported from your FaceTec server using their SDK's export API. Use
  name: Wise Sca Facemaps API
  slug: transferwise-com-sca-facemaps-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: For phone-based OTP (one-time password) authentication — where an OTP is a single-use 6-digit code sent to verify the identity of a user — Wise supports multiple delivery methods, including SMS, Whats
  name: Wise Sca Otp API
  slug: transferwise-com-sca-otp-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: One-time tokens are temporary authentication sessions used to track SCA challenges. When an SCA-protected endpoint is called, a one-time token is returned containing the challenges that must be comple
  name: Wise Sca Ott API
  slug: transferwise-com-sca-ott-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: PIN (Personal Identification Number) is a knowledge-based SCA challenge factor. Users create a 4-digit PIN that can be used to verify their identity when accessing SCA-protected endpoints. All PIN cre
  name: Wise Sca Pin API
  slug: transferwise-com-sca-pin-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: SCA sessions allow you to manually trigger Strong Customer Authentication, returning a one-time token along with a list of associated challenges. These challenges can be cleared using the verify endpo
  name: Wise Sca Sessions API
  slug: transferwise-com-sca-sessions-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Settlement APIs enable the allocation of settled funds across multiple recipients. A settlement allocation request specifies how a received amount should be distributed. Wise processes each allocation
  name: Wise Settlement API
  slug: transferwise-com-settlement-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Use these endpoints to simulate key actions in the sandbox environment, including transfer state changes, balance top-ups, card transactions, KYC reviews, and incoming payments. {% admonition type="in
  name: Wise Simulation API
  slug: transferwise-com-simulation-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Control which card transactions are permitted by creating rules based on merchant category code (MCC) or transaction currency. An authorisation rule dictates whether transactions should be declined or
  name: Wise Spend Controls API
  slug: transferwise-com-spend-controls-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Manage spending limits applied to profiles and cards. Profile limits are shared across all cards under the same profile, while card limits apply to individual cards. For more details on how profile an
  name: Wise Spend Limits API
  slug: transferwise-com-spend-limits-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Create and manage transfers over API, either from your own Wise account or on behalf of your customers.
  name: Wise Standard Transfer API
  slug: transferwise-com-standard-transfer-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Create and manage transfers over API on behalf of your customers, under your own financial license.
  name: Wise Third Party Transfer API
  slug: transferwise-com-third-party-transfer-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: A transfer is a payment order to a [recipient account](/api-reference/recipient) based on a [quote](/api-reference/quote). Once created, a transfer usually needs to be funded within fourteen days. Oth
  name: Wise Transfer API
  slug: transferwise-com-transfer-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: A User serves as the primary entity and can possess multiple Profiles to represent different contexts or settings. A User can have one personal Profile and multiple business Profiles. Each [Profile](/
  name: Wise User API
  slug: transferwise-com-user-api
- baseURL: https://api.wise.com
  baseurl_source: declared
  description: '{% admonition type="warning" %} These endpoints are deprecated. Please refer to [PIN](/api-reference/legacy/sca-pin), [Facemaps](/api-reference/legacy/sca-facemaps), and [Device Fingerprints](/api-ref'
  name: Wise User Security API
  slug: transferwise-com-user-security-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: '{% admonition type="warning" %} This endpoint is being deprecated. Use [KYC review endpoints](/guides/product/account-setup/customer-onboarding/api-hybrid-kyc) to verify your customers. {% /admonition'
  name: Wise Verification API
  slug: transferwise-com-verification-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Manage webhook subscriptions at both the application and profile level. Create, list, retrieve, and delete subscriptions, as well as test your webhook endpoints. For more information on creating and m
  name: Wise Webhook API
  slug: transferwise-com-webhook-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: Webhook events are notifications Wise sends to your server when specific actions occur. Subscribe to events using the [Webhook](/api-reference/webhook) endpoints at the application or profile level. S
  name: Wise Webhook Event API
  slug: transferwise-com-webhook-event-api
- baseURL: https://api.wise.com/2026Q4
  baseurl_source: declared
  description: To manage certain aspects of the 3D Secure (3DS) authentication, you will need to integrate with the following APIs.
  name: Wise 3 DS API
  slug: transferwise-com-3-ds-api
artifact_total: 80
asyncapis:
- description: ''
  name: Transferwise Com Webhooks
  slug: transferwise-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/transferwise-com/agentic-access/transferwise-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transferwise-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/transferwise-com/rate-limits/transferwise-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transferwise-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transferwise-com/plans/transferwise-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transferwise-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/rules/transferwise-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transferwise-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/json-ld/transferwise-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transferwise-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transferwise-com/vocabulary/transferwise-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transferwise-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/transferwise-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/asyncapi/transferwise-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/transferwise-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/data-model/transferwise-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transferwise-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/components/transferwise-com-components.yml
  title: ''
  type: Components
  url: components/transferwise-com-components.yml
- group: operate
  href: https://artifacts.apis.io/transferwise-com/changelog/transferwise-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/transferwise-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/conventions/transferwise-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/transferwise-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/conventions/transferwise-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transferwise-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/transferwise-com/sandbox/transferwise-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/transferwise-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://wise.com/gb/safety-and-security/
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/wise
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.wise.com/guides/developer/global-versioning#deprecation-and-sunset-policy
- group: design
  href: https://artifacts.apis.io/transferwise-com/lifecycle/transferwise-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/transferwise-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/errors/transferwise-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transferwise-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transferwise-com/conformance/transferwise-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transferwise-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transferwise-com/llms/transferwise-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transferwise-com-llms.txt
- group: other
  href: https://artifacts.apis.io/transferwise-com/a2a/transferwise-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/transferwise-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/transferwise-com/mcp/transferwise-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/transferwise-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/transferwise-com/well-known/transferwise-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transferwise-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/transferwise-com/well-known/transferwise-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transferwise-com-security.txt
- group: agent
  href: https://artifacts.apis.io/transferwise-com/well-known/transferwise-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transferwise-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transferwise-com/hosts/transferwise-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transferwise-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/transferwise-com/integrations/transferwise-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/transferwise-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/transferwise-com/vendors/transferwise-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transferwise-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/transferwise-com/packages/transferwise-com-packages.yml
  title: ''
  type: SDKs
  url: packages/transferwise-com-packages.yml
- group: build
  href: https://artifacts.apis.io/transferwise-com/packages/transferwise-com-packages.yml
  title: ''
  type: Packages
  url: packages/transferwise-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wise.com/
- group: auth
  href: https://artifacts.apis.io/transferwise-com/authentication/transferwise-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transferwise-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/transferwise-com/security/transferwise-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/transferwise-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/transferwise-com/security/transferwise-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transferwise-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transferwise-com/security/transferwise-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transferwise-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wise.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wise.com/guides/developer
- group: operate
  title: ''
  type: Support
  url: https://wise.com/help/
- group: company
  title: ''
  type: Blog
  url: https://wise.com/us/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transferwise
- group: commercial
  title: ''
  type: Pricing
  url: https://wise.com/us/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://wise.com/register
- group: start
  title: ''
  type: Login
  url: https://wise.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wise.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wise.com/gb/legal/privacy-notices
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.wise.com/changelog
- group: company
  title: ''
  type: Newsroom
  url: https://wise.com/us/press
- group: design
  title: ''
  type: Versioning
  url: https://docs.wise.com/guides/developer/global-versioning
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wise.com/gb/legal/privacy-notice-personal-en
- group: build
  title: ''
  type: Integrations
  url: https://wise.com/us/business/accounting-software
created: '2026-12-24'
description: Wise (formerly TransferWise) is a global money-movement company offering personal and business accounts for sending, receiving, holding and converting money across currencies, plus Wise Platform, which lets banks, financial institutions and enterprises embed its cross-border payment network. The Wise Platform API is a quarterly-versioned REST API covering quotes, recipients, transfers, balances, multi-currency accounts, card issuing, KYC and webhooks, and Wise also runs a remote MCP server for account data and a public docs MCP server.
image: https://wise.com/public-resources/assets/icons/wise-personal/share_landscape.png
json_schemas:
- name: account-requirements-response
  property_count: 0
  slug: transferwise-com-account-requirements-response
- name: Card Transaction
  property_count: 22
  slug: transferwise-com-card-transaction
- name: Card Transaction (V3)
  property_count: 17
  slug: transferwise-com-card-transaction-v3
- name: ProductionStatus
  property_count: 5
  slug: transferwise-com-production-status
- name: Quote
  property_count: 23
  slug: transferwise-com-quote
- name: Recipient Account
  property_count: 19
  slug: transferwise-com-recipient
- name: swift-in-request
  property_count: 16
  slug: transferwise-com-swift-in-request
jsonld:
- class_count: 120
  name: Transferwise Com Context
  property_count: 276
  slug: transferwise-com-context
layout: provider
mcp_servers:
- description: Wise publishes two hosted remote MCP servers. Wise MCP (accounts) gives an AI client OAuth-scoped, read-only access to a Wise account (profiles, balances, recipients, transfer history, exchange rates,
  name: Wise MCP servers
  slug: wise-mcp
modified: '2026-12-24'
name: Wise
nav: Providers
network: true
overview: 'Wise publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Activity API, Address API, Balance API, and 56 more. Tagged areas include Payments, Money Transfer, Cross-Border Payments, Multi-Currency Accounts, and Foreign Exchange.


  The Wise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Wise''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 46 more developer resources.'
plans:
- name: Wise Plans Pricing
  plan_count: 1
  slug: transferwise-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Wise Rate Limits
  slug: transferwise-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Wise API Rules
  rule_count: 63
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 17
  slug: transferwise-com-rules
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 19.5
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.41
  coverage:
    artifact_dirs: 30
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 62.2
    discoverability: 86.7
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Wise Authentication
  slug: transferwise-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wise Domain Security
  slug: transferwise-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wise Vulnerability Disclosure
  slug: transferwise-com-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Wise Trust Center
  slug: transferwise-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 3
skills:
- name: wise-send-money
  slug: transferwise-com-send-money
  url: https://artifacts.apis.io/transferwise-com/skills/transferwise-com-send-money.md
- name: wise-track-and-cancel-transfer
  slug: transferwise-com-track-and-cancel-transfer
  url: https://artifacts.apis.io/transferwise-com/skills/transferwise-com-track-and-cancel-transfer.md
- name: wise-webhook-subscriptions
  slug: transferwise-com-webhooks
  url: https://artifacts.apis.io/transferwise-com/skills/transferwise-com-webhooks.md
slug: transferwise-com
tags:
- Payments
- Money Transfer
- Cross-Border Payments
- Multi-Currency Accounts
- Foreign Exchange
- Card Issuing
- Banking as a Service
- MCP
website: https://wise.com/
---
