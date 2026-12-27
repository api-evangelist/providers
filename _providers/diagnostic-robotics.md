---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 33.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://sandbox.precision-population-health.diagnosticrobotics.com
  baseurl_source: declared
  description: The API Auth API from Diagnostic Robotics — 1 operation(s) for api auth.
  name: Diagnostic Robotics API Auth API
  phrasing_intents:
  - id: login_for_access_token_api_oauth_token_post
    intent: Get an OAuth access token
    question: How do I get an access token for the Diagnostic Robotics API?
  phrasing_ops: 1
  slug: diagnostic-robotics-api-auth-api
- baseURL: https://sandbox.precision-population-health.diagnosticrobotics.com
  baseurl_source: declared
  description: The Dataset Upload API API from Diagnostic Robotics — 1 operation(s) for dataset upload api.
  name: Diagnostic Robotics Dataset Upload API
  phrasing_intents:
  - id: upload_api_v1_dataset__dataset_type__upload_post
    intent: Upload a dataset file
    question: How do I upload a dataset file for a given dataset type?
  phrasing_ops: 1
  slug: diagnostic-robotics-dataset-upload-api-api
- baseURL: https://env-name.diagnosticrobotics.com/api/search
  baseurl_source: contract
  description: Global
  name: Diagnostic Robotics Default API
  phrasing_intents:
  - id: get_symptom_search_autocomplete_resource
    intent: Autocomplete a symptom search term
    question: How do I suggest symptoms as a patient types a search term?
  phrasing_ops: 1
  slug: diagnostic-robotics-default-api
- baseURL: https://sandbox.precision-population-health.diagnosticrobotics.com
  baseurl_source: declared
  description: The Patient Profile API from Diagnostic Robotics — 1 operation(s) for patient profile.
  name: Diagnostic Robotics Patient Profile API
  phrasing_intents:
  - id: get_patient_profile_api_v2_PatientProfile__patientId__get
    intent: Get a patient profile
    question: What does a patient's profile contain?
  phrasing_ops: 1
  slug: diagnostic-robotics-patient-profile-api
- baseURL: https://env-name.diagnosticrobotics.com/api/pq
  baseurl_source: contract
  description: Patients resource
  name: Diagnostic Robotics Patients v2 API
  phrasing_intents:
  - id: post_patient_list_resource
    intent: Create a patient
    question: How do I add a new patient to the system with their age and sex?
  - id: get_get_patient_resource
    intent: Get a patient's demographic data
    question: What age and sex does the system hold for a patient?
  - id: post_create_visit_to_patient_resource
    intent: Start a new visit for a patient
    question: How do I start a new visit for a patient?
  - id: get_create_visit_to_patient_resource
    intent: List a patient's active visits
    question: Which visits are still open for a patient?
  phrasing_ops: 4
  slug: diagnostic-robotics-patients-v2-api
- baseURL: https://env-name.diagnosticrobotics.com/api/pq
  baseurl_source: contract
  description: Questions resource
  name: Diagnostic Robotics Questions v2 API
  phrasing_intents:
  - id: get_questions_first_unanswered_resource
    intent: Get the next unanswered question for a visit
    question: What is the next question a patient should answer in a visit?
  - id: get_question_by_seed_resource
    intent: Get a question by its seed
    question: How do I fetch a question's details when I know its seed?
  - id: post_question_response_resource
    intent: Answer a question in a visit
    question: How do I record a patient's answer to a question in a visit?
  phrasing_ops: 3
  slug: diagnostic-robotics-questions-v2-api
- baseURL: https://sandbox.precision-population-health.diagnosticrobotics.com
  baseurl_source: declared
  description: The Risk Adjustment Profile API from Diagnostic Robotics — 2 operation(s) for risk adjustment profile.
  name: Diagnostic Robotics Risk Adjustment Profile API
  phrasing_intents:
  - id: update_diagnoses_api_v2_RiskAdjustmentProfile__patientId__diagnoses_patch
    intent: Update a patient's diagnoses
    question: How do I add or change a patient's ICD-10 diagnoses?
  - id: get_patient_raf_gaps_data_by_patient_id_api_v2_RiskAdjustmentProfile__patientId__get
    intent: Get a patient's RAF risk adjustment profile
    question: What risk adjustment gaps does a patient have?
  phrasing_ops: 2
  slug: diagnostic-robotics-risk-adjustment-profile-api
