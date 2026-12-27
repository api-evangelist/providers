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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 3
  name: Firma.dev Agentic Access
  operation_count: 115
  slug: firma-dev-agentic-access
  summary_line: 115 operations · 71 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Company information and settings
  name: Firma.dev Company API
  phrasing_intents:
  - id: getCompany
    intent: Get my company's profile
    question: What name and website does my company have?
  - id: updateCompany
    intent: Replace my company's profile
    question: How do I change my company's name and website in one full update?
  - id: patchCompany
    intent: Change one company field
    question: Can I change just the company website without resending everything?
  - id: getCompanySettings
    intent: Get my company's settings
    question: What default signing request expiration does my company use?
  - id: updateCompanySettings
    intent: Change company settings
    question: How do I require signers to accept terms before signing?
  - id: uploadCompanyLogo
    intent: Upload a company logo
    question: How do I upload a logo for my company?
  - id: deleteCompanyLogo
    intent: Remove the company logo
    question: What happens to certificates when my company logo is removed?
  phrasing_ops: 7
  slug: firma-dev-company-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Custom field definition management for workspaces, templates, and signing requests
  name: Firma.dev Custom Fields API
  phrasing_intents:
  - id: listWorkspaceCustomFields
    intent: List custom fields in a workspace
    question: What custom fields are defined for my workspace?
  - id: createWorkspaceCustomField
    intent: Create a custom field in a workspace
    question: How do I add a custom field to a workspace?
  - id: updateWorkspaceCustomField
    intent: Update a workspace custom field definition
    question: Can I rename a custom field already defined in a workspace?
  - id: deleteWorkspaceCustomField
    intent: Delete a workspace custom field
    question: Can I remove a custom field from a workspace?
  - id: listTemplateCustomFields
    intent: List custom fields on a template
    question: What custom fields are on a template?
  - id: createTemplateCustomField
    intent: Add a custom field to a template
    question: How do I add a custom field to a template?
  - id: deleteTemplateCustomField
    intent: Remove a custom field from a template
    question: Can I remove a custom field from a template?
  - id: listSigningRequestCustomFields
    intent: List custom fields on a signing request
    question: What custom fields are on a signing request?
  phrasing_ops: 10
  slug: firma-dev-custom-fields-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Email domain setup and verification for sending signing request emails from custom domains
  name: Firma.dev Email Domains API
  phrasing_intents:
  - id: listCompanyDomains
    intent: List the company's email domains
    question: Which email domains are configured for my company?
  - id: createCompanyDomain
    intent: Add an email domain to the company
    question: How do I add a new company-wide email domain?
  - id: getCompanyDomain
    intent: Get a company email domain
    question: What verification status does a company domain have?
  - id: deleteCompanyDomain
    intent: Remove a company email domain
    question: How do I remove a company email domain?
  - id: verifyCompanyDomainOwnership
    intent: Verify a company domain's TXT record
    question: How do I confirm my company owns a domain?
  - id: finalizeCompanyDomain
    intent: Register a company domain with the email provider
    question: What DNS records does a company domain need to send emails?
  - id: verifyCompanyDomainDns
    intent: Verify a company domain's DNS records
    question: How do I confirm SPF, DKIM and DMARC are set up for a company domain?
  - id: setCompanyPrimaryDomain
    intent: Set a company's primary sending domain
    question: How do I make a company domain the primary sending domain?
  phrasing_ops: 16
  slug: firma-dev-email-domains-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Email template management for workspace and company-level customization of signing request notifications
  name: Firma.dev Email Templates API
  phrasing_intents:
  - id: listWorkspaceEmailTemplates
    intent: List a workspace's email templates
    question: What custom email templates exist for my workspace?
  - id: getWorkspaceEmailTemplate
    intent: Get one workspace email template
    question: How do I read a single email template my workspace uses?
  - id: updateWorkspaceEmailTemplate
    intent: Create or update a workspace email template
    question: How do I change the signing email a workspace sends?
  - id: deleteWorkspaceEmailTemplate
    intent: Delete a workspace email template
    question: How do I remove a custom email template from a workspace?
  - id: listCompanyEmailTemplates
    intent: List company-level email templates
    question: Which email templates are set at the company level?
  - id: updateCompanyEmailTemplate
    intent: Create or update a company email template
    question: How do I change the default signing email for the whole company?
  - id: deleteCompanyEmailTemplate
    intent: Delete a company email template
    question: How do I remove a company-level email template?
  - id: getEmailTemplateDefaults
    intent: Get the built-in default email templates
    question: What are the default email templates when no custom ones are set?
  phrasing_ops: 9
  slug: firma-dev-email-templates-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: JWT token generation and revocation for embedded templates
  name: Firma.dev JWT Management API
  phrasing_intents:
  - id: generateTemplateToken
    intent: Generate a JWT to embed a template
    question: How do I get a link that lets someone fill in a template?
  - id: revokeTemplateToken
    intent: Revoke a template embedding JWT
    question: Can I stop a template link from working by revoking its JWT?
  - id: generateSigningRequestToken
    intent: Generate a JWT to embed a signing request
    question: How do I embed a signing request so a signer can edit it?
  - id: revokeSigningRequestToken
    intent: Revoke a signing request JWT
    question: Can I revoke a signing request JWT so the embedded editor stops working?
  phrasing_ops: 4
  slug: firma-dev-jwt-management-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: 'Organization seal management: create, update, revoke, and erase seals applied to signing requests'
  name: Firma.dev Organization Seals API
  phrasing_intents:
  - id: listOrganizationSeals
    intent: List organization seals
    question: Which company seals are active?
  - id: createOrganizationSeal
    intent: Create an organization seal
    question: How do I add a typed or drawn seal to my company?
  - id: getOrganizationSeal
    intent: Get an organization seal
    question: What are the details of one seal?
  - id: updateOrganizationSeal
    intent: Update an organization seal
    question: Can I change the image on an existing seal?
  - id: revokeOrganizationSeal
    intent: Revoke an organization seal
    question: How do I revoke a seal so it can't be used?
  - id: getOrganizationSealImage
    intent: Get an organization seal's image
    question: Can I download the PNG image of a seal?
  - id: eraseOrganizationSealLineage
    intent: Permanently erase a seal's image data
    question: How do I permanently wipe every version of a seal?
  - id: listOrganizationSealApplications
    intent: List signing requests using a seal
    question: Which signing requests have used a particular seal?
  phrasing_ops: 9
  slug: firma-dev-organization-seals-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Custom signer terms-of-service / consent statements, company-level with per-language workspace overrides
  name: Firma.dev Signer Terms API
  phrasing_intents:
  - id: listCompanySignerTerms
    intent: List company signer consent terms
    question: What consent statement do signers see company-wide?
  - id: updateCompanySignerTerms
    intent: Set company signer terms for a language
    question: How do I change the consent statement signers see company-wide?
  - id: deleteCompanySignerTerms
    intent: Delete company signer terms for a language
    question: Can I remove the company-wide signer consent statement for one language?
  - id: listWorkspaceSignerTerms
    intent: List a workspace's signer terms
    question: What signer consent statement does a workspace use?
  - id: updateWorkspaceSignerTerms
    intent: Set a workspace's signer terms for a language
    question: How do I customize the signer consent statement for one workspace?
  - id: deleteWorkspaceSignerTerms
    intent: Delete a workspace's signer terms for a language
    question: Can I remove the workspace-level signer consent statement for one language?
  phrasing_ops: 6
  slug: firma-dev-signer-terms-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Document signing request operations
  name: Firma.dev Signing Requests API
  phrasing_intents:
  - id: listSigningRequests
    intent: List signing requests
    question: Which signing requests have I created?
  - id: createSigningRequest
    intent: Create a signing request from a document or template
    question: How do I set up a new document for several recipients to sign?
  - id: createAndSendSigningRequest
    intent: Create and send a signing request in one step
    question: Can I create a signing request and send it to signers in a single call?
  - id: getSigningRequest
    intent: Get a signing request
    question: What are the details of one signing request?
  - id: patchSigningRequest
    intent: Update a signing request or a recipient
    question: Can I change a recipient on a signing request before it is sent?
  - id: updateSigningRequest
    intent: Update a signing request comprehensively
    question: Can I change a signing request's properties, recipients and fields in one update?
  - id: deleteSigningRequest
    intent: Delete an unsent signing request
    question: Can I delete a signing request that hasn't been sent yet?
  - id: listSigningRequestUsers
    intent: List recipients of a signing request
    question: Who are the recipients on a signing request?
  phrasing_ops: 21
  slug: firma-dev-signing-requests-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Template management operations
  name: Firma.dev Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List document templates
    question: Which document templates have I saved?
  - id: createTemplate
    intent: Create a document template
    question: How do I create a template from a PDF?
  - id: getTemplate
    intent: Get a document template
    question: What fields and recipients are in a template?
  - id: patchTemplate
    intent: Update a template
    question: Can I change a single user on a template?
  - id: updateTemplate
    intent: Replace a template's fields, users and reminders
    question: How do I change the order of fields on a template?
  - id: deleteTemplate
    intent: Soft delete a template
    question: Can I delete a template I no longer use?
  - id: listTemplateUsers
    intent: List recipients on a template
    question: Who are the signers and CCs on a template?
  - id: listTemplateFields
    intent: List fields on a template
    question: What fields are on a template?
  phrasing_ops: 12
  slug: firma-dev-templates-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Webhook configuration and management
  name: Firma.dev Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are set up to receive signing events?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified when a signing request is completed?
  - id: getWebhook
    intent: Get a webhook
    question: What events and URL does a particular webhook subscribe to?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events without deleting it?
  - id: testWebhook
    intent: Send a test payload to a webhook
    question: How do I check that my webhook URL is reachable before relying on it?
  - id: rotateWebhookSecret
    intent: Rotate the company webhook signing secret
    question: How do I rotate the company-wide webhook signing secret?
  - id: getWebhookSecretStatus
    intent: Check the company webhook secret rotation status
    question: When was the current company webhook secret created, and when does the old one expire?
  phrasing_ops: 10
  slug: firma-dev-webhooks-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Workspace configuration and settings
  name: Firma.dev Workspace Settings API
  phrasing_intents:
  - id: getWorkspaceSettings
    intent: Get a workspace's settings
    question: What signing request email header and body does a workspace use?
  - id: updateWorkspaceSettings
    intent: Update a workspace's settings
    question: How do I change the signing request email body for a workspace?
  phrasing_ops: 2
  slug: firma-dev-workspace-settings-api
