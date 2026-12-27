---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WellCare Health Plans Agentic Access
  operation_count: 15
  slug: wellcare-health-plans-agentic-access
  summary_line: 15 operations
api_count: 2
apis:
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Member diagnosed conditions and clinical data.
  name: wellcare-health-plans Condition API
  slug: wellcare-health-plans-condition-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Member insurance coverage and enrollment information.
  name: wellcare-health-plans Coverage API
  slug: wellcare-health-plans-coverage-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Member care encounters and visits.
  name: wellcare-health-plans Encounter API
  slug: wellcare-health-plans-encounter-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Claims and EOB data for medical, pharmacy, dental, and vision.
  name: wellcare-health-plans Explanation of Benefits API
  slug: wellcare-health-plans-explanation-of-benefits-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Immunization records and history.
  name: wellcare-health-plans Immunization API
  slug: wellcare-health-plans-immunization-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Insurance plan details including networks and coverage areas.
  name: wellcare-health-plans Insurance Plan API
  slug: wellcare-health-plans-insurance-plan-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Physical care delivery locations and addresses.
  name: wellcare-health-plans Location API
  slug: wellcare-health-plans-location-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Prescribed medications and medication orders.
  name: wellcare-health-plans Medication Request API
  slug: wellcare-health-plans-medication-request-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Clinical observations, lab results, and vital signs.
  name: wellcare-health-plans Observation API
  slug: wellcare-health-plans-observation-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Healthcare organizations, hospitals, and facilities.
  name: wellcare-health-plans Organization API
  slug: wellcare-health-plans-organization-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Patient demographic and identity resources.
  name: wellcare-health-plans Patient API
  slug: wellcare-health-plans-patient-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: Individual healthcare practitioners and clinicians.
  name: wellcare-health-plans Practitioner API
  slug: wellcare-health-plans-practitioner-api
- baseURL: https://partners.centene.com
  baseurl_source: declared
  description: A practitioner's role within an organization and network.
  name: wellcare-health-plans Practitioner Role API
  slug: wellcare-health-plans-practitioner-role-api
artifact_total: 44
collections:
- collection_type: open
  name: WellCare FHIR Patient Access API
  slug: open-wellcare-fhir-patient-access-api
- collection_type: open
  name: WellCare FHIR Provider Directory API
  slug: open-wellcare-fhir-provider-directory-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition API
  slug: open-wellcare-health-plans-condition-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Coverage API
  slug: open-wellcare-health-plans-coverage-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Encounter API
  slug: open-wellcare-health-plans-encounter-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Explanation of Benefits API
  slug: open-wellcare-health-plans-explanation-of-benefits-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Immunization API
  slug: open-wellcare-health-plans-immunization-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Insurance Plan API
  slug: open-wellcare-health-plans-insurance-plan-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Location API
  slug: open-wellcare-health-plans-location-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Medication Request API
  slug: open-wellcare-health-plans-medication-request-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Observation API
  slug: open-wellcare-health-plans-observation-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Organization API
  slug: open-wellcare-health-plans-organization-api
- collection_type: open
  name: WellCare FHIR Access Condition Patient API
  slug: open-wellcare-health-plans-patient-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Practitioner API
  slug: open-wellcare-health-plans-practitioner-api
- collection_type: open
  name: WellCare FHIR Patient Access Condition Practitioner Role API
  slug: open-wellcare-health-plans-practitioner-role-api
common:
- group: commercial
  href: https://artifacts.apis.io/wellcare-health-plans/plans/wellcare-health-plans-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellcare-health-plans-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wellcare-health-plans/rate-limits/wellcare-health-plans-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wellcare-health-plans-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wellcare-health-plans/finops/wellcare-health-plans-finops.yml
  title: ''
  type: FinOps
  url: finops/wellcare-health-plans-finops.yml
- group: other
  title: Centene Corporation
  type: ParentCompany
  url: https://apis.io/providers/centene-corporation/
- group: agent
  href: https://artifacts.apis.io/wellcare-health-plans/agentic-access/wellcare-health-plans-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wellcare-health-plans-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wellcare-health-plans/security/wellcare-health-plans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellcare-health-plans-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wellcare-health-plans/authentication/wellcare-health-plans-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wellcare-health-plans-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wellcare-health-plans/scopes/wellcare-health-plans-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wellcare-health-plans-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wellcare
- group: company
  title: ''
  type: Website
  url: https://www.wellcare.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.centene.com/apis