- baseURL: https://sandbox.precision-population-health.diagnosticrobotics.com
  baseurl_source: declared
  description: The Risk List API API from Diagnostic Robotics — 3 operation(s) for risk list api.
  name: Diagnostic Robotics Risk List API
  phrasing_intents:
  - id: search_risk_lists_api_v2_RiskList_get
    intent: Search risk lists
    question: Which risk lists are available for a product or population?
  - id: get_risk_list_api_v2_RiskList__id__get
    intent: Get a risk list
    question: What does a particular risk list contain?
  - id: export_risk_list_api_v2_RiskList__id___export_get
    intent: Export a risk list
    question: Can I download a risk list as a file?
  phrasing_ops: 3
  slug: diagnostic-robotics-risk-list-api-api
- baseURL: https://sandbox.precision-population-health.diagnosticrobotics.com
  baseurl_source: declared
  description: The Risk Profile API from Diagnostic Robotics — 3 operation(s) for risk profile.
  name: Diagnostic Robotics Risk Profile API
  phrasing_intents:
  - id: get_risk_profile_api_v2_RiskProfile__patientId__get
    intent: Get a patient's risk profile
    question: What risk profile does a patient have?
  - id: update_next_step_api_v2_RiskProfile__patientId__NextStep__nextStepId___update_post
    intent: Update a patient's next step
    question: How do I mark a patient's next step as done?
  - id: ignore_next_step_api_v2_RiskProfile__patientId__NextStep__nextStepId___ignore_post
    intent: Ignore a patient's next step
    question: Can I skip a patient's next step for a number of days?
  phrasing_ops: 3
  slug: diagnostic-robotics-risk-profile-api
- baseURL: https://env-name.diagnosticrobotics.com/api/search
  baseurl_source: contract
  description: The Visits API from Diagnostic Robotics — 1 operation(s) for visits.
  name: Diagnostic Robotics Visits API
  phrasing_intents:
  - id: get_symptom_search_resource
    intent: Search symptoms for a visit
    question: How do I find symptoms that match a patient's complaint?
  phrasing_ops: 1
  slug: diagnostic-robotics-visits-api
- baseURL: https://env-name.diagnosticrobotics.com/api/pq
  baseurl_source: contract
  description: Patient visits resource
  name: Diagnostic Robotics Visits v2 API
  phrasing_intents:
  - id: get_get_visit_by_id_resource
    intent: Get a patient visit
    question: What questions has a patient answered so far in a visit?
  - id: patch_get_visit_by_id_resource
    intent: Update a patient visit
    question: Can I update a visit's status or notes?
  - id: post_finished_resource
    intent: Finalize a patient visit
    question: How do I mark a patient visit as finished?
  - id: get_medical_summary_resource
    intent: Get a visit's medical summary
    question: What is the medical summary for a visit?
  - id: get_visit_outcomes_resource
    intent: Get predicted outcomes of a visit
    question: What does the questionnaire predict for a patient's condition?
  - id: post_symptoms_resource
    intent: Add a symptom to a visit
    question: Can I add a symptom to a patient's visit?
  phrasing_ops: 6
  slug: diagnostic-robotics-visits-v2-api
- baseURL: https://sandbox.precision-population-health.diagnosticrobotics.com
  baseurl_source: declared
  description: The Widgets API API from Diagnostic Robotics — 4 operation(s) for widgets api.
  name: Diagnostic Robotics Widgets API
  phrasing_intents:
  - id: get_risk_list_widget_api_v2_RiskList__id___widget_get
    intent: Get a risk list widget
    question: How do I get the widget for a risk list?
  - id: get_risk_profile_widget_api_v2_RiskProfile__patientId___widget_get
    intent: Get a patient's risk profile widget
    question: How do I get the risk profile widget for a patient?
  - id: get_patient_profile_widget_api_v2_PatientProfile__patientId___widget_get
    intent: Get a patient profile widget
    question: How do I get the patient profile widget?
  - id: get_patient_risk_adjustment_profile_widget_api_v2_RiskAdjustmentProfile__patientId___widget_get
    intent: Get a patient risk adjustment widget
    question: How do I get the risk adjustment profile widget for a patient?
  phrasing_ops: 4
  slug: diagnostic-robotics-widgets-api-api
