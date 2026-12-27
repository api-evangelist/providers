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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  description: Credit balance and plan
  name: JuriSign Account API
  phrasing_intents:
  - id: getAccountCredits
    intent: Check signature credit balance
    question: How many signature credits does my organization have left?
  phrasing_ops: 1
  slug: jurisign-account-api
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Obtain and revoke API tokens
  name: JuriSign Authentication API
  phrasing_intents:
  - id: getStatus
    intent: Check the API status
    question: Is the JuriSign API up right now?
  - id: createToken
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the JuriSign API?
  - id: revokeToken
    intent: Revoke the current API token
    question: How do I invalidate the API token I'm using right now?
  - id: createSandboxToken
    intent: Get a sandbox auth token
    question: How do I get a sandbox token for testing SMS and email signing without using real credits?
  phrasing_ops: 4
  slug: jurisign-authentication-api
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  description: Merge templates and bulk campaigns (one individualised request per recipient)
  name: JuriSign Bulk API
  phrasing_intents:
  - id: listBulkTemplates
    intent: List reusable bulk templates
    question: Which merge-field templates can I reuse for bulk campaigns?
  - id: createBulkTemplate
    intent: Create a reusable bulk template
    question: How do I create a reusable HTML template with merge fields for bulk campaigns?
  - id: getBulkTemplate
    intent: Get a bulk template
    question: What HTML content does a particular bulk template contain?
  - id: updateBulkTemplate
    intent: Update a bulk template
    question: Can I change the HTML content of an existing bulk template?
  - id: deleteBulkTemplate
    intent: Delete a bulk template
    question: Can I delete a bulk template that is still in use by a campaign?
  - id: listBulkCampaigns
    intent: List bulk campaigns
    question: Which bulk campaigns have I created?
  - id: createBulkCampaign
    intent: Create a bulk campaign
    question: How do I send individualized sign requests to a list of recipients without uploading an Excel file?
  - id: getBulkCampaign
    intent: Get a bulk campaign
    question: What is the status of a bulk campaign I created?
  phrasing_ops: 13
  slug: jurisign-bulk-api
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  description: Upload and manage PDF documents
  name: JuriSign Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List my organization's documents
    question: Which documents have I uploaded to JuriSign?
  - id: uploadDocument
    intent: Upload a PDF for signing
    question: How do I upload a PDF so it can be signed?
  - id: getDocument
    intent: Get a document's details
    question: What is the status of a specific document?
  - id: deleteDocument
    intent: Delete a draft document
    question: Can I delete a document that hasn't been sent out?
  - id: downloadDocument
    intent: Download a document's original PDF
    question: Can I download the original PDF of a document?
  phrasing_ops: 5
  slug: jurisign-documents-api
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  description: 'Shareable links: each respondent signs their own generated request, no account needed'
  name: JuriSign Public Forms API
  phrasing_intents:
  - id: listPublicForms
    intent: List shareable public forms
    question: Which shareable forms has my organization published?
  - id: createPublicForm
    intent: Publish a shareable form link
    question: How do I publish a link so anyone can sign a document on their own?
  - id: getPublicForm
    intent: Get a shareable form
    question: What are the details of one public form?
  - id: updatePublicForm
    intent: Rename, pause or cap a public form
    question: Can I pause a public form without deleting it?
  - id: deletePublicForm
    intent: Delete a shareable form
    question: How do I permanently remove a shareable form?
  - id: rotatePublicFormToken
    intent: Rotate a public form's token
    question: What happens to the old link when I rotate a public form's token?
  phrasing_ops: 6
  slug: jurisign-public-forms-api
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  description: Create, send, and track signature requests
  name: JuriSign Sign Requests API
  phrasing_intents:
  - id: listSignRequests
    intent: List signature requests
    question: Which signature requests have I sent out?
  - id: createSignRequest
    intent: Create a signature request
    question: How do I ask several people to sign a document?
  - id: getSignRequest
    intent: Get a signature request
    question: What signers and zones does a signature request have?
  - id: sendSignRequest
    intent: Send a signature request to signers
    question: How do I send the invitation emails to signers?
  - id: cancelSignRequest
    intent: Cancel a pending signature request
    question: Can I cancel a signature request before anyone signs?
  - id: downloadSignedPdf
    intent: Download the signed document
    question: Where do I get the final signed PDF?
  - id: downloadProof
    intent: Download the audit proof
    question: Can I get an audit trail of who signed when?
  phrasing_ops: 7
  slug: jurisign-sign-requests-api
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  description: Reusable sign request templates
  name: JuriSign Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List reusable sign request templates
    question: What reusable templates exist for sending signature requests?
  - id: getTemplate
    intent: Get a sign request template
    question: What signers and signature zones does a template have?
  - id: deleteTemplate
    intent: Delete a sign request template
    question: How do I delete a reusable template?
  - id: createSignRequestFromTemplate
    intent: Send a signature request from a template
    question: How do I send a signature request using a reusable template?
  phrasing_ops: 4
  slug: jurisign-templates-api
