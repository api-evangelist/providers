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
    cli: half
    consent_identity: signal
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
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 69.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 1
  name: Resend Agentic Access
  operation_count: 112
  slug: resend-agentic-access
  summary_line: 112 operations · 65 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Primary Resend email API.
  name: Resend API
  slug: resend-main-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Audiences through the Resend API.
  name: Resend Audiences API
  phrasing_intents:
  - id: postAudiences
    intent: Create a contact audience
    question: How do I create a new contact list?
  - id: getAudiences
    intent: List contact audiences
    question: What contact audiences have I created?
  - id: deleteAudiencesById
    intent: Delete a contact audience
    question: How do I delete an entire audience?
  - id: getAudiencesById
    intent: Retrieve a contact audience
    question: What are the details of one audience?
  - id: postAudiencesByAudienceIdContacts
    intent: Add a contact to an audience
    question: How do I add a single email to an audience?
  - id: getAudiencesByAudienceIdContacts
    intent: List contacts in an audience
    question: Who is in a particular audience?
  - id: deleteAudiencesByAudienceIdContactsByEmail
    intent: Remove a contact by email
    question: How do I remove one person from an audience by email?
  - id: deleteAudiencesByAudienceIdContactsById
    intent: Remove a contact by id
    question: How do I remove a contact from an audience by id?
  phrasing_ops: 10
  slug: resend-audiences-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: The Broadcasts API from Resend — 2 operation(s) for broadcasts.
  name: Resend Broadcasts API
  phrasing_intents:
  - id: postBroadcasts
    intent: Send an email broadcast
    question: How do I send a newsletter to an audience?
  - id: getBroadcasts
    intent: List email broadcasts
    question: Which email broadcasts have I created?
  - id: deleteBroadcastsById
    intent: Delete a draft broadcast
    question: Can I delete a broadcast that hasn't been sent yet?
  - id: getBroadcastsById
    intent: Get an email broadcast
    question: What's in a particular broadcast?
  phrasing_ops: 4
  slug: resend-broadcasts-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage domains through the Resend API.
  name: Resend Domains API
  phrasing_intents:
  - id: postDomains
    intent: Add a sending domain
    question: How do I add a new domain so I can send email from it?
  - id: getDomains
    intent: List sending domains
    question: Which domains have I added for sending email?
  - id: getDomainsByDomainId
    intent: Get a sending domain
    question: What are the settings of one sending domain?
  - id: patchDomainsByDomainId
    intent: Update a sending domain
    question: Can I turn on open tracking for an existing domain?
  - id: deleteDomainsByDomainId
    intent: Remove a sending domain
    question: How do I stop sending from a domain I no longer use?
  - id: postDomainsByDomainIdVerify
    intent: Verify a sending domain
    question: How do I verify a domain I added so I can start sending?
  phrasing_ops: 6
  slug: resend-domains-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Start sending emails through the Resend API.
  name: Resend Emails API
  phrasing_intents:
  - id: postEmails
    intent: Send an email
    question: How do I send a plain text email to a customer?
  - id: getEmailsByEmailId
    intent: Get an email
    question: What subject and status does a sent email have?
  - id: patchEmailsByEmailId
    intent: Update an email
    question: Can I change the subject of an email after sending it?
  - id: postEmailsByEmailIdCancel
    intent: Cancel a scheduled email
    question: How do I stop an email that's scheduled to go out later?
  - id: postEmailsBatch
    intent: Send up to 100 emails at once
    question: Can I send a batch of up to 100 emails in one request?
  phrasing_ops: 5
  slug: resend-emails-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: The Send API from Resend — 1 operation(s) for send.
  name: Resend Send API
  phrasing_intents:
  - id: postBroadcastsByIdSend
    intent: Send or schedule a broadcast
    question: How do I send a broadcast right away?
  phrasing_ops: 1
  slug: resend-send-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: The Apis API from Resend — 2 operation(s) for apis.
  name: Resend APIS API
  phrasing_intents:
  - id: postApiKeys
    intent: Create an API key
    question: How do I generate a new API key for my app?
  - id: getApiKeys
    intent: List API keys
    question: Which API keys have been issued to my account?
  - id: deleteApiKeysByApiKeyId
    intent: Revoke an API key
    question: How do I revoke an API key that leaked?
  phrasing_ops: 3
  slug: resend-apis-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: The API keys API from Resend, for api keys.
  name: Resend API keys API
  slug: resend-api-keys-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Automations through the Resend API.
  name: Resend Automations API
  slug: resend-automations-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Contact Properties through the Resend API.
  name: Resend Contact Properties API
  slug: resend-contact-properties-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Contacts through the Resend API.
  name: Resend Contacts API
  slug: resend-contacts-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Events through the Resend API.
  name: Resend Events API
  slug: resend-events-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Retrieve API request logs through the Resend API.
  name: Resend Logs API
  slug: resend-logs-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Retrieve and manage received emails and attachments through the Resend API.
  name: Resend Receiving Emails API
  slug: resend-receiving-emails-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Segments through the Resend API.
  name: Resend Segments API
  slug: resend-segments-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Templates through the Resend API.
  name: Resend Templates API
  slug: resend-templates-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Topics through the Resend API.
  name: Resend Topics API
  slug: resend-topics-api