artifact_total: 29
collections:
- collection_type: open
  name: Diagnostic Robotics API
  slug: open-diagnostic-robotics-patient-questionnaire
- collection_type: open
  name: Diagnostic Robotics API
  slug: open-diagnostic-robotics-precision-population-health
- collection_type: open
  name: Search Service
  slug: open-diagnostic-robotics-symptom-search
common:
- group: other
  href: https://artifacts.apis.io/diagnostic-robotics/capabilities/diagnostic-robotics-capability-edges.yml
  title: Diagnostic Robotics Business Capability Map
  type: CapabilityMap
  url: capabilities/diagnostic-robotics-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/diagnostic-robotics/overlays/diagnostic-robotics-precision-population-health-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/diagnostic-robotics-precision-population-health-overlay.yaml
- group: other
  href: https://artifacts.apis.io/diagnostic-robotics/overlays/diagnostic-robotics-patient-questionnaire-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/diagnostic-robotics-patient-questionnaire-overlay.yaml
- group: other
  href: https://artifacts.apis.io/diagnostic-robotics/overlays/diagnostic-robotics-symptom-search-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/diagnostic-robotics-symptom-search-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://diagnosticrobotics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.diagnosticrobotics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.diagnosticrobotics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.diagnosticrobotics.com/docs/proactive-patient-risk-feed-api/usgko1x40nf1c-diagnostic-robotics-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.diagnosticrobotics.com/docs/proactive-patient-risk-feed-api/3y8qknbsqo42r-authentication
- group: operate
  title: ''
  type: Support
  url: https://diagnosticrobotics.com/contact
- group: company
  title: ''
  type: Blog
  url: https://diagnosticrobotics.com/thought-leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Diagnostic-Robotics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diagnosticrobotics.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://diagnosticrobotics.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://diagnosticrobotics.statuspage.io
- group: auth
  href: https://artifacts.apis.io/diagnostic-robotics/security/diagnostic-robotics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/diagnostic-robotics-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://diagnosticrobotics.com/about/trust-center
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diagnostic-robotics/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DiagnosticRobo
- group: auth
  href: https://artifacts.apis.io/diagnostic-robotics/authentication/diagnostic-robotics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diagnostic-robotics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/diagnostic-robotics/scopes/diagnostic-robotics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/diagnostic-robotics-scopes.yml
- group: design
  href: https://artifacts.apis.io/diagnostic-robotics/conventions/diagnostic-robotics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diagnostic-robotics-conventions.yml
- group: design
  href: https://artifacts.apis.io/diagnostic-robotics/errors/diagnostic-robotics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/diagnostic-robotics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/diagnostic-robotics/lifecycle/diagnostic-robotics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diagnostic-robotics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diagnostic-robotics/conformance/diagnostic-robotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diagnostic-robotics-conformance.yml
- group: design
  href: https://artifacts.apis.io/diagnostic-robotics/data-model/diagnostic-robotics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diagnostic-robotics-data-model.yml
- group: design
  href: https://artifacts.apis.io/diagnostic-robotics/components/diagnostic-robotics-components.yml
  title: ''
  type: Components
  url: components/diagnostic-robotics-components.yml
- group: start
  href: https://artifacts.apis.io/diagnostic-robotics/sandbox/diagnostic-robotics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/diagnostic-robotics-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/diagnostic-robotics/security/diagnostic-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diagnostic-robotics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/diagnostic-robotics/plans/diagnostic-robotics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diagnostic-robotics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/diagnostic-robotics/rate-limits/diagnostic-robotics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/diagnostic-robotics-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/diagnostic-robotics/llms/diagnostic-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diagnostic-robotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/diagnostic-robotics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/diagnostic-robotics/terms/diagnostic-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diagnostic-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diagnostic-robotics/privacy/diagnostic-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diagnostic-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/diagnostic-robotics/compliance/diagnostic-robotics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/diagnostic-robotics-compliance.yml
- group: other
  href: https://artifacts.apis.io/diagnostic-robotics/eligibility/diagnostic-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diagnostic-robotics-eligibility.yml
