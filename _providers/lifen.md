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
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.lifen.fr/fhir/v3
  baseurl_source: declared
  description: The CommunicationRequest API from Lifen — 3 operation(s) for communicationrequest.
  name: Lifen CommunicationRequest API
  phrasing_intents:
  - id: communicationrequestsend-to-ehr-1
    intent: Send a document to the EHR
    question: How do I push a discharge summary into the patient's EHR?
  - id: send-document-to-the-hcp
    intent: Send a document to a healthcare professional
    question: How can I send a document to a healthcare professional through Lifen?
  - id: send-to-mss-check-sending-status
    intent: Check the sending status of a document
    question: Was the document I sent to a healthcare professional delivered?
  phrasing_ops: 3
  slug: lifen-communicationrequest-api
- baseURL: https://api.lifen.fr/fhir/v3
  baseurl_source: declared
  description: The Coverage API from Lifen — 1 operation(s) for coverage.
  name: Lifen Coverage API
  phrasing_intents:
  - id: access-coverage-patient-information
    intent: Look up a patient's coverage
    question: What does a patient's insurance coverage include?
  phrasing_ops: 1
  slug: lifen-coverage-api
- baseURL: https://api.lifen.fr/fhir/v3
  baseurl_source: declared
  description: The Encounter API from Lifen — 2 operation(s) for encounter.
  name: Lifen Encounter API
  phrasing_intents:
  - id: encounter_search
    intent: Search patient encounters
    question: How do I find a patient's encounters on a given date?
  - id: access-encounter-by-id
    intent: Get one encounter
    question: Can I fetch a single encounter by its id?
  phrasing_ops: 2
  slug: lifen-encounter-api
- baseURL: https://api.lifen.fr/fhir/v3
  baseurl_source: declared
  description: The Organization API from Lifen — 1 operation(s) for organization.
  name: Lifen Organization API
  phrasing_intents:
  - id: search-healthcare-structure
    intent: Search healthcare structures
    question: How do I find a healthcare structure by name or FINESS?
  phrasing_ops: 1
  slug: lifen-organization-api
- baseURL: https://api.lifen.fr/fhir/v3
  baseurl_source: declared
  description: The Patient API from Lifen — 2 operation(s) for patient.
  name: Lifen Patient API
  phrasing_intents:
  - id: patient
    intent: Search patients by name, birthdate or phone
    question: How do I find a patient by their first name?
  - id: access-patient-by-id
    intent: Get a patient record by id
    question: How do I fetch one patient's record when I have their id?
  phrasing_ops: 2
  slug: lifen-patient-api
- baseURL: https://api.lifen.fr/fhir/v3
  baseurl_source: declared
  description: The Practitioner API from Lifen — 1 operation(s) for practitioner.
  name: Lifen Practitioner API
  phrasing_intents:
  - id: search-healthcare-professional
    intent: Find a healthcare professional
    question: How do I find a French doctor by name or RPPS number?
  phrasing_ops: 1
  slug: lifen-practitioner-api
- baseURL: https://api.lifen.fr/fhir/v3
  baseurl_source: declared
  description: The Token API from Lifen — 1 operation(s) for token.
  name: Lifen Token API
  phrasing_intents:
  - id: authenticate-application
    intent: Get an access token for the API
    question: How do I get an access token for Lifen's API from my server?
  phrasing_ops: 1
  slug: lifen-token-api
artifact_total: 30
asyncapis:
- description: ''
  name: Lifen Platform Webhooks
  slug: lifen-platform-webhooks
collections:
- collection_type: postman
  name: lifen-authentication-api CommunicationRequest API
  slug: postman-lifen-communicationrequest-api
- collection_type: postman
  name: lifen-authentication-api CommunicationRequest Coverage API
  slug: postman-lifen-coverage-api
- collection_type: postman
  name: lifen-authentication-api CommunicationRequest Encounter API
  slug: postman-lifen-encounter-api
- collection_type: postman
  name: lifen-authentication-api CommunicationRequest Organization API
  slug: postman-lifen-organization-api
- collection_type: postman
  name: lifen-authentication-api CommunicationRequest Patient API
  slug: postman-lifen-patient-api
- collection_type: postman
  name: lifen-authentication-api CommunicationRequest Practitioner API
  slug: postman-lifen-practitioner-api
- collection_type: postman
  name: lifen-authentication-api CommunicationRequest Token API
  slug: postman-lifen-token-api
- collection_type: open
  name: lifen-authentication-api CommunicationRequest API
  slug: open-lifen-communicationrequest-api
- collection_type: open
  name: lifen-authentication-api CommunicationRequest Coverage API
  slug: open-lifen-coverage-api
- collection_type: open
  name: lifen-authentication-api CommunicationRequest Encounter API
  slug: open-lifen-encounter-api
- collection_type: open
  name: lifen-authentication-api CommunicationRequest Organization API
  slug: open-lifen-organization-api
- collection_type: open
  name: lifen-authentication-api CommunicationRequest Patient API
  slug: open-lifen-patient-api
- collection_type: open
  name: lifen-authentication-api CommunicationRequest Practitioner API
  slug: open-lifen-practitioner-api
