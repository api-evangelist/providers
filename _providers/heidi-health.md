---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Heidi Health Agentic Access
  operation_count: 24
  slug: heidi-health-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 2
apis:
- description: 'Embeddable JavaScript widget for dropping Heidi''s ambient documentation experience directly into a web-based EHR or clinical workflow with minimal engineering, with documented initialisation options, '
  name: Heidi Widget SDK
  slug: heidi-widget-sdk
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Streamed AI-assistant responses scoped to a session.
  name: Heidi Health Ask Heidi API
  phrasing_intents:
  - id: askHeidi
    intent: Ask Heidi to summarize a session
    question: Can I ask Heidi to summarize a session's notes?
  phrasing_ops: 1
  slug: heidi-health-ask-heidi-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Token exchange.
  name: Heidi Health Authentication API
  phrasing_intents:
  - id: getJwt
    intent: Exchange an API key for a JWT
    question: How do I get a short-lived bearer token for an EHR user?
  phrasing_ops: 1
  slug: heidi-health-authentication-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: ICD/SNOMED/CPT and related code generation.
  name: Heidi Health Clinical Coding API
  phrasing_intents:
  - id: getSessionClinicalCodes
    intent: Get clinical codes for a session
    question: How do I get ICD-10 codes for a session?
  phrasing_ops: 1
  slug: heidi-health-clinical-coding-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Streamed consult-note generation.
  name: Heidi Health Consult Notes API
  phrasing_intents:
  - id: generateConsultNote
    intent: Generate a consult note from a session
    question: How do I turn a session's transcript into a clinical consult note?
  - id: generateCustomTemplateConsultNote
    intent: Generate a consult note from a client JSON template
    question: Can I generate a consult note from a JSON template my practice supplied?
  phrasing_ops: 2
  slug: heidi-health-consult-notes-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Auxiliary template-driven documents.
  name: Heidi Health Documents API
  phrasing_intents:
  - id: generateDocument
    intent: Generate a clinical document for a session
    question: How do I generate a discharge note or consult note for a session?
  - id: listSessionDocuments
    intent: List documents generated for a session
    question: What clinical documents has Heidi generated for a session?
  phrasing_ops: 2
  slug: heidi-health-documents-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Longitudinal patient records.
  name: Heidi Health Patient Profiles API
  phrasing_intents:
  - id: createPatientProfile
    intent: Create a patient profile
    question: How do I create a patient profile for a new patient?
  - id: listPatientProfiles
    intent: List patient profiles
    question: Which patients have profiles in Heidi for a given EHR patient ID?
  - id: getPatientProfile
    intent: Get a patient profile
    question: What are the demographics on a patient profile?
  - id: updatePatientProfile
    intent: Update a patient profile
    question: How do I correct a patient's birth date in their profile?
  - id: batchDeletePatientProfiles
    intent: Delete several patient profiles
    question: Can I delete multiple patient profiles at once?
  - id: linkSessionToPatientProfile
    intent: Link a session to a patient profile
    question: How do I attach a session to a patient profile?
  phrasing_ops: 6
  slug: heidi-health-patient-profiles-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Notes, linked sessions, and context document attachments.
  name: Heidi Health Session Context API
  phrasing_intents:
  - id: uploadContextDocument
    intent: Attach a document to a session
    question: How do I attach a PDF or note to a session?
  - id: listContextDocuments
    intent: List documents attached to a session
    question: What documents have been attached to a session?
  - id: deleteContextDocuments
    intent: Delete context documents from a session
    question: Can I remove specific documents from a session?
  phrasing_ops: 3
  slug: heidi-health-session-context-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Clinical session lifecycle.
  name: Heidi Health Sessions API
  phrasing_intents:
  - id: createSession
    intent: Create a clinical session
    question: How do I start a session for a patient profile?
  - id: getSession
    intent: Get a session
    question: What happened in a specific session?
  - id: updateSession
    intent: Update a session
    question: Can I change the duration or language of a session?
  - id: listLinkedUserSessions
    intent: List sessions for the linked user
    question: Which sessions belong to the user I'm signed in as?
  phrasing_ops: 4
  slug: heidi-health-sessions-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Consult-note templates.
  name: Heidi Health Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List consult note templates
    question: Which consult note templates can I use for clinical documentation?
  phrasing_ops: 1
  slug: heidi-health-templates-api
