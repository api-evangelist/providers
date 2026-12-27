---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: Dropbox Sign (HelloSign) Agentic Access
  operation_count: 73
  slug: hellosign-agentic-access
  summary_line: 73 operations · 46 acting
api_count: 1
apis:
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/account-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Account API
  phrasing_intents:
  - id: accountCreate
    intent: Create a Dropbox Sign account
    question: How do I create a new Dropbox Sign account for an email address?
  - id: accountGet
    intent: Get my account's properties and settings
    question: What are the callback URL and locale settings of my account?
  - id: accountUpdate
    intent: Update my account's callback URL and locale
    question: How do I change the callback URL my account receives events on?
  - id: accountVerify
    intent: Check whether an account exists for an email
    question: Does a Dropbox Sign account already exist for a given email address?
  phrasing_ops: 4
  slug: hellosign-account-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/api-app-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Api App API
  phrasing_intents:
  - id: apiAppCreate
    intent: Create an API App
    question: How do I create an API App to integrate my own branding and OAuth?
  - id: apiAppGet
    intent: Get an API App
    question: What domains and callback URL does a given API App have?
  - id: apiAppUpdate
    intent: Update an API App
    question: How do I change the callback URL on an API App I already created?
  - id: apiAppDelete
    intent: Delete an API App
    question: How do I delete an API App I no longer need?
  - id: apiAppList
    intent: List API Apps
    question: Which API Apps do I have access to?
  phrasing_ops: 5
  slug: hellosign-api-app-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/bulk-send-job-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Bulk Send Job API
  phrasing_intents:
  - id: bulkSendJobGet
    intent: Check a bulk send job's status
    question: Has my bulk send job finished sending all documents?
  - id: bulkSendJobList
    intent: List my bulk send jobs
    question: Which bulk send jobs have I created?
  phrasing_ops: 2
  slug: hellosign-bulk-send-job-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/embedded-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Embedded API
  phrasing_intents:
  - id: embeddedEditUrl
    intent: Get an embedded edit link for a template
    question: How do I let a signer edit a template in an iframe?
  - id: embeddedSignUrl
    intent: Get an embedded sign link for a signature
    question: How do I open a signature request in an iframe for signing?
  phrasing_ops: 2
  slug: hellosign-embedded-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The Fax API from Dropbox Sign (HelloSign) — 4 operation(s) for fax.
  name: Dropbox Sign (HelloSign) Fax API
  phrasing_intents:
  - id: faxGet
    intent: Get a fax
    question: What are the details of a fax I sent?
  - id: faxDelete
    intent: Delete a fax
    question: Can I delete a fax I sent by mistake?
  - id: faxFiles
    intent: Download a fax's files
    question: How do I download the pages of a fax?
  - id: faxList
    intent: List my faxes
    question: Which faxes have I sent?
  - id: faxSend
    intent: Send a fax
    question: How do I send a document by fax?
  phrasing_ops: 5
  slug: hellosign-fax-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/fax-lines-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Fax Line API
  phrasing_intents:
  - id: faxLineAddUser
    intent: Grant a user access to a fax line
    question: How do I give a teammate access to my fax line?
  - id: faxLineAreaCodeGet
    intent: List available fax line area codes
    question: Which area codes are available for a city?
  - id: faxLineCreate
    intent: Purchase a new fax line
    question: How do I buy a new fax line for my account?
  - id: faxLineGet
    intent: Get a fax line's settings
    question: What are the settings of a particular fax line?
  - id: faxLineDelete
    intent: Delete a fax line
    question: How do I remove a fax line from my subscription?
  - id: faxLineList
    intent: List fax lines
    question: Which fax lines does my account have?
  - id: faxLineRemoveUser
    intent: Revoke a user's access to a fax line
    question: How do I take away a user's access to a fax line?
  phrasing_ops: 7
  slug: hellosign-fax-line-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/report-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Report API
  phrasing_intents:
  - id: reportCreate
    intent: Request a usage or document status report
    question: How do I get a CSV of user activity across my account?
  phrasing_ops: 1
  slug: hellosign-report-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/signature-request-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Signature Request API
  phrasing_intents:
  - id: signatureRequestBulkCreateEmbeddedWithTemplate
    intent: Send many embedded signature requests from templates
    question: Can I send up to 250 signature requests in one embedded bulk send?
  - id: signatureRequestBulkSendWithTemplate
    intent: Send multiple signatures from a template at once
    question: How do I send up to 250 signature requests from templates in one bulk job?
  - id: signatureRequestCancel
    intent: Cancel an incomplete signature request
    question: Can I cancel a signature request that no one has signed yet?
  - id: signatureRequestCreateEmbedded
    intent: Create an embedded signature request
    question: How do I send documents for signature inside an embedded iFrame?
  - id: signatureRequestCreateEmbeddedWithTemplate
    intent: Create an embedded signature request from a template
    question: How do I send a templated document for signature inside an embedded iFrame?
  - id: signatureRequestEdit
    intent: Edit and resend a signature request
    question: Can I change the documents on a signature request that's already sent?
  - id: signatureRequestEditEmbedded
    intent: Edit an embedded signature request
    question: Can I change the documents on an embedded signature request?
  - id: signatureRequestEditEmbeddedWithTemplate
    intent: Edit an embedded signature request based on a template
    question: Can I edit an embedded signature request that was built from a template?
  phrasing_ops: 20
  slug: hellosign-signature-request-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/team-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Team API
  phrasing_intents:
  - id: teamAddMember
    intent: Invite a user to my team
    question: How do I invite a colleague to my Dropbox Sign team?
  - id: teamCreate
    intent: Create a new team
    question: How do I create a team for my organization?
  - id: teamDelete
    intent: Delete my team
    question: How do I delete my team?
  - id: teamGet
    intent: Get my team's details
    question: Which team am I on and who are its members?
  - id: teamUpdate
    intent: Rename my team
    question: How do I rename the team I'm on?
  - id: teamInfo
    intent: Get information about a team
    question: What details are stored for a team?
  - id: teamInvites
    intent: List team invites
    question: Which team invites have been sent out?
  - id: teamMembers
    intent: List members of a team
    question: Who are the members of a team?
  phrasing_ops: 10
  slug: hellosign-team-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/template-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Template API
  phrasing_intents:
  - id: templateAddUser
    intent: Give a team member access to a template
    question: How do I let a teammate edit a template I created?
  - id: templateCreate
    intent: Create a reusable signature template
    question: How do I create a template from a document so I can send it to signers again?
  - id: templateCreateEmbeddedDraft
    intent: Start an embedded template workflow
    question: What's the first step in building an embedded template?
  - id: templateDelete
    intent: Delete a template
    question: How do I permanently remove a template?
  - id: templateFiles
    intent: Download a template's files
    question: How do I download the current version of a template as a PDF?
  - id: templateFilesAsDataUri
    intent: Get a template's files as a data URI
    question: How do I get a base64-encoded data URI of a template's document?
  - id: templateFilesAsFileUrl
    intent: Get a template's files as a download URL
    question: How do I get a link to download a template's document?
  - id: templateGet
    intent: Get a template's details
    question: What signer roles and fields does a template have?
  phrasing_ops: 11
  slug: hellosign-template-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/unclaimed-draft-tag-description.md''}'
  name: Dropbox Sign (HelloSign) Unclaimed Draft API
  phrasing_intents:
  - id: unclaimedDraftCreate
    intent: Create a claimable draft
    question: How do I create a draft that a signer can claim later?
  - id: unclaimedDraftCreateEmbedded
    intent: Create an embedded claimable draft
    question: Can I create a draft that a signer claims inside an iframe?
  - id: unclaimedDraftCreateEmbeddedWithTemplate
    intent: Create an embedded draft from a template
    question: Can I create an embedded draft from a saved template?
  - id: unclaimedDraftEditAndResend
    intent: Edit and resend an embedded draft
    question: Can I edit an embedded draft before sending it to signers?
  phrasing_ops: 4
  slug: hellosign-unclaimed-draft-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The Callbacks and Events API from Dropbox Sign (HelloSign) — 0 operation(s) for callbacks and events.
  name: Dropbox Sign (HelloSign) Callbacks and Events API
  slug: hellosign-callbacks-and-events-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: '{''$ref'': ''./markdown/en/tags/oauth-tag-description.md''}'
  name: Dropbox Sign (HelloSign) O Auth API
  phrasing_intents:
  - id: oauthTokenGenerate
    intent: Exchange an OAuth code for an access token
    question: How do I turn the authorization code from the user callback into an access token?
  - id: oauthTokenRefresh
    intent: Refresh an expired access token
    question: My access token expired; how do I get a new one with the refresh token?
  phrasing_ops: 2
  slug: hellosign-oauth-api
