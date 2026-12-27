---
access_model:
  confidence: high
  label: Unknown pricing · Registration request required
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://ehr.meditech.com/ehr-solutions/greenfield-workspace
  - https://greenfield.meditech.com/explorer/topic/welcome
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MEDITECH Agentic Access
  operation_count: 10
  slug: meditech-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: 'MEDITECH''s FHIR API surface for Expanse, exposed to approved developers through the Greenfield Workspace. US Core FHIR R4 provides view-only access to patient-facing data after the patient authorizes '
  name: MEDITECH Expanse FHIR API
  slug: meditech-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: Allergy and intolerance records
  name: meditech Allergy API
  slug: meditech-allergy-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: FHIR server capability
  name: meditech Capability API
  slug: meditech-capability-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: Problem list and diagnoses
  name: meditech Condition API
  slug: meditech-condition-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: Diagnostic reports (lab, radiology, pathology)
  name: meditech Diagnostic API
  slug: meditech-diagnostic-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: Clinical encounters and visits
  name: meditech Encounter API
  slug: meditech-encounter-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: Medication requests and prescriptions
  name: meditech Medication API
  slug: meditech-medication-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: Vital signs and laboratory results
  name: meditech Observation API
  slug: meditech-observation-api
- baseURL: https://{facility}.meditech.com/fhir/r4
  baseurl_source: declared
  description: US Core Patient resources
  name: meditech Patient API
  slug: meditech-patient-api
artifact_total: 32
collections:
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy API
  slug: open-meditech-allergy-api
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy Capability API
  slug: open-meditech-capability-api
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy Condition API
  slug: open-meditech-condition-api
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy Diagnostic API
  slug: open-meditech-diagnostic-api
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy Encounter API
  slug: open-meditech-encounter-api
- collection_type: open
  name: Meditech Expanse FHIR R4 API
  slug: open-meditech-fhir
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy Medication API
  slug: open-meditech-medication-api
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy Observation API
  slug: open-meditech-observation-api
- collection_type: open
  name: Meditech Expanse FHIR R4 Allergy Patient API
  slug: open-meditech-patient-api
common:
- group: agent
  href: https://artifacts.apis.io/meditech/agentic-access/meditech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meditech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/meditech/security/meditech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meditech-domain-security.yml
- group: design
  href: https://artifacts.apis.io/meditech/conformance/meditech-greenfield-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meditech-greenfield-conformance.yml
- group: other
  href: https://artifacts.apis.io/meditech/conformance/meditech-greenfield-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: conformance/meditech-greenfield-capabilitystatement.json
- group: agent
  href: https://artifacts.apis.io/meditech/well-known/meditech-greenfield-smart-configuration.json
  title: ''
  type: WellKnown
  url: well-known/meditech-greenfield-smart-configuration.json
- group: auth
  href: https://artifacts.apis.io/meditech/authentication/meditech-greenfield-oauth.yml
  title: ''
  type: Authentication
  url: authentication/meditech-greenfield-oauth.yml
- group: auth
  href: https://artifacts.apis.io/meditech/authentication/meditech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meditech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meditech/scopes/meditech-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meditech-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meditech
- group: start
  title: ''
  type: Portal
  url: https://greenfield.meditech.com/
- group: company
  title: ''
  type: Website
  url: https://www.meditech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://greenfield.meditech.com/explorer/topic/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://greenfield.meditech.com/explorer/api
- group: other
  title: ''
  type: Endpoints
  url: https://greenfield.meditech.com/explorer/endpoints
- group: auth
  title: ''
  type: Scopes
  url: https://greenfield.meditech.com/explorer/scope
- group: auth
  title: ''
  type: Authentication
  url: https://greenfield.meditech.com/explorer/authorization
- group: design
  title: ''
  type: Errors
  url: https://greenfield.meditech.com/explorer/status-codes
- group: start
  title: ''
  type: SignUp
  url: https://ehr.meditech.com/ehr-solutions/greenfield-workspace
- group: start
  title: ''
  type: GettingStarted
  url: https://ehr.meditech.com/ehr-solutions/how-to-work-in-the-greenfield-workspace
- group: other
  title: ''
  type: Resources
  url: https://ehr.meditech.com/ehr-solutions/greenfield-workspace-resources
- group: other
  title: ''
  type: HL7Interfaces
  url: https://ehr.meditech.com/hl7-outbound-list-for-greenfield
- group: other
  title: ''
  type: Interoperability
  url: https://ehr.meditech.com/ehr-solutions/meditech-interoperability
- group: company
  title: ''
  type: Blog
  url: https://blog.meditech.com/
- group: operate
  title: ''
  type: Support
  url: https://ehr.meditech.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ehr.meditech.com/privacy-policy
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/meditech/refs/heads/main/openapi/_original/meditech-fhir-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/meditech/refs/heads/main/json-schema/meditech-patient-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/meditech/refs/heads/main/json-ld/meditech-context.jsonld
- group: build
  href: https://artifacts.apis.io/meditech/collections/meditech-fhir.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/meditech-fhir.postman_collection.json