- baseURL: https://registrar.api.heidihealth.com/api/v2/ml-scribe/open-api
  baseurl_source: spec
  description: Audio upload and transcript retrieval.
  name: Heidi Health Transcription API
  phrasing_intents:
  - id: uploadSessionAudio
    intent: Upload audio for a session to transcribe
    question: How do I upload a patient session's audio for transcription?
  - id: getSessionTranscript
    intent: Get the final transcript of a session
    question: What did the patient say in a session?
  - id: getLiveSessionTranscript
    intent: Get the live transcript of a session
    question: Can I see the session transcript as it's being spoken?
  phrasing_ops: 3
  slug: heidi-health-transcription-api
- baseURL: https://au.api.heidihealth.com
  baseurl_source: declared
  description: The Heidi API API from Heidi Health, for heidi api.
  name: Heidi Health Heidi API
  phrasing_intents:
  - id: generate_jwt_api_v2_ml_scribe_open_api_jwt_get
    intent: Get an API JWT for a clinician
    question: How do I get an API key to call the clinician scribe endpoints?
  - id: create_session_api_v2_ml_scribe_open_api_sessions_post
    intent: Start a scribe session
    question: How do I start a new scribe session for a patient?
  - id: get_session_details_api_v2_ml_scribe_open_api_sessions__session_id__get
    intent: Get a scribe session's details
    question: What are the details of a scribe session?
  - id: update_session_api_v2_ml_scribe_open_api_sessions__session_id__patch
    intent: Update a scribe session
    question: Can I change the language or duration of a session?
  - id: delete_session_api_v2_ml_scribe_open_api_sessions__session_id__delete
    intent: Delete a scribe session
    question: How do I delete a scribe session?
  - id: generate_consult_note_api_v2_ml_scribe_open_api_sessions__session_id__consult_note_post
    intent: Generate a session consult note
    question: How do I generate a consult note from a session?
  - id: update_latest_consult_note_api_v2_ml_scribe_open_api_sessions__session_id__consult_note_patch
    intent: Edit the latest consult note
    question: Can I edit the most recent consult note on a session?
  - id: get_documents_api_v2_ml_scribe_open_api_sessions__session_id__documents_get
    intent: List documents in a session
    question: What documents exist for a session?
  phrasing_ops: 38
  slug: heidi-health-heidi-api-api
artifact_total: 81
asyncapis:
- description: ''
  name: Heidi Health Webhooks
  slug: heidi-health-webhooks
collections:
- collection_type: postman
  name: Heidi Health Ask Heidi API
  slug: postman-heidi-health-ask-heidi-api
- collection_type: postman
  name: Heidi Health Ask Heidi Authentication API
  slug: postman-heidi-health-authentication-api
- collection_type: postman
  name: Heidi Health Ask Heidi Clinical Coding API
  slug: postman-heidi-health-clinical-coding-api
- collection_type: postman
  name: Heidi Health Ask Heidi Consult Notes API
  slug: postman-heidi-health-consult-notes-api
- collection_type: postman
  name: Heidi Health Ask Heidi Documents API
  slug: postman-heidi-health-documents-api
- collection_type: postman
  name: Heidi Health Ask Heidi Patient Profiles API
  slug: postman-heidi-health-patient-profiles-api
- collection_type: postman
  name: Heidi Health Ask Heidi Session Context API
  slug: postman-heidi-health-session-context-api
- collection_type: postman
  name: Heidi Health Ask Heidi Sessions API
  slug: postman-heidi-health-sessions-api
- collection_type: postman
  name: Heidi Health Ask Heidi Templates API
  slug: postman-heidi-health-templates-api
- collection_type: postman
  name: Heidi Health Ask Heidi Transcription API
  slug: postman-heidi-health-transcription-api
- collection_type: open
  name: Heidi Health Ask Heidi API
  slug: open-heidi-health-ask-heidi-api
- collection_type: open
  name: Heidi Health Ask Heidi Authentication API
  slug: open-heidi-health-authentication-api
- collection_type: open
  name: Heidi Health Ask Heidi Clinical Coding API
  slug: open-heidi-health-clinical-coding-api
- collection_type: open
  name: Heidi Health Ask Heidi Consult Notes API
  slug: open-heidi-health-consult-notes-api
- collection_type: open
  name: Heidi Health Ask Heidi Documents API
  slug: open-heidi-health-documents-api
