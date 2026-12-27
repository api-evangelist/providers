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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
api_count: 38
apis:
- description: HL7 FHIR R4 (4.0.1) server exposing Cambio COSMIC clinical data through 24 FHIR resource types — Patient, Practitioner, Organization, Encounter, Condition, Observation, MedicationRequest, MedicationDi
  name: Cambio Open Services FHIR R4 API
  slug: cambio-healthcare-systems-fhir-r4
- baseURL: https://api.openservices.cambio.se/api/open/attentionsignals
  baseurl_source: declared
  description: The Booked Appointments API from Cambio Healthcare Systems — 1 operation(s) for booked appointments.
  name: Cambio Healthcare Systems Booked Appointments API
  phrasing_intents:
  - id: get-bookings
    intent: List a patient's booked appointments
    question: Which appointments has a patient booked with the practice?
  - id: update-appointment
    intent: Mark a booked appointment as arrived
    question: How do I record that a patient has arrived for an appointment?
  phrasing_ops: 2
  slug: cambio-healthcare-systems-booked-appointments-api
- baseURL: https://api.openservices.cambio.se/api/open/attentionsignals
  baseurl_source: declared
  description: The * API from Cambio Healthcare Systems — 1 operation(s) for *.
  name: Cambio Healthcare Systems * API
  phrasing_intents:
  - id: fhir-get
    intent: Read FHIR resources
    question: How do I read a FHIR resource like a Questionnaire or Observation?
  - id: fhir-post
    intent: Create a FHIR resource
    question: How do I create a new FHIR resource?
  - id: fhir-put
    intent: Update a FHIR resource
    question: How do I update an existing FHIR resource?
  phrasing_ops: 3
  slug: cambio-healthcare-systems-default-api
- baseURL: https://api.openservices.cambio.se/api/open/attentionsignals
  baseurl_source: declared
  description: The Payment Notice API from Cambio Healthcare Systems — 1 operation(s) for payment notice.
  name: Cambio Healthcare Systems Payment Notice API
  phrasing_intents:
  - id: register-payment
    intent: Record a payment for an appointment
    question: How do I mark an appointment as paid for a patient?
  phrasing_ops: 1
  slug: cambio-healthcare-systems-payment-notice-api
- baseURL: https://api.openservices.cambio.se/api/open/attentionsignals
  baseurl_source: declared
  description: The Protocol API from Cambio Healthcare Systems — 2 operation(s) for protocol.
  name: Cambio Healthcare Systems Protocol API
  phrasing_intents:
  - id: get-open-id-connect
    intent: Fetch OpenID Connect discovery
    question: Where is the OpenID Connect discovery document for the authorizer?
  - id: token-endpoint
    intent: Exchange a code for an access token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 2
  slug: cambio-healthcare-systems-protocol-api
- baseURL: https://api.openservices.cambio.se/api/open/attentionsignals
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Cambio Healthcare Systems — 1 operation(s) for .well known.
  name: Cambio Healthcare Systems .well Known API
  phrasing_intents:
  - id: openid-configuration
    intent: Get the OpenID Connect configuration
    question: Where is the OpenID Connect discovery document for my client?
  phrasing_ops: 1
  slug: cambio-healthcare-systems-well-known-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/capabilities/cambio-healthcare-systems-capability-edges.yml
  title: Cambio Healthcare Systems Business Capability Map
  type: CapabilityMap
  url: capabilities/cambio-healthcare-systems-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cambiogroup.com/newsandevents/
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-attention-signal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-attention-signal-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-authorizer-openid-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-authorizer-openid-connect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-booked-appointments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-booked-appointments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-care-contacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-care-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-care-contacts-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-care-contacts-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-chemistry-lab-results-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-chemistry-lab-results-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-chemistry-lab-results-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-chemistry-lab-results-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-diagnosis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-diagnosis-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-diagnosis-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-diagnosis-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-fhir-r4-public-profiles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-fhir-r4-public-profiles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-journal-notes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-journal-notes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-journal-notes-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-journal-notes-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-medication-prescriptions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-medication-prescriptions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-medication-prescriptions-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-medication-prescriptions-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-patient-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-patient-information-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-patient-information-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-patient-information-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-payment-notice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-payment-notice-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-referral-requests-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-referral-requests-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/overlays/cambio-healthcare-systems-video-meetings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cambio-healthcare-systems-video-meetings-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cambio-healthcare-systems/security/cambio-healthcare-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cambio-healthcare-systems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cambio-healthcare-systems/authentication/cambio-healthcare-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cambio-healthcare-systems-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cambiogroup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.openservices.cambio.se/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.openservices.cambio.se/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.openservices.cambio.se/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.openservices.cambio.se/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.openservices.cambio.se/signup
- group: start
  title: ''
  type: Login
  url: https://developer.openservices.cambio.se/signin
