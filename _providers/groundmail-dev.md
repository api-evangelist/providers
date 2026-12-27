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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 4
  name: groundmail-dev Agentic Access
  operation_count: 91
  slug: groundmail-dev-agentic-access
  summary_line: 91 operations · 53 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Create and manage event-driven transactional automations
  name: groundmail-dev Automations API
  phrasing_intents:
  - id: listAutomations
    intent: List my email automations
    question: Which email automations have I set up?
  - id: createAutomation
    intent: Create a new email automation
    question: How do I build an email automation that fires on a trigger?
  - id: getAutomation
    intent: Get an email automation
    question: What trigger and steps does one automation have?
  - id: updateAutomation
    intent: Update an automation's definition
    question: Can I change the trigger or steps of an existing automation?
  - id: deleteAutomation
    intent: Delete an automation
    question: How do I permanently remove an automation?
  - id: automationAction
    intent: Activate or pause an automation
    question: How do I pause an automation I don't need right now?
  - id: listAutomationRuns
    intent: List runs of an automation
    question: Which runs of an automation have failed?
  - id: getAutomationRun
    intent: Get an automation run
    question: What happened in a particular automation run?
  phrasing_ops: 9
  slug: groundmail-dev-automations-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Best-effort metrics computed from stored email events
  name: groundmail-dev Deliverability API
  phrasing_intents:
  - id: getDeliverability
    intent: Get deliverability insights for recent sends
    question: How deliverable are my recent transactional sends?
  phrasing_ops: 1
  slug: groundmail-dev-deliverability-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: DMARC monitoring per domain (aggregate reports, sending sources, enforcement readiness)
  name: groundmail-dev Dmarc API
  phrasing_intents:
  - id: getDmarcMonitoring
    intent: Get DMARC monitoring for a domain
    question: Is DMARC monitoring on for my domain?
  - id: enableDmarcMonitoring
    intent: Turn on DMARC monitoring
    question: How do I start DMARC monitoring for my domain?
  - id: updateDmarcMonitoring
    intent: Turn the DMARC digest on or off
    question: Can I stop the weekly DMARC digest email?
  - id: disableDmarcMonitoring
    intent: Stop DMARC monitoring
    question: How do I stop DMARC monitoring for my domain?
  phrasing_ops: 4
  slug: groundmail-dev-dmarc-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: The Domains API from groundmail-dev — 2 operation(s) for domains.
  name: groundmail-dev Domains API
  phrasing_intents:
  - id: listDomains
    intent: List sending domains
    question: Which domains am I sending email from?
  - id: createDomain
    intent: Add a sending domain
    question: How do I add a new domain to send email from?
  - id: getDomain
    intent: Get a sending domain and its DNS records
    question: What DNS records do I need to publish for a sending domain?
  - id: domainAction
    intent: Verify a domain's DNS or apply DNS via a provider
    question: How do I verify a domain's DNS records?
  - id: updateDomain
    intent: Update a domain's tracking and TLS settings
    question: Can I turn on open and click tracking for a sending domain?
  - id: deleteDomain
    intent: Delete a sending domain
    question: How do I stop sending from a domain?
  phrasing_ops: 6
  slug: groundmail-dev-domains-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: The Emails API from groundmail-dev — 5 operation(s) for emails.
  name: groundmail-dev Emails API
  phrasing_intents:
  - id: listEmails
    intent: List recent sent emails
    question: Which emails have I sent recently?
  - id: sendEmail
    intent: Send a transactional email
    question: How do I send a transactional email to a customer?
  - id: sendEmailBatch
    intent: Send a batch of transactional emails
    question: Can I send many transactional emails in one request?
  - id: getEmail
    intent: Retrieve a sent email
    question: What was the subject and body of an email I sent?
  - id: updateScheduledEmail
    intent: Reschedule or cancel a scheduled email
    question: Can I reschedule an email I scheduled for later?
  - id: resendEmail
    intent: Resend a previously stored email
    question: Can I resend an email I already sent?
  - id: testEmailWebhookEvent
    intent: Simulate a webhook event
    question: How do I test my webhook endpoint with a simulated email event?
  phrasing_ops: 7
  slug: groundmail-dev-emails-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Custom events that trigger transactional automations
  name: groundmail-dev Events API
  phrasing_intents:
  - id: triggerEvent
    intent: Ingest a custom event for automations
    question: How do I send a custom event to trigger my automations?
  phrasing_ops: 1
  slug: groundmail-dev-events-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Receive domains, inbound ingestion, and received email retrieval
  name: groundmail-dev Inbound API
  phrasing_intents:
  - id: listReceivedEmails
    intent: List received inbound emails
    question: How do I see all the emails my domain received through Groundmail?
  - id: getReceivedEmail
    intent: Retrieve an inbound email with attachments
    question: How do I download the attachments from an email I received?
  phrasing_ops: 2
  slug: groundmail-dev-inbound-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: The Integrations API from groundmail-dev — 3 operation(s) for integrations.
  name: groundmail-dev Integrations API
  phrasing_intents:
  - id: getCloudflareIntegration
    intent: Check the Cloudflare integration status
    question: Is my Cloudflare integration connected?
  - id: putCloudflareIntegration
    intent: Save a Cloudflare API token
    question: How do I connect Cloudflare DNS to Groundmail?
  - id: deleteCloudflareIntegration
    intent: Disconnect Cloudflare
    question: How do I disconnect Cloudflare DNS?
  - id: getVercelIntegration
    intent: Check the Vercel integration status
    question: Is my Vercel integration connected?
  - id: putVercelIntegration
    intent: Save a Vercel API token
    question: How do I connect Vercel DNS to Groundmail?
  - id: deleteVercelIntegration
    intent: Disconnect Vercel
    question: How do I disconnect Vercel DNS?
  - id: getTwilioIntegration
    intent: Check the Twilio integration status
    question: Is my Twilio integration connected?
  - id: putTwilioIntegration
    intent: Connect Twilio for SMS automations
    question: How do I connect Twilio for SMS automations?
  phrasing_ops: 9
  slug: groundmail-dev-integrations-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: 'Beta. Import templates, suppressions, sending domains and webhooks from SendGrid, Postmark, Mailgun, Resend or Amazon SES. The provider key (Amazon SES: access key and secret) is used for the request '
  name: groundmail-dev Migrations API
  phrasing_intents:
  - id: listMigrations
    intent: List email account imports
    question: Which email account imports have I run?
  - id: createMigration
    intent: Import an email account
    question: How do I import my SendGrid account?
  - id: getMigration
    intent: Get an import report
    question: What did my import miss and what are the next steps?
  - id: downloadMigrationReport
    intent: Download an import report
    question: Can I download my import report as CSV?
  phrasing_ops: 4
  slug: groundmail-dev-migrations-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: OAuth 2.0 Device Authorization Grant (RFC 8628) for the CLI and agents, the authorization code grant with PKCE for the hosted MCP server, dynamic client registration (RFC 7591), token refresh with rot
  name: groundmail-dev OAuth API
  phrasing_intents:
  - id: registerOAuthClient
    intent: Register an OAuth client
    question: How do I register an OAuth client for my MCP app?
  - id: startDeviceAuthorization
    intent: Start a device sign-in
    question: How do I start a device sign-in for my CLI?
  - id: oauthToken
    intent: Exchange a device code or refresh token for tokens
    question: How do I poll a device sign-in with a device code?
  - id: oauthRevoke
    intent: Revoke an access or refresh token
    question: How do I end a user's sign-in by revoking their refresh token?
  - id: oauthUserInfo
    intent: Get the signed-in user from an access token
    question: Who is the user behind my current access token?
  - id: oauthUserInfoPost
    intent: Get the signed-in user from an access token (POST)
    question: Is there a POST form of the user info endpoint?
  phrasing_ops: 6
  slug: groundmail-dev-oauth-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: The SmtpCredentials API from groundmail-dev — 2 operation(s) for smtpcredentials.
  name: groundmail-dev Smtp Credentials API
  phrasing_intents:
  - id: listSmtpCredentials
    intent: List SMTP credentials
    question: Which SMTP credentials have I created for sending email?
  - id: createSmtpCredential
    intent: Create an SMTP credential
    question: How do I generate a new SMTP username and password for sending email?
  - id: deleteSmtpCredential
    intent: Revoke an SMTP credential
    question: How do I revoke an SMTP credential I no longer use?
  phrasing_ops: 3
  slug: groundmail-dev-smtpcredentials-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Account-level recipient suppressions (bounce/complaint/manual)
  name: groundmail-dev Suppressions API
  phrasing_intents:
  - id: listSuppressions
    intent: List suppression list entries
    question: Which emails are on my suppression list?
  - id: createSuppression
    intent: Add an email to the suppression list
    question: How do I stop sending mail to a specific address?
  - id: deleteSuppressionByEmail
    intent: Remove a suppression by email
    question: Can I lift a suppression for one email address?
  - id: deleteSuppression
    intent: Remove a suppression by id
    question: Can I delete a suppression entry by its id?
  phrasing_ops: 4
  slug: groundmail-dev-suppressions-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Email templates with `{{variable}}` interpolation
  name: groundmail-dev Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List email templates
    question: Which email templates are in my account?
  - id: createTemplate
    intent: Create a draft email template
    question: How do I create a new email template as a draft?
  - id: listTemplateStarters
    intent: List starter templates
    question: What starter templates are available to copy into my account?
  - id: createTemplateFromStarter
    intent: Create a published template from a starter
    question: How do I copy a starter template into my account as a published template?
  - id: getTemplate
    intent: Get an email template
    question: How do I view one email template by its id or alias?
  - id: updateTemplate
    intent: Update an email template
    question: How do I change the subject of an existing template?
  - id: deleteTemplate
    intent: Delete an email template
    question: How do I delete an email template?
  - id: templateAction
    intent: Publish or duplicate a template
    question: How do I publish a draft template?
  phrasing_ops: 13
  slug: groundmail-dev-templates-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Your own customers inside one Groundmail account, each with its own domains, suppression list, stats, sending ramp and pause switch. Included on Scale and Dedicated.
  name: groundmail-dev Tenants API
  phrasing_intents:
  - id: listTenants
    intent: List tenants
    question: Which tenants do I have inside my account?
  - id: createTenant
    intent: Create a tenant
    question: How do I add a new customer as a tenant?
  - id: getTenant
    intent: Retrieve a tenant
    question: What are the settings of one tenant?
  - id: updateTenant
    intent: Pause, resume or update a tenant
    question: How do I pause a tenant's sending?
  - id: deleteTenant
    intent: Delete a tenant
    question: How do I remove a tenant and its suppression list?
  - id: getTenantStats
    intent: Get a tenant's email stats
    question: How many emails has a tenant sent in the last 30 days?
  - id: listTenantDomains
    intent: List a tenant's domains
    question: Which domains belong to a tenant?
  - id: assignTenantDomain
    intent: Give an existing domain to a tenant
    question: How do I hand an existing domain over to a tenant?
  phrasing_ops: 9
  slug: groundmail-dev-tenants-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: A test domain per team. Mail sent to it from any email provider is caught and never delivered, so tests can wait for an email and read its code and links.
  name: groundmail-dev Test inbox API
  phrasing_intents:
  - id: getTestInbox
    intent: Get the team test inbox
    question: What test email address does my team get?
  - id: listTestInboxEmails
    intent: List caught test emails
    question: Which test emails has my team caught?
  - id: getTestInboxEmail
    intent: Get a caught test email
    question: What did a test email contain?
  - id: waitForTestInboxEmail
    intent: Wait for a test email
    question: How do I wait for a test email to arrive?
  phrasing_ops: 4
  slug: groundmail-dev-test-inbox-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Groundmail validation — check an address before you accept or send to it
  name: groundmail-dev Validation API
  phrasing_intents:
  - id: validateEmail
    intent: Check whether an email address is valid
    question: Is this email address syntactically valid and deliverable?
  phrasing_ops: 1
  slug: groundmail-dev-validation-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: The Webhooks API from groundmail-dev — 2 operation(s) for webhooks.
  name: groundmail-dev Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I get notified when an email is sent?
  - id: getWebhook
    intent: Retrieve a webhook endpoint
    question: What URL and events does a particular webhook have?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 5
  slug: groundmail-dev-webhooks-api