- collection_type: open
  name: Heidi Health Ask Heidi Patient Profiles API
  slug: open-heidi-health-patient-profiles-api
- collection_type: open
  name: Heidi Health Ask Heidi Session Context API
  slug: open-heidi-health-session-context-api
- collection_type: open
  name: Heidi Health Ask Heidi Sessions API
  slug: open-heidi-health-sessions-api
- collection_type: open
  name: Heidi Health Ask Heidi Templates API
  slug: open-heidi-health-templates-api
- collection_type: open
  name: Heidi Health Ask Heidi Transcription API
  slug: open-heidi-health-transcription-api
- collection_type: open
  name: Heidi Health API
  slug: open-heidi-health
common:
- group: agent
  href: https://artifacts.apis.io/heidi-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heidi-health/errors/heidi-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heidi-health-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/heidi-health/well-known/heidi-health-heidihealth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heidi-health-heidihealth-security.txt
- group: design
  href: https://artifacts.apis.io/heidi-health/rules/heidi-health-rules.yml
  title: ''
  type: Spectral
  url: rules/heidi-health-rules.yml
- group: design
  href: https://artifacts.apis.io/heidi-health/rules/heidi-health-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/heidi-health-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/heidi-health/asyncapi/heidi-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/heidi-health-webhooks.yml
- group: design
  href: https://artifacts.apis.io/heidi-health/data-model/heidi-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heidi-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/heidi-health/conventions/heidi-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heidi-health-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://heidihealth.com/legal/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/heidi-health/conformance/heidi-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heidi-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heidi-health/llms/heidi-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heidi-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/heidi-health/well-known/heidi-health-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heidi-health-support-security.txt
- group: auth
  href: https://artifacts.apis.io/heidi-health/well-known/heidi-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heidi-health-security.txt
- group: agent
  href: https://artifacts.apis.io/heidi-health/well-known/heidi-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heidi-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/heidi-health/hosts/heidi-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heidi-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/heidi-health/integrations/heidi-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/heidi-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heidi-health/vendors/heidi-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heidi-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heidi-health/security/heidi-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heidi-health-trust-center.yml
- group: other
  href: https://artifacts.apis.io/heidi-health/capabilities/heidi-health-capability-edges.yml
  title: Heidi Health Business Capability Map
  type: CapabilityMap
  url: capabilities/heidi-health-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/heidi-health/overview
- group: agent
  href: https://artifacts.apis.io/heidi-health/agentic-access/heidi-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heidi-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/heidi-health/security/heidi-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heidi-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heidi-health/security/heidi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heidi-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/heidi-health/authentication/heidi-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heidi-health-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.heidihealth.com
- group: start
  title: ''
  type: Portal
  url: https://www.heidihealth.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.heidihealth.com/developers/heidi-api/overview
- group: docs
  title: ''
  type: Documentation
  url: https://www.heidihealth.com/developers/faq
- group: start
  title: ''
  type: Signup
  url: https://scribe.heidihealth.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heidihealth.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.heidihealth.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.heidihealth.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heidihealth.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.heidihealth.com
- group: operate
  title: ''
  type: Support
  url: https://support.heidihealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heidihealth.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heidihealth.com/legal/terms-of-service
- group: other
  title: ''
  type: AcceptableUse
  url: https://www.heidihealth.com/legal/usage-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.heidihealth.com/compliance/hipaa
- group: auth
  title: ''
  type: Compliance
  url: https://www.heidihealth.com/compliance/gdpr
- group: auth
  title: ''
  type: Compliance
  url: https://www.heidihealth.com/compliance/uk
- group: auth
  title: ''
  type: Compliance
  url: https://www.heidihealth.com/compliance/canada
- group: auth
  title: ''
  type: Compliance
  url: https://www.heidihealth.com/compliance/au-nz
- group: other
  title: ''
  type: Safety
  url: https://www.heidihealth.com/safety
- group: other
  title: ''
  type: Company
  url: https://www.heidihealth.com/company
- group: other
  title: ''
  type: Customers
  url: https://www.heidihealth.com/customer-stories
- group: company
  title: ''
  type: Press
  url: https://www.heidihealth.com/media
- group: company
  title: ''
  type: Careers
  url: https://www.heidihealth.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.heidihealth.com/contact
- group: operate
  title: ''
  type: Contact
  url: https://www.heidihealth.com/contact-sales
- group: company
  title: ''
  type: Partners
  url: https://www.heidihealth.com/partners
