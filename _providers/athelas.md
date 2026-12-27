---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Athelas Agentic Access
  operation_count: 18
  slug: athelas-agentic-access
  summary_line: 18 operations · 11 acting
api_count: 1
apis:
- description: ONC (g)(10)-certified, US Core 6.1.0-compliant FHIR R4B server exposing patient health data from Air to authorized third-party apps. Secured with SMART on FHIR v2 / OAuth2 (AWS Cognito), supporting st
  name: Commure EHR FHIR API
  slug: commure-ehr-fhir-api
- baseURL: https://api.athelas.com/enterprise/v1
  baseurl_source: declared
  description: The Auth API from Athelas — 1 operation(s) for auth.
  name: Athelas Auth API
  phrasing_intents:
  - id: login
    intent: Log in to the Athelas API
    question: How do I get a bearer token to call the Athelas API?
  phrasing_ops: 1
  slug: athelas-auth-api
- baseURL: https://api.athelas.com/enterprise/v1
  baseurl_source: declared
  description: The Patients API from Athelas — 8 operation(s) for patients.
  name: Athelas Patients API
  phrasing_intents:
  - id: create
    intent: Create a RPM patient
    question: How do I enroll a patient in remote RPM with the right devices?
  - id: edit
    intent: Update a RPM patient's details
    question: Can I change an RPM patient's device preferences after they are enrolled?
  - id: activate-1
    intent: Activate a patient
    question: How do I activate a patient so they start receiving messages?
  - id: deactivate
    intent: Deactivate a patient
    question: How do I stop messages going to a patient?
  - id: get
    intent: Get a patient's profile
    question: What are the details of a patient, like their address and insurance?
  - id: view-test-results
    intent: View a patient's test results
    question: What blood pressure and weight readings has a patient sent?
  - id: verify-address
    intent: Verify a patient's address
    question: How do I confirm a patient's address is deliverable?
  - id: address-verified
    intent: Check whether a patient's address was verified
    question: Has the address verification I queued for a patient succeeded?
  phrasing_ops: 8
  slug: athelas-patients-api
- baseURL: https://api.athelas.com/enterprise/v1
  baseurl_source: declared
  description: The Prescribers API from Athelas — 3 operation(s) for prescribers.
  name: Athelas Prescribers API
  phrasing_intents:
  - id: create-2
    intent: Create a prescriber
    question: How do I add a doctor as a prescriber for a patient?
  - id: update-1
    intent: Update a prescriber
    question: How do I change a prescriber's NPI number?
  - id: get-2
    intent: Get a prescriber
    question: What NPI and title does a given prescriber have?
  phrasing_ops: 3
  slug: athelas-prescribers-api
- baseURL: https://api.athelas.com/enterprise/v1
  baseurl_source: declared
  description: The Sites API from Athelas — 5 operation(s) for sites.
  name: Athelas Sites API
  phrasing_intents:
  - id: create-1
    intent: Create a site
    question: How do I create a new site for a group of patients?
  - id: edit-1
    intent: Update a site
    question: How do I change a site's address or name?
  - id: get-1
    intent: Get a site
    question: What address and status does a site have?
  - id: get-patients
    intent: List a site's patients
    question: Which patients are assigned to a site?
  - id: get-prescribers
    intent: List a site's prescribers
    question: Which prescribers are linked to a site?
  phrasing_ops: 5
  slug: athelas-sites-api
- baseURL: https://api.athelas.com/enterprise/v1
  baseurl_source: declared
  description: The Test Types API from Athelas — 1 operation(s) for test types.
  name: Athelas Test Types API
  phrasing_intents:
  - id: queue-rpm-device-for-shipping
    intent: Queue an RPM device for shipment
    question: How do I ship a remote patient monitoring device to a patient?
  phrasing_ops: 1
  slug: athelas-test-types-api
artifact_total: 19
asyncapis:
- description: ''
  name: Athelas Webhooks
  slug: athelas-webhooks
collections:
- collection_type: open
  name: Athelas Enterprise Auth API
  slug: open-athelas-auth-api
- collection_type: open
  name: Athelas Enterprise Auth Patients API
  slug: open-athelas-patients-api
- collection_type: open
  name: Athelas Enterprise Auth Prescribers API
  slug: open-athelas-prescribers-api
- collection_type: open
  name: Athelas Enterprise Auth Sites API
  slug: open-athelas-sites-api
- collection_type: open
  name: Athelas Enterprise Auth Test Types API
  slug: open-athelas-test-types-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/athelas/overview
- group: other
  href: https://artifacts.apis.io/athelas/capabilities/athelas-capability-edges.yml
  title: Athelas Business Capability Map
  type: CapabilityMap
  url: capabilities/athelas-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://athelas.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://athelas.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.athelas.com/
