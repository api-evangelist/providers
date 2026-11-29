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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: AdvancedMD Agentic Access
  operation_count: 81
  slug: advancedmd-agentic-access
  summary_line: 81 operations · 19 acting
api_count: 3
apis:
- description: Developer-portal helper API that mints JWT client assertions for testing the FHIR Bulk Data workflow. Documented as POST /v1/fhir-jwks/token with a grant_type=client_credentials&alg=rsa body, authoriz
  name: AdvancedMD FHIR Bulk JWKS API
  slug: advancedmd-fhir-bulk-jwks-api
- description: 'Public, unauthenticated service base URL publication required of ONC-certified API suppliers. GET https://providerapi.advancedmd.com/v1/r4/endpoints returns a FHIR Bundle of Endpoint and Organization '
  name: AdvancedMD FHIR Endpoint Directory
  slug: advancedmd-fhir-endpoint-directory
- description: AdvancedMD's proprietary partner API family, published in both XML-RPC and REST formats, which lets developers build companion applications that replicate functionality available in the AdvancedMD use
  name: AdvancedMD Connect APIs
  slug: advancedmd-connect-apis
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The Authentication API from AdvancedMD — 1 operation(s) for authentication.
  name: AdvancedMD Authentication API
  slug: advancedmd-authentication-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Cancel Bulk Data Export API from AdvancedMD — 1 operation(s) for cancel bulk data export.
  name: AdvancedMD Cancel Bulk Data Export API
  slug: advancedmd-cancel-bulk-data-export-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The CareTeam API from AdvancedMD — 3 operation(s) for careteam.
  name: AdvancedMD Care Team API
  slug: advancedmd-careteam-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Check Data Export Status API from AdvancedMD — 1 operation(s) for check data export status.
  name: AdvancedMD Check Data Export Status API
  slug: advancedmd-check-data-export-status-api
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The Clinical API from AdvancedMD — 15 operation(s) for clinical.
  name: AdvancedMD Clinical API
  slug: advancedmd-clinical-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Condition API from AdvancedMD — 3 operation(s) for condition.
  name: AdvancedMD Condition API
  slug: advancedmd-condition-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Coverage API from AdvancedMD — 3 operation(s) for coverage.
  name: AdvancedMD Coverage API
  slug: advancedmd-coverage-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Device API from AdvancedMD — 3 operation(s) for device.
  name: AdvancedMD Device API
  slug: advancedmd-device-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The DiagnosticReport API from AdvancedMD — 3 operation(s) for diagnosticreport.
  name: AdvancedMD Diagnostic Report API
  slug: advancedmd-diagnosticreport-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Encounter API from AdvancedMD — 2 operation(s) for encounter.
  name: AdvancedMD Encounter API
  slug: advancedmd-encounter-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Get FHIR Entity API from AdvancedMD — 1 operation(s) for get fhir entity.
  name: AdvancedMD Get FHIR Entity API
  slug: advancedmd-get-fhir-entity-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Goal API from AdvancedMD — 3 operation(s) for goal.
  name: AdvancedMD Goal API
  slug: advancedmd-goal-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Immunization API from AdvancedMD — 3 operation(s) for immunization.
  name: AdvancedMD Immunization API
  slug: advancedmd-immunization-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Location API from AdvancedMD — 2 operation(s) for location.
  name: AdvancedMD Location API
  slug: advancedmd-location-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The MedicationDispense API from AdvancedMD — 3 operation(s) for medicationdispense.
  name: AdvancedMD Medication Dispense API
  slug: advancedmd-medicationdispense-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Observation API from AdvancedMD — 3 operation(s) for observation.
  name: AdvancedMD Observation API
  slug: advancedmd-observation-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Obtain Access Token API from AdvancedMD — 1 operation(s) for obtain access token.
  name: AdvancedMD Obtain Access Token API
  slug: advancedmd-obtain-access-token-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Organization API from AdvancedMD — 2 operation(s) for organization.
  name: AdvancedMD Organization API
  slug: advancedmd-organization-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Patient API from AdvancedMD — 3 operation(s) for patient.
  name: AdvancedMD Patient API
  slug: advancedmd-patient-api
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The Patient Demographics API from AdvancedMD — 1 operation(s) for patient demographics.
  name: AdvancedMD Patient Demographics API
  slug: advancedmd-patient-demographics-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Practitioner API from AdvancedMD — 2 operation(s) for practitioner.
  name: AdvancedMD Practitioner API
  slug: advancedmd-practitioner-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Procedure API from AdvancedMD — 3 operation(s) for procedure.
  name: AdvancedMD Procedure API
  slug: advancedmd-procedure-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Provenance API from AdvancedMD — 1 operation(s) for provenance.
  name: AdvancedMD Provenance API
  slug: advancedmd-provenance-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The RelatedPerson API from AdvancedMD — 3 operation(s) for relatedperson.
  name: AdvancedMD Related Person API
  slug: advancedmd-relatedperson-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Start Bulk Data Export API from AdvancedMD — 1 operation(s) for start bulk data export.
  name: AdvancedMD Start Bulk Data Export API
  slug: advancedmd-start-bulk-data-export-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Allergy Intolerance API from AdvancedMD — 3 operation(s) for allergy intolerance.
  name: AdvancedMD Allergy Intolerance API
  slug: advancedmd-allergy-intolerance-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Care plan API from AdvancedMD — 3 operation(s) for care plan.
  name: AdvancedMD Care plan API
  slug: advancedmd-care-plan-api
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The CCDA API from AdvancedMD — 1 operation(s) for ccda.
  name: AdvancedMD CCDA API
  slug: advancedmd-ccda-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Document Reference API from AdvancedMD — 4 operation(s) for document reference.
  name: AdvancedMD Document Reference API
  slug: advancedmd-document-reference-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Medication Request API from AdvancedMD — 3 operation(s) for medication request.
  name: AdvancedMD Medication Request API
  slug: advancedmd-medication-request-api