- baseURL: https://api.groundmail.dev
  baseurl_source: declared
  description: Manage API keys (list, create, revoke)
  name: groundmail-dev API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: createApiKey
    intent: Create an API key
    question: How do I create a new API key?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: groundmail-dev-api-keys-api
artifact_total: 86
asyncapis:
- description: ''
  name: Groundmail Dev Webhooks
  slug: groundmail-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/groundmail-dev/capabilities/groundmail-dev-capability-edges.yml
  title: groundmail-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/groundmail-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/groundmail-dev/agentic-access/groundmail-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groundmail-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/groundmail-dev/plans/groundmail-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groundmail-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/rules/groundmail-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/groundmail-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/json-ld/groundmail-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groundmail-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/groundmail-dev/vocabulary/groundmail-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groundmail-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/groundmail-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/asyncapi/groundmail-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/groundmail-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/data-model/groundmail-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groundmail-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/groundmail-dev/cli/groundmail-dev-cli.yml
  title: ''
  type: CLI
  url: cli/groundmail-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/conventions/groundmail-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/groundmail-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/conventions/groundmail-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groundmail-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/groundmail-dev/security/groundmail-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/groundmail-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/groundmail-dev/authentication/groundmail-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groundmail-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/errors/groundmail-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groundmail-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groundmail-dev/conformance/groundmail-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundmail-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groundmail-dev/llms/groundmail-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundmail-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/groundmail-dev/well-known/groundmail-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groundmail-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/groundmail-dev/well-known/groundmail-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundmail-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/groundmail-dev/hosts/groundmail-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groundmail-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/groundmail-dev/vendors/groundmail-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groundmail-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groundmail.dev/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://groundmail.dev/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.groundmail.dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groundmail.dev/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://groundmail.dev/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://groundmail.dev/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Groundmail
