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
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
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
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: SignNow Agentic Access
  operation_count: 22
  slug: signnow-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: OAuth2 token management
  name: SignNow Authentication API
  phrasing_intents:
  - id: createOAuthToken
    intent: Get an OAuth access token
    question: How do I get an access token for the SignNow API?
  phrasing_ops: 1
  slug: signnow-authentication-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Upload, manage, and retrieve documents
  name: SignNow Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List my documents
    question: Which documents have I uploaded to SignNow?
  - id: uploadDocument
    intent: Upload a document for signing
    question: How do I upload a PDF so it can be signed?
  - id: getDocument
    intent: Get a document's status and signers
    question: Who are the signers on a document and what is its status?
  - id: deleteDocument
    intent: Delete a document
    question: Can I permanently delete a document?
  - id: downloadDocument
    intent: Download a signed document
    question: How do I download a document with signatures?
  phrasing_ops: 5
  slug: signnow-documents-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Document group envelope management
  name: SignNow Envelopes API
  phrasing_intents:
  - id: listEnvelopes
    intent: List envelopes
    question: Which envelopes have I sent out?
  - id: createEnvelope
    intent: Create an envelope with documents
    question: How do I send several documents out for signature at once?
  - id: getEnvelope
    intent: Get an envelope
    question: What are the details of one envelope?
  phrasing_ops: 3
  slug: signnow-envelopes-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Send signature invitations and manage signers
  name: SignNow Signing API
  phrasing_intents:
  - id: sendSignatureInvite
    intent: Send signature invites to recipients
    question: How do I invite a signer to sign a document?
  - id: cancelSignatureInvite
    intent: Cancel pending signature invites
    question: How do I cancel signature invites that are still pending?
  - id: sendBulkInvite
    intent: Send bulk signature invites from a CSV
    question: How do I send signature invites to many recipients at once using a CSV?
  phrasing_ops: 3
  slug: signnow-signing-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Create and manage document templates
  name: SignNow Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List my document templates
    question: What reusable templates have I saved for signing?
  - id: createTemplate
    intent: Create a template from a document
    question: How do I turn an uploaded document into a reusable template?
  - id: getTemplate
    intent: Get a document template
    question: What fields and placeholders does a specific template have?
  - id: deleteTemplate
    intent: Delete a document template
    question: How do I remove a template I no longer use?
  phrasing_ops: 4
  slug: signnow-templates-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: User account management
  name: SignNow Users API
  phrasing_intents:
  - id: createUser
    intent: Create a new user account
    question: How do I create a new SignNow user account?
  - id: getCurrentUser
    intent: Get my own user profile
    question: What profile details are stored for the user I'm signed in as?
  - id: getUser
    intent: Get another user's profile
    question: How do I look up a user's profile by ID?
  phrasing_ops: 3
  slug: signnow-users-api
- baseURL: https://api.signnow.com
  baseurl_source: declared
  description: Event subscription and notification management
  name: SignNow Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List registered webhook subscriptions
    question: Which webhook endpoints am I subscribed to?
  - id: createWebhook
    intent: Subscribe a webhook to an event
    question: How do I get notified when a document is signed?
  - id: deleteWebhook
    intent: Remove a webhook subscription
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 3
  slug: signnow-webhooks-api
artifact_total: 38
collections:
- collection_type: postman
  name: SignNow REST Authentication API
  slug: postman-signnow-authentication-api
- collection_type: postman
  name: SignNow REST Authentication Documents API
  slug: postman-signnow-documents-api
- collection_type: postman
  name: SignNow REST Authentication Envelopes API
  slug: postman-signnow-envelopes-api
- collection_type: postman
  name: SignNow REST Authentication Signing API
  slug: postman-signnow-signing-api
- collection_type: postman
  name: SignNow REST Authentication Templates API
  slug: postman-signnow-templates-api
- collection_type: postman
  name: SignNow REST Authentication Users API
  slug: postman-signnow-users-api
- collection_type: postman
  name: SignNow REST Authentication Webhooks API
  slug: postman-signnow-webhooks-api
- collection_type: open
  name: SignNow REST Authentication API
  slug: open-signnow-authentication-api