- baseURL: https://www.jurisign.fr/api/v1
  baseurl_source: declared
  description: Manage webhook endpoints for event notifications
  name: JuriSign Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints are registered for my organization?
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I start receiving webhook notifications when documents are signed?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL or events a webhook listens to?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop webhook notifications by removing the endpoint?
  - id: getWebhookLogs
    intent: View a webhook's delivery logs
    question: Did my webhook actually receive the signed document notification?
  - id: regenerateWebhookSecret
    intent: Regenerate a webhook's signing secret
    question: What happens to the old signing secret when I regenerate it?
  phrasing_ops: 6
  slug: jurisign-webhooks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Jurisign Webhooks
  slug: jurisign-webhooks
common:
- group: other
  href: https://artifacts.apis.io/jurisign/capabilities/jurisign-capability-edges.yml
  title: JuriSign Business Capability Map
  type: CapabilityMap
  url: capabilities/jurisign-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.jurisign.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.jurisign.fr/developpeurs
- group: docs
  title: ''
  type: Documentation
  url: https://www.jurisign.fr/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.jurisign.fr/api/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jurisign.fr/api/guide
- group: operate
  title: ''
  type: Support
  url: https://www.jurisign.fr/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.jurisign.fr/aide
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jurisign.fr/tarifs
- group: start
  title: ''
  type: SignUp
  url: https://www.jurisign.fr/register
- group: start
  title: ''
  type: Login
  url: https://www.jurisign.fr/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jurisign.fr/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jurisign.fr/confidentialite
- group: auth
  href: https://artifacts.apis.io/jurisign/authentication/jurisign-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jurisign-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jurisign/scopes/jurisign-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jurisign-scopes.yml
- group: design
  href: https://artifacts.apis.io/jurisign/conventions/jurisign-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jurisign-conventions.yml
- group: design
  href: https://artifacts.apis.io/jurisign/conventions/jurisign-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jurisign-conventions.yml
- group: design
  href: https://artifacts.apis.io/jurisign/errors/jurisign-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jurisign-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/jurisign/rate-limits/jurisign-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jurisign-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jurisign/plans/jurisign-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jurisign-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/jurisign/sandbox/jurisign-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jurisign-sandbox.yml
- group: design
  href: https://artifacts.apis.io/jurisign/asyncapi/jurisign-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jurisign-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jurisign/lifecycle/jurisign-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jurisign-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jurisign/conformance/jurisign-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jurisign-conformance.yml
- group: auth
  href: https://artifacts.apis.io/jurisign/conformance/jurisign-conformance.yml
  title: ''
  type: Compliance
  url: conformance/jurisign-conformance.yml
- group: design
  href: https://artifacts.apis.io/jurisign/data-model/jurisign-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jurisign-data-model.yml
- group: build
  href: https://artifacts.apis.io/jurisign/examples/jurisign-examples.yml
  title: ''
  type: Examples
  url: examples/jurisign-examples.yml