- group: build
  href: https://artifacts.apis.io/meditech/collections/meditech-fhir.opencollection.json
  title: ''
  type: OpenCollection
  url: collections/meditech-fhir.opencollection.json
- group: agent
  href: https://artifacts.apis.io/meditech/well-known/meditech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meditech-well-known.yml
- group: agent
  href: https://artifacts.apis.io/meditech/mcp/meditech-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/meditech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meditech/llms/meditech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meditech-llms.txt
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-allergy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-allergy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-capability-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-capability-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-condition-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-condition-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-diagnostic-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-diagnostic-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-encounter-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-encounter-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-medication-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-medication-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-observation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-observation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/meditech/overlays/meditech-patient-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meditech-patient-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/meditech/errors/meditech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meditech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meditech/lifecycle/meditech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meditech-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/meditech/changelog/meditech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meditech-changelog.yml
- group: auth
  href: https://artifacts.apis.io/meditech/security/meditech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/meditech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/meditech/security/meditech-trust-center.yml
  title: ''
  type: Compliance
  url: security/meditech-trust-center.yml
- group: start
  href: https://artifacts.apis.io/meditech/sandbox/meditech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/meditech-sandbox.yml
- group: design
  href: https://artifacts.apis.io/meditech/conventions/meditech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meditech-conventions.yml
- group: design
  href: https://artifacts.apis.io/meditech/data-model/meditech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meditech-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/meditech/plans/meditech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meditech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meditech/rate-limits/meditech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meditech-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/meditech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://home.meditech.com/en/d/restapiresources/pages/apidoc.htm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://home.meditech.com/en/d/restapiresources/pages/apiterms.htm
- group: commercial
  href: https://artifacts.apis.io/meditech/terms/meditech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meditech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meditech/privacy/meditech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meditech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meditech/eligibility/meditech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meditech-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/meditech/data-license/meditech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meditech-data-license.yml
created: '2026-05-04'
description: MEDITECH (Medical Information Technology, Inc.) is an electronic health record vendor serving community hospitals and health systems, primarily through its MEDITECH Expanse platform. Its API program is delivered through the Greenfield Workspace — a registration-gated developer environment where approved app developers get interactive documentation and a sandbox to execute APIs against a real MEDITECH EHR. Published surfaces are US Core FHIR R4 (view-only patient-facing data, USCDI v1, DSTU2/R4 compatible) and FHIR Scheduling APIs. MEDITECH also operates Traverse Exchange, its national data exchange network and TEFCA on-ramp, connecting 700+ facilities across 41 US states plus Canadian deployments.
finops:
- has_sources: true
  method: derived
  name: MEDITECH Finops
  primary_unit: ''
  service_category: ''
  slug: meditech-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meditech.png
json_schemas:
- name: Meditech FHIR R4 Patient
  property_count: 16
  slug: meditech-patient
jsonld:
- class_count: 16
  name: Meditech Context
  property_count: 6
  slug: meditech-context
layout: provider
modified: '2026-08-14'
name: MEDITECH
nav: Providers
network: true
overview: 'MEDITECH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Allergy API, Capability API, Condition API, and 6 more. Tagged areas include Company, Electronic Health Records, Healthcare, FHIR, and HL7.


  The MEDITECH catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MEDITECH''s developer surface includes authentication, developer portal, documentation, API reference, signup flow, getting-started guide, engineering blog, and 51 more developer resources.'
plans:
- name: MEDITECH Plans Pricing
  plan_count: 0
  slug: meditech-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: MEDITECH Rate Limits
  slug: meditech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: MEDITECH — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: meditech-jsonschema-spectral-rules
scopes:
- name: MEDITECH Scopes
  scope_count: 0
  slug: meditech-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 12.1
      score: 33.4
      weight: 0.15
    base: 40.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.31
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.7
    catalog_earned_first_party: 0.0
    catalog_gap: 61.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 9.8
    contract_quality: 34.2
    developer_ergonomics: 56.4
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/meditech/meditech-2026-06-20T185121.png
security:
- kind: authentication
  name: MEDITECH Authentication
  slug: meditech-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: MEDITECH Domain Security
  slug: meditech-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MEDITECH Vulnerability Disclosure
  slug: meditech-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: MEDITECH Trust Center
  slug: meditech-trust-center
  summary_line: ONC Health IT Certification (2015 Edition Cures Update)
skill_count: 2
skills:
- name: meditech-patient-clinical-summary
  slug: meditech-patient-clinical-summary
  url: https://artifacts.apis.io/meditech/skills/meditech-patient-clinical-summary.md
- name: meditech-patient-record-search
  slug: meditech-patient-record-search
  url: https://artifacts.apis.io/meditech/skills/meditech-patient-record-search.md
slug: meditech
tags:
- Company
- Electronic Health Records
- Healthcare
- FHIR
- HL7
- Interoperability
website: https://www.meditech.com/
---
