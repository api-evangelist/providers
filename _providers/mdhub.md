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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: mdhub Agentic Access
  operation_count: 84
  slug: mdhub-agentic-access
  summary_line: 84 operations · 34 acting
api_count: 1
apis:
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Booked, pending, or cancelled appointments.
  name: mdhub Appointment API
  slug: mdhub-appointment-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: The Calls API from mdhub, for calls.
  name: mdhub Calls API
  slug: mdhub-calls-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Charges for the services a clinic has billed, with the payments posted against each one. Charges are read-only through this API. Patient and coverage details, when available, are included as `containe
  name: mdhub Charge Item API
  slug: mdhub-chargeitem-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Diagnoses and problems (ICD-10) recorded for a patient.
  name: mdhub Condition API
  slug: mdhub-condition-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: FHIR capability statement describing supported resources and interactions.
  name: mdhub Conformance API
  slug: mdhub-conformance-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: HIPAA and treatment consents recorded for a patient.
  name: mdhub Consent API
  slug: mdhub-consent-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Insurance or payor coverage on file for a patient.
  name: mdhub Coverage API
  slug: mdhub-coverage-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Behavioral-health-specific eligibility and benefits verification, including session limits and TMS/IOP authorization.
  name: mdhub Eligibility API
  slug: mdhub-eligibility-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Visits. An `Encounter` has the same id as the `Appointment` it comes from, and `appointment` points back to it. Every appointment of the clinic is a visit, whether it is still to come, finished, cance
  name: mdhub Encounter API
  slug: mdhub-encounter-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Clinic locations and the organizations that operate them.
  name: mdhub Location API
  slug: mdhub-location-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Medications a patient is taking or has been prescribed.
  name: mdhub Medication API
  slug: mdhub-medication-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Measurement-based care results and other structured observations.
  name: mdhub Observation API
  slug: mdhub-observation-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Demographics and administrative information about a patient receiving care.
  name: mdhub Patient API
  slug: mdhub-patient-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: The Patients API from mdhub, for patients.
  name: mdhub Patients API
  slug: mdhub-patients-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Providers (psychiatrists, NPs, PAs, therapists) and their roles.
  name: mdhub Practitioner API
  slug: mdhub-practitioner-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Intake forms, screeners, and their submitted responses.
  name: mdhub Questionnaire API
  slug: mdhub-questionnaire-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: The Questionnaires API from mdhub, for questionnaires.
  name: mdhub Questionnaires API
  slug: mdhub-questionnaires-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: A person related to the patient, such as an emergency or related contact.
  name: mdhub Related Person API
  slug: mdhub-relatedperson-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Provider and resource schedules that appointment slots belong to.
  name: mdhub Schedule API
  slug: mdhub-schedule-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Referrals and prior-authorization requests, including TMS and IOP.
  name: mdhub Service Request API
  slug: mdhub-servicerequest-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: The Sessions API from mdhub, for sessions.
  name: mdhub Sessions API
  slug: mdhub-sessions-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Bookable time slots used for patient self-scheduling and provider matching.
  name: mdhub Slot API
  slug: mdhub-slot-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Event notifications delivered via webhooks (rest-hook channel).
  name: mdhub Subscription API
  slug: mdhub-subscription-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Allergies and intolerances recorded for a patient.
  name: mdhub Allergy Intolerance API
  slug: mdhub-allergy-intolerance-api
- baseURL: https://api.mdhub.ai/v1
  baseurl_source: declared
  description: Clinical notes written for a patient's sessions, one `DocumentReference` per note. Transcripts and audio recordings are never returned. Only sessions that have a note are listed. A session without any
  name: mdhub Document Reference API
  slug: mdhub-document-reference-api
artifact_total: 45
common:
- group: agent
  href: https://artifacts.apis.io/mdhub/agentic-access/mdhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mdhub-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mdhub/rate-limits/mdhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mdhub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mdhub/plans/mdhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mdhub-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mdhub/rules/mdhub-rules.yml
  title: ''
  type: Spectral
  url: rules/mdhub-rules.yml
- group: design
  href: https://artifacts.apis.io/mdhub/json-ld/mdhub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mdhub-context.jsonld
- group: design
  href: https://artifacts.apis.io/mdhub/vocabulary/mdhub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mdhub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mdhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mdhub/data-model/mdhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mdhub-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mdhub/changelog/mdhub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mdhub-changelog.yml
- group: design
  href: https://artifacts.apis.io/mdhub/conventions/mdhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mdhub-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mdhub.ai/security
- group: operate
  href: https://artifacts.apis.io/mdhub/lifecycle/mdhub-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mdhub-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mdhub.statuspage.io/
- group: design
  href: https://artifacts.apis.io/mdhub/lifecycle/mdhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mdhub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mdhub/errors/mdhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mdhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mdhub/conformance/mdhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mdhub-conformance.yml
- group: other
  href: https://artifacts.apis.io/mdhub/overlays/mdhub-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mdhub-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mdhub/hosts/mdhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mdhub-hosts.yml
- group: build
  href: https://artifacts.apis.io/mdhub/integrations/mdhub-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mdhub-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mdhub/vendors/mdhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mdhub-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mdhub/scopes/mdhub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mdhub-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mdhub/authentication/mdhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mdhub-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mdhub.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mdhub.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mdhub.ai/reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mdhub.ai/guides.html#getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.mdhub.ai/guides.html#authentication
- group: company
  title: ''
  type: Blog
  url: https://www.mdhub.ai/blog-posts
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mdhub.ai/updates
- group: operate
  title: ''
  type: Support
  url: https://www.mdhub.ai/contact
- group: company
  title: ''
  type: About
  url: https://www.mdhub.ai/about
- group: auth
  title: ''
  type: Security
  url: https://www.mdhub.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mdhub.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mdhub.ai/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.mdhub.ai/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mdhub-ai
- group: company
  title: ''
  type: Careers
  url: https://www.ycombinator.com/companies/mdhub/jobs
- group: auth
  href: https://artifacts.apis.io/mdhub/security/mdhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mdhub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mdhub/security/mdhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mdhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mdhub/security/mdhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdhub-domain-security.yml
created: '2026-12-09'
description: mdhub is an AI operating system for behavioral health clinics, founded in 2023 in San Francisco and backed by Y Combinator (S24). It combines AI workers -- Sarah (admissions coordinator), Emma (clinical assistant) and Eric (billing specialist) -- with an AI-powered EHR, healthcare CRM and revenue cycle management built for mental health practices. Its developer API lets integrators record sessions, retrieve generated clinical notes, sync patients over FHIR R4 and push structured data back into an EHR, authenticated with API keys or OAuth 2.0 for FHIR endpoints.
image: https://cdn.prod.website-files.com/698f96f909723bf8dd5a085e/69a8d6ff2687163eca545e13_mdhub_logo.png
json_schemas:
- name: FHIR_ChargeItem
  property_count: 15
  slug: mdhub-fhir-charge-item
- name: FHIR_DocumentReference
  property_count: 10
  slug: mdhub-fhir-document-reference
- name: FHIR_Encounter
  property_count: 12
  slug: mdhub-fhir-encounter
- name: FHIR_MedicationStatement
  property_count: 10
  slug: mdhub-fhir-medication-statement
- name: SubmitMdhubQuestionnaireRequest
  property_count: 5
  slug: mdhub-submit-mdhub-questionnaire-request
- name: UpdatePatientRequest
  property_count: 16
  slug: mdhub-update-patient-request
jsonld:
- class_count: 62
  name: Mdhub Context
  property_count: 166
  slug: mdhub-context
layout: provider
modified: '2026-12-09'
name: mdhub
nav: Providers
network: true
overview: 'mdhub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Appointment API, Calls API, Charge Item API, and 22 more. Tagged areas include Company, Healthcare, Behavioral Health, Mental Health, and Electronic Health Records.


  The mdhub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mdhub''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 33 more developer resources.'
plans:
- name: mdhub Plans Pricing
  plan_count: 6
  slug: mdhub-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: mdhub Rate Limits
  slug: mdhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: mdhub API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 10
  slug: mdhub-rules
scopes:
- name: mdhub Scopes
  scope_count: 43
  slug: mdhub-scopes
  summary_line: 43 scopes · clientCredentials
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.59
      facet: regulatory
      mean: 12.1
      score: 56.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.62
  coverage:
    artifact_dirs: 27
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 56.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: mdhub Authentication
  slug: mdhub-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: mdhub Domain Security
  slug: mdhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: mdhub Vulnerability Disclosure
  slug: mdhub-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: mdhub Trust Center
  slug: mdhub-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 4
skills:
- name: book-an-appointment
  slug: mdhub-book-an-appointment
  url: https://artifacts.apis.io/mdhub/skills/mdhub-book-an-appointment.md
- name: check-eligibility
  slug: mdhub-check-eligibility
  url: https://artifacts.apis.io/mdhub/skills/mdhub-check-eligibility.md
- name: pull-session-transcript-and-notes
  slug: mdhub-pull-session-transcript-and-notes
  url: https://artifacts.apis.io/mdhub/skills/mdhub-pull-session-transcript-and-notes.md
- name: sync-a-patient
  slug: mdhub-sync-a-patient
  url: https://artifacts.apis.io/mdhub/skills/mdhub-sync-a-patient.md
slug: mdhub
tags:
- Company
- Healthcare
- Behavioral Health
- Mental Health
- Electronic Health Records
- Artificial Intelligence
- FHIR
- Revenue Cycle Management
- Clinical Documentation
website: https://www.mdhub.ai/
---
