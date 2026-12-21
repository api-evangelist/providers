---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Suki AI Agentic Access
  operation_count: 51
  slug: suki-ai-agentic-access
  summary_line: 51 operations · 24 acting
api_count: 3
apis:
- description: The Suki Platform REST API and SDKs let healthcare technology partners embed Suki's ambient clinical documentation, dictation, voice command, and form-filling capabilities into EHRs, telehealth platfo
  name: Suki Platform REST API
  slug: suki-platform-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The Ambient Content API from Suki AI — 6 operation(s) for ambient content.
  name: Suki AI Ambient Content API
  slug: suki-ai-ambient-content-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The Ambient Sessions API from Suki AI — 4 operation(s) for ambient sessions.
  name: Suki AI Ambient Sessions API
  slug: suki-ai-ambient-sessions-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The Authentication API from Suki AI — 3 operation(s) for authentication.
  name: Suki AI Authentication API
  slug: suki-ai-authentication-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The Form Filling Content API from Suki AI — 1 operation(s) for form filling content.
  name: Suki AI Form Filling Content API
  slug: suki-ai-form-filling-content-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The Form Filling Sessions API from Suki AI — 4 operation(s) for form filling sessions.
  name: Suki AI Form Filling Sessions API
  slug: suki-ai-form-filling-sessions-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The Info API from Suki AI — 5 operation(s) for info.
  name: Suki AI Info API
  slug: suki-ai-info-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The Notifications API from Suki AI — 1 operation(s) for notifications.
  name: Suki AI Notifications API
  slug: suki-ai-notifications-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: The User Preferences API from Suki AI — 1 operation(s) for user preferences.
  name: Suki AI User Preferences API
  slug: suki-ai-user-preferences-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: Provider Personalization
  name: Suki AI Preferences API
  slug: suki-ai-preferences-api
- baseURL: https://developer.suki.ai
  baseurl_source: declared
  description: Suki Hosted Form Templates
  name: Suki AI Templates API
  slug: suki-ai-templates-api
- baseURL: https://sdp.suki-stage.com/api/v1
  baseurl_source: declared
  description: Generated Note And Transcript Retrieval
  name: Suki AI Content API
  slug: suki-ai-content-api
- baseURL: https://sdp.suki-stage.com/api/v1
  baseurl_source: declared
  description: Note And Section Feedback
  name: Suki AI Feedback API
  slug: suki-ai-feedback-api
- baseURL: https://sdp.suki-stage.com/api/v1
  baseurl_source: declared
  description: Ambient Session Lifecycle
  name: Suki AI Sessions API
  slug: suki-ai-sessions-api
artifact_total: 81
asyncapis:
- description: AsyncAPI description for the three WebSocket audio-streaming channels exposed by the Suki Speech Service (Suki for Partners). Each REST session-create call (Ambient, Dictation, Form Filling) returns a
  name: Suki Speech Service Streaming API
  slug: suki-ai-asyncapi
collections:
- collection_type: open
  name: Suki Ambient API
  slug: open-suki-ai-ambient-api
- collection_type: open
  name: Suki Platform Ambient Content API
  slug: open-suki-ai-ambient-content-api
- collection_type: open
  name: Suki Platform Ambient Content Ambient Sessions API
  slug: open-suki-ai-ambient-sessions-api
- collection_type: open
  name: Suki Ambient Auth API
  slug: open-suki-ai-auth-api
- collection_type: open
  name: Suki Platform Ambient Content Authentication API
  slug: open-suki-ai-authentication-api
- collection_type: open
  name: Suki Ambient Auth Content API
  slug: open-suki-ai-content-api
- collection_type: open
  name: Suki Ambient Auth Dictation API
  slug: open-suki-ai-dictation-api
- collection_type: open
  name: Suki Platform Ambient Content Feedback API
  slug: open-suki-ai-feedback-api
- collection_type: open
  name: Suki Form Filling API
  slug: open-suki-ai-form-filling-api
- collection_type: open
  name: Suki Platform Ambient Content Form Filling Content API
  slug: open-suki-ai-form-filling-content-api
- collection_type: open
  name: Suki Platform Ambient Content Form Filling Sessions API
  slug: open-suki-ai-form-filling-sessions-api
- collection_type: open
  name: Suki Platform Ambient Content Info API
  slug: open-suki-ai-info-api
- collection_type: open
  name: Suki Ambient Auth MedicationOrders API
  slug: open-suki-ai-medicationorders-api
- collection_type: open
  name: Suki Platform Ambient Content Notifications API
  slug: open-suki-ai-notifications-api
