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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Nitro Software Agentic Access
  operation_count: 39
  slug: nitro-software-agentic-access
  summary_line: 39 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.gonitro.dev
  baseurl_source: declared
  description: The Authentication API from Nitro Software — 1 operation(s) for authentication.
  name: Nitro Software Authentication API
  phrasing_intents:
  - id: getTokenRfc6749
    intent: Get an access token with client credentials
    question: How do I get an access token for the Nitro Sign API using my client ID and secret?
  phrasing_ops: 1
  slug: nitro-software-authentication-api
- baseURL: https://api.gonitro.dev
  baseurl_source: declared
  description: The Platform API from Nitro Software — 6 operation(s) for platform.
  name: Nitro Software Platform API
  phrasing_intents:
  - id: forwardTransformationsRequest
    intent: Request a transformation job
    question: How do I send a document to be transformed into another format?
  - id: forwardGenerationsRequest
    intent: Request a generation job
    question: How do I generate a new document from a template?
  - id: forwardExtractionsRequest
    intent: Request an extraction job
    question: How do I extract data from a document?
  - id: forwardConversionsRequest
    intent: Request a conversion job
    question: How do I convert a file to another format?
  - id: getJobResult
    intent: Get the result of a job
    question: What was the output of a job I queued?
  - id: getJobStatus_1
    intent: Check the status of a job
    question: Is my queued job finished yet?
  phrasing_ops: 6
  slug: nitro-software-platform-api
- baseURL: https://api.gonitro.dev
  baseurl_source: declared
  description: The Sign API from Nitro Software — 22 operation(s) for sign.
  name: Nitro Software Sign API
  phrasing_intents:
  - id: cancelEnvelope
    intent: Cancel a signing envelope
    question: Can I cancel a signing request before it's finished?
  - id: reorderDocuments
    intent: Reorder documents in an envelope
    question: Can I change the order documents appear in a signing envelope?
  - id: sendReminders
    intent: Send signing reminders to an envelope
    question: How do I nudge participants who haven't signed an envelope yet?
  - id: sendForSigning
    intent: Send an envelope to participants for signatures
    question: How do I send an envelope out for signature collection?
  - id: deleteParticipants
    intent: Delete several participants from an envelope
    question: Can I remove multiple participants from an envelope at once?
  - id: listParticipants
    intent: List participants on an envelope
    question: Who are the participants on a signing envelope?
  - id: createParticipant
    intent: Add participants to an envelope
    question: How do I add signers to a signing envelope?
  - id: deleteFields
    intent: Delete several fields from a document
    question: Can I remove multiple signature fields from one document?
  phrasing_ops: 32
  slug: nitro-software-sign-api
artifact_total: 18
asyncapis:
- description: ''
  name: Nitro Software Sign Webhooks
  slug: nitro-software-sign-webhooks
collections:
- collection_type: open
  name: Nitro Sign Public Authentication API
  slug: open-nitro-software-authentication-api
- collection_type: open
  name: Nitro Sign Public Authentication Platform API
  slug: open-nitro-software-platform-api
- collection_type: open
  name: Nitro Public Authentication Sign API
  slug: open-nitro-software-sign-api
common:
- group: commercial
  href: https://artifacts.apis.io/nitro-software/plans/nitro-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nitro-software-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.gonitro.com/
- group: agent
  href: https://artifacts.apis.io/nitro-software/agentic-access/nitro-software-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nitro-software-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nitro-software/authentication/nitro-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nitro-software-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gonitro.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gonitro.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.gonitro.com/docs/api-reference/sign/list-envelopes
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gonitro.com/docs/getting-started/basic-setup
- group: operate
  href: https://artifacts.apis.io/nitro-software/changelog/nitro-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nitro-software-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gonitro.com
- group: operate
  href: https://artifacts.apis.io/nitro-software/lifecycle/nitro-software-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nitro-software-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nitro-software/asyncapi/nitro-software-sign-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nitro-software-sign-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gonitro.com/security-compliance/security/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/nitro-software/security/nitro-software-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nitro-software-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.gonitro.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.gonitro.com/security
- group: auth
  href: https://artifacts.apis.io/nitro-software/security/nitro-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nitro-software-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gonitro.com/pricing
