---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 1
  name: Notarize Agentic Access
  operation_count: 111
  slug: notarize-agentic-access
  summary_line: 111 operations · 64 acting · 1 human-in-the-loop
api_count: 12
apis:
- description: REST API for creating and managing notarization, eSign, Identify, and real-estate transactions, documents, signers, notaries, templates, and Webhooks V2 subscriptions.
  name: Proof API (formerly Notarize)
  slug: proof-api-formerly-notarize
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Cost Centers API from Notarize — 2 operation(s) for cost centers.
  name: Notarize Cost Centers API
  phrasing_intents:
  - id: getAllCostCenters
    intent: List proof cost centers
    question: Which cost centers are defined for my organization?
  - id: getAllRealEstateCostCenters
    intent: List mortgage cost centers
    question: What cost centers exist for my mortgage business?
  phrasing_ops: 2
  slug: notarize-cost-centers-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Documents API from Notarize — 7 operation(s) for documents.
  name: Notarize Documents API
  phrasing_intents:
  - id: updateDocuments
    intent: Update a document's name or tracking ID
    question: Can I rename a document or change its tracking ID?
  - id: patchDocuments
    intent: Patch a document's settings
    question: Can I change whether a witness is required on a document?
  - id: deleteDocument
    intent: Delete a document
    question: How do I delete a document from a transaction?
  - id: addDocument
    intent: Add a document to a transaction
    question: How do I upload a PDF to a transaction?
  - id: getDocument
    intent: Get a document from a transaction
    question: Where do I download a document from a transaction?
  - id: updateMortgageDocuments
    intent: Update a mortgage document
    question: Can I change the requirement on a mortgage document?
  - id: patchMortgageDocuments
    intent: Update a real estate document
    question: How do I rename a mortgage document?
  - id: deleteMortgageDocument
    intent: Delete a real estate document
    question: Can I delete a mortgage document from a real estate transaction?
  phrasing_ops: 11
  slug: notarize-documents-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Eligibilities API from Notarize — 3 operation(s) for eligibilities.
  name: Notarize Eligibilities API
  phrasing_intents:
  - id: getRecordingLocations
    intent: Find recording locations for a mortgage
    question: Which county recorder can notarize a refinance in California?
  - id: getValidUnderwriters
    intent: List underwriters allowed for a transaction
    question: Which title underwriters are valid for a refinance in California?
  - id: verifyPropertyAddress
    intent: Verify a property address for a mortgage
    question: Is this address eligible for a refinance in a particular state?
  phrasing_ops: 3
  slug: notarize-eligibilities-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The eNote API from Notarize — 1 operation(s) for enote.
  name: Notarize E Note API
  phrasing_intents:
  - id: addEnote
    intent: Add an eNote to a mortgage transaction
    question: How do I upload an eNote to a mortgage transaction?
  - id: deleteEnote
    intent: Delete the eNote from a mortgage transaction
    question: Can I remove the eNote from a mortgage transaction?
  phrasing_ops: 2
  slug: notarize-enote-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Integrations API from Notarize — 1 operation(s) for integrations.
  name: Notarize Integrations API
  phrasing_intents:
  - id: createIntegration
    intent: Create an integration
    question: How do I set up an integration for my organization?
  phrasing_ops: 1
  slug: notarize-integrations-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Notaries API from Notarize — 4 operation(s) for notaries.
  name: Notarize Notaries API
  phrasing_intents:
  - id: createNotary
    intent: Add a notary to an organization
    question: How do I add a new notary to my organization?
  - id: getAllNotaries
    intent: List notaries in an organization
    question: Which notaries are on file for my organization?
  - id: getNotary
    intent: Get a notary
    question: What details are on file for a specific notary?
  - id: deleteNotary
    intent: Remove a notary from an organization
    question: How do I remove a notary from my organization?
  - id: createMortgageNotary
    intent: Add a mortgage notary
    question: How do I add a notary to the mortgage notary list?
  - id: getAllMortgageNotaries
    intent: List mortgage notaries
    question: Which notaries are available for mortgage closings?
  - id: getMortgageNotary
    intent: Get a mortgage notary
    question: How do I look up a notary's details for a home loan closing?
  - id: deleteMortgageNotary
    intent: Remove a mortgage notary
    question: How do I remove a notary from the mortgage notary list?
  phrasing_ops: 8
  slug: notarize-notaries-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Notarization Records API from Notarize — 3 operation(s) for notarization records.
  name: Notarize Notarization Records API
  phrasing_intents:
  - id: getNotarizationRecords
    intent: List notarization records
    question: What notarization records have been created for a transaction?
  - id: getNotarizationRecord
    intent: Retrieve a notarization record
    question: How do I look up one notarization record by ID?
  - id: getMortgageNotarizationRecord
    intent: Retrieve a mortgage notarization record
    question: How do I fetch the notarization record for a mortgage transaction?
  phrasing_ops: 3
  slug: notarize-notarization-records-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The OAuth 2.0 API from Notarize — 7 operation(s) for oauth 2.0.
  name: Notarize OAuth 2.0 API
  phrasing_intents:
  - id: getOAuthAuthorizationServerMetadata
    intent: Get the OAuth authorization server metadata
    question: Which grant types, scopes and response modes does the OAuth server support?
  - id: authorizeOAuth
    intent: Start an OAuth authorization code flow
    question: How do I send a user to the Notarize authorization endpoint to sign in?
  - id: introspectOAuthToken
    intent: Check whether an OAuth token is active
    question: Is a given access token still valid?
  - id: registerOAuthClient
    intent: Register an OAuth client
    question: How do I register a new OAuth client with Notarize?
  - id: revokeOAuthToken
    intent: Revoke an OAuth token
    question: How do I invalidate an access token issued to my client?
  - id: createOAuthToken
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: getOAuthTokenInfo
    intent: Get information about the current access token
    question: Which scopes does my current access token cover?
  phrasing_ops: 7
  slug: notarize-oauth-2-0-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The OID4VP API from Notarize — 4 operation(s) for oid4vp.
  name: Notarize OID4VP API
  phrasing_intents:
  - id: authorizeVerifiableCredentialPresentation
    intent: Start a verifiable credential presentation
    question: How does a verifier ask a user to present verifiable credentials?
  - id: createPresentationX401Handoff
    intent: Hand off a credential presentation request
    question: Can I hand off a credential presentation request to Proof over x401?
  - id: getX401Result
    intent: Poll an x401 credential presentation result
    question: Did the user finish the credential presentation I handed off?
  - id: getX401Signatures
    intent: Fetch detached signatures for an x401 presentation
    question: Why are signatures missing from an invoice-billed x401 presentation?
  phrasing_ops: 4
  slug: notarize-oid4vp-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Organizations API from Notarize — 5 operation(s) for organizations.
  name: Notarize Organizations API
  phrasing_intents:
  - id: getOrganizationInformation
    intent: Get my organization's information
    question: What details are stored about my Notarize organization?
  - id: createPartnerOrganization
    intent: Create a partner organization
    question: How do I add a partner organization with its own branding?
  - id: updatePartnerOrganization
    intent: Update a partner organization
    question: Can I change the branding of a partner organization?
  - id: createMortgagePartnerOrganization
    intent: Create a mortgage partner organization
    question: How do I create a partner organization for the mortgage product?
  - id: updateMortgagePartnerOrganization
    intent: Update a mortgage partner organization
    question: Can I update the branding of a mortgage partner?
  phrasing_ops: 5
  slug: notarize-organizations-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Referrals API from Notarize — 2 operation(s) for referrals.
  name: Notarize Referrals API
  phrasing_intents:
  - id: createReferral
    intent: Create a referral campaign
    question: How do I start a referral program for my customers?
  - id: generateReferralCode
    intent: Generate a single use referral link
    question: How do I create a one-time link for a referral campaign?
  phrasing_ops: 2
  slug: notarize-referrals-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The SCIM API from Notarize — 6 operation(s) for scim.
  name: Notarize SCIM API
  phrasing_intents:
  - id: resourceTypes
    intent: List the SCIM resource types
    question: Which resource types does SCIM support for my organization?
  - id: userSchema
    intent: Get the SCIM user schema
    question: What attributes does the SCIM user schema define?
  - id: serviceProviderConfig
    intent: Get the SCIM service provider config
    question: What SCIM capabilities does the service provider advertise?
  - id: listUser
    intent: List users in an organization
    question: How do I list all users provisioned in my organization?
  - id: createUser
    intent: Provision a user in an organization
    question: How do I provision a new user into an organization?
  - id: retrieveUser
    intent: Get a user in an organization
    question: How do I look up one user's details in an organization?
  - id: replaceUser
    intent: Replace a user's details
    question: How do I overwrite a user's roles and emails in one call?
  - id: updateUser
    intent: Patch a user's roles or emails
    question: How do I change just a user's roles without resending everything?
  phrasing_ops: 9
  slug: notarize-scim-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Security Events API from Notarize — 1 operation(s) for security events.
  name: Notarize Security Events API
  phrasing_intents:
  - id: listSecurityEvents
    intent: List security events
    question: What security events has Notarize seen for my organization?
  phrasing_ops: 1
  slug: notarize-security-events-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Templates API from Notarize — 2 operation(s) for templates.
  name: Notarize Templates API
  phrasing_intents:
  - id: getAllTemplates
    intent: List business templates
    question: Which business templates are available for documents?
  - id: getAllRealEstateTemplates
    intent: List mortgage templates
    question: What mortgage templates exist for real estate documents?
  phrasing_ops: 2
  slug: notarize-templates-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Title Agencies API from Notarize — 1 operation(s) for title agencies.
  name: Notarize Title Agencies API
  phrasing_intents:
  - id: getMortgageV2TitleAgencies
    intent: Find a title agency by email or address
    question: Which title agencies can I use for a mortgage?
  phrasing_ops: 1
  slug: notarize-title-agencies-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Transactions API from Notarize — 21 operation(s) for transactions.
  name: Notarize Transactions API
  phrasing_intents:
  - id: createOpenIdConnectTransaction
    intent: Start an OpenID Connect identity transaction
    question: How do I start an identity verification transaction for a user?
  - id: getAllTransactions
    intent: List transactions across Proof
    question: Which transactions exist across my Proof organization?
  - id: createTransaction
    intent: Create a notarization transaction
    question: How do I notarize a document with a signer?
  - id: getTransaction
    intent: Retrieve a transaction
    question: What is the status of a specific transaction?
  - id: updateDraftTransaction
    intent: Replace a draft transaction's details
    question: How do I overwrite all fields of a draft transaction?
  - id: patchDraftTransaction
    intent: Change fields of a draft transaction
    question: How do I change just the signer on a draft transaction?
  - id: deleteTransaction
    intent: Delete a transaction
    question: How do I permanently delete a notarization transaction?
  - id: getAuditTrail
    intent: Download a transaction's audit trail
    question: Where can I get the audit trail of a notarization transaction?
  phrasing_ops: 28
  slug: notarize-transactions-api