- group: build
  title: ''
  type: Integrations
  url: https://www.heidihealth.com/integrations
- group: other
  title: ''
  type: Downloads
  url: https://www.heidihealth.com/downloads
- group: other
  title: ''
  type: SystemRequirements
  url: https://www.heidihealth.com/system-requirements
- group: other
  title: ''
  type: Templates
  url: https://www.heidihealth.com/template-community
- group: other
  title: ''
  type: ROICalculator
  url: https://www.heidihealth.com/roi-calculator
- group: commercial
  href: https://artifacts.apis.io/heidi-health/plans/heidi-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heidi-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heidi-health/rate-limits/heidi-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heidi-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heidi-health/finops/heidi-health-finops.yml
  title: ''
  type: FinOps
  url: finops/heidi-health-finops.yml
- group: design
  href: https://artifacts.apis.io/heidi-health/json-ld/heidi-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heidi-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/heidi-health/vocabulary/heidi-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heidi-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heidi-health/rules/heidi-health-rules.yml
  title: ''
  type: SpectralRules
  url: rules/heidi-health-rules.yml
- group: other
  href: https://artifacts.apis.io/heidi-health/privacy/heidi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heidi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heidi-health/compliance/heidi-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/heidi-health-compliance.yml
created: '2026-05-24'
description: 'Heidi Health is a Melbourne, Australia-founded AI care partner for clinicians, founded in 2019 by Dr. Tom Kelly (CEO), Waleed Mussa (CFO), and Yu Liu (CTO). The product began as an ambient AI medical scribe and now spans four capability surfaces: Scribe (real-time clinical documentation from audio), Evidence (clinical decision support and literature lookup with citations), Remote (a 21-gram wearable microphone with on-device encryption for offline ambient capture), and Comms (clinical communications). The platform is used by more than one million clinicians across 50+ countries spanning family medicine, specialists, nursing, mental health, allied health, dentistry, veterinary medicine, and trainees, and claims to have returned over 18 million hours of clinician time to date. Heidi exposes a public Heidi API and embeddable Heidi Widget that EHR vendors, telehealth platforms, and partners use to embed ambient documentation into their own workflows; documented integrations include
  Epic (Hyperspace/Hyperdrive/Haiku), Oracle Cerner (PowerChart/FirstNet), Athenahealth, eClinicalWorks (via Vim), Best Practice, Medical Director, Gentu, Cliniko, Halaxy, MediRecords, and many others. Heidi holds SOC 2, ISO 27001, ISO 42001, HIPAA, GDPR, APP, PIPEDA, NHS, Cyber Essentials+, UKCA, and Swiss FDPA attestations, has raised approximately $80M across Seed, Series A (Blackbird), and a $65M Series B led by Point72 Private Investments with Blackbird, Headline, and Latitude, and recently announced a strategic partnership with R1 RCM to embed Heidi into US revenue cycle management workflows.'
examples:
- key_count: 5
  name: Heidi Health Create Session Example
  slug: heidi-health-create-session-example
- key_count: 5
  name: Heidi Health Generate Consult Note Example
  slug: heidi-health-generate-consult-note-example
- key_count: 5
  name: Heidi Health Get Clinical Codes Example
  slug: heidi-health-get-clinical-codes-example
- key_count: 5
  name: Heidi Health Get Jwt Example
  slug: heidi-health-get-jwt-example
features:
- Heidi Scribe — ambient AI medical scribe generating real-time consult notes from clinical audio
- Heidi Evidence — clinical decision-support and literature lookup with transparent citations and CPD/CME tracking
- Heidi Remote — 21-gram wearable microphone with offline capture and on-device encryption
- Heidi Comms — clinical communications module
- Heidi API — public REST API at registrar.api.heidihealth.com for sessions, transcription, consult notes, documents, coding, Ask Heidi
- Heidi Widget — embeddable JavaScript widget for any web-based EHR
- Custom JSON templates for organisation-specific consult-note structures
- Multilingual transcription and output across 50+ countries
- Voice-style controls (Goldilocks, Detailed, Brief, Super-Detailed, My Voice)
- Clinical coding generation in ICD-10, ICD-10-CM, ICD-9, ICD-9-CM, SNOMED, SNOMED-CT, OPCS-410, ACHI-13, CPT-2025
- Streamed generation responses for incremental UI rendering
- Patient profiles linking many sessions to a single patient for longitudinal context
- Context attachments (PDF, JPG, PNG, DOCX, DOC) per session
- EHR integrations spanning Epic, Cerner, Athenahealth, eClinicalWorks (via Vim), Best Practice, Medical Director, Gentu, Cliniko, Halaxy, MediRecords, and 15+ others
- Free plan with unlimited transcription and standard templates
- Evidence Plus, Clinician, and Enterprise paid tiers with 14-day trials
- Enterprise features including SSO, centralised billing, custom hosting, dedicated CSM
- SOC 2, ISO 27001, ISO 42001, HIPAA, GDPR, APP, PIPEDA, NHS, Cyber Essentials+, UKCA, Swiss FDPA compliance
- No clinician data used for AI model training
- R1 RCM strategic partnership for US revenue cycle management
finops:
- has_sources: true
  method: generated
  name: Heidi Health Finops
  primary_unit: ''
  service_category: ''
  slug: heidi-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heidi-health.png
