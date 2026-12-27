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
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: signatureapi-com Agentic Access
  operation_count: 23
  slug: signatureapi-com-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.signatureapi.com/v1
  baseurl_source: declared
  description: A **deliverable** is the final signed PDF generated after an envelope completes. It contains the signed documents and an audit trail.
  name: signatureapi-com Deliverables API
  phrasing_intents:
  - id: CreateDeliverable
    intent: Create a deliverable from a completed envelope
    question: How do I generate an extra deliverable from a completed envelope?
  - id: ListEnvelopeDeliverables
    intent: List deliverables for an envelope
    question: What deliverables were created for an envelope?
  - id: GetDeliverable
    intent: Get a deliverable's status and download URL
    question: Is my deliverable ready to download yet?
  phrasing_ops: 3
  slug: signatureapi-com-deliverables-api
- baseURL: https://api.signatureapi.com/v1
  baseurl_source: declared
  description: An **envelope** holds documents and recipients, and manages the signing process from start to finish. Create an envelope to send documents for signature.
  name: signatureapi-com Envelopes API
  phrasing_intents:
  - id: CreateEnvelope
    intent: Create and send an envelope
    question: How do I send a document out for signature?
  - id: ListEnvelopes
    intent: List envelopes in the account
    question: Which envelopes have I sent out in Signature?
  - id: GetEnvelope
    intent: Get an envelope's status and details
    question: Has a particular envelope been completed yet?
  - id: UpdateEnvelope
    intent: Change an envelope's label
    question: Can I change the internal label on an envelope?
  - id: DeleteEnvelope
    intent: Delete an envelope
    question: Can I permanently delete an envelope?
  - id: CancelEnvelope
    intent: Cancel an envelope
    question: How do I stop an envelope that is still in progress?
  phrasing_ops: 6
  slug: signatureapi-com-envelopes-api
- baseURL: https://api.signatureapi.com/v1
  baseurl_source: declared
  description: An **event** records a change or action in your account. Events are delivered via webhooks and available through the API.
  name: signatureapi-com Events API
  phrasing_intents:
  - id: ListEnvelopeEvents
    intent: List events for an envelope
    question: What happened to a specific envelope, like signing and delivery events?
  - id: ListRecipientEvents
    intent: List events for a recipient
    question: Did a specific recipient open, sign or bounce a document?
  - id: ListEvents
    intent: List all events across the account
    question: What are the most recent events across my whole account?
  phrasing_ops: 3
  slug: signatureapi-com-events-api
- baseURL: https://api.signatureapi.com/v1
  baseurl_source: declared
  description: A **recipient** is a person who receives an envelope. Recipients can be signers, approvers, or preparers.
  name: signatureapi-com Recipients API
  phrasing_intents:
  - id: GetRecipient
    intent: Check a recipient's signing progress
    question: Has a particular recipient completed their signing yet?
  - id: ReplaceRecipient
    intent: Replace a recipient who can't sign
    question: How do I swap in a new person for a recipient who bounced or stepped down?
  - id: ResendRequest
    intent: Resend an invitation to a recipient
    question: Can I send the signing invitation to a recipient again after it bounced?
  - id: CreateRecipientCeremony
    intent: Create a signing ceremony for a recipient
    question: How do I set up a signing ceremony for a recipient after the envelope is created?
  phrasing_ops: 4
  slug: signatureapi-com-recipients-api
- baseURL: https://api.signatureapi.com/v1
  baseurl_source: declared
  description: The Senders API from signatureapi-com — 2 operation(s) for senders.
  name: signatureapi-com Senders API
  phrasing_intents:
  - id: CreateSender
    intent: Register a sender email for signing
    question: How do I register a new email address so I can send envelopes?
  - id: GetSender
    intent: Check a sender's verification status
    question: Has my sender email been verified yet?
  - id: DeleteSender
    intent: Delete a sender email
    question: Can I stop using an email address on new envelopes?
  phrasing_ops: 3
  slug: signatureapi-com-senders-api
