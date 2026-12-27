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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: SignWell Agentic Access
  operation_count: 27
  slug: signwell-agentic-access
  summary_line: 27 operations · 14 acting
api_count: 1
apis:
- baseURL: https://www.signwell.com/api/v1
  baseurl_source: declared
  description: Manage API application settings and branding.
  name: SignWell API Application API
  slug: signwell-api-application-api
- baseURL: https://www.signwell.com/api/v1
  baseurl_source: declared
  description: Send a document to multiple recipients in batch using templates.
  name: SignWell Bulk Send API
  slug: signwell-bulk-send-api
- baseURL: https://www.signwell.com/api/v1
  baseurl_source: declared
  description: Create, send, and manage documents for electronic signing.
  name: SignWell Document API
  slug: signwell-document-api
- baseURL: https://www.signwell.com/api/v1
  baseurl_source: declared
  description: Retrieve account information for the authenticated API key.
  name: SignWell Me API
  slug: signwell-me-api
- baseURL: https://www.signwell.com/api/v1
  baseurl_source: declared
  description: Access region-specific endpoints for data residency compliance.
  name: SignWell Regional API
  slug: signwell-regional-api
- baseURL: https://www.signwell.com/api/v1
  baseurl_source: declared
  description: Create and manage reusable document templates.
  name: SignWell Template API
  slug: signwell-template-api
- baseURL: https://www.signwell.com/api/v1
  baseurl_source: declared
  description: Subscribe to document lifecycle events via webhook callbacks.
  name: SignWell Webhooks API
  slug: signwell-webhooks-api
artifact_total: 134
collections:
- collection_type: open
  name: SignWell Developer API Application API
  slug: open-signwell-api-application-api
- collection_type: open
  name: SignWell Developer API Application Bulk Send API
  slug: open-signwell-bulk-send-api
- collection_type: open
  name: SignWell Developer API Application Document API
  slug: open-signwell-document-api
- collection_type: open
  name: SignWell Developer API Application Me API
  slug: open-signwell-me-api
- collection_type: open
  name: SignWell Developer API Application Regional API
  slug: open-signwell-regional-api
- collection_type: open
  name: SignWell Developer API Application Template API
  slug: open-signwell-template-api
- collection_type: open
  name: SignWell Developer API Application Webhooks API
  slug: open-signwell-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/signwell/agentic-access/signwell-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signwell-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/signwell/security/signwell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signwell-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signwell/security/signwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signwell-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signwell/authentication/signwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signwell-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.signwell.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.signwell.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Bidsketch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signwellapp
- group: company
  title: ''
  type: Blog
  url: https://www.signwell.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.signwell.com/resources/feed/
- group: company
  title: ''
  type: Blog
  url: https://raw.githubusercontent.com/api-evangelist/signwell/refs/heads/main/blogs/blogs.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signwell.com/api-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signwell.com
- group: other
  title: ''
  type: X
  url: https://x.com/signwellapp
- group: commercial
  href: https://artifacts.apis.io/signwell/plans/signwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signwell-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signwell/rate-limits/signwell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signwell-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signwell/finops/signwell-finops.yml
  title: ''
  type: FinOps
  url: finops/signwell-finops.yml
- group: other
  href: https://artifacts.apis.io/signwell/compliance/signwell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/signwell-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.signwell.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://signwell.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: E-signature platform with a REST API for sending documents for signature, creating templates, tracking document status, and managing signers programmatically. Supports embedded signing, bulk send, webhooks, and white-label customization with compliance for ESIGN, UETA, GDPR, and HIPAA.
examples:
- key_count: 8
  name: Createbulksend
  slug: createBulkSend
- key_count: 8
  name: Createdocument
  slug: createDocument
- key_count: 8
  name: Createdocumentfromtemplate
  slug: createDocumentFromTemplate
- key_count: 8
  name: Createtemplate
  slug: createTemplate
- key_count: 8
  name: Createwebhook
  slug: createWebhook
- key_count: 7
  name: Deleteapiapplication
  slug: deleteApiApplication
- key_count: 7
  name: Deletedocument
  slug: deleteDocument
- key_count: 7
  name: Deletetemplate
  slug: deleteTemplate
- key_count: 7
  name: Deletewebhook
  slug: deleteWebhook
- key_count: 7
  name: Getapiapplication
  slug: getApiApplication
- key_count: 7
  name: Getbulksend
  slug: getBulkSend
- key_count: 7
  name: Getbulksendcsvtemplate
  slug: getBulkSendCsvTemplate
- key_count: 7
  name: Getbulksenddocuments
  slug: getBulkSendDocuments