- group: operate
  title: ''
  type: Support
  url: https://developer.openservices.cambio.se/help
- group: company
  title: ''
  type: Blog
  url: https://www.cambiogroup.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cambiogroup.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cambiogroup.com/about-us/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CambioHealthcare
- group: auth
  title: ''
  type: Compliance
  url: https://www.cambiogroup.com/compliance-eng/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.openservices.cambio.se/api-changelog
- group: auth
  href: https://artifacts.apis.io/cambio-healthcare-systems/scopes/cambio-healthcare-systems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cambio-healthcare-systems-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cambio-healthcare-systems/well-known/cambio-healthcare-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cambio-healthcare-systems-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://api.openservices.cambio.se/auth/realms/COS/.well-known/openid-configuration
- group: design
  href: https://artifacts.apis.io/cambio-healthcare-systems/errors/cambio-healthcare-systems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cambio-healthcare-systems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cambio-healthcare-systems/lifecycle/cambio-healthcare-systems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cambio-healthcare-systems-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cambio-healthcare-systems/lifecycle/cambio-healthcare-systems-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cambio-healthcare-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cambio-healthcare-systems/conventions/cambio-healthcare-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cambio-healthcare-systems-conventions.yml
- group: design
  href: https://artifacts.apis.io/cambio-healthcare-systems/conformance/cambio-healthcare-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cambio-healthcare-systems-conformance.yml
- group: build
  href: https://artifacts.apis.io/cambio-healthcare-systems/packages/cambio-healthcare-systems-packages.yml
  title: ''
  type: Packages
  url: packages/cambio-healthcare-systems-packages.yml
- group: agent
  href: https://artifacts.apis.io/cambio-healthcare-systems/mcp/cambio-healthcare-systems-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cambio-healthcare-systems-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cambio-healthcare-systems/llms/cambio-healthcare-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cambio-healthcare-systems-llms.txt
- group: agent
  href: https://artifacts.apis.io/cambio-healthcare-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cambio-healthcare-systems/data-model/cambio-healthcare-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cambio-healthcare-systems-data-model.yml
- group: build
  href: https://artifacts.apis.io/cambio-healthcare-systems/examples/cambio-healthcare-systems-examples.yml
  title: ''
  type: Examples
  url: examples/cambio-healthcare-systems-examples.yml