artifact_total: 53
asyncapis:
- description: 'AsyncAPI description of the Dropbox Sign (formerly HelloSign) outbound event / callback surface. Dropbox Sign delivers event notifications by issuing HTTP POST requests to a subscriber-configured URL '
  name: Dropbox Sign Events and Callbacks
  slug: hellosign-events-asyncapi
- description: ''
  name: Hellosign Events Webhooks
  slug: hellosign-events-webhooks
collections:
- collection_type: postman
  name: Dropbox Sign Account API
  slug: postman-hellosign-account-api
- collection_type: postman
  name: Dropbox Sign Account Api App API
  slug: postman-hellosign-api-app-api
- collection_type: postman
  name: Dropbox Sign Account Bulk Send Job API
  slug: postman-hellosign-bulk-send-job-api
- collection_type: postman
  name: Dropbox Sign Account Embedded API
  slug: postman-hellosign-embedded-api
- collection_type: postman
  name: Dropbox Sign Account Fax API
  slug: postman-hellosign-fax-api
- collection_type: postman
  name: Dropbox Sign Account Fax Line API
  slug: postman-hellosign-fax-line-api
- collection_type: postman
  name: Dropbox Sign Account OAuth API
  slug: postman-hellosign-oauth-api
- collection_type: postman
  name: Dropbox Sign Account Report API
  slug: postman-hellosign-report-api