- collection_type: open
  name: Suki Ambient Auth Preferences API
  slug: open-suki-ai-preferences-api
- collection_type: open
  name: Suki Ambient Auth Sessions API
  slug: open-suki-ai-sessions-api
- collection_type: open
  name: Suki Ambient Auth Templates API
  slug: open-suki-ai-templates-api
- collection_type: open
  name: Suki Platform Ambient Content User Preferences API
  slug: open-suki-ai-user-preferences-api
- collection_type: open
  name: Suki Platform API
  slug: open-suki-ai
common:
- group: design
  href: https://artifacts.apis.io/suki-ai/rules/suki-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/suki-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/suki-ai/rules/suki-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/suki-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/suki-ai/rules/suki-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/suki-ai-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/suki-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/suki-ai/asyncapi/suki-ai-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/suki-ai-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/suki-ai/data-model/suki-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suki-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/suki-ai/errors/suki-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suki-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suki-ai/conformance/suki-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suki-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suki-ai/mcp/suki-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/suki-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/suki-ai/well-known/suki-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suki-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/suki-ai/well-known/suki-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suki-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/suki-ai/hosts/suki-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suki-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/suki-ai/vendors/suki-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suki-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.suki.ai/
- group: other
  href: https://artifacts.apis.io/suki-ai/capabilities/suki-ai-capability-edges.yml
  title: Suki AI Business Capability Map
  type: CapabilityMap
  url: capabilities/suki-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/suki-ai/agentic-access/suki-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suki-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/suki-ai/security/suki-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suki-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/suki-ai/authentication/suki-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suki-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.suki.ai/
- group: company
  title: ''
  type: PartnersPlatform
  url: https://www.suki.ai/suki-platform/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.suki.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.suki.ai/documentation/overview
- group: other
  title: ''
  type: Technology
  url: https://www.suki.ai/technology/
- group: company
  title: ''
  type: Blog
  url: https://www.suki.ai/blog/
- group: company
  title: ''
  type: Press
  url: https://www.suki.ai/press-releases/
- group: company
  title: ''
  type: Careers
  url: https://www.suki.ai/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.suki.ai/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/suki-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sukiAI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.suki.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.suki.ai/privacy-policy/
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: Adoption
  url: ''
- group: company
  title: ''
  type: About
  url: https://www.suki.ai/about/
- group: build
  title: ''
  type: Clinicians
  url: https://www.suki.ai/clinicians/
- group: company
  title: ''
  type: Partners
  url: https://www.suki.ai/partners/
- group: build
  title: ''
  type: EHRIntegrations
  url: https://www.suki.ai/ehr-integrations/
- group: other
  title: ''
  type: Epic
  url: https://www.suki.ai/epic/
- group: other
  title: ''
  type: athenahealth
  url: https://www.suki.ai/athena/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.suki.ai/api-reference/overview
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.suki.ai/updates/release-notes
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.suki.ai/llms.txt
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.suki.ai
- group: start
  title: ''
  type: TrustPortal
  url: https://trust.suki.ai
- group: operate
  title: ''
  type: PressReleases
  url: https://www.suki.ai/press-media/
- group: other
  title: ''
  type: Download
  url: https://www.suki.ai/download/
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/suki/id1425102117
- group: commercial
  href: https://artifacts.apis.io/suki-ai/plans/suki-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suki-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/suki-ai/rate-limits/suki-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/suki-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/suki-ai/finops/suki-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/suki-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/suki-ai/json-ld/suki-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suki-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/suki-ai/vocabulary/suki-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suki-ai-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/suki-ai/terms/suki-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suki-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suki-ai/privacy/suki-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suki-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suki-ai/eligibility/suki-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suki-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/suki-ai/ai-preferences/suki-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/suki-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/suki-ai/data-license/suki-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/suki-ai-data-license.yml
created: '2026-05-23'
description: Suki AI provides voice-enabled, ambient clinical intelligence used by clinicians to generate clinical notes, dictate, and complete documentation tasks across more than 400 health systems. Suki for Partners is a developer platform offering REST APIs and SDKs (Web SDK, Headless Web SDK, Mobile SDK for iOS, and Dictation SDK) that let healthcare technology companies embed ambient documentation, dictation, voice commands, and form filling into their applications. Partner credentials and access are issued through Suki rather than self-service public sign-up.
examples:
- key_count: 2
  name: Suki AI Ambient Create Session Example
  slug: suki-ai-ambient-create-session-example
features:
- description: Automatic clinical note generation from clinician-patient conversations across 100+ specialties.
  name: Ambient Documentation
- description: Medically tuned, high-accuracy speech recognition that understands clinical language.
  name: Medical Dictation