- group: operate
  title: ''
  type: ChangeLog
  url: https://groundmail.dev/changelog/
- group: company
  title: ''
  type: Blog
  url: https://groundmail.dev/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.groundmail.dev/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.groundmail.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.groundmail.dev.\n-
- group: docs
  title: ''
  type: APIReference
  url: https://docs.groundmail.dev/api-explorer
- group: auth
  href: https://artifacts.apis.io/groundmail-dev/security/groundmail-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/groundmail-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/groundmail-dev/security/groundmail-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundmail-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groundmail.dev/
- group: commercial
  href: https://artifacts.apis.io/groundmail-dev/terms/groundmail-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groundmail-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groundmail-dev/privacy/groundmail-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groundmail-dev-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/groundmail/groundmail-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/groundmail/groundmail-openclaw
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://groundmail.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.groundmail.dev/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Groundmail provides a transactional email API and SMTP service designed for developers to send password resets, receipts, alerts, and other automated messages. The platform separates transactional mail from marketing campaigns, offering dedicated IPs, automation features, and a free tier of 3,000 emails per month. It aims to simplify email integration for applications while ensuring deliverability and compliance.
finops:
- has_sources: true
  method: derived
  name: groundmail-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: groundmail-dev-finops
  template: false
image: https://groundmail.dev/opengraph-image
json_schemas:
- name: Asset
  property_count: 8
  slug: groundmail-dev-asset