artifact_total: 48
collections:
- collection_type: open
  name: AdvancedMD Application Access APIs
  slug: open-advancedmd-application-access-apis-swagger
- collection_type: open
  name: FHIR Bulk API
  slug: open-advancedmd-fhir-bulk-api
- collection_type: open
  name: FHIR Single API - US Core 6.1.0
  slug: open-advancedmd-fhir-single-api
common:
- group: other
  href: https://artifacts.apis.io/advancedmd/capabilities/advancedmd-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/advancedmd-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/overlays/advancedmd-fhir-single-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/advancedmd-fhir-single-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/advancedmd/overlays/advancedmd-fhir-bulk-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/advancedmd-fhir-bulk-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/advancedmd/overlays/advancedmd-application-access-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/advancedmd-application-access-apis-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/advancedmd/agentic-access/advancedmd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/advancedmd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/advancedmd/security/advancedmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advancedmd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/advancedmd/authentication/advancedmd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/advancedmd-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.advancedmd.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fhir.advancedmd.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.advancedmd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.advancedmd.com/group-practice/developer-solutions/
- group: docs
  title: ''
  type: APIReference
  url: https://fhir.advancedmd.com/fhir/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://fhir.advancedmd.com/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://fhir.advancedmd.com/fhir/launch-and-authorization
- group: other
  href: https://artifacts.apis.io/advancedmd/fhir/advancedmd-fhir-r4-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: fhir/advancedmd-fhir-r4-capabilitystatement.json
- group: other
  href: https://artifacts.apis.io/advancedmd/fhir/advancedmd-smart-configuration.json
  title: ''
  type: SMARTConfiguration
  url: fhir/advancedmd-smart-configuration.json
- group: other
  href: https://artifacts.apis.io/advancedmd/fhir/advancedmd-openid-configuration.json
  title: ''
  type: OpenIDConfiguration
  url: fhir/advancedmd-openid-configuration.json
- group: operate
  title: ''
  type: FAQ
  url: https://fhir.advancedmd.com/faq-s
- group: start
  title: ''
  type: SignUp
  url: https://www.advancedmd.com/api-connection-request/
- group: start
  title: ''
  type: Login
  url: https://login.advancedmd.com/
- group: operate
  title: ''
  type: Support
  url: https://www.advancedmd.com/support/interoperability/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.advancedmd.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.advancedmd.com/software-pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.advancedmd.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.advancedmd.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdvancedMD
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fhir.advancedmd.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.advancedmd.com/privacy-notice/
- group: auth
  title: ''
  type: Security
  url: https://www.advancedmd.com/medical-office-software/security/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.advancedmd.com/support/
- group: auth
  title: ''
  type: Compliance
  url: https://www.advancedmd.com/ai-information
- group: design
  href: https://artifacts.apis.io/advancedmd/conformance/advancedmd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advancedmd-conformance.yml
- group: auth
  href: https://artifacts.apis.io/advancedmd/scopes/advancedmd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/advancedmd-scopes.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/conventions/advancedmd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/advancedmd-conventions.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/conventions/advancedmd-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/advancedmd-conventions.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/errors/advancedmd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/advancedmd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/lifecycle/advancedmd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/advancedmd-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/advancedmd/rate-limits/advancedmd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advancedmd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/advancedmd/plans/advancedmd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advancedmd-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/advancedmd/sandbox/advancedmd-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/advancedmd-sandbox.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/data-model/advancedmd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/advancedmd-data-model.yml