created: '2026-08-12'
description: 'Diagnostic Robotics is a Tel Aviv and Boston based clinical AI company whose platform turns medical claims, EHR and FHIR data into predictive risk stratification, actionable next steps and automated care operations for health plans, providers and care organizations. The company publishes two public developer projects on a Stoplight-hosted documentation portal: a Patient Questionnaire / triage API that walks a patient through symptom search, adaptive questioning and a triage outcome, and a Proactive Patient Risk Feed (Precision Population Health) API that ingests FHIR R4 US Core, CCLF and custom claims datasets and returns ranked risk lists, per-patient risk profiles, HCC/RAF risk-adjustment gaps and embeddable widgets. Access is OAuth 2.0 client-credentials or API key and is provisioned per customer on a dedicated per-client subdomain.'
finops:
- has_sources: true
  method: derived
  name: Diagnostic Robotics Finops
  primary_unit: ''
  service_category: ''
  slug: diagnostic-robotics-finops
  template: true
image: https://storage.googleapis.com/gpt-engineer-file-uploads/fKseK09ayVTXZOhSuXAlVH1splM2/social-images/social-1781800345789-Screenshot_2026-06-18_at_19.32.17.webp
layout: provider
modified: '2026-08-12'
name: Diagnostic Robotics
nav: Providers
network: true
overview: 'Diagnostic Robotics publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Auth API, Dataset Upload API, Default API, and 9 more. Tagged areas include Health, Healthcare, Clinical AI, Population Health, and Risk Adjustment.


  The Diagnostic Robotics catalog on APIs.io includes 1 Spectral governance ruleset.


  Diagnostic Robotics'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 30 more developer resources.'
plans:
- name: Diagnostic Robotics Plans Pricing
  plan_count: 0
  slug: diagnostic-robotics-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Diagnostic Robotics Rate Limits
  slug: diagnostic-robotics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Diagnostic Robotics API Rules
  rule_count: 51
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 11
  slug: diagnostic-robotics-rules
scopes:
- name: Diagnostic Robotics Scopes
  scope_count: 0
  slug: diagnostic-robotics-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 12.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.54
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 47.4
    developer_ergonomics: 64.5
    discoverability: 71.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    conformance: first-party
    contracts:
      callable: 58.3
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/diagnostic-robotics/diagnostic-robotics-2026-08-17T080902.png
security:
- kind: authentication
  name: Diagnostic Robotics Authentication
  slug: diagnostic-robotics-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Diagnostic Robotics Domain Security
  slug: diagnostic-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Diagnostic Robotics Trust Center
  slug: diagnostic-robotics-trust-center
  summary_line: HIPAA, ISO 27001, ISO 27799, SOC 2 Type II
skill_count: 6
skills:
- name: Authenticate against the Diagnostic Robotics Precision Population Health API
  slug: diagnostic-robotics-authenticate
  url: https://artifacts.apis.io/diagnostic-robotics/skills/diagnostic-robotics-authenticate.md
- name: Close HCC / RAF risk-adjustment gaps with Diagnostic Robotics
  slug: diagnostic-robotics-close-risk-adjustment-gaps
  url: https://artifacts.apis.io/diagnostic-robotics/skills/diagnostic-robotics-close-risk-adjustment-gaps.md
- name: Embed a Diagnostic Robotics population-health widget
  slug: diagnostic-robotics-embed-a-widget
  url: https://artifacts.apis.io/diagnostic-robotics/skills/diagnostic-robotics-embed-a-widget.md
- name: Run a Diagnostic Robotics patient triage questionnaire
  slug: diagnostic-robotics-run-a-triage-questionnaire
  url: https://artifacts.apis.io/diagnostic-robotics/skills/diagnostic-robotics-run-a-triage-questionnaire.md
- name: Upload a claims or EHR dataset to Diagnostic Robotics
  slug: diagnostic-robotics-upload-claims-dataset
  url: https://artifacts.apis.io/diagnostic-robotics/skills/diagnostic-robotics-upload-claims-dataset.md
- name: Work a Diagnostic Robotics actionable risk list
  slug: diagnostic-robotics-work-the-risk-list
  url: https://artifacts.apis.io/diagnostic-robotics/skills/diagnostic-robotics-work-the-risk-list.md
slug: diagnostic-robotics
tags:
- Health
- Healthcare
- Clinical AI
- Population Health
- Risk Adjustment
- Predictive Analytics
- triage
- FHIR
- Claims Data
- Care Management
- Payers
- Medical Coding
website: https://diagnosticrobotics.com/
---
