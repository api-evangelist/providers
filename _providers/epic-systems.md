---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 36.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Epic's HL7 FHIR R4 (4.0.1) REST API, aligned to the US Core implementation guides and exposing 59 resource types (Patient, Encounter, Observation, Condition, MedicationRequest, DiagnosticReport, Docum
  name: Epic FHIR R4 API
  slug: epic-fhir-r4-api
- description: Epic's HL7 FHIR STU3 (3.0.1) REST API for clinical and administrative resources, authorized with SMART on FHIR / OAuth 2.0. A live public sandbox CapabilityStatement was harvested verbatim.
  name: Epic FHIR STU3 API
  slug: epic-fhir-stu3-api
- description: Epic's HL7 FHIR DSTU2 (1.0.2) REST API, published as a FHIR Conformance resource covering the legacy DSTU2 resource set. A live public sandbox Conformance statement was harvested verbatim.
  name: Epic FHIR DSTU2 API
  slug: epic-fhir-dstu2-api
- description: Epic's SMART on FHIR / OAuth 2.0 authorization surface backing the FHIR APIs. The live .well-known/smart-configuration advertises authorize/token endpoints, grant types (authorization_code, refresh_to
  name: Epic SMART on FHIR Authorization
  slug: epic-smart-on-fhir-authorization
- description: Epic's implementation of the HL7 FHIR Bulk Data Access (Flat FHIR) specification, providing backend system-level population export via the $export operation, authorized with OAuth 2.0 client-credentia
  name: Epic FHIR Bulk Data Access API
  slug: epic-fhir-bulk-data-api
- description: Epic's support for the CDS Hooks specification, letting external clinical decision support services return cards and SMART app launch links at documented workflow hook points inside the Epic EHR. Docu
  name: Epic CDS Hooks API
  slug: epic-cds-hooks-api
artifact_total: 17
asyncapis:
- description: ''
  name: Epic Systems Cds Hooks Webhooks
  slug: epic-systems-cds-hooks-webhooks
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://fhir.epic.com/Documentation?docId=cms_prior_auth_playbook
- group: company
  title: ''
  type: Blog
  url: https://www.epic.com/epic/newsroom/
- group: auth
  href: https://artifacts.apis.io/epic-systems/security/epic-systems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epic-systems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epic-systems/security/epic-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epic-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.epic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fhir.epic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fhir.epic.com/Documentation
- group: docs
  title: ''
  type: APIReference
  url: https://fhir.epic.com/Specifications
- group: start
  title: ''
  type: GettingStarted
  url: https://fhir.epic.com/Documentation?docId=fhirtutorial
- group: auth
  href: https://artifacts.apis.io/epic-systems/authentication/epic-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epic-systems-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://fhir.epic.com/Developer/Index
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fhir.epic.com/Download/ApiLicenseAgreement
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epic1979/
- group: agent
  href: https://artifacts.apis.io/epic-systems/well-known/epic-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epic-systems-well-known.yml
- group: auth
  href: https://artifacts.apis.io/epic-systems/well-known/epic-systems-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/epic-systems-security.txt
- group: auth
  href: https://artifacts.apis.io/epic-systems/scopes/epic-systems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/epic-systems-scopes.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/conformance/epic-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epic-systems-conformance.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/conventions/epic-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epic-systems-conventions.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/conventions/epic-systems-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/epic-systems-conventions.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/errors/epic-systems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epic-systems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/data-model/epic-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epic-systems-data-model.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/lifecycle/epic-systems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epic-systems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/asyncapi/epic-systems-cds-hooks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/epic-systems-cds-hooks-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/epic-systems/llms/epic-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epic-systems-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://www.epic.com/epic/page/reporting-potential-security-vulnerability/
- group: build
  href: https://artifacts.apis.io/epic-systems/packages/epic-systems-packages.yml
  title: ''
  type: Packages
  url: packages/epic-systems-packages.yml
- group: start
  href: https://artifacts.apis.io/epic-systems/sandbox/epic-systems-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/epic-systems-sandbox.yml