- baseURL: https://api.signatureapi.com/v1
  baseurl_source: declared
  description: An **upload** is a file stored in SignatureAPI for use as a document source in envelopes. Supports PDF, DOCX, and image files.
  name: signatureapi-com Uploads API
  phrasing_intents:
  - id: CreateUpload
    intent: Upload a file for envelopes
    question: How do I upload a file so I can use it as a document source in an envelope?
  - id: GetUpload
    intent: Get an upload's metadata
    question: What format and size is an upload?
  - id: GetUploadStructure
    intent: Analyze an upload's structure
    question: Are the placeholders and template fields in my DOCX template detected correctly?
  - id: StoreUpload
    intent: Make an upload permanent
    question: How do I keep an uploaded file beyond its 24-hour expiry?
  phrasing_ops: 4
  slug: signatureapi-com-uploads-api
- baseURL: https://api.signatureapi.com/v1
  baseurl_source: declared
  description: The Webhooks API from signatureapi-com — 0 operation(s) for webhooks.
  name: signatureapi-com Webhooks API
  slug: signatureapi-com-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Signatureapi Com Webhooks
  slug: signatureapi-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/signatureapi-com/capabilities/signatureapi-com-capability-edges.yml
  title: signatureapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/signatureapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signatureapi-com/agentic-access/signatureapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signatureapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/signatureapi-com/rate-limits/signatureapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signatureapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signatureapi-com/plans/signatureapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signatureapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/signatureapi-com/rules/signatureapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signatureapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/signatureapi-com/json-ld/signatureapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signatureapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/signatureapi-com/vocabulary/signatureapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signatureapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signatureapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signatureapi-com/asyncapi/signatureapi-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/signatureapi-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/signatureapi-com/data-model/signatureapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signatureapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/signatureapi-com/conventions/signatureapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signatureapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/signatureapi-com/authentication/signatureapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signatureapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/signatureapi-com/errors/signatureapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signatureapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signatureapi-com/conformance/signatureapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signatureapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signatureapi-com/llms/signatureapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signatureapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/signatureapi-com/well-known/signatureapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signatureapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signatureapi-com/hosts/signatureapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signatureapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signatureapi-com/vendors/signatureapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signatureapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/signatureapi-com/packages/signatureapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/signatureapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/signatureapi-com/packages/signatureapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/signatureapi-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signatureapi.com/terms
- group: operate
  title: ''
  type: Support
  url: https://signatureapi.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://signatureapi.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signatureapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://signatureapi.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://signatureapi.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://signatureapi.com/docs/api/guides/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://signatureapi.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://signatureapi.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://signatureapi.com/docs/api/guides/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.signatureapi.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://signatureapi.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/signatureapi-com/security/signatureapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signatureapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signatureapi.com/
- group: commercial
  href: https://artifacts.apis.io/signatureapi-com/terms/signatureapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signatureapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signatureapi-com/privacy/signatureapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signatureapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/signatureapi-com/eligibility/signatureapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signatureapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/signatureapi-com/ai-preferences/signatureapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/signatureapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/signatureapi-com/data-license/signatureapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/signatureapi-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://signatureapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://signatureapi.com/.well-known/skills/index.json
created: '2026-10-31'
description: SignatureAPI provides a modern electronic signature API that enables developers to integrate e‑signatures into applications and workflows at scale. The platform offers API endpoints for document creation, template management, envelope handling, and compliance features such as HIPAA, SOC2, GDPR, and CCPA. It includes AI Toolkit integrations, low‑cost pricing, and extensive documentation, making it suitable for businesses seeking automated signing solutions.
finops:
- has_sources: true
  method: derived
  name: signatureapi-com Finops
  primary_unit: seat
  service_category: ''
  slug: signatureapi-com-finops
  template: false