- collection_type: postman
  name: Dropbox Sign Account Signature Request API
  slug: postman-hellosign-signature-request-api
- collection_type: postman
  name: Dropbox Sign Account Team API
  slug: postman-hellosign-team-api
- collection_type: postman
  name: Dropbox Sign Account Template API
  slug: postman-hellosign-template-api
- collection_type: postman
  name: Dropbox Sign Account Unclaimed Draft API
  slug: postman-hellosign-unclaimed-draft-api
- collection_type: open
  name: Dropbox Sign Account API
  slug: open-hellosign-account-api
- collection_type: open
  name: Dropbox Sign Account Api App API
  slug: open-hellosign-api-app-api
- collection_type: open
  name: Dropbox Sign Account Bulk Send Job API
  slug: open-hellosign-bulk-send-job-api
- collection_type: open
  name: Dropbox Sign Account Embedded API
  slug: open-hellosign-embedded-api
- collection_type: open
  name: Dropbox Sign Account Fax API
  slug: open-hellosign-fax-api
- collection_type: open
  name: Dropbox Sign Account Fax Line API
  slug: open-hellosign-fax-line-api
- collection_type: open
  name: Dropbox Sign Account OAuth API
  slug: open-hellosign-oauth-api
- collection_type: open
  name: Dropbox Sign Account Report API
  slug: open-hellosign-report-api
- collection_type: open
  name: Dropbox Sign Account Signature Request API
  slug: open-hellosign-signature-request-api
- collection_type: open
  name: Dropbox Sign Account Team API
  slug: open-hellosign-team-api
- collection_type: open
  name: Dropbox Sign Account Template API
  slug: open-hellosign-template-api
- collection_type: open
  name: Dropbox Sign Account Unclaimed Draft API
  slug: open-hellosign-unclaimed-draft-api
common:
- group: commercial
  href: https://artifacts.apis.io/hellosign/plans/hellosign-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hellosign-plans-pricing.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dropboxsign
- group: company
  title: ''
  type: Blog
  url: https://sign.dropbox.com/blog
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.hellosign.com/llms.txt
- group: other
  href: https://artifacts.apis.io/hellosign/capabilities/hellosign-capability-edges.yml
  title: Dropbox Sign (HelloSign) Business Capability Map
  type: CapabilityMap
  url: capabilities/hellosign-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://hellosign.com
- group: other
  title: Dropbox
  type: ParentCompany
  url: https://apis.io/providers/dropbox/
- group: other
  href: https://artifacts.apis.io/hellosign/overlays/hellosign-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hellosign-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dropbox-sign-hellosign/overview
- group: agent
  href: https://artifacts.apis.io/hellosign/agentic-access/hellosign-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hellosign-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hellosign/security/hellosign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellosign-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hellosign/authentication/hellosign-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hellosign-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hellosign/scopes/hellosign-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hellosign-scopes.yml
- group: agent
  href: https://artifacts.apis.io/hellosign/mcp/hellosign-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hellosign-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hellosign/llms/hellosign-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hellosign-llms.txt
- group: build
  href: https://artifacts.apis.io/hellosign/packages/hellosign-packages.yml
  title: ''
  type: Packages
  url: packages/hellosign-packages.yml
- group: build
  href: https://artifacts.apis.io/hellosign/packages/hellosign-packages.yml
  title: ''
  type: SDKs
  url: packages/hellosign-packages.yml
- group: design
  href: https://artifacts.apis.io/hellosign/errors/hellosign-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hellosign-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hellosign/conventions/hellosign-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hellosign-conventions.yml
- group: design
  href: https://artifacts.apis.io/hellosign/lifecycle/hellosign-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hellosign-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hellosign.com/
- group: operate
  href: https://artifacts.apis.io/hellosign/lifecycle/hellosign-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hellosign-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hellosign/conformance/hellosign-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hellosign-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sign.dropbox.com/trust
- group: auth
  href: https://artifacts.apis.io/hellosign/security/hellosign-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hellosign-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hellosign/security/hellosign-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hellosign-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://app.intigriti.com/programs/dropbox/dropbox-vdp