- baseURL: https://api.resend.com
  baseurl_source: declared
  description: Create and manage Webhooks through the Resend API.
  name: Resend Webhooks API
  slug: resend-webhooks-api
artifact_total: 129
asyncapis:
- description: 'AsyncAPI 2.6 description of the Resend webhook surface. Resend delivers webhook events to subscriber-configured HTTPS endpoints using Svix as the underlying delivery and signing infrastructure. Every '
  name: Resend Webhooks
  slug: resend-webhooks-asyncapi
- description: ''
  name: Resend Webhooks
  slug: resend-webhooks
collections:
- collection_type: postman
  name: Resend Apis API
  slug: postman-resend-apis-api
- collection_type: postman
  name: Resend Audience API
  slug: postman-resend-audience-api
- collection_type: postman
  name: Resend Audiences API
  slug: postman-resend-audiences-api
- collection_type: postman
  name: Resend Batch API
  slug: postman-resend-batch-api
- collection_type: postman
  name: Resend Broadcasts API
  slug: postman-resend-broadcasts-api
- collection_type: postman
  name: Resend Cancel API
  slug: postman-resend-cancel-api
- collection_type: postman
  name: Resend Contacts API
  slug: postman-resend-contacts-api
- collection_type: postman
  name: Resend Domains API
  slug: postman-resend-domains-api
- collection_type: postman
  name: Resend Email API
  slug: postman-resend-email-api
- collection_type: postman
  name: Resend Emails API
  slug: postman-resend-emails-api
- collection_type: postman
  name: Resend Keys API
  slug: postman-resend-keys-api
- collection_type: postman
  name: Resend Send API
  slug: postman-resend-send-api
- collection_type: postman
  name: Resend Verify API
  slug: postman-resend-verify-api
- collection_type: open
  name: Resend Apis API
  slug: open-resend-apis-api
- collection_type: open
  name: Resend Audience API
  slug: open-resend-audience-api
- collection_type: open
  name: Resend Audiences API
  slug: open-resend-audiences-api
- collection_type: open
  name: Resend Batch API
  slug: open-resend-batch-api
- collection_type: open
  name: Resend Broadcasts API
  slug: open-resend-broadcasts-api
- collection_type: open
  name: Resend Cancel API
  slug: open-resend-cancel-api
- collection_type: open
  name: Resend Contacts API
  slug: open-resend-contacts-api
- collection_type: open
  name: Resend Domains API
  slug: open-resend-domains-api
- collection_type: open
  name: Resend Email API
  slug: open-resend-email-api
- collection_type: open
  name: Resend Emails API
  slug: open-resend-emails-api
- collection_type: open
  name: Resend Keys API
  slug: open-resend-keys-api
- collection_type: open
  name: Resend Send API
  slug: open-resend-send-api
- collection_type: open
  name: Resend Verify API
  slug: open-resend-verify-api
common:
- group: agent
  href: https://artifacts.apis.io/resend/agentic-access/resend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/resend-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/resend/rate-limits/resend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resend-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/resend/rules/resend-rules.yml
  title: ''
  type: Spectral
  url: rules/resend-rules.yml