- baseURL: https://api.firma.dev/functions/v1/signing-request-api
  baseurl_source: spec
  description: Workspace management operations
  name: Firma.dev Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces
    question: Which workspaces does my company have?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace for my company?
  - id: getWorkspace
    intent: Get a workspace and its API key
    question: What is the API key for a workspace?
  - id: updateWorkspace
    intent: Replace a workspace's name
    question: Can I rename a workspace with a full update?
  - id: patchWorkspace
    intent: Change a workspace's name
    question: Can I change just the name of a workspace without sending the rest of its details?
  - id: regenerateWorkspaceApiKey
    intent: Regenerate a workspace's API key
    question: How do I rotate a workspace's API key?
  - id: expireWorkspaceApiKey
    intent: Expire pending workspace keys
    question: How do I retire pending API keys after verifying the new one?
  - id: uploadWorkspaceLogo
    intent: Upload a workspace logo
    question: How do I brand certificates and emails with my own logo?
  phrasing_ops: 9
  slug: firma-dev-workspaces-api
artifact_total: 84
asyncapis:
- description: ''
  name: Firma Dev Webhooks
  slug: firma-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/firma-dev/capabilities/firma-dev-capability-edges.yml
  title: Firma.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/firma-dev-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/firma-dev/mcp/firma-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/firma-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/firma-dev/agentic-access/firma-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firma-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/firma-dev/plans/firma-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firma-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firma-dev/rules/firma-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/firma-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/firma-dev/json-ld/firma-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firma-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/firma-dev/vocabulary/firma-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firma-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firma-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firma-dev/data-model/firma-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firma-dev-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://firma.dev/trust