json_schemas:
- name: HeidiClinicalCode
  property_count: 7
  slug: heidi-health-clinical-code
- name: HeidiConsultNote
  property_count: 9
  slug: heidi-health-consult-note
- name: HeidiDocument
  property_count: 10
  slug: heidi-health-document
- name: HeidiPatientProfile
  property_count: 9
  slug: heidi-health-patient-profile
- name: HeidiSession
  property_count: 16
  slug: heidi-health-session
- name: HeidiTranscript
  property_count: 5
  slug: heidi-health-transcript
json_structures:
- name: Heidi Health Session Structure
  property_count: 0
  slug: heidi-health-session-structure
jsonld:
- class_count: 43
  name: Heidi Health Context
  property_count: 0
  slug: heidi-health-context
layout: provider
modified: '2026-05-24'
name: Heidi Health
nav: Providers
network: true
overview: 'Heidi Health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Ask Heidi API, Authentication API, Clinical Coding API, and 9 more. Tagged areas include Healthcare, Health Tech, AI Medical Scribe, Ambient AI, and Clinical Documentation.


  The Heidi Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Heidi Health''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, changelog, and 57 more developer resources.'
plans:
- name: Heidi Health Plans Pricing
  plan_count: 4
  slug: heidi-health-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Heidi Health Rate Limits
  slug: heidi-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Heidi Health — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: heidi-health-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Heidi Health API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: heidi-health-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 12.1
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.37
  coverage:
    artifact_dirs: 42
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 74.4
    developer_ergonomics: 37.8
    discoverability: 76.8
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heidi-health/heidi-health-2026-06-20T182614.png
security:
- kind: authentication
  name: Heidi Health Authentication
  slug: heidi-health-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Heidi Health Domain Security
  slug: heidi-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Heidi Health Vulnerability Disclosure
  slug: heidi-health-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Heidi Health Trust Center
  slug: heidi-health-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: heidi-health-create-and-link-patient-profile
  slug: heidi-health-create-and-link-patient-profile
  url: https://artifacts.apis.io/heidi-health/skills/heidi-health-create-and-link-patient-profile.md
- name: heidi-health-create-consult-note
  slug: heidi-health-create-consult-note
  url: https://artifacts.apis.io/heidi-health/skills/heidi-health-create-consult-note.md
- name: heidi-health-documents-generate-and-list
  slug: heidi-health-documents-generate-and-list
  url: https://artifacts.apis.io/heidi-health/skills/heidi-health-documents-generate-and-list.md
- name: heidi-health-generate-consult-note
  slug: heidi-health-generate-consult-note
  url: https://artifacts.apis.io/heidi-health/skills/heidi-health-generate-consult-note.md
- name: heidi-health-sessions-workflow
  slug: heidi-health-sessions-workflow
  url: https://artifacts.apis.io/heidi-health/skills/heidi-health-sessions-workflow.md
slug: heidi-health
tags:
- Healthcare
- Health Tech
- AI Medical Scribe
- Ambient AI
- Clinical Documentation
- Clinical Decision Support
- Artificial Intelligence
- Speech-to-Text
- Transcription
- EHR Integration
- Electronic Health Records
- Telehealth
- Clinical Coding
- ICD-10
- SNOMED
- HIPAA
- GDPR
- SOC 2
- ISO 27001
- ISO 42001
- Wearables
- Voice
- Audio
- Australia
- Melbourne
website: https://www.heidihealth.com
---
