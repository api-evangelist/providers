---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Solventum's Health Information Systems (formerly 3M HIS) provides APIs for clinical documentation, coding and grouping, computer-assisted coding (CAC), revenue cycle management, and healthcare analyti
  name: Solventum Health Information Systems API
  slug: health-information-systems
- description: APIs supporting computer-assisted clinical documentation improvement (CDI) workflows, providing real-time query generation, physician query management, and documentation quality analysis to improve sp
  name: Solventum Clinical Documentation Improvement API
  slug: clinical-documentation-improvement
artifact_total: 30
common:
- group: commercial
  href: https://artifacts.apis.io/solventum/plans/solventum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solventum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solventum/rate-limits/solventum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solventum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solventum/finops/solventum-finops.yml
  title: ''
  type: FinOps
  url: finops/solventum-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://news.solventum.com/press-releases/rss
- group: auth
  href: https://artifacts.apis.io/solventum/security/solventum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solventum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solventum.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.solventum.com/en-us/home/health-information-systems/
- group: company
  title: ''
  type: Blog
  url: https://www.solventum.com/en-us/home/about-solventum/newsroom/
- group: company
  title: ''
  type: Investors
  url: https://investors.solventum.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solventum/
- group: operate
  title: ''
  type: Support
  url: https://www.solventum.com/en-us/home/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solventum.com/en-us/home/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solventum.com/en-us/home/terms-of-use/
created: '2026-03-21'
description: Solventum is a Fortune 500 healthcare company spun off from 3M in 2024, focused on healthcare technology including medical-surgical solutions, dental and orthodontic products, health information systems, and purification and filtration technologies. Solventum serves hospitals, clinics, dental practices, and healthcare IT organizations worldwide.
examples:
- key_count: 13
  name: Solventum Clinical Encounter Example
  slug: solventum-clinical-encounter-example
- key_count: 7
  name: Solventum Coding Result Example
  slug: solventum-coding-result-example
features:
- description: AI-powered ICD-10, CPT, and DRG coding from clinical documentation.
  name: Computer-Assisted Coding
- description: Real-time CDI queries and documentation quality analysis.
  name: Clinical Documentation Improvement
- description: Diagnosis-related group calculation for inpatient reimbursement.
  name: DRG Grouping
- description: End-to-end revenue cycle analytics and workflow tools.
  name: Revenue Cycle Management
- description: Native integration with Epic, Cerner, Oracle Health, and other EHR systems.
  name: EHR Integration
- description: Clinical and financial analytics for quality and performance reporting.
  name: Healthcare Analytics
finops:
- has_sources: false
  method: generated
  name: Solventum Finops
  primary_unit: request
  service_category: API
  slug: solventum-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solventum.png
integrations:
- description: Native integration with Epic EHR for embedded coding workflows.
  name: Epic
- description: Integration with Cerner/Oracle Health for clinical documentation.
  name: Oracle Health (Cerner)
- description: Integration with MEDITECH EHR platform.
  name: MEDITECH
- description: FHIR-based data exchange for interoperability.
  name: HL7 FHIR
- description: ICD-10-CM/PCS coding standard support.
  name: ICD-10
- description: Current Procedural Terminology coding support.
  name: CPT
json_schemas:
- name: ClinicalEncounter
  property_count: 13
  slug: solventum-clinical-encounter
- name: CodingResult
  property_count: 7
  slug: solventum-coding-result
json_structures:
- name: Solventum His Structure
  property_count: 0
  slug: solventum-his-structure
jsonld:
- class_count: 1
  name: Solventum Context
  property_count: 6
  slug: solventum-context
layout: provider
modified: '2026-10-06'
name: Solventum
nav: Providers
network: true
overview: 'Solventum is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Electronic Health Records, Healthcare, Healthcare IT, and Health Information Systems.


  The Solventum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Solventum''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
plans:
- name: Solventum Plans Pricing
  plan_count: 3
  slug: solventum-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Solventum Rate Limits
  slug: solventum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Solventum — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: solventum-jsonschema-spectral-rules
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 7.9
    developer_ergonomics: 3.5
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solventum/solventum-2026-06-20T194155.png
security:
- kind: domain-security
  name: Solventum Domain Security
  slug: solventum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solventum
tags:
- Dental
- Electronic Health Records
- Healthcare
- Healthcare IT
- Health Information Systems
- Medical Devices
- Medical Technology
use_cases:
- description: Automate ICD-10-CM/PCS coding for inpatient encounters.
  name: Inpatient Coding
- description: Automate CPT and ICD-10-CM coding for outpatient and ambulatory encounters.
  name: Outpatient Coding
- description: Generate CMS quality measure data for value-based care programs.
  name: Quality Reporting
- description: Identify missed revenue opportunities through coding accuracy analysis.
  name: Revenue Optimization
- description: Improve physician documentation specificity for accurate reimbursement.
  name: Clinical Documentation
website: https://www.solventum.com
---