- baseURL: https://api.proof.com/v1
  baseurl_source: declared
  description: The Webhooks API from Notarize — 12 operation(s) for webhooks.
  name: Notarize Webhooks API
  phrasing_intents:
  - id: createTestWebhook
    intent: Send a test webhook to a URL
    question: How do I test that my webhook URL receives events?
  - id: getWebhookURL
    intent: Get the current webhook URL
    question: What URL is Proof currently posting events to?
  - id: createWebhookURL
    intent: Set the webhook URL for events
    question: How do I start receiving Proof events at my own endpoint?
  - id: deleteWebhookURL
    intent: Remove the webhook URL
    question: How do I stop Proof from posting events to my endpoint?
  - id: getAllWebhooksV2
    intent: List webhooks (v2)
    question: Which webhooks have I set up with Proof?
  - id: createWebhookV2
    intent: Create a webhook (v2)
    question: How do I start receiving specific events at my own endpoint?
  - id: getWebhookSubscriptionsV2
    intent: List v2 webhook event types
    question: Which events can I subscribe a webhook to?
  - id: getWebhookV2
    intent: Get a webhook (v2)
    question: What URL and subscriptions does a particular webhook use?
  phrasing_ops: 22
  slug: notarize-webhooks-api
artifact_total: 74
asyncapis:
- description: ''
  name: Notarize Webhooks
  slug: notarize-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/notarize/plans/notarize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notarize-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/notarize/capabilities/notarize-capability-edges.yml
  title: Notarize Business Capability Map
  type: CapabilityMap
  url: capabilities/notarize-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/notarize/agentic-access/notarize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notarize-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/notarize/rules/notarize-rules.yml
  title: ''
  type: Spectral
  url: rules/notarize-rules.yml