- collection_type: open
  name: SignNow REST Authentication Documents API
  slug: open-signnow-documents-api
- collection_type: open
  name: SignNow REST Authentication Envelopes API
  slug: open-signnow-envelopes-api
- collection_type: open
  name: SignNow REST Authentication Signing API
  slug: open-signnow-signing-api
- collection_type: open
  name: SignNow REST Authentication Templates API
  slug: open-signnow-templates-api
- collection_type: open
  name: SignNow REST Authentication Users API
  slug: open-signnow-users-api
- collection_type: open
  name: SignNow REST Authentication Webhooks API
  slug: open-signnow-webhooks-api
- collection_type: open
  name: SignNow REST API
  slug: open-signnow
common:
- group: commercial
  href: https://artifacts.apis.io/signnow/plans/signnow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signnow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signnow/rate-limits/signnow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signnow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signnow/finops/signnow-finops.yml
  title: ''
  type: FinOps
  url: finops/signnow-finops.yml
- group: other
  href: https://artifacts.apis.io/signnow/capabilities/signnow-capability-edges.yml
  title: SignNow Business Capability Map
  type: CapabilityMap
  url: capabilities/signnow-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.signnow.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/signnow/overview
- group: agent
  href: https://artifacts.apis.io/signnow/agentic-access/signnow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signnow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signnow/security/signnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signnow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signnow/authentication/signnow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signnow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signnow-esignature
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signnow
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.signnow.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.signnow.com
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.signnow.com/release-notes/signnow-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signnow.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signnow.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signnow.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.signnow.com/security
- group: build
  title: ''
  type: Integrations
  url: https://www.signnow.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.signnow.com/blog/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/signnow/sn-api-helper-mcp
- group: commercial
  href: https://artifacts.apis.io/signnow/terms/signnow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signnow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signnow/eligibility/signnow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signnow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/signnow/ai-preferences/signnow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signnow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/signnow/data-license/signnow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signnow-data-license.yml
created: '2026-05-02'
description: SignNow is an e-signature platform by airSlate that enables businesses to send, sign, and manage legally binding documents electronically. It provides a REST API for embedding e-signature workflows, document creation, template management, and bulk signing operations into any application.
examples:
- key_count: 4
  name: SignNow Send Signature Invite Example
  slug: signnow-send-signature-invite-example
- key_count: 4
  name: SignNow Upload Document Example
  slug: signnow-upload-document-example
finops:
- has_sources: true
  method: derived
  name: SignNow Finops
  primary_unit: month / billed annually
  service_category: ''
  slug: signnow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signnow.png
json_schemas:
- name: SignNow Document
  property_count: 13
  slug: signnow-document
json_structures:
- name: SignNow Document Structure
  property_count: 0
  slug: signnow-document-structure
jsonld:
- class_count: 26
  name: Signnow Context
  property_count: 2
  slug: signnow-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp-server.signnow.com over HTTP.
  name: SignNow MCP Server
  slug: signnow
modified: '2026-05-19'
name: SignNow
nav: Providers
network: true
overview: 'SignNow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Documents API, Envelopes API, and 4 more. Tagged areas include E-Signature, Document Management, and Workflow Automation.


  The SignNow catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SignNow''s developer surface includes authentication, documentation, release notes, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: SignNow Plans Pricing
  plan_count: 4
  slug: signnow-plans-pricing
- name: SignNow Price Estimates
  plan_count: 0
  slug: signnow-price-estimates
random_paper: 13
rate_limits:
- limit_count: 5
  name: SignNow Rate Limits
  slug: signnow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SignNow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: signnow-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SignNow API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: signnow-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.94
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 13.6
    contract_quality: 59.8
    developer_ergonomics: 44.2
    discoverability: 66.7
    operational_transparency: 35.7
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signnow/signnow-2026-06-20T193914.png
security:
- kind: authentication
  name: SignNow Authentication
  slug: signnow-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SignNow Domain Security
  slug: signnow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signnow
tags:
- E-Signature
- Document Management
- Workflow Automation
website: https://www.signnow.com/
---