- key_count: 7
  name: Getcompletedpdf
  slug: getCompletedPdf
- key_count: 7
  name: Getdocument
  slug: getDocument
- key_count: 7
  name: Getme
  slug: getMe
- key_count: 7
  name: Getnom151Certificate
  slug: getNom151Certificate
- key_count: 7
  name: Gettemplate
  slug: getTemplate
- key_count: 7
  name: Listbulksends
  slug: listBulkSends
- key_count: 7
  name: Listdocuments
  slug: listDocuments
- key_count: 7
  name: Listtemplates
  slug: listTemplates
- key_count: 7
  name: Listwebhooks
  slug: listWebhooks
- key_count: 8
  name: Senddocument
  slug: sendDocument
- key_count: 8
  name: Sendreminder
  slug: sendReminder
- key_count: 8
  name: Updaterecipients
  slug: updateRecipients
- key_count: 8
  name: Updatetemplate
  slug: updateTemplate
- key_count: 8
  name: Validatebulksendcsv
  slug: validateBulkSendCsv
finops:
- has_sources: false
  method: generated
  name: SignWell Finops
  primary_unit: ''
  service_category: ''
  slug: signwell-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signwell.png
json_schemas:
- name: AccountInfoResponse
  property_count: 9
  slug: AccountInfoResponse
- name: AdditionalFields
  property_count: 0
  slug: AdditionalFields
- name: AdditionalFiles
  property_count: 0
  slug: AdditionalFiles
- name: ApiApplicationId
  property_count: 0
  slug: ApiApplicationId
- name: ApiApplicationResponse
  property_count: 7
  slug: ApiApplicationResponse
- name: AttachmentRequestInfo
  property_count: 3
  slug: AttachmentRequestInfo
- name: AttachmentRequests
  property_count: 0
  slug: AttachmentRequests
- name: Base64Flag
  property_count: 0
  slug: Base64Flag
- name: BulkSendCreateResponse
  property_count: 7
  slug: BulkSendCreateResponse
- name: BulkSendCsv
  property_count: 0
  slug: BulkSendCsv
- name: BulkSendCsvRequest
  property_count: 2
  slug: BulkSendCsvRequest
- name: BulkSendCsvTemplateResponse
  property_count: 1
  slug: BulkSendCsvTemplateResponse
- name: BulkSendDocumentsResponse
  property_count: 12
  slug: BulkSendDocumentsResponse
- name: BulkSendId
  property_count: 0
  slug: BulkSendId
- name: BulkSendListItem
  property_count: 10
  slug: BulkSendListItem
- name: BulkSendListResponse
  property_count: 6
  slug: BulkSendListResponse
- name: BulkSendResponse
  property_count: 10
  slug: BulkSendResponse
- name: BulkSendTemplateIds
  property_count: 0
  slug: BulkSendTemplateIds
- name: BulkSendValidateCsvResponse
  property_count: 8
  slug: BulkSendValidateCsvResponse
- name: CheckboxGroupInfo
  property_count: 9
  slug: CheckboxGroupInfo
- name: CheckboxGroups
  property_count: 0
  slug: CheckboxGroups
- name: CheckboxValidation
  property_count: 0
  slug: CheckboxValidation
- name: CompletedDocumentId
  property_count: 0
  slug: CompletedDocumentId
- name: CompletedPdfBinaryResponse
  property_count: 0
  slug: CompletedPdfBinaryResponse
- name: CompletedPdfResponse
  property_count: 0
  slug: CompletedPdfResponse
- name: CompletedPdfUrlResponse
  property_count: 1
  slug: CompletedPdfUrlResponse
- name: CompletedPdfZipResponse
  property_count: 0
  slug: CompletedPdfZipResponse
- name: CopiedContactInfo
  property_count: 3
  slug: CopiedContactInfo
- name: CopiedContacts
  property_count: 0
  slug: CopiedContacts
- name: CopiedPlaceholders
  property_count: 0
  slug: CopiedPlaceholders
- name: CreateBulkSendRequest
  property_count: 10
  slug: CreateBulkSendRequest
- name: DateFormat
  property_count: 0
  slug: DateFormat
- name: DocumentFromTemplateRequest
  property_count: 32
  slug: DocumentFromTemplateRequest
- name: DocumentFromTemplateResponse
  property_count: 37
  slug: DocumentFromTemplateResponse
- name: DocumentId
  property_count: 0
  slug: DocumentId
- name: DocumentListResponse
  property_count: 6
  slug: DocumentListResponse
- name: DocumentRequest
  property_count: 29
  slug: DocumentRequest
- name: DocumentResponse
  property_count: 37
  slug: DocumentResponse