- group: design
  href: https://artifacts.apis.io/resend/rules/resend-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/resend-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/resend/rules/resend-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/resend-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/resend/json-ld/resend-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resend-context.jsonld
- group: design
  href: https://artifacts.apis.io/resend/vocabulary/resend-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resend-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/resend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/resend/asyncapi/resend-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/resend-webhooks.yml
- group: design
  href: https://artifacts.apis.io/resend/asyncapi/resend-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/resend-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/resend/asyncapi/resend-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/resend-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/resend/data-model/resend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resend-data-model.yml
- group: build
  href: https://artifacts.apis.io/resend/cli/resend-cli.yml
  title: ''
  type: CLI
  url: cli/resend-cli.yml
- group: operate
  href: https://artifacts.apis.io/resend/changelog/resend-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/resend-changelog.yml
- group: design
  href: https://artifacts.apis.io/resend/conventions/resend-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/resend-conventions.yml
- group: design
  href: https://artifacts.apis.io/resend/conventions/resend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/resend-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://resend.com/security
- group: auth
  href: https://artifacts.apis.io/resend/authentication/resend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resend-authentication.yml
- group: design
  href: https://artifacts.apis.io/resend/errors/resend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/resend/conformance/resend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resend-conformance.yml
- group: other
  href: https://artifacts.apis.io/resend/overlays/resend-apis-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/resend-apis-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/resend/llms/resend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resend-llms.txt
- group: agent
  href: https://artifacts.apis.io/resend/well-known/resend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resend-well-known.yml
- group: other
  href: https://artifacts.apis.io/resend/hosts/resend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resend-hosts.yml
- group: build
  href: https://artifacts.apis.io/resend/integrations/resend-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/resend-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/resend/vendors/resend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resend-vendors.yml
- group: build
  href: https://artifacts.apis.io/resend/packages/resend-packages.yml
  title: ''
  type: Packages
  url: packages/resend-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://resend.com/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resend.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://resend.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resend.com/legal/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://resend.com/docs/introduction
- group: commercial
  href: https://artifacts.apis.io/resend/plans/resend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resend-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/resend/finops/resend-finops.yml
  title: ''
  type: FinOps
  url: finops/resend-finops.yml
- group: other
  href: https://artifacts.apis.io/resend/capabilities/resend-capability-edges.yml
  title: Resend Business Capability Map
  type: CapabilityMap
  url: capabilities/resend-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.resend.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/resend/overview
- group: auth
  href: https://artifacts.apis.io/resend/security/resend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/resend-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/resend/security/resend-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/resend-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/resend/security/resend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resend-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/resend
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/resend
- group: operate
  title: Changelog
  type: ChangeLog
  url: https://resend.com/changelog
- group: company
  title: Blog
  type: Blog
  url: https://resend.com/blog
- group: operate
  title: Migration Guides
  type: Migrations
  url: https://resend.com/migrate
- group: other
  title: Customers
  type: Customers
  url: https://resend.com/customers
- group: company
  title: About
  type: About
  url: https://resend.com/about
- group: auth
  title: Security
  type: Security
  url: https://resend.com/security
- group: build
  title: Integrations
  type: Integrations
  url: https://resend.com/docs/integrations
- group: build
  title: Examples
  type: Examples
  url: https://resend.com/docs/examples
- group: build
  title: SDKs
  type: SDKs
  url: https://resend.com/docs/sdks
- group: commercial
  title: Pricing
  type: Pricing
  url: https://resend.com/pricing
- group: start
  title: Login
  type: Login
  url: https://resend.com/login
- group: start
  title: Sign Up
  type: Signup
  url: https://resend.com/signup
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/resend/resend-node
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/resend/resend-python
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/resend/resend-go
- group: build
  title: .NET SDK
  type: SDKs
  url: https://github.com/resend/resend-dotnet
- group: build
  title: CLI
  type: CLI
  url: https://github.com/resend/resend-cli
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/resend/resend-mcp
- group: build
  title: React Email
  type: Library
  url: https://github.com/resend/react-email