- group: start
  title: ''
  type: InteroperabilityPortal
  url: https://www.wellcare.com/en/interoperability-and-patient-access
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/wellcare-health-plans
- group: design
  href: https://artifacts.apis.io/wellcare-health-plans/json-ld/wellcare-health-plans-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/wellcare-health-plans-context.jsonld
- group: design
  href: https://artifacts.apis.io/wellcare-health-plans/vocabulary/wellcare-health-plans-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wellcare-health-plans-vocabulary.yml
description: WellCare Health Plans was a managed care company that focused exclusively on government-sponsored managed care services through Medicaid, Medicare Advantage, and Medicare Prescription Drug Plans before being acquired by Centene Corporation. Now operating under Centene, WellCare provides FHIR- compliant APIs for interoperability and patient access as required by CMS Interoperability and Patient Access final rules (CMS-9115-F). The Centene Developer Partner Portal at partners.centene.com/apis provides access to WellCare FHIR APIs.
examples:
- key_count: 2
  name: Wellcare Fhir Patient Access Api Getpatient Example
  slug: wellcare-fhir-patient-access-api-getPatient-example
- key_count: 2
  name: Wellcare Fhir Patient Access Api Listexplanationofbenefit Example
  slug: wellcare-fhir-patient-access-api-listExplanationOfBenefit-example
- key_count: 2
  name: Wellcare Fhir Provider Directory Api Searchpractitioners Example
  slug: wellcare-fhir-provider-directory-api-searchPractitioners-example
finops:
- has_sources: false
  method: generated
  name: WellCare Health Plans Finops
  primary_unit: request
  service_category: API
  slug: wellcare-health-plans-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wellcare-health-plans.png
json_schemas:
- name: WellCare FHIR Explanation of Benefit
  property_count: 9
  slug: wellcare-fhir-eob
- name: WellCare FHIR Patient
  property_count: 9
  slug: wellcare-fhir-patient
json_structures:
- name: Wellcare Fhir Patient Structure
  property_count: 0
  slug: wellcare-fhir-patient-structure
jsonld:
- class_count: 7
  name: Wellcare Health Plans Context
  property_count: 27
  slug: wellcare-health-plans-context
layout: provider
modified: '2026-05-19'
name: WellCare Health Plans
nav: Providers
network: true
overview: 'WellCare Health Plans publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including wellcare-health-plans Condition API, wellcare-health-plans Coverage API, wellcare-health-plans Encounter API, and 10 more. Tagged areas include Fortune 500.


  The WellCare Health Plans catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  WellCare Health Plans'' developer surface includes authentication and 14 more developer resources.'
plans:
- name: WellCare Health Plans Plans Pricing
  plan_count: 3
  slug: wellcare-health-plans-plans-pricing
press:
- date: ''
  title: Centene Completes Acquisition of Apixio - Dec 8, 2020
  url: https://investors.centene.com/2020-12-08-Centene-Completes-Acquisition-of-Apixio
- date: ''
  title: Cohere Health Adds Dr. Mark Leenay to Board of Directors ...
  url: https://www.prnewswire.com/news-releases/cohere-health-adds-dr-mark-leenay-to-board-of-directors-to-advance-clinical-ai-leadership-and-health-plan-collaborations-302694925.html
- date: ''
  title: WellCare Health Plans, Inc.
  url: https://www.sec.gov/enforcement-litigation/litigation-releases/lr-21044
- date: ''
  title: Wellcare Enhances Offering of Affordable, Quality ...
  url: https://www.prnewswire.com/news-releases/wellcare-enhances-offering-of-affordable-quality-medicare-advantage-and-medicare-prescription-drug-plans-in-2026-302582597.html
- date: ''
  title: Wellcare Announces Refreshed Brand in Effort to Better ...
  url: https://www.prnewswire.com/news-releases/wellcare-announces-refreshed-brand-in-effort-to-better-serve-medicare-members-301366933.html
random_paper: 29
rate_limits:
- limit_count: 5
  name: WellCare Health Plans Rate Limits
  slug: wellcare-health-plans-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WellCare Health Plans — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wellcare-health-plans-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: WellCare Health Plans API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 5
  slug: wellcare-health-plans-rules
scopes:
- name: WellCare Health Plans Scopes
  scope_count: 8
  slug: wellcare-health-plans-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 34.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 77.8
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 11.9
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wellcare-health-plans/wellcare-health-plans-2026-08-17T082908.png
security:
- kind: authentication
  name: WellCare Health Plans Authentication
  slug: wellcare-health-plans-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: WellCare Health Plans Domain Security
  slug: wellcare-health-plans-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wellcare-health-plans
tags:
- Fortune 500
website: https://www.wellcare.com
---