- group: design
  href: https://artifacts.apis.io/hellosign/asyncapi/hellosign-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hellosign-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hellosign/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/hellosign/sandbox/hellosign-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hellosign-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hellosign/components/hellosign-components.yml
  title: ''
  type: Components
  url: components/hellosign-components.yml
- group: design
  href: https://artifacts.apis.io/hellosign/data-model/hellosign-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hellosign-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hellosign/changelog/hellosign-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hellosign-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.hellosign.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hellosign.com/docs/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.hellosign.com/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.hellosign.com/api/api-quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.dropbox.com/sign
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hellosign
- group: commercial
  title: ''
  type: Pricing
  url: https://sign.dropbox.com/products/api
- group: start
  title: ''
  type: SignUp
  url: https://app.hellosign.com/account/signUp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellosign.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellosign.com/privacy
- group: commercial
  href: https://artifacts.apis.io/hellosign/terms/hellosign-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hellosign-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hellosign/privacy/hellosign-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hellosign-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hellosign/compliance/hellosign-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hellosign-compliance.yml
- group: other
  href: https://artifacts.apis.io/hellosign/eligibility/hellosign-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hellosign-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hellosign/ai-preferences/hellosign-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hellosign-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hellosign/data-license/hellosign-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hellosign-data-license.yml
created: '2026-07-17'
description: Dropbox Sign (formerly HelloSign) is an eSignature platform whose v3 REST API lets developers send documents for legally binding electronic signature, build reusable templates, embed signing directly in their own apps, run bulk send jobs, and manage accounts, teams, and API apps. The API exposes 73 operations across 12 product areas (Signature Request, Template, Bulk Send, Embedded, Account, Team, Report, Fax, Fax Line, Unclaimed Draft, API App, OAuth), with API-key and OAuth 2.0 authentication, 23 webhook event types, official SDKs in six languages, and a published hosted documentation MCP server. HelloSign was a Y Combinator company (S11), acquired by Dropbox in 2019 and rebranded to Dropbox Sign in 2022; the API base host remains api.hellosign.com.
finops:
- has_sources: true
  method: derived
  name: Dropbox Sign (HelloSign) Finops
  primary_unit: subscription
  service_category: ''
  slug: hellosign-finops
  template: false
image: https://github.com/hellosign.png
layout: provider
mcp_servers:
- description: Official hosted MCP server published by Dropbox Sign (formerly HelloSign) for AI client integration (Claude Code, Cursor, etc.), advertised in the docs llms.txt. Serves the Dropbox Sign developer docu
  name: Dropbox Sign (HelloSign) MCP Server
  slug: dropbox-sign-docs
modified: '2026-09-16'
name: Dropbox Sign (HelloSign)
nav: Providers
network: true
overview: 'Dropbox Sign (HelloSign) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Api App API, Bulk Send Job API, and 10 more. Tagged areas include Company, E-Signature, Documents, Digital Agreements, and Signature Workflow.


  The Dropbox Sign (HelloSign) catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Dropbox Sign (HelloSign)''s developer surface includes engineering blog, authentication, sandbox, changelog, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: Dropbox Sign (HelloSign) Plans Pricing
  plan_count: 3
  slug: hellosign-plans-pricing
- name: Dropbox Sign (HelloSign) Price Estimates
  plan_count: 0
  slug: hellosign-price-estimates
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Dropbox Sign (HelloSign) API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 14
  slug: hellosign-rules
scopes:
- name: Dropbox Sign (HelloSign) Scopes
  scope_count: 7
  slug: hellosign-scopes
  summary_line: 7 scopes
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.69
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 65.2
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.3
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hellosign/hellosign-2026-07-25T220935.png
security:
- kind: authentication
  name: Dropbox Sign (HelloSign) Authentication
  slug: hellosign-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Dropbox Sign (HelloSign) Domain Security
  slug: hellosign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dropbox Sign (HelloSign) Vulnerability Disclosure
  slug: hellosign-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Dropbox Sign (HelloSign) Trust Center
  slug: hellosign-trust-center
  summary_line: HIPAA, ISO 9001, SOC (CPA/AICPA attestation), Skyhigh Enterprise-Ready
skill_count: 3
skills:
- name: Embedded signing with Dropbox Sign
  slug: hellosign-embedded-signing
  url: https://artifacts.apis.io/hellosign/skills/hellosign-embedded-signing.md
- name: Send a signature request with Dropbox Sign
  slug: hellosign-send-signature-request
  url: https://artifacts.apis.io/hellosign/skills/hellosign-send-signature-request.md
- name: Reuse a template and bulk-send with Dropbox Sign
  slug: hellosign-templates-and-bulk-send
  url: https://artifacts.apis.io/hellosign/skills/hellosign-templates-and-bulk-send.md
slug: hellosign
tags:
- Company
- E-Signature
- Documents
- Digital Agreements
- Signature Workflow
- Embedded Signing
- Compliance
website: https://hellosign.com
---