- group: agent
  href: https://artifacts.apis.io/advancedmd/well-known/advancedmd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advancedmd-well-known.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/well-known/advancedmd-jwks.json
  title: ''
  type: JSONWebKeySet
  url: well-known/advancedmd-jwks.json
- group: build
  href: https://artifacts.apis.io/advancedmd/packages/advancedmd-packages.yml
  title: ''
  type: Packages
  url: packages/advancedmd-packages.yml
- group: agent
  href: https://artifacts.apis.io/advancedmd/llms/advancedmd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advancedmd-llms.txt
- group: agent
  href: https://artifacts.apis.io/advancedmd/mcp/advancedmd-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/advancedmd-mcp.yml
- group: build
  href: https://artifacts.apis.io/advancedmd/mcp/advancedmd-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/advancedmd-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/advancedmd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/advancedmd/terms/advancedmd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/advancedmd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/privacy/advancedmd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advancedmd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/compliance/advancedmd-compliance.yml
  title: ''
  type: Attestations
  url: compliance/advancedmd-compliance.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/eligibility/advancedmd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/advancedmd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/advancedmd/data-license/advancedmd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/advancedmd-data-license.yml
created: '2026-07-27'
description: AdvancedMD is a cloud practice-management, medical-billing and electronic health record (EHR) software company founded in 1999 and headquartered in South Jordan, Utah, serving independent ambulatory practices, mental-health and physical-medicine clinics, med spas and medical-billing services across the United States. A standalone company again since Francisco Partners acquired it from Global Payments in December 2024, AdvancedMD operates two clearly separated developer surfaces. The first is a public, no-cost HL7 FHIR R4 (4.0.1) read-only API estate published for ONC (g)(10) Cures Act certification at fhir.advancedmd.com, aligned to the US Core 6.1.0 Implementation Guide, authorized with SMART-on-FHIR OAuth 2.0 and covering both single-patient access and FHIR Bulk Data Access group export. The second is a gated proprietary Connect API estate (REST and XML-RPC) plus an ODBC data-access driver, which require a signed Certified API Developer Agreement with licensing and support
  fees before sandbox or production credentials are issued.
finops:
- has_sources: true
  method: derived
  name: AdvancedMD Finops
  primary_unit: provider
  service_category: ''
  slug: advancedmd-finops
  template: false
image: https://www.advancedmd.com/wp-content/uploads/2025/06/cropped-bird_solid_5121-300x300.png
layout: provider
modified: '2026-08-15'
name: AdvancedMD
nav: Providers
network: true
overview: 'AdvancedMD publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Authentication API, Cancel Bulk Data Export API, Care Team API, and 30 more. Tagged areas include Healthcare, United States, Electronic Health Records, Practice Management, and Medical Billing.


  The AdvancedMD catalog on APIs.io includes 1 Spectral governance ruleset.


  AdvancedMD''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, FAQ, signup flow, and 46 more developer resources.'
plans:
- name: AdvancedMD Plans Pricing
  plan_count: 15
  slug: advancedmd-plans-pricing
- name: AdvancedMD Price Estimates
  plan_count: 0
  slug: advancedmd-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: AdvancedMD Rate Limits
  slug: advancedmd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AdvancedMD API Rules
  rule_count: 47
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 9
  slug: advancedmd-rules
scopes:
- name: AdvancedMD Scopes
  scope_count: 128
  slug: advancedmd-scopes
  summary_line: 128 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.44
      facet: regulatory
      mean: 12.1
      score: 48.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.3
  coverage:
    artifact_dirs: 39
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 32.7
    discoverability: 69.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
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
    score: 48.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/advancedmd/advancedmd-2026-08-07T160939.png
security:
- kind: authentication
  name: AdvancedMD Authentication
  slug: advancedmd-authentication
  summary_line: oauth2/openIdConnect/apiKey/http · 7 schemes
- kind: domain-security
  name: AdvancedMD Domain Security
  slug: advancedmd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Pull a patient's clinical record with the Application Access APIs
  slug: advancedmd-application-access-clinical-pull
- name: Export a patient group with FHIR Bulk Data
  slug: advancedmd-bulk-group-export
- name: Launch a SMART app and read a patient's record
  slug: advancedmd-smart-patient-launch
slug: advancedmd
tags:
- Healthcare
- United States
- Electronic Health Records
- Practice Management
- Medical Billing
- FHIR
- HL7
- SMART on FHIR
- US Core
- Interoperability
- Revenue Cycle Management
- Scheduling
website: https://www.advancedmd.com/
---