- group: design
  href: https://artifacts.apis.io/firma-dev/errors/firma-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firma-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firma-dev/conformance/firma-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firma-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firma-dev/llms/firma-dev-llms.txt
  title: Firma.dev llms.txt (https://www.firma.dev/llms.txt)
  type: LLMsTxt
  url: llms/firma-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/firma-dev/llms/firma-dev-docs-llms.txt
  title: Firma.dev docs llms.txt (https://docs.firma.dev/llms.txt)
  type: LLMsTxt
  url: llms/firma-dev-docs-llms.txt
- group: design
  href: https://artifacts.apis.io/firma-dev/asyncapi/firma-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/firma-dev-webhooks.yml
- group: design
  title: Firma.dev webhooks guide
  type: Webhooks
  url: https://docs.firma.dev/guides/webhooks
- group: design
  title: Firma.dev API reference - Webhooks
  type: Webhooks
  url: https://docs.firma.dev/api-reference/v01.00.02/webhooks/create-webhook
- group: other
  href: https://artifacts.apis.io/firma-dev/a2a/firma-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/firma-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/firma-dev/mcp/firma-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firma-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/firma-dev/hosts/firma-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firma-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/firma-dev/vendors/firma-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firma-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firma.dev/legal/terms-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firma.dev
- group: auth
  title: ''
  type: Security
  url: https://firma.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firma.dev/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://firma.dev/media
- group: auth
  href: https://artifacts.apis.io/firma-dev/authentication/firma-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firma-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/firma-dev/security/firma-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/firma-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/firma-dev/security/firma-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firma-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firma.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firma.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.firma.dev/api-reference/v01.38.00/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.firma.dev/guides/complete-setup-guide
- group: commercial
  title: ''
  type: Pricing
  url: https://firma.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.firma.dev/signup
- group: operate
  title: ''
  type: Support
  url: https://firma.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://firma.dev/insights
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/firma-dev/workspace
- group: commercial
  href: https://artifacts.apis.io/firma-dev/terms/firma-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firma-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firma-dev/privacy/firma-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firma-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firma-dev/compliance/firma-dev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/firma-dev-compliance.yml
- group: other
  href: https://artifacts.apis.io/firma-dev/eligibility/firma-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firma-dev-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.firma.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.firma.dev/.well-known/skills/index.json
created: '2026-09-25'
description: Firma.dev provides an electronic signature API for developers, with pay-as-you-go pricing starting at €0.049 per envelope and no minimums or contracts. It offers embeddable signing with custom branding - template and signing-request editors and the signing experience embed in the customer's own product, with isolated customer workspaces. It is built for ESIGN, UETA and eIDAS with audit trails, supports SOC 2 and ISO/IEC 27001, and addresses GDPR. It offers a REST API described in OpenAPI, webhook events, and sample apps for embedding e-signatures directly into applications.
finops:
- has_sources: true
  method: derived
  name: Firma.dev Finops
  primary_unit: ''
  service_category: ''
  slug: firma-dev-finops
  template: true
image: https://framerusercontent.com/assets/6BZ6uZhXFZ37plllWJaDRaNVyoo.png
json_schemas:
- name: AnchorTag
  property_count: 25
  slug: firma-dev-anchor-tag
- name: ApiKeyExpireResponse
  property_count: 4
  slug: firma-dev-api-key-expire-response
- name: ApiKeyRegenerateResponse
  property_count: 4
  slug: firma-dev-api-key-regenerate-response
- name: CompanyEmailTemplateListResponse
  property_count: 1
  slug: firma-dev-company-email-template-list-response
- name: Company
  property_count: 10
  slug: firma-dev-company
- name: CompanySettings
  property_count: 27
  slug: firma-dev-company-settings
- name: ConditionSet
  property_count: 2
  slug: firma-dev-condition-set
- name: CustomFieldListResponse
  property_count: 1
  slug: firma-dev-custom-field-list-response
- name: DomainCreateResponse
  property_count: 2
  slug: firma-dev-domain-create-response
- name: DomainFinalizeResponse
  property_count: 4
  slug: firma-dev-domain-finalize-response
- name: DomainListResponse
  property_count: 2
  slug: firma-dev-domain-list-response
- name: Domain
  property_count: 10
  slug: firma-dev-domain
- name: DomainVerifyDnsResponse
  property_count: 4
  slug: firma-dev-domain-verify-dns-response
- name: DomainVerifyOwnershipResponse
  property_count: 3
  slug: firma-dev-domain-verify-ownership-response
- name: EmailTemplateDefaultsResponse
  property_count: 2
  slug: firma-dev-email-template-defaults-response
- name: EmailTemplateDeleteResponse
  property_count: 2
  slug: firma-dev-email-template-delete-response
- name: EmailTemplatePlaceholdersResponse
  property_count: 1
  slug: firma-dev-email-template-placeholders-response
- name: EmailTemplate
  property_count: 6
  slug: firma-dev-email-template
- name: Field
  property_count: 22
  slug: firma-dev-field
- name: GenerateJWTRequest
  property_count: 1
  slug: firma-dev-generate-jwtrequest
- name: GenerateSigningRequestJWTRequest
  property_count: 1
  slug: firma-dev-generate-signing-request-jwtrequest
- name: GenerateSigningRequestJWTResponse
  property_count: 5
  slug: firma-dev-generate-signing-request-jwtresponse
- name: GenerateTemplateTokenResponse
  property_count: 3
  slug: firma-dev-generate-template-token-response
- name: LogoDeleteResponse
  property_count: 1
  slug: firma-dev-logo-delete-response
- name: LogoUploadResponse
  property_count: 2
  slug: firma-dev-logo-upload-response
- name: MessageResponse
  property_count: 1
  slug: firma-dev-message-response
- name: OrganizationSealCreate
  property_count: 10
  slug: firma-dev-organization-seal-create
- name: OrganizationSeal
  property_count: 19
  slug: firma-dev-organization-seal
- name: Recipient
  property_count: 17
  slug: firma-dev-recipient
- name: Reminder
  property_count: 10
  slug: firma-dev-reminder
- name: RevokeJWTResponse
  property_count: 3
  slug: firma-dev-revoke-jwtresponse
- name: RevokeSigningRequestJWTResponse
  property_count: 3
  slug: firma-dev-revoke-signing-request-jwtresponse
- name: RotateSecretResponse
  property_count: 4
  slug: firma-dev-rotate-secret-response
- name: SealAccessLogEntry
  property_count: 7
  slug: firma-dev-seal-access-log-entry
- name: SealApplication
  property_count: 8
  slug: firma-dev-seal-application
- name: SealImage
  property_count: 3
  slug: firma-dev-seal-image
- name: SealStatement
  property_count: 6
  slug: firma-dev-seal-statement
- name: SecretStatusResponse
  property_count: 4
  slug: firma-dev-secret-status-response
- name: SignerTermsDeleteResponse
  property_count: 2
  slug: firma-dev-signer-terms-delete-response
- name: SignerTermsListResponse
  property_count: 1
  slug: firma-dev-signer-terms-list-response
- name: SignerTermsUpdateResponse
  property_count: 3
  slug: firma-dev-signer-terms-update-response
- name: SigningRequestCustomField
  property_count: 6
  slug: firma-dev-signing-request-custom-field
- name: SigningRequestDetail
  property_count: 26
  slug: firma-dev-signing-request-detail
- name: SigningRequestSettings
  property_count: 15
  slug: firma-dev-signing-request-settings
- name: SigningRequestUpdateResponse
  property_count: 6
  slug: firma-dev-signing-request-update-response
- name: TemplateCopyResponse
  property_count: 4
  slug: firma-dev-template-copy-response
- name: TemplateCustomField
  property_count: 5
  slug: firma-dev-template-custom-field
- name: TemplateDuplicateResponse
  property_count: 6
  slug: firma-dev-template-duplicate-response
- name: TemplatePatchResponse
  property_count: 3
  slug: firma-dev-template-patch-response
- name: Template
  property_count: 13
  slug: firma-dev-template
- name: TestWebhookResponse
  property_count: 5
  slug: firma-dev-test-webhook-response
- name: WebhookListResponse
  property_count: 2
  slug: firma-dev-webhook-list-response
- name: Webhook
  property_count: 9
  slug: firma-dev-webhook
- name: WorkspaceCustomField
  property_count: 7
  slug: firma-dev-workspace-custom-field
- name: WorkspaceEmailTemplateListResponse
  property_count: 2
  slug: firma-dev-workspace-email-template-list-response
- name: WorkspaceListResponse
  property_count: 2
  slug: firma-dev-workspace-list-response
- name: Workspace
  property_count: 13
  slug: firma-dev-workspace
- name: WorkspaceSettings
  property_count: 32
  slug: firma-dev-workspace-settings
jsonld:
- class_count: 108
  name: Firma Dev Context
  property_count: 312
  slug: firma-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.firma.dev; 3 tools listed.
  name: Firma.dev MCP Server
  slug: firma-dev-mcp-yml
modified: '2026-10-06'
name: Firma.dev
nav: Providers
network: true
overview: 'Firma.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Company API, Custom Fields API, Email Domains API, and 9 more. Tagged areas include Company, E-Signature, Developer Tools, and Low Cost.


  The Firma.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Firma.dev''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 37 more developer resources.'
plans:
- name: Firma.dev Plans Pricing
  plan_count: 2
  slug: firma-dev-plans-pricing
- name: Firma.dev Price Estimates
  plan_count: 0
  slug: firma-dev-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Firma.dev API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: firma-dev-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.21
  coverage:
    artifact_dirs: 36
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 43.6
    discoverability: 51.7
    operational_transparency: 31.0
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.3
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/firma-dev/firma-dev-2026-10-11T104506.png
security:
- kind: authentication
  name: Firma.dev Authentication
  slug: firma-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Firma.dev Domain Security
  slug: firma-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Firma.dev Trust Center
  slug: firma-dev-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: firma-dev-create-and-test-webhook
  slug: firma-dev-create-and-test-webhook
  url: https://artifacts.apis.io/firma-dev/skills/firma-dev-create-and-test-webhook.md
- name: firma-dev-create-workspace-with-logo
  slug: firma-dev-create-workspace-with-logo
  url: https://artifacts.apis.io/firma-dev/skills/firma-dev-create-workspace-with-logo.md
- name: firma-dev-jwt-management-generate-and-revoke-signing-request
  slug: firma-dev-jwt-management-generate-and-revoke-signing-request
  url: https://artifacts.apis.io/firma-dev/skills/firma-dev-jwt-management-generate-and-revoke-signing-request.md
slug: firma-dev
tags:
- Company
- E-Signature
- Developer Tools
- Low Cost
website: https://firma.dev/
---