- group: docs
  title: ''
  type: APIReference
  url: https://athelas.readme.io/reference/login
- group: start
  title: ''
  type: GettingStarted
  url: https://athelas.readme.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/athelas/authentication/athelas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/athelas-authentication.yml
- group: auth
  href: https://artifacts.apis.io/athelas/scopes/athelas-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/athelas-scopes.yml
- group: operate
  href: https://artifacts.apis.io/athelas/changelog/athelas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/athelas-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.athelas.com/
- group: design
  href: https://artifacts.apis.io/athelas/asyncapi/athelas-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/athelas-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/athelas/mcp/athelas-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/athelas-mcp.yml
- group: agent
  href: https://artifacts.apis.io/athelas/llms/athelas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/athelas-llms.txt
- group: agent
  href: https://artifacts.apis.io/athelas/well-known/athelas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athelas-well-known.yml
- group: design
  href: https://artifacts.apis.io/athelas/conformance/athelas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/athelas-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.athelas.com/air_developer/onc_certification/mandatory_disclosure
- group: design
  href: https://artifacts.apis.io/athelas/errors/athelas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/athelas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/athelas/lifecycle/athelas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/athelas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/athelas/conventions/athelas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/athelas-conventions.yml
- group: design
  href: https://artifacts.apis.io/athelas/data-model/athelas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/athelas-data-model.yml
- group: start
  href: https://artifacts.apis.io/athelas/sandbox/athelas-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/athelas-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/athelas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/athelas/agentic-access/athelas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/athelas-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/athelas/overlays/athelas-enterprise-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/athelas-enterprise-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/athelas/security/athelas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athelas-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.athelas.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.athelas.com/legal/privacy-policy-current
- group: company
  title: ''
  type: Blog
  url: https://www.athelas.com/tbh
- group: operate
  title: ''
  type: Support
  url: https://athelas.readme.io/discuss
- group: commercial
  href: https://artifacts.apis.io/athelas/terms/athelas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/athelas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/athelas/compliance/athelas-compliance.yml
  title: ''
  type: Attestations
  url: compliance/athelas-compliance.yml
- group: other
  href: https://artifacts.apis.io/athelas/eligibility/athelas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/athelas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/athelas/ai-preferences/athelas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/athelas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/athelas/data-license/athelas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/athelas-data-license.yml
created: '2026-07-17'
description: 'Athelas (Commure d/b/a Athelas) is a healthcare technology company building AI-powered infrastructure for provider organizations, spanning remote patient monitoring (RPM), an AI-native EHR ("Air"), ambient AI scribing, and revenue cycle management (RCM / "Insights"). Its developer surface exposes two public APIs: the Athelas Enterprise RPM API (Bearer-token REST over api.athelas.com/enterprise/v1) for enrolling patients, managing sites and prescribers, shipping cellular-connected monitoring devices, and streaming device test results via webhook; and the Commure EHR FHIR API, an ONC (g)(10)-certified, US Core 6.1.0-compliant FHIR R4B server secured with SMART on FHIR v2 / OAuth2 for third-party app integrations with Air. Backed by General Catalyst and Initialized Capital; Athelas and Commure merged to form a multi-billion-dollar healthcare infrastructure company.'
image: https://www.athelas.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Athelas
nav: Providers
network: true
overview: 'Athelas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Patients API, Prescribers API, and 3 more. Tagged areas include Company, Healthcare, Remote Patient Monitoring, Electronic Health Records, and FHIR.


  The Athelas catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Athelas'' developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, engineering blog, and 28 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Athelas API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: athelas-rules
scopes:
- name: Athelas Scopes
  scope_count: 31
  slug: athelas-scopes
  summary_line: 31 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 12.1
      score: 39.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.24
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 60.0
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: us-core
    - jurisdiction: US
      standard: uscdi
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 39.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/athelas/athelas-2026-07-25T201527.png
security:
- kind: authentication
  name: Athelas Authentication
  slug: athelas-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Athelas Domain Security
  slug: athelas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Enroll an RPM patient and ship a device
  slug: athelas-enroll-rpm-patient
  url: https://artifacts.apis.io/athelas/skills/athelas-enroll-rpm-patient.md
- name: Read a patient's RPM test results
  slug: athelas-read-patient-test-results
  url: https://artifacts.apis.io/athelas/skills/athelas-read-patient-test-results.md
slug: athelas
tags:
- Company
- Healthcare
- Remote Patient Monitoring
- Electronic Health Records
- FHIR
- Revenue Cycle Management
- Medical Devices
- SMART on FHIR
- Interoperability
- Artificial Intelligence
website: https://athelas.com/
---