- name: AutomationActionRequest
  property_count: 1
  slug: groundmail-dev-automation-action-request
- name: AutomationResponse
  property_count: 2
  slug: groundmail-dev-automation-response
- name: CloudflareIntegrationResponse
  property_count: 1
  slug: groundmail-dev-cloudflare-integration-response
- name: CreateApiKeyRequest
  property_count: 6
  slug: groundmail-dev-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 10
  slug: groundmail-dev-create-api-key-response
- name: CreateAutomationRequest
  property_count: 4
  slug: groundmail-dev-create-automation-request
- name: CreateMigrationRequest
  property_count: 11
  slug: groundmail-dev-create-migration-request
- name: CreateSmtpCredentialRequest
  property_count: 1
  slug: groundmail-dev-create-smtp-credential-request
- name: CreateSmtpCredentialResponse
  property_count: 10
  slug: groundmail-dev-create-smtp-credential-response
- name: CreateSuppressionRequest
  property_count: 3
  slug: groundmail-dev-create-suppression-request
- name: CreateTemplateRequest
  property_count: 12
  slug: groundmail-dev-create-template-request
- name: CreateWebhookRequest
  property_count: 3
  slug: groundmail-dev-create-webhook-request
- name: CreateWebhookResponse
  property_count: 2
  slug: groundmail-dev-create-webhook-response