- group: design
  href: https://artifacts.apis.io/notarize/json-ld/notarize-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notarize-context.jsonld
- group: design
  href: https://artifacts.apis.io/notarize/vocabulary/notarize-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notarize-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/notarize/lifecycle/notarize-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/notarize-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/notarize/errors/notarize-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notarize-problem-types.yml
- group: other
  href: https://artifacts.apis.io/notarize/hosts/notarize-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notarize-hosts.yml
- group: other
  href: https://artifacts.apis.io/notarize/vendors/notarize-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notarize-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.proof.com/about/press
- group: company
  title: ''
  type: BlogRSS
  url: https://www.proof.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/notarize/security/notarize-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/notarize-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/notarize/security/notarize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notarize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proof.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.proof.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.proof.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev.proof.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.proof.com/docs/business-quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.proof.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.proof.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.proof.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proof.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@proof.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notarize
- group: operate
  title: ''
  type: StatusPage
  url: https://status.proof.com
- group: auth
  title: ''
  type: Compliance
  url: https://security.proof.com/
- group: auth
  href: https://artifacts.apis.io/notarize/authentication/notarize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notarize-authentication.yml
- group: auth
  href: https://artifacts.apis.io/notarize/scopes/notarize-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/notarize-scopes.yml
- group: design
  href: https://artifacts.apis.io/notarize/conventions/notarize-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notarize-conventions.yml