- group: design
  href: https://artifacts.apis.io/epic-systems/errors/epic-systems-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/epic-systems-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/epic-systems/changelog/epic-systems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/epic-systems-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://fhir.epic.com/Documentation?docId=developerguidelines
- group: operate
  href: https://artifacts.apis.io/epic-systems/rate-limits/epic-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epic-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epic-systems/plans/epic-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epic-systems-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/epic-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/epic-systems/fhir/epic-systems-endpoint-catalog.yml
  title: ''
  type: APICatalog
  url: fhir/epic-systems-endpoint-catalog.yml
- group: operate
  title: ''
  type: Support
  url: https://open.epic.com/Home/Contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epic.com/privacypolicies/
- group: start
  title: ''
  type: Portal
  url: https://open.epic.com/
- group: other
  href: https://artifacts.apis.io/epic-systems/privacy/epic-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epic-systems-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/epic-systems/deprecation/epic-systems-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/epic-systems-deprecation-policy.yml
created: '2026-07-24'
description: Epic Systems Corporation is a privately held electronic health record (EHR/EMR) software company founded in 1979 and headquartered in Verona, Wisconsin, United States. Epic's software supports the medical records of a large share of U.S. hospital systems and academic medical centers, and its "Epic on FHIR" developer program (fhir.epic.com / open.epic.com) exposes a standards-based HL7 FHIR interoperability surface for patient- and provider-facing apps. Epic serves live, public sandbox FHIR endpoints across three FHIR versions - R4 (4.0.1), STU3 (3.0.1), and DSTU2 (1.0.2) - aligned to the US Core implementation guides, with SMART on FHIR / OAuth 2.0 authorization, CDS Hooks, and FHIR Bulk Data ($export) access. Production access requires client registration and a health system's participation; the developer sandbox, specifications, and CapabilityStatements are openly published. Epic is a core node of the U.S. healthcare interoperability landscape shaped by the ONC/CMS 21st Century
  Cures Act information-blocking rules and TEFCA.
finops:
- has_sources: true
  method: derived
  name: Epic Systems Finops
  primary_unit: ''
  service_category: ''
  slug: epic-systems-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Epic Systems
nav: Providers
network: true
overview: 'Epic Systems is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United States, Electronic Health Records, FHIR, and HL7.


  The Epic Systems catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Epic Systems'' developer surface includes pricing, engineering blog, documentation, API reference, getting-started guide, authentication, signup flow, and 32 more developer resources.'
plans:
- name: Epic Systems Plans Pricing
  plan_count: 2
  slug: epic-systems-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Epic Systems Rate Limits
  slug: epic-systems-rate-limits
scopes:
- name: Epic Systems Scopes
  scope_count: 0
  slug: epic-systems-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 12.1
      score: 44.6
      weight: 0.15
    base: 56.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.21
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 50.5
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 61.2
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 44.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/epic-systems/epic-systems-2026-07-25T213516.png
security:
- kind: authentication
  name: Epic Systems Authentication
  slug: epic-systems-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Epic Systems Domain Security
  slug: epic-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Epic Systems Vulnerability Disclosure
  slug: epic-systems-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Export a population from Epic with FHIR Bulk Data
  slug: epic-systems-backend-bulk-export
  url: https://artifacts.apis.io/epic-systems/skills/epic-systems-backend-bulk-export.md
- name: Read a patient's clinical record from Epic (patient-context SMART app)
  slug: epic-systems-patient-context-read
  url: https://artifacts.apis.io/epic-systems/skills/epic-systems-patient-context-read.md
- name: Write data back into an Epic chart
  slug: epic-systems-write-back-observation
  url: https://artifacts.apis.io/epic-systems/skills/epic-systems-write-back-observation.md
slug: epic-systems
tags:
- Healthcare
- United States
- Electronic Health Records
- FHIR
- HL7
- Interoperability
- SMART on FHIR
- US Core
- Clinical Data
website: https://www.epic.com/
---