- name: DeliverabilityInsightsResponse
  property_count: 8
  slug: groundmail-dev-deliverability-insights-response
- name: DeviceAuthorizationRequest
  property_count: 4
  slug: groundmail-dev-device-authorization-request
- name: DeviceAuthorizationResponse
  property_count: 6
  slug: groundmail-dev-device-authorization-response
- name: DmarcResponse
  property_count: 1
  slug: groundmail-dev-dmarc-response
- name: Domain
  property_count: 16
  slug: groundmail-dev-domain
- name: EmailListItem
  property_count: 25
  slug: groundmail-dev-email-list-item
- name: EmailWebhookEventPayload
  property_count: 3
  slug: groundmail-dev-email-webhook-event-payload
- name: ListApiKeysResponse
  property_count: 3
  slug: groundmail-dev-list-api-keys-response
- name: ListAutomationRunsResponse
  property_count: 1
  slug: groundmail-dev-list-automation-runs-response
- name: ListAutomationsResponse
  property_count: 1
  slug: groundmail-dev-list-automations-response
- name: ListCategoryOptOutsResponse
  property_count: 3
  slug: groundmail-dev-list-category-opt-outs-response
- name: ListReceivedEmailsResponse
  property_count: 3
  slug: groundmail-dev-list-received-emails-response
- name: ListSmtpCredentialsResponse
  property_count: 3
  slug: groundmail-dev-list-smtp-credentials-response
- name: ListSuppressionsResponse
  property_count: 3
  slug: groundmail-dev-list-suppressions-response
- name: ListTemplatesResponse
  property_count: 3
  slug: groundmail-dev-list-templates-response
- name: ListTestInboxEmailsResponse
  property_count: 3
  slug: groundmail-dev-list-test-inbox-emails-response
- name: ListWebhooksResponse
  property_count: 3
  slug: groundmail-dev-list-webhooks-response
- name: OAuthClientRegistrationRequest
  property_count: 4
  slug: groundmail-dev-oauth-client-registration-request
- name: OAuthClientRegistrationResponse
  property_count: 8
  slug: groundmail-dev-oauth-client-registration-response
- name: OAuthTokenRequest
  property_count: 10
  slug: groundmail-dev-oauth-token-request
- name: OAuthTokenResponse
  property_count: 7
  slug: groundmail-dev-oauth-token-response
- name: ReceivedEmailResponse
  property_count: 1
  slug: groundmail-dev-received-email-response
- name: RemoteApplyDnsCredentials
  property_count: 17
  slug: groundmail-dev-remote-apply-dns-credentials
- name: SendEmailRequest
  property_count: 24
  slug: groundmail-dev-send-email-request