- description: Natural-language voice interaction to complete tasks inside clinical applications.
  name: Voice Commands
- description: Coding and billing workflow support layered onto documentation.
  name: Assisted Revenue Cycle
- description: Documentation in multiple languages for diverse patient populations.
  name: Multilingual Support
- description: Available across iOS, Android, and desktop.
  name: Cross-Platform Apps
- description: Voice and text-driven form completion via the Suki Platform.
  name: Form Filling
finops:
- has_sources: false
  method: generated
  name: Suki AI Finops
  primary_unit: ''
  service_category: API
  slug: suki-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/suki-ai.png
integrations:
- description: Compatible with the Epic EHR.
  name: Epic
- description: Compatible with Oracle Health (formerly Cerner).
  name: Oracle Health
- description: Integrated into athenaOne via Suki Platform SDK and APIs.
  name: athenahealth
- description: Compatible with MEDITECH EHRs.
  name: MEDITECH
- description: Partner that has signed on to use Suki Platform to AI-enable its solution.
  name: MEDENT
- description: Partner that has signed on to use Suki Platform to AI-enable its solution.
  name: Azalea Health
json_schemas:
- name: AmbientFeedback
  property_count: 4
  slug: suki-ai-ambient-feedback
- name: AmbientSessionCreate
  property_count: 7
  slug: suki-ai-ambient-session-create
- name: Suki Ambient Session
  property_count: 12
  slug: suki-ai-ambient-session
- name: Suki Clinical Note
  property_count: 7
  slug: suki-ai-clinical-note
- name: FormFillingContext
  property_count: 2
  slug: suki-ai-form-filling-context
- name: FormFillingFeedback
  property_count: 4
  slug: suki-ai-form-filling-feedback
- name: FormFillingSession
  property_count: 5
  slug: suki-ai-form-filling-session
- name: FormStructuredData
  property_count: 3
  slug: suki-ai-form-structured-data
- name: Suki Form Template
  property_count: 5
  slug: suki-ai-form-template
- name: RecordingUrl
  property_count: 3
  slug: suki-ai-recording-url
- name: SessionContext
  property_count: 3
  slug: suki-ai-session-context
- name: SessionStatus
  property_count: 4
  slug: suki-ai-session-status
- name: StructuredClinicalData
  property_count: 3
  slug: suki-ai-structured-clinical-data
- name: Transcript
  property_count: 2
  slug: suki-ai-transcript
- name: UserPreferences
  property_count: 4
  slug: suki-ai-user-preferences
jsonld:
- class_count: 26
  name: Suki Ai Context
  property_count: 7
  slug: suki-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.suki.ai over HTTP; 3 tools listed.
  name: Suki AI MCP Server
  slug: suki-ai
modified: '2026-08-08'
name: Suki AI
nav: Providers
network: true
overview: 'Suki AI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Ambient Content API, Ambient Sessions API, Authentication API, and 11 more. Tagged areas include Healthcare, Ambient AI, Clinical Documentation, Voice AI, and Speech Recognition.


  The Suki AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Suki AI''s developer surface includes authentication, documentation, engineering blog, API reference, release notes, and 50 more developer resources.'
plans:
- name: Suki AI Plans Pricing
  plan_count: 1
  slug: suki-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Suki AI Rate Limits
  slug: suki-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Suki AI — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: suki-ai-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Suki AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: suki-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Suki AI API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: suki-ai-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 12.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.98
  coverage:
    artifact_dirs: 41
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 66.4
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 28.6
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/suki-ai/suki-ai-2026-06-20T194641.png
security:
- kind: authentication
  name: Suki AI Authentication
  slug: suki-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Suki AI Domain Security
  slug: suki-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: suki-ai-ambient-session-workflow
  slug: suki-ai-ambient-session-workflow
- name: suki-ai-form-filling-workflow
  slug: suki-ai-form-filling-workflow
- name: suki-ai-submit-feedback
  slug: suki-ai-submit-feedback
slug: suki-ai
tags:
- Healthcare
- Ambient AI
- Clinical Documentation
- Voice AI
- Speech Recognition
- EHR Integration
- SDK
- Dictation
- Real-Time
use_cases:
- description: Clinical notes generated during patient visits without interrupting the encounter.
  name: Ambient Note Generation
- description: Sync of structured notes and orders into major EHRs.
  name: EHR Documentation
- description: Embedded documentation for telehealth and virtual care providers.
  name: Telehealth Documentation
- description: Coding and billing support at the point of conversation.
  name: Revenue Cycle Workflows
website: https://www.suki.ai/
---