- collection_type: open
  name: lifen-authentication-api CommunicationRequest Token API
  slug: open-lifen-token-api
common:
- group: other
  href: https://artifacts.apis.io/lifen/capabilities/lifen-capability-edges.yml
  title: Lifen Business Capability Map
  type: CapabilityMap
  url: capabilities/lifen-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lifen/overview
- group: auth
  href: https://artifacts.apis.io/lifen/security/lifen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lifen.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lifen.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lifen.fr/docs/platform-services-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lifen.fr/reference/patient
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.lifen.fr/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.lifen.fr/contact
- group: company
  title: ''
  type: Blog
  url: https://www.lifen.fr/ressources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honestica
- group: start
  title: ''
  type: SignUp
  url: https://www.lifen.fr/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.lifen.fr/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lifen.fr/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lifen.fr/donnees-personnelles
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.lifen.fr/mentions-legales
- group: build
  title: ''
  type: Postman
  url: https://developer.lifen.fr/docs/quickstart
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lifen.fr/793930656
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.lifen.fr/changelog
- group: auth
  title: ''
  type: Compliance
  url: https://www.lifen.fr/nos-expertises/securite-des-donnees-de-sante
- group: agent
  href: https://artifacts.apis.io/lifen/llms/lifen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifen-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifen/well-known/lifen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifen-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lifen/authentication/lifen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lifen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lifen/scopes/lifen-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lifen-scopes.yml
- group: design
  href: https://artifacts.apis.io/lifen/conventions/lifen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lifen-conventions.yml
- group: design
  href: https://artifacts.apis.io/lifen/errors/lifen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lifen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lifen/lifecycle/lifen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lifen-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lifen/changelog/lifen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lifen-changelog.yml
- group: design
  href: https://artifacts.apis.io/lifen/conformance/lifen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifen-conformance.yml
- group: design
  href: https://artifacts.apis.io/lifen/asyncapi/lifen-platform-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lifen-platform-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/lifen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lifen/mcp/lifen-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lifen-mcp.yml
- group: other
  href: https://artifacts.apis.io/lifen/overlays/lifen-fhir-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lifen-fhir-api-overlay.yaml
- group: start
  href: https://artifacts.apis.io/lifen/sandbox/lifen-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lifen-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lifen/data-model/lifen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lifen-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lifen/rate-limits/lifen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lifen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lifen/terms/lifen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lifen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lifen/privacy/lifen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lifen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lifen/compliance/lifen-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lifen-compliance.yml
- group: other
  href: https://artifacts.apis.io/lifen/eligibility/lifen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lifen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lifen/data-license/lifen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lifen-data-license.yml
created: '2026-07-17'
description: 'Lifen (Honestica SAS, Paris) is a French digital-health company whose Lifen Platform exposes FHIR R4 APIs that let e-health applications exchange health data with French hospital information systems and with healthcare professionals over the national MSSanté secure-messaging network. The platform is organised as API Services: Hospital API Services (an Identity & Encounter service giving secure access to patient administrative, coverage, encounter and appointment data inside a given hospital, and a Send-documents-to-EHR service that pushes medical documents into hospital Electronic Health Records), and National API Services (the MSS service for sending medical documents to healthcare professionals via MSSanté). Access is machine-to-machine over OAuth 2.0 client credentials, scoped by functional scopes and bound to a healthcare organisation through a database_reference. Lifen also ships an SSO/OIDC API and a signed webhook surface for patient and encounter events. The company
  is ISO 27001 certified and an HDS (Hebergeur de Donnees de Sante) certified health-data host.'
image: https://files.readme.io/ea56e58-small-Logo_couleur.png
layout: provider
modified: '2026-07-19'
name: Lifen
nav: Providers
network: true
overview: 'Lifen publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including CommunicationRequest API, Coverage API, Encounter API, and 4 more. Tagged areas include Company, Healthcare, FHIR, Interoperability, and Health Data.


  The Lifen catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lifen''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 34 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 6
  name: Lifen Rate Limits
  slug: lifen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Lifen API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: lifen-rules
scopes:
- name: Lifen Scopes
  scope_count: 0
  slug: lifen-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.54
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 56.5
  provenance:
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
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lifen/lifen-2026-07-25T225040.png
security:
- kind: authentication
  name: Lifen Authentication
  slug: lifen-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Lifen Domain Security
  slug: lifen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Find a patient and their hospital stay in Lifen
  slug: lifen-find-patient-and-encounter
  url: https://artifacts.apis.io/lifen/skills/lifen-find-patient-and-encounter.md
- name: Send a medical document into a hospital EHR with Lifen
  slug: lifen-send-document-to-ehr
  url: https://artifacts.apis.io/lifen/skills/lifen-send-document-to-ehr.md
- name: Send a medical document to a healthcare professional over MSSanté
  slug: lifen-send-document-to-mssante
  url: https://artifacts.apis.io/lifen/skills/lifen-send-document-to-mssante.md
slug: lifen
tags:
- Company
- Healthcare
- FHIR
- Interoperability
- Health Data
- Electronic Health Records
- Medical Documents
- Secure Messaging
- France
- HL7
website: https://www.lifen.fr/
---