- group: start
  title: ''
  type: Login
  url: https://admin.gonitro.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gonitro.com/legal/pdf-sign/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gonitro.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.gonitro.com/blog
- group: operate
  title: ''
  type: Support
  url: https://community.gonitro.com
- group: design
  href: https://artifacts.apis.io/nitro-software/conventions/nitro-software-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nitro-software-conventions.yml
- group: design
  href: https://artifacts.apis.io/nitro-software/conventions/nitro-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nitro-software-conventions.yml
- group: design
  href: https://artifacts.apis.io/nitro-software/errors/nitro-software-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nitro-software-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nitro-software/lifecycle/nitro-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nitro-software-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nitro-software/data-model/nitro-software-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nitro-software-data-model.yml
- group: design
  href: https://artifacts.apis.io/nitro-software/conformance/nitro-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nitro-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nitro-software/mcp/nitro-software-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nitro-software-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nitro-software/llms/nitro-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nitro-software-llms.txt
- group: other
  href: https://artifacts.apis.io/nitro-software/overlays/nitro-software-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nitro-software-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nitro-software/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nitro-software/terms/nitro-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nitro-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nitro-software/privacy/nitro-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nitro-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nitro-software/compliance/nitro-software-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nitro-software-compliance.yml
- group: other
  href: https://artifacts.apis.io/nitro-software/eligibility/nitro-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nitro-software-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nitro-software/ai-preferences/nitro-software-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nitro-software-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nitro-software/data-license/nitro-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nitro-software-data-license.yml
created: '2026-07-17'
description: 'Nitro Software is a document productivity company (San Francisco, CA; part of the Nitro Productivity Platform) offering PDF editing, eSignature (Nitro Sign), and document intelligence. Nitro publishes a public developer platform of REST APIs at developers.gonitro.com covering two surfaces: a PDF Services / Document Intelligence Platform API (convert, extract, transform, redact, OCR, generate/fill forms) and the Nitro Sign API (envelopes, documents, participants, fields, sealing, audit trails, and signer signing URLs). The APIs use machine-to-machine OAuth 2.0 client-credentials with short-lived bearer JWTs, RFC 9457 problem+json errors, cursor pagination, asynchronous jobs with callbacks, and RFC 9421 signed Sign webhooks. API access requires a Nitro Sign Enterprise plan.'
finops:
- has_sources: true
  method: derived
  name: Nitro Software Finops
  primary_unit: ''
  service_category: ''
  slug: nitro-software-finops
  template: true
image: https://www.gonitro.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Nitro Software
nav: Providers
network: true
overview: 'Nitro Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, Platform API, and Sign API. Tagged areas include Company, PDF, Documents, E-Signature, and Document Management.


  The Nitro Software catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nitro Software''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, pricing, engineering blog, and 32 more developer resources.'
plans:
- name: Nitro Software Plans Pricing
  plan_count: 6
  slug: nitro-software-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Nitro Software API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 13
  slug: nitro-software-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.64
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nitro-software/nitro-software-2026-08-07T185343.png
security:
- kind: authentication
  name: Nitro Software Authentication
  slug: nitro-software-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Nitro Software Domain Security
  slug: nitro-software-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nitro Software Vulnerability Disclosure
  slug: nitro-software-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Nitro Software Trust Center
  slug: nitro-software-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, eIDAS QTSP, EU-U.S. Data Privacy Framework
skill_count: 3
skills:
- name: Track and collect signed documents from Nitro Sign
  slug: nitro-software-collect-signed-documents
  url: https://artifacts.apis.io/nitro-software/skills/nitro-software-collect-signed-documents.md
- name: Run an async Nitro PDF Services job
  slug: nitro-software-pdf-services-async-job
  url: https://artifacts.apis.io/nitro-software/skills/nitro-software-pdf-services-async-job.md
- name: Send an envelope for signature with Nitro Sign
  slug: nitro-software-send-envelope-for-signature
  url: https://artifacts.apis.io/nitro-software/skills/nitro-software-send-envelope-for-signature.md
slug: nitro-software
tags:
- Company
- PDF
- Documents
- E-Signature
- Document Management
- Document Intelligence
- OCR
- Data Extraction
- Productivity
website: https://www.gonitro.com/
---