- name: DocumentTemplateListResponse
  property_count: 6
  slug: DocumentTemplateListResponse
- name: DocumentTemplateRequest
  property_count: 22
  slug: DocumentTemplateRequest
- name: DocumentTemplateResponse
  property_count: 30
  slug: DocumentTemplateResponse
- name: DocumentTemplateUpdateRequest
  property_count: 15
  slug: DocumentTemplateUpdateRequest
- name: DropdownOption
  property_count: 0
  slug: DropdownOption
- name: ErrorResponse
  property_count: 2
  slug: ErrorResponse
- name: FieldType
  property_count: 0
  slug: FieldType
- name: Fields
  property_count: 0
  slug: Fields
- name: FileFormat
  property_count: 0
  slug: FileFormat
- name: FileInfo
  property_count: 2
  slug: FileInfo
- name: Files
  property_count: 0
  slug: Files
- name: IncludeAuditPage
  property_count: 0
  slug: IncludeAuditPage
- name: LabelInfo
  property_count: 2
  slug: LabelInfo
- name: LabelRequest
  property_count: 1
  slug: LabelRequest
- name: LabelResponse
  property_count: 2
  slug: LabelResponse
- name: Labels
  property_count: 0
  slug: Labels
- name: LabelsResponse
  property_count: 0
  slug: LabelsResponse
- name: LabelsUpdate
  property_count: 0
  slug: LabelsUpdate
- name: Limit
  property_count: 0
  slug: Limit
- name: MeResponse
  property_count: 7
  slug: MeResponse
- name: Nom151CertificateResponse
  property_count: 1
  slug: Nom151CertificateResponse
- name: Nom151UrlResponse
  property_count: 1
  slug: Nom151UrlResponse
- name: ObjectOnly
  property_count: 0
  slug: ObjectOnly
- name: Page
  property_count: 0
  slug: Page
- name: PaginationMeta
  property_count: 5
  slug: PaginationMeta
- name: Placeholders
  property_count: 0
  slug: Placeholders
- name: RateLimitErrorResponse
  property_count: 1
  slug: RateLimitErrorResponse
- name: Recipients
  property_count: 0
  slug: Recipients
- name: ReminderRecipients
  property_count: 0
  slug: ReminderRecipients
- name: SendReminderRequest
  property_count: 1
  slug: SendReminderRequest
- name: TemplateAttachmentRequests
  property_count: 0
  slug: TemplateAttachmentRequests
- name: TemplateCheckboxGroups
  property_count: 0
  slug: TemplateCheckboxGroups
- name: TemplateFieldValues
  property_count: 0
  slug: TemplateFieldValues
- name: TemplateFields
  property_count: 0
  slug: TemplateFields
- name: TemplateId
  property_count: 0
  slug: TemplateId
- name: TemplateIds
  property_count: 0
  slug: TemplateIds
- name: TemplateRecipients
  property_count: 0
  slug: TemplateRecipients
- name: TextValidation
  property_count: 0
  slug: TextValidation
- name: UpdateDocumentAndSendRequest
  property_count: 19
  slug: UpdateDocumentAndSendRequest
- name: UrlOnly
  property_count: 0
  slug: UrlOnly
- name: UserEmail
  property_count: 0
  slug: UserEmail
- name: ValidationErrorResponse
  property_count: 1
  slug: ValidationErrorResponse
- name: WebhookListResponse
  property_count: 0
  slug: WebhookListResponse
- name: WebhookResponse
  property_count: 3
  slug: WebhookResponse
- name: update_recipients_map
  property_count: 0
  slug: update_recipients_map
- name: update_recipients_request
  property_count: 1
  slug: update_recipients_request
jsonld:
- class_count: 4
  name: Signwell Context
  property_count: 35
  slug: signwell-context
layout: provider
modified: '2026-06-13'
name: SignWell
nav: Providers
network: true
overview: 'SignWell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API Application API, Bulk Send API, Document API, and 4 more. Tagged areas include E-Signature, Documents, PDF, Signing, and Templates.


  The SignWell catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SignWell''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: SignWell Plans Pricing
  plan_count: 7
  slug: signwell-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: SignWell Rate Limits
  slug: signwell-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SignWell — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: signwell-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 23.5
    contract_quality: 70.3
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signwell/signwell-2026-06-20T193916.png
security:
- kind: authentication
  name: SignWell Authentication
  slug: signwell-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SignWell Domain Security
  slug: signwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SignWell Trust Center
  slug: signwell-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: signwell
tags:
- E-Signature
- Documents
- PDF
- Signing
- Templates
- Workflows
- HIPAA
- SOC 2
website: https://www.signwell.com/
---