- group: design
  href: https://artifacts.apis.io/notarize/errors/notarize-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/notarize-error-codes.yml
- group: design
  href: https://artifacts.apis.io/notarize/lifecycle/notarize-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/notarize-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/notarize/sandbox/notarize-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/notarize-sandbox.yml
- group: design
  href: https://artifacts.apis.io/notarize/asyncapi/notarize-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/notarize-webhooks.yml
- group: design
  href: https://artifacts.apis.io/notarize/conformance/notarize-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notarize-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notarize/well-known/notarize-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notarize-well-known.yml
- group: agent
  href: https://artifacts.apis.io/notarize/mcp/notarize-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/notarize-mcp.yml
- group: agent
  href: https://artifacts.apis.io/notarize/llms/notarize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notarize-llms.txt
- group: design
  href: https://artifacts.apis.io/notarize/data-model/notarize-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notarize-data-model.yml
- group: agent
  href: https://artifacts.apis.io/notarize/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/notarize/privacy/notarize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/notarize-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/notarize/compliance/notarize-compliance.yml
  title: ''
  type: Attestations
  url: compliance/notarize-compliance.yml
created: '2026-07-17'
description: Notarize (rebranded as Proof) provides Remote Online Notarization (RON), eSignature, identity verification, and reusable digital credentials through the Notarize Network. Its REST API (api.proof.com) lets businesses create notarization, eSign, Identify, and real-estate/mortgage closing transactions, attach and template documents, invite signers, manage notaries, and receive V2 webhooks for every transaction and notary state change. Authentication is by API key or OAuth 2.0 client credentials, with a Fairfax test environment for end-to-end sandbox testing. Widely used across proptech, lending, title, and legal workflows.
finops:
- has_sources: true
  method: derived
  name: Notarize Finops
  primary_unit: subscription
  service_category: ''
  slug: notarize-finops
  template: false
image: https://github.com/notarize.png
json_schemas:
- name: authorization_server_metadata
  property_count: 20
  slug: notarize-authorization-server-metadata
- name: branding
  property_count: 1
  slug: notarize-branding
- name: client_registration_request
  property_count: 12
  slug: notarize-client-registration-request
- name: client_registration_response
  property_count: 19
  slug: notarize-client-registration-response
- name: cost_center_objects
  property_count: 2
  slug: notarize-cost-center-objects
- name: document_creation_params
  property_count: 19
  slug: notarize-document-creation-params
- name: document_params
  property_count: 9
  slug: notarize-document-params
- name: document
  property_count: 26
  slug: notarize-document
- name: document_update_params
  property_count: 8
  slug: notarize-document-update-params
- name: integration_params
  property_count: 3
  slug: notarize-integration-params
- name: introspection_response
  property_count: 10
  slug: notarize-introspection-response
- name: notary_object_2
  property_count: 8
  slug: notarize-notary-object-2
- name: notary_object
  property_count: 8
  slug: notarize-notary-object
- name: notary_objects
  property_count: 0
  slug: notarize-notary-objects
