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
    auth_clarity: served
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: EMIS Health Agentic Access
  operation_count: 80
  slug: emis-health-agentic-access
  summary_line: 80 operations · 8 acting
api_count: 1
apis:
- description: EMIS-X App Launch lets partner applications be launched in-context from within the EMIS-X / EMIS Web clinical workflow, passing an authenticated user and patient context to the integrating application
  name: EMIS-X App Launch
  slug: emis-x-app-launch
- description: EMIS-X Analytics provides partner access to an EMIS-X data warehouse with modelled datasets across domains including Community Pharmacy, Incremental Primary Care Views (iPCVs), OpenSAFELY, Recruit, an
  name: EMIS-X Analytics
  slug: emis-x-analytics
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The appointments API from EMIS Health — 17 operation(s) for appointments.
  name: EMIS Health Appointments API
  slug: emis-health-appointments-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The CORS API from EMIS Health — 40 operation(s) for cors.
  name: EMIS Health CORS API
  slug: emis-health-cors-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The health API from EMIS Health — 1 operation(s) for health.
  name: EMIS Health API
  slug: emis-health-health-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The medicalRecord API from EMIS Health — 12 operation(s) for medicalrecord.
  name: EMIS Health Medical Record API
  slug: emis-health-medicalrecord-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The organisation API from EMIS Health — 2 operation(s) for organisation.
  name: EMIS Health Organisation API
  slug: emis-health-organisation-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The patient API from EMIS Health — 1 operation(s) for patient.
  name: EMIS Health Patient API
  slug: emis-health-patient-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The patientMatching API from EMIS Health — 4 operation(s) for patientmatching.
  name: EMIS Health Patient Matching API
  slug: emis-health-patientmatching-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The search API from EMIS Health — 1 operation(s) for search.
  name: EMIS Health Search API
  slug: emis-health-search-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The swagger API from EMIS Health — 1 operation(s) for swagger.
  name: EMIS Health Swagger API
  slug: emis-health-swagger-api
- baseURL: https://api.platform.emis-x.uk/partner
  baseurl_source: declared
  description: The user API from EMIS Health — 1 operation(s) for user.
  name: EMIS Health User API
  slug: emis-health-user-api
artifact_total: 21
collections:
- collection_type: open
  name: Partner API
  slug: open-emis-health-partner-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.enliviohealth.com/news/news
- group: other
  href: https://artifacts.apis.io/emis-health/capabilities/emis-health-capability-edges.yml
  title: EMIS Health Business Capability Map
  type: CapabilityMap
  url: capabilities/emis-health-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/emis-health/overlays/emis-health-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emis-health-partner-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/emis-health/mcp/emis-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/emis-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emis-health/agentic-access/emis-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emis-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emis-health/security/emis-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emis-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emis-health/authentication/emis-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emis-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/emis-health/scopes/emis-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/emis-health-scopes.yml
- group: agent
  href: https://artifacts.apis.io/emis-health/well-known/emis-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emis-health-well-known.yml
- group: design
  href: https://artifacts.apis.io/emis-health/conventions/emis-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emis-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/emis-health/lifecycle/emis-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emis-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emis-health/conformance/emis-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emis-health-conformance.yml
- group: start
  href: https://artifacts.apis.io/emis-health/sandbox/emis-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/emis-health-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/emis-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/emis-health/llms/emis-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emis-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.emishealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.partner.emis-x.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.partner.emis-x.uk/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.partner.emis-x.uk/openapi/papi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.partner.emis-x.uk/getting-started/
- group: start
  title: ''
  type: Onboarding
  url: https://docs.partner.emis-x.uk/onboarding-one/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.partner.emis-x.uk/auth/
- group: other
  title: ''
  type: OpenIDConfiguration
  url: https://identity.stg.emis-x.uk/b205162c-c95a-4639-8076-bb1fcb152d2b/b2c_1a_clientcredentials/.well-known/openid-configuration
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emishealth.com/privacy-policy
created: '2026-07-24'
description: EMIS Health is a United Kingdom health-technology company and one of the two dominant GP clinical-system providers in the NHS (alongside TPP SystmOne), supplying the EMIS Web electronic patient record used across primary care, community pharmacy, and other care settings. EMIS is migrating from EMIS Web to EMIS-X, a cloud-first platform, and exposes third-party integration through the EMIS Partner Developer Portal at docs.partner.emis-x.uk. The gated partner programme documents a RESTful JSON Partner API (PAPI) covering appointments, the clinical/medical record, patient demographics and matching, organisation lookup and clinical searches, plus EMIS-X App Launch and an EMIS-X Analytics data warehouse. Authentication is OAuth2 / OIDC (Microsoft Entra External ID / Azure AD B2C) using authorization-code, PKCE, and client-credentials flows with scoped JWT access tokens; native HL7 FHIR resource support is documented as upcoming rather than yet available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: EMIS Health
nav: Providers
network: true
overview: 'EMIS Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Appointments API, CORS API, and 10 more. Tagged areas include Healthcare, United Kingdom, Electronic Health Records, Interoperability, and HL7.


  The EMIS Health catalog on APIs.io includes 1 Spectral governance ruleset.


  EMIS Health''s developer surface includes engineering blog, authentication, sandbox, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: EMIS Health API Rules
  rule_count: 49
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 10
  slug: emis-health-rules
scopes:
- name: EMIS Health Scopes
  scope_count: 7
  slug: emis-health-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.59
  coverage:
    artifact_dirs: 24
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 46.5
    developer_ergonomics: 59.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emis-health/emis-health-2026-07-25T213240.png
security:
- kind: authentication
  name: EMIS Health Authentication
  slug: emis-health-authentication
  summary_line: http/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: EMIS Health Domain Security
  slug: emis-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Find a slot and book an appointment
  slug: emis-health-book-appointment
  url: https://artifacts.apis.io/emis-health/skills/emis-health-book-appointment.md
- name: File a record into a patient's clinical record
  slug: emis-health-file-clinical-record
  url: https://artifacts.apis.io/emis-health/skills/emis-health-file-clinical-record.md
- name: Retrieve a patient's medical record
  slug: emis-health-retrieve-medical-record
  url: https://artifacts.apis.io/emis-health/skills/emis-health-retrieve-medical-record.md
slug: emis-health
tags:
- Healthcare
- United Kingdom
- Electronic Health Records
- Interoperability
- HL7
- FHIR
- Primary Care
- NHS
- Clinical Data
- Electronic Patient Record
website: https://www.emishealth.com/
---
