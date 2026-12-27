---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
  score: 20.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Veradigm FHIR R4 API provides RESTful access to clinical, demographic, and facility data using the HL7 FHIR R4 standard. It supports 28 FHIR resources including Patient, Condition, Observation, Me
  name: Veradigm FHIR R4 API
  slug: veradigm-fhir-r4-api
- description: The Veradigm Unity API exposes clinical, scheduling, demographic, and practice management functions across Allscripts EHR product lines including Touchworks, Professional EHR, and acute care solutions
  name: Veradigm Unity API
  slug: veradigm-unity-api
- description: 'The Paragon Open API provides FHIR-compliant access to data from the Veradigm Paragon acute care EHR platform. It enables third-party applications to integrate with Paragon to access patient clinical '
  name: Veradigm Paragon Open API
  slug: veradigm-paragon-open-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/veradigm/security/veradigm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veradigm-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/veradigm/rate-limits/unity-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unity-api-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://veradigm.com/
- group: auth
  href: https://artifacts.apis.io/veradigm/security/allscripts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allscripts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/veradigm/authentication/allscripts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allscripts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/veradigm/scopes/allscripts-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allscripts-scopes.yml
- group: other
  href: https://artifacts.apis.io/veradigm/conformance/allscripts-fhir-r4-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: conformance/allscripts-fhir-r4-capabilitystatement.json
- group: design
  href: https://artifacts.apis.io/veradigm/conformance/allscripts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allscripts-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veradigm/well-known/allscripts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allscripts-well-known.yml
- group: build
  href: https://artifacts.apis.io/veradigm/packages/allscripts-packages.yml
  title: ''
  type: Packages
  url: packages/allscripts-packages.yml
- group: agent
  href: https://artifacts.apis.io/veradigm/mcp/allscripts-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/allscripts-mcp.yml
- group: agent
  href: https://artifacts.apis.io/veradigm/llms/allscripts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allscripts-llms.txt
- group: design
  href: https://artifacts.apis.io/veradigm/errors/allscripts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allscripts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veradigm/lifecycle/allscripts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allscripts-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/veradigm/lifecycle/allscripts-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/allscripts-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veradigm/conventions/allscripts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allscripts-conventions.yml
- group: design
  href: https://artifacts.apis.io/veradigm/data-model/allscripts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allscripts-data-model.yml
- group: start
  href: https://artifacts.apis.io/veradigm/sandbox/allscripts-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/allscripts-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/veradigm/skills/allscripts-fhir-patient-summary.md
  title: ''
  type: AgentSkill
  url: skills/allscripts-fhir-patient-summary.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veradigm
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.veradigm.com/
- group: start
  title: ''
  type: DeveloperPortalLegacy
  url: https://developer.allscripts.com/
- group: other
  title: ''
  type: AppExpo
  url: https://expo.veradigm.com/apps
- group: start
  title: ''
  type: Signup
  url: https://developer.veradigm.com/Content/fhir/content/Developer_Signup/
- group: commercial
  title: ''
  type: Plans
  url: https://developer.veradigm.com/Home/LearnMore
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veradigm.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veradigm.com/legal/privacy-notice/
- group: build
  title: ''
  type: MasterClientAgreement
  url: https://veradigm.com/img/legal/Client-Master-Agreement.pdf
- group: auth
  title: ''
  type: SecurityProgram
  url: https://veradigm.com/legal/privacy-and-security-program/
- group: auth
  title: ''
  type: ComplianceONC
  url: https://veradigm.com/legal/onc-reg-compliance/
- group: company
  title: ''
  type: Blog
  url: https://veradigm.com/blog/
- group: learn
  title: ''
  type: APIWorkshop
  url: https://lp.veradigm.com/api-workshop-registration-april
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/veradigm/refs/heads/main/finops/allscripts-finops.yml
- group: commercial
  href: https://artifacts.apis.io/veradigm/terms/veradigm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veradigm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veradigm/privacy/veradigm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veradigm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/veradigm/eligibility/veradigm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/veradigm-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/veradigm/data-license/veradigm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/veradigm-data-license.yml
created: '2026-06-13'
description: Allscripts, now operating as Veradigm, is a healthcare IT company providing REST and FHIR APIs for EHR data exchange, clinical workflows, patient portal, and practice management integrations. The Veradigm Developer Program (formerly Allscripts Developer Program) offers FHIR R4 APIs covering 28 clinical resources as well as a Unity API for clinical, scheduling, demographic, and practice management functions across Allscripts EHR products.
finops:
- has_sources: false
  method: generated
  name: Allscripts Finops
  primary_unit: ''
  service_category: ''
  slug: allscripts-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allscripts.png
jsonld:
- class_count: 0
  name: Allscripts Context
  property_count: 19
  slug: allscripts-context
layout: provider
modified: '2026-08-14'
name: Veradigm (Allscripts)
nav: Providers
network: true
overview: 'Veradigm (Allscripts) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare IT, Electronic Health Records, FHIR, Clinical Data, and Practice Management.


  The Veradigm (Allscripts) catalog on APIs.io includes 1 JSON-LD context.


  Veradigm (Allscripts)''s developer surface includes authentication, sandbox, signup flow, engineering blog, and 33 more developer resources.'
plans:
- name: Unity Api Plans
  plan_count: 3
  slug: unity-api-plans
- name: Veradigm (Allscripts) Fhir Plans
  plan_count: 6
  slug: veradigm-fhir-plans
random_paper: 7
rate_limits:
- limit_count: 0
  name: Unity Api Rate Limits
  slug: unity-api-rate-limits
- limit_count: 0
  name: Veradigm (Allscripts) Fhir Rate Limits
  slug: veradigm-fhir-rate-limits
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 12.1
      score: 33.9
      weight: 0.15
    base: 48.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.0
    catalog_earned_first_party: 12.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 54.3
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 52.2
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
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veradigm/allscripts-2026-06-20T171537.png
security:
- kind: authentication
  name: Allscripts Authentication
  slug: allscripts-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Allscripts Domain Security
  slug: allscripts-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: domain-security
  name: Veradigm (Allscripts) Domain Security
  slug: veradigm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: veradigm-fhir-patient-summary
  slug: allscripts-fhir-patient-summary
  url: https://artifacts.apis.io/veradigm/skills/allscripts-fhir-patient-summary.md
slug: veradigm
tags:
- Healthcare IT
- Electronic Health Records
- FHIR
- Clinical Data
- Practice Management
- HL7
website: https://veradigm.com/
---