- name: SuppressionResponse
  property_count: 1
  slug: groundmail-dev-suppression-response
- name: TemplateStarter
  property_count: 10
  slug: groundmail-dev-template-starter
- name: TemplateVersion
  property_count: 13
  slug: groundmail-dev-template-version
- name: TestInboxEmailResponse
  property_count: 1
  slug: groundmail-dev-test-inbox-email-response
- name: TestInboxResponse
  property_count: 1
  slug: groundmail-dev-test-inbox-response
- name: TriggerEventRequest
  property_count: 6
  slug: groundmail-dev-trigger-event-request
- name: TriggerEventResponse
  property_count: 6
  slug: groundmail-dev-trigger-event-response
- name: TwilioConnectRequest
  property_count: 4
  slug: groundmail-dev-twilio-connect-request
- name: TwilioIntegrationResponse
  property_count: 1
  slug: groundmail-dev-twilio-integration-response
- name: UpdateAutomationRequest
  property_count: 4
  slug: groundmail-dev-update-automation-request
- name: UpdateTemplateRequest
  property_count: 12
  slug: groundmail-dev-update-template-request
- name: UpdateWebhookRequest
  property_count: 4
  slug: groundmail-dev-update-webhook-request
- name: ValidateEmailRequest
  property_count: 1
  slug: groundmail-dev-validate-email-request
- name: ValidateEmailResponse
  property_count: 7
  slug: groundmail-dev-validate-email-response
- name: VercelIntegrationResponse
  property_count: 1
  slug: groundmail-dev-vercel-integration-response
- name: WebhookResponse
  property_count: 1
  slug: groundmail-dev-webhook-response
jsonld:
- class_count: 120
  name: Groundmail Dev Context
  property_count: 335
  slug: groundmail-dev-context
layout: provider
modified: '2026-10-30'
name: groundmail-dev
nav: Providers
network: true
overview: 'groundmail-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Automations API, Deliverability API, Dmarc API, and 15 more. Tagged areas include Email, Transactional, SMTP, and Developers.


  The groundmail-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  groundmail-dev''s developer surface includes CLI, authentication, support, pricing, changelog, engineering blog, getting-started guide, and 36 more developer resources.'
plans:
- name: groundmail-dev Plans Pricing
  plan_count: 2
  slug: groundmail-dev-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: groundmail-dev API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 2
  slug: groundmail-dev-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.47
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 62.2
    discoverability: 76.8
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/groundmail-dev/groundmail-dev-2026-11-03T133105.png
security:
- kind: authentication
  name: groundmail-dev Authentication
  slug: groundmail-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: groundmail-dev Domain Security
  slug: groundmail-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: groundmail-dev Vulnerability Disclosure
  slug: groundmail-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: groundmail-dev-create-and-activate-automation
  slug: groundmail-dev-create-and-activate-automation
  url: https://artifacts.apis.io/groundmail-dev/skills/groundmail-dev-create-and-activate-automation.md
- name: groundmail-dev-create-and-test-template
  slug: groundmail-dev-create-and-test-template
  url: https://artifacts.apis.io/groundmail-dev/skills/groundmail-dev-create-and-test-template.md
- name: groundmail-dev-manage-tenant-domain
  slug: groundmail-dev-manage-tenant-domain
  url: https://artifacts.apis.io/groundmail-dev/skills/groundmail-dev-manage-tenant-domain.md
- name: groundmail-dev-manage-webhooks
  slug: groundmail-dev-manage-webhooks
  url: https://artifacts.apis.io/groundmail-dev/skills/groundmail-dev-manage-webhooks.md
- name: groundmail-dev-send-transactional-email
  slug: groundmail-dev-send-transactional-email
  url: https://artifacts.apis.io/groundmail-dev/skills/groundmail-dev-send-transactional-email.md
slug: groundmail-dev
tags:
- Email
- Transactional
- SMTP
- Developers
website: https://groundmail.dev/
---