- name: notary_params
  property_count: 5
  slug: notarize-notary-params
- name: organization_object_2
  property_count: 5
  slug: notarize-organization-object-2
- name: organization_object
  property_count: 5
  slug: notarize-organization-object
- name: organization
  property_count: 2
  slug: notarize-organization
- name: recording_location
  property_count: 8
  slug: notarize-recording-location
- name: referral_code_params
  property_count: 1
  slug: notarize-referral-code-params
- name: referral_link_object
  property_count: 1
  slug: notarize-referral-link-object
- name: referral_object
  property_count: 2
  slug: notarize-referral-object
- name: referral_params
  property_count: 5
  slug: notarize-referral-params
- name: revocation_request
  property_count: 6
  slug: notarize-revocation-request
- name: security_events_response
  property_count: 2
  slug: notarize-security-events-response
- name: template_objects
  property_count: 2
  slug: notarize-template-objects
- name: title_agency
  property_count: 6
  slug: notarize-title-agency
- name: token_info_response
  property_count: 11
  slug: notarize-token-info-response
- name: transaction_create_params
  property_count: 32
  slug: notarize-transaction-create-params
- name: transaction_object
  property_count: 43
  slug: notarize-transaction-object
- name: transaction_params
  property_count: 31
  slug: notarize-transaction-params
- name: user_creation_params
  property_count: 6
  slug: notarize-user-creation-params
- name: webhook_test_object
  property_count: 1
  slug: notarize-webhook-test-object
- name: webhook_v2_event_2
  property_count: 4
  slug: notarize-webhook-v2-event-2
- name: webhook_v2_event
  property_count: 4
  slug: notarize-webhook-v2-event
- name: webhook_v2_object
  property_count: 9
  slug: notarize-webhook-v2-object
- name: webhook_v2_params
  property_count: 7
  slug: notarize-webhook-v2-params
- name: webhook_v2_subscriptions
  property_count: 0
  slug: notarize-webhook-v2-subscriptions
- name: x401_handoff_response
  property_count: 2
  slug: notarize-x401-handoff-response
- name: x401_payload
  property_count: 2
  slug: notarize-x401-payload
- name: x401_result_response
  property_count: 2
  slug: notarize-x401-result-response
- name: x401_signature_response
  property_count: 2
  slug: notarize-x401-signature-response
jsonld:
- class_count: 81
  name: Notarize Context
  property_count: 319
  slug: notarize-context
layout: provider
modified: '2026-10-06'
name: Notarize
nav: Providers
network: true
overview: 'Notarize publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Cost Centers API, Documents API, Eligibilities API, and 15 more. Tagged areas include Company, PropTech, Notarization, Remote Online Notarization, and Identity Verification.


  The Notarize catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Notarize''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 35 more developer resources.'
plans:
- name: Notarize Plans Pricing
  plan_count: 5
  slug: notarize-plans-pricing
- name: Notarize Price Estimates
  plan_count: 0
  slug: notarize-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Notarize API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 5
  slug: notarize-rules
scopes:
- name: Notarize Scopes
  scope_count: 2
  slug: notarize-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 59.7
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
    base: 58.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.7
  coverage:
    artifact_dirs: 38
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 75.8
    developer_ergonomics: 51.7
    discoverability: 80.4
    operational_transparency: 33.3
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/notarize/notarize-2026-08-07T185539.png
security:
- kind: authentication
  name: Notarize Authentication
  slug: notarize-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Notarize Domain Security
  slug: notarize-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Notarize Trust Center
  slug: notarize-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: Create and complete a notarization transaction
  slug: notarize-create-notarization-transaction
  url: https://artifacts.apis.io/notarize/skills/notarize-create-notarization-transaction.md
- name: Send an eSign transaction
  slug: notarize-esign-transaction
  url: https://artifacts.apis.io/notarize/skills/notarize-esign-transaction.md
- name: Subscribe to Proof transaction webhooks (V2)
  slug: notarize-subscribe-webhooks
  url: https://artifacts.apis.io/notarize/skills/notarize-subscribe-webhooks.md
slug: notarize
tags:
- Company
- PropTech
- Notarization
- Remote Online Notarization
- Identity Verification
- E-Signature
- Digital Credentials
- Real Estate
- Mortgage
- Legal Tech
website: https://www.proof.com/
---