- group: commercial
  href: https://artifacts.apis.io/cambio-healthcare-systems/plans/cambio-healthcare-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cambio-healthcare-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cambio-healthcare-systems/rate-limits/cambio-healthcare-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cambio-healthcare-systems-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/cambio-healthcare-systems/sandbox/cambio-healthcare-systems-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cambio-healthcare-systems-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/cambio-healthcare-systems/changelog/cambio-healthcare-systems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cambio-healthcare-systems-changelog.yml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/fhir/cambio-healthcare-systems-fhir.yml
  title: ''
  type: CapabilityStatement
  url: fhir/cambio-healthcare-systems-fhir.yml
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/CambioHealthcare/cp-nordic-hackathon-2025
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/privacy/cambio-healthcare-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cambio-healthcare-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cambio-healthcare-systems/compliance/cambio-healthcare-systems-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cambio-healthcare-systems-compliance.yml
created: '2026-09-02'
description: Cambio Healthcare Systems is a Swedish health-IT company founded in 1993 in Linkoping and headquartered in Stockholm, best known for Cambio COSMIC, an electronic health record and clinical decision support platform used across Swedish regions, Denmark and the United Kingdom by well over 100,000 clinical users. Cambio runs a public developer programme, Cambio Open Services (COS), which publishes 19 REST APIs and an HL7 FHIR R4 server on Azure API Management at api.openservices.cambio.se, together with a published FHIR Implementation Guide of COSMIC-specific profiles, a Keycloak OpenID Connect authorization server with SMART-on-FHIR style scopes, and a synthetic-data sandbox. COSMIC and its clinical decision support are CE-marked and MDR-certified (notified body BSI-2797), and the company holds ISO 9001, 13485, 14001, 20000 and 27001 certifications.
finops:
- has_sources: true
  method: derived
  name: Cambio Healthcare Systems Finops
  primary_unit: ''
  service_category: ''
  slug: cambio-healthcare-systems-finops
  template: true
image: https://www.cambiogroup.com/wp-content/uploads/2021/03/cropped-Cambio-C-560x560px-270x270.png
layout: provider
modified: '2026-10-06'
name: Cambio Healthcare Systems
nav: Providers
network: true
overview: 'Cambio Healthcare Systems publishes 38 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Booked Appointments API, * API, Payment Notice API, and 3 more. Tagged areas include Healthcare, Electronic Health Records, Clinical Decision Support, FHIR, and HL7.


  The Cambio Healthcare Systems catalog on APIs.io includes 1 Spectral governance ruleset.


  Cambio Healthcare Systems'' developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, signup flow, support, and 52 more developer resources.'
plans:
- name: Cambio Healthcare Systems Plans Pricing
  plan_count: 0
  slug: cambio-healthcare-systems-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Cambio Healthcare Systems Rate Limits
  slug: cambio-healthcare-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Cambio Healthcare Systems API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: cambio-healthcare-systems-rules
scopes:
- name: Cambio Healthcare Systems Scopes
  scope_count: 0
  slug: cambio-healthcare-systems-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.0
      facet: regulatory
      mean: 12.1
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 52.3
  provenance:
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cambio-healthcare-systems/cambio-healthcare-systems-2026-10-11T102654.png
security:
- kind: authentication
  name: Cambio Healthcare Systems Authentication
  slug: cambio-healthcare-systems-authentication
  summary_line: apiKey/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Cambio Healthcare Systems Domain Security
  slug: cambio-healthcare-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: cambio-appointments-and-referrals
  slug: cambio-healthcare-systems-appointments-and-referrals
  url: https://artifacts.apis.io/cambio-healthcare-systems/skills/cambio-healthcare-systems-appointments-and-referrals.md
- name: cambio-fhir-r4-access
  slug: cambio-healthcare-systems-fhir-r4-access
  url: https://artifacts.apis.io/cambio-healthcare-systems/skills/cambio-healthcare-systems-fhir-r4-access.md
- name: cambio-patient-clinical-summary
  slug: cambio-healthcare-systems-patient-clinical-summary
  url: https://artifacts.apis.io/cambio-healthcare-systems/skills/cambio-healthcare-systems-patient-clinical-summary.md
slug: cambio-healthcare-systems
tags:
- Healthcare
- Electronic Health Records
- Clinical Decision Support
- FHIR
- HL7
- Interoperability
- Health IT
- Sweden
- Nordic
- Patient Data
- Medical Records
- openEHR
- SMART on FHIR
- Company
website: https://www.cambiogroup.com/
---