- group: operate
  title: Status
  type: StatusPage
  url: https://resend-status.com/
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://resend.com/docs/api-reference/introduction
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/resend/resend-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://resend.com/llms.txt
- group: other
  href: https://artifacts.apis.io/resend/compliance/resend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/resend-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/resend/design-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/resend/resend-migration-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/resend/codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/resend/email-best-practices
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.resend.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://resend.com/.well-known/agent-skills/index.json
created: '2024-11-07'
description: Resend is a developer-first email API platform that simplifies sending and managing transactional and marketing emails. It provides a clean REST API with bearer token authentication, supporting email sending, domain management, API key management, audience and contact management, and broadcast campaigns. Resend offers SDKs for Node.js, Python, Go, Ruby, PHP, Java, .NET, Rust, Elixir, and more, along with a React Email library and official MCP server.
examples:
- key_count: 3
  name: Resend Create Audience Example
  slug: resend-create-audience-example
- key_count: 4
  name: Resend Send Email Example
  slug: resend-send-email-example
finops:
- has_sources: true
  method: derived
  name: Resend Finops
  primary_unit: emails
  service_category: ''
  slug: resend-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resend.png
json_schemas:
- name: Resend Audience
  property_count: 4
  slug: resend-audience
- name: AutomationRun
  property_count: 7
  slug: resend-automation-run
- name: Automation
  property_count: 8
  slug: resend-automation
- name: CreateApiKeyRequest
  property_count: 3
  slug: resend-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 2
  slug: resend-create-api-key-response
- name: CreateAutomationRequest
  property_count: 4
  slug: resend-create-automation-request
- name: CreateContactOptions
  property_count: 8
  slug: resend-create-contact-options
- name: CreateContactPropertyOptions
  property_count: 3
  slug: resend-create-contact-property-options
- name: CreateContactPropertyResponseSuccess
  property_count: 2
  slug: resend-create-contact-property-response-success
- name: CreateEventRequest
  property_count: 2
  slug: resend-create-event-request
- name: CreateSegmentOptions
  property_count: 3
  slug: resend-create-segment-options
- name: CreateSegmentResponseSuccess
  property_count: 2
  slug: resend-create-segment-response-success
- name: CreateTemplateRequest
  property_count: 8
  slug: resend-create-template-request
- name: CreateTopicOptions
  property_count: 4
  slug: resend-create-topic-options
- name: CreateTopicResponseSuccess
  property_count: 2
  slug: resend-create-topic-response-success
- name: CreateWebhookRequest
  property_count: 2
  slug: resend-create-webhook-request
- name: CreateWebhookResponse
  property_count: 3
  slug: resend-create-webhook-response
- name: DeleteApiKeyResponse
  property_count: 3
  slug: resend-delete-api-key-response
- name: DeleteWebhookResponse
  property_count: 3
  slug: resend-delete-webhook-response
- name: Resend Domain
  property_count: 7
  slug: resend-domain
- name: DuplicateTemplateResponseSuccess
  property_count: 2
  slug: resend-duplicate-template-response-success
- name: Resend Email
  property_count: 12
  slug: resend-email
- name: Event
  property_count: 6
  slug: resend-event
- name: GetContactPropertyResponseSuccess
  property_count: 6
  slug: resend-get-contact-property-response-success
- name: GetContactResponseSuccess
  property_count: 8
  slug: resend-get-contact-response-success
- name: GetContactTopicsResponseSuccess
  property_count: 3
  slug: resend-get-contact-topics-response-success
- name: GetReceivedEmailResponse
  property_count: 14
  slug: resend-get-received-email-response
- name: GetSegmentResponseSuccess
  property_count: 6
  slug: resend-get-segment-response-success
- name: GetTopicResponseSuccess
  property_count: 7
  slug: resend-get-topic-response-success
- name: GetWebhookResponse
  property_count: 7
  slug: resend-get-webhook-response
- name: ListApiKeysResponse
  property_count: 3
  slug: resend-list-api-keys-response
- name: ListAttachmentsResponse
  property_count: 3
  slug: resend-list-attachments-response
- name: ListAutomationRunsResponse
  property_count: 3
  slug: resend-list-automation-runs-response
- name: ListAutomationsResponse
  property_count: 3
  slug: resend-list-automations-response
- name: ListContactPropertiesResponseSuccess
  property_count: 3
  slug: resend-list-contact-properties-response-success