image: https://signatureapi.com/og-image.jpg
json_schemas:
- name: Deliverable
  property_count: 0
  slug: signatureapi-com-deliverable-deliverable-input
- name: Deliverable
  property_count: 0
  slug: signatureapi-com-deliverable-deliverable
- name: Envelope
  property_count: 15
  slug: signatureapi-com-envelope-envelope-input
- name: Envelope
  property_count: 22
  slug: signatureapi-com-envelope-envelope
- name: Envelope Event
  property_count: 0
  slug: signatureapi-com-event-envelope-context-event
- name: Event
  property_count: 0
  slug: signatureapi-com-event-event
- name: Event.RecipientEvent
  property_count: 0
  slug: signatureapi-com-event-recipient-event
- name: Recipient
  property_count: 0
  slug: signatureapi-com-recipient-recipient
- name: Sender Input
  property_count: 1
  slug: signatureapi-com-sender-sender-input
- name: Sender
  property_count: 4
  slug: signatureapi-com-sender-sender
- name: Pagination Links
  property_count: 2
  slug: signatureapi-com-shared-pagination-links
- name: Upload Key
  property_count: 0
  slug: signatureapi-com-upload-key
- name: Permanent Upload
  property_count: 8
  slug: signatureapi-com-upload-permanent-upload
- name: Structure
  property_count: 0
  slug: signatureapi-com-upload-structure
- name: Temporary Upload
  property_count: 8
  slug: signatureapi-com-upload-temporary-upload
- name: Upload.Upload
  property_count: 0
  slug: signatureapi-com-upload-upload
jsonld:
- class_count: 116
  name: Signatureapi Com Context
  property_count: 107
  slug: signatureapi-com-context
layout: provider
modified: '2026-10-31'
name: signatureapi-com
nav: Providers
network: true
overview: 'signatureapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Deliverables API, Envelopes API, Events API, and 4 more. Tagged areas include Company, E-Signature, Software-as-a-Service, Compliance, and Automation.


  The signatureapi-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  signatureapi-com''s developer surface includes authentication, support, pricing, documentation, changelog, engineering blog, getting-started guide, and 34 more developer resources.'
plans:
- name: signatureapi-com Plans Pricing
  plan_count: 3
  slug: signatureapi-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: signatureapi-com Rate Limits
  slug: signatureapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: signatureapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: signatureapi-com-rules
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.59
  coverage:
    artifact_dirs: 39
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 81.4
    developer_ergonomics: 59.9
    discoverability: 85.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signatureapi-com/signatureapi-com-2026-11-03T143158.png
security:
- kind: authentication
  name: signatureapi-com Authentication
  slug: signatureapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: signatureapi-com Domain Security
  slug: signatureapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: signatureapi-com-create-and-retrieve-deliverable
  slug: signatureapi-com-create-and-retrieve-deliverable
  url: https://artifacts.apis.io/signatureapi-com/skills/signatureapi-com-create-and-retrieve-deliverable.md
- name: signatureapi-com-envelope-workflow
  slug: signatureapi-com-envelope-workflow
  url: https://artifacts.apis.io/signatureapi-com/skills/signatureapi-com-envelope-workflow.md
- name: signatureapi-com-resend-recipient-request
  slug: signatureapi-com-resend-recipient-request
  url: https://artifacts.apis.io/signatureapi-com/skills/signatureapi-com-resend-recipient-request.md
- name: signatureapi-com-send-sender-lifecycle
  slug: signatureapi-com-send-sender-lifecycle
  url: https://artifacts.apis.io/signatureapi-com/skills/signatureapi-com-send-sender-lifecycle.md
- name: signatureapi-com-upload-file
  slug: signatureapi-com-upload-file
  url: https://artifacts.apis.io/signatureapi-com/skills/signatureapi-com-upload-file.md
slug: signatureapi-com
tags:
- Company
- E-Signature
- Software-as-a-Service
- Compliance
- Automation
website: https://signatureapi.com/
---