- group: other
  href: https://artifacts.apis.io/jurisign/overlays/jurisign-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jurisign-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jurisign/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/jurisign/llms/jurisign-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jurisign-llms.txt
- group: build
  href: https://artifacts.apis.io/jurisign/packages/jurisign-packages.yml
  title: ''
  type: Packages
  url: packages/jurisign-packages.yml
- group: agent
  href: https://artifacts.apis.io/jurisign/well-known/jurisign-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jurisign-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jurisign/well-known/jurisign-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jurisign-security.txt
- group: auth
  href: https://artifacts.apis.io/jurisign/security/jurisign-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jurisign-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jurisign/security/jurisign-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jurisign-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jurisign/security/jurisign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jurisign-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jurisign/terms/jurisign-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jurisign-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jurisign/privacy/jurisign-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jurisign-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jurisign/eligibility/jurisign-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jurisign-eligibility.yml
created: '2026-08-31'
description: eIDAS electronic signature API developed in France by PCFrance and hosted in Europe. JuriSign issues Simple Electronic Signatures (SES) under eIDAS Regulation (EU) No 910/2014 only -- not advanced (AdES) and not qualified (QES). The 46-operation REST contract covers PDF upload with multi-file merge, multi-signer signature requests with email or SMS OTP verification, pixel-placed signature zones, reusable templates, bulk campaigns, shareable public self-signing forms, pay-at-signature collection through Stripe Connect, HMAC-signed webhooks across twelve events, and download of both the signed PDF and its SHA-256 chained audit proof. Signature level is Simple Electronic Signature (SES) under eIDAS Regulation (EU) 910/2014; the provider states in its own GDPR Article 28 annex that it is not a qualified trust service provider and issues neither advanced nor qualified signatures. Bearer tokens carry one of five restrictable scopes, an Idempotency-Key makes the billable write safely
  repeatable, and a free sandbox needs no credit card. All data stays in the European Union.
finops:
- has_sources: true
  method: derived
  name: JuriSign Finops
  primary_unit: organisation
  service_category: ''
  slug: jurisign-finops
  template: false
image: https://www.jurisign.fr/images/icons/icon-192x192.png
layout: provider
modified: '2026-08-31'
name: JuriSign
nav: Providers
network: true
overview: 'JuriSign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Authentication API, Bulk API, and 5 more. Tagged areas include E-Signature, eIDAS, PDF, Webhook, and OTP.


  The JuriSign catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  JuriSign''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 32 more developer resources.'
plans:
- name: JuriSign Plans Pricing
  plan_count: 14
  slug: jurisign-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 6
  name: JuriSign Rate Limits
  slug: jurisign-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: JuriSign API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 10
  slug: jurisign-rules
scopes:
- name: JuriSign Scopes
  scope_count: 5
  slug: jurisign-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.93
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 71.3
    developer_ergonomics: 62.2
    discoverability: 80.4
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 68.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jurisign/jurisign-2026-09-02T150005.png
security:
- kind: authentication
  name: JuriSign Authentication
  slug: jurisign-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JuriSign Domain Security
  slug: jurisign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JuriSign Vulnerability Disclosure
  slug: jurisign-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: jurisign-bulk-and-public-forms
  slug: jurisign-bulk-and-public-forms
  url: https://artifacts.apis.io/jurisign/skills/jurisign-bulk-and-public-forms.md
- name: jurisign-receive-signature-webhooks
  slug: jurisign-receive-signature-webhooks
  url: https://artifacts.apis.io/jurisign/skills/jurisign-receive-signature-webhooks.md
- name: jurisign-send-document-for-signature
  slug: jurisign-send-document-for-signature
  url: https://artifacts.apis.io/jurisign/skills/jurisign-send-document-for-signature.md
slug: jurisign
tags:
- E-Signature
- eIDAS
- PDF
- Webhook
- OTP
- GDPR
- France
- Legal Tech
- Identity Verification
- Audit Trail
- Data Residency EU
website: https://www.jurisign.fr/
---