- name: ListContactSegmentsResponseSuccess
  property_count: 3
  slug: resend-list-contact-segments-response-success
- name: ListContactsResponseSuccess
  property_count: 2
  slug: resend-list-contacts-response-success
- name: ListEventsResponse
  property_count: 3
  slug: resend-list-events-response
- name: ListLogsResponse
  property_count: 3
  slug: resend-list-logs-response
- name: ListReceivedEmailsResponse
  property_count: 3
  slug: resend-list-received-emails-response
- name: ListSegmentsResponseSuccess
  property_count: 3
  slug: resend-list-segments-response-success
- name: ListTemplatesResponseSuccess
  property_count: 3
  slug: resend-list-templates-response-success
- name: ListTopicsResponseSuccess
  property_count: 3
  slug: resend-list-topics-response-success
- name: ListWebhooksResponse
  property_count: 3
  slug: resend-list-webhooks-response
- name: Log
  property_count: 9
  slug: resend-log
- name: PatchAutomationRequest
  property_count: 4
  slug: resend-patch-automation-request
- name: RemoveContactPropertyResponseSuccess
  property_count: 3
  slug: resend-remove-contact-property-response-success
- name: RemoveEventResponse
  property_count: 3
  slug: resend-remove-event-response
- name: RemoveSegmentResponseSuccess
  property_count: 3
  slug: resend-remove-segment-response-success
- name: RemoveTemplateResponseSuccess
  property_count: 3
  slug: resend-remove-template-response-success
- name: RemoveTopicResponseSuccess
  property_count: 3
  slug: resend-remove-topic-response-success
- name: RetrievedAttachment
  property_count: 9
  slug: resend-retrieved-attachment
- name: SendEventRequest
  property_count: 4
  slug: resend-send-event-request
- name: Template
  property_count: 16
  slug: resend-template
- name: UpdateContactOptions
  property_count: 5
  slug: resend-update-contact-options
- name: UpdateContactPropertyResponseSuccess
  property_count: 2
  slug: resend-update-contact-property-response-success
- name: UpdateEventRequest
  property_count: 1
  slug: resend-update-event-request
- name: UpdateTemplateOptions
  property_count: 8
  slug: resend-update-template-options
- name: UpdateTopicOptions
  property_count: 3
  slug: resend-update-topic-options
- name: UpdateWebhookRequest
  property_count: 3
  slug: resend-update-webhook-request
json_structures:
- name: Resend Email Structure
  property_count: 0
  slug: resend-email-structure
jsonld:
- class_count: 21
  name: Resend Context
  property_count: 0
  slug: resend-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.resend.com over HTTP.
  name: Resend MCP Server
  slug: resend
modified: '2026-05-29'
name: Resend
nav: Providers
network: true
overview: 'Resend publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Audiences API, Broadcasts API, Domains API, and 15 more. Tagged areas include Email, Developer Tools, Transactional Email, and Marketing Email.


  The Resend catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Resend''s developer surface includes CLI, changelog, authentication, support, documentation, engineering blog, code examples, and 65 more developer resources.'
plans:
- name: Resend Plans Pricing
  plan_count: 10
  slug: resend-plans-pricing
- name: Resend Price Estimates
  plan_count: 0
  slug: resend-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: Resend Rate Limits
  slug: resend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Resend — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: resend-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Resend — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: resend-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 11
  extends: []
  name: Resend API Rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 6
  slug: resend-rules
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.71
  coverage:
    artifact_dirs: 45
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 45.5
    contract_quality: 74.8
    developer_ergonomics: 56.4
    discoverability: 66.7
    operational_transparency: 61.9
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 17
    mcp: first-party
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/resend/resend-2026-08-17T125201.png
security:
- kind: authentication
  name: Resend Authentication
  slug: resend-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Resend Domain Security
  slug: resend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Resend Vulnerability Disclosure
  slug: resend-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Resend Trust Center
  slug: resend-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: agent-email-inbox
  slug: agent-email-inbox
- name: email-best-practices
  slug: email-best-practices
- name: react-email
  slug: react-email
- name: resend-cli
  slug: resend-cli
- name: resend
  slug: resend
slug: resend
tags:
- Email
- Developer Tools
- Transactional Email
- Marketing Email
website: https://www.resend.com/
---
