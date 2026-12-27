---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.kareo.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.tebra.com/ — a different registrable domain (kareo.com -> tebra.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Kareo Agentic Access
  operation_count: 32
  slug: kareo-agentic-access
  summary_line: 32 operations · 15 acting
api_count: 1
apis:
- description: The Kareo Integration SOAP API provides a web services interface for integrating third-party applications with practice management data. Supports read access to patients, providers, appointments, tran
  name: Kareo Integration SOAP API
  slug: kareo-soap-api
- description: The Kareo Clinical Open API provides REST-based access to EHR clinical data, exposing patient clinical records, MACRA/MIPS reporting data, and related healthcare information. The API is documented wit
  name: Kareo Clinical Open API
  slug: kareo-clinical-open-api
- baseURL: https://webservice.kareo.com/services/soap/2.1/KareoServices.svc
  baseurl_source: declared
  description: Vendor registration, throttles, and configuration
  name: Kareo Administrative API
  slug: kareo-administrative-api
- baseURL: https://webservice.kareo.com/services/soap/2.1/KareoServices.svc
  baseurl_source: declared
  description: Appointment scheduling and management
  name: Kareo Appointments API
  slug: kareo-appointments-api
- baseURL: https://webservice.kareo.com/services/soap/2.1/KareoServices.svc
  baseurl_source: declared
  description: Charges, payments, and transactions
  name: Kareo Billing API
  slug: kareo-billing-api
- baseURL: https://webservice.kareo.com/services/soap/2.1/KareoServices.svc
  baseurl_source: declared
  description: Clinical encounter and document management
  name: Kareo Encounters API
  slug: kareo-encounters-api
- baseURL: https://webservice.kareo.com/services/soap/2.1/KareoServices.svc
  baseurl_source: declared
  description: Patient demographic and record management
  name: Kareo Patients API
  slug: kareo-patients-api
- baseURL: https://webservice.kareo.com/services/soap/2.1/KareoServices.svc
  baseurl_source: declared
  description: Provider and practice administration
  name: Kareo Providers API
  slug: kareo-providers-api
artifact_total: 28
collections:
- collection_type: open
  name: Kareo Integration SOAP Administrative API
  slug: open-kareo-administrative-api
- collection_type: open
  name: Kareo Integration SOAP Administrative Appointments API
  slug: open-kareo-appointments-api
- collection_type: open
  name: Kareo Integration SOAP Administrative Billing API
  slug: open-kareo-billing-api
- collection_type: open
  name: Kareo Integration SOAP Administrative Encounters API
  slug: open-kareo-encounters-api
- collection_type: open
  name: Kareo Integration SOAP Administrative Patients API
  slug: open-kareo-patients-api
- collection_type: open
  name: Kareo Integration SOAP Administrative Providers API
  slug: open-kareo-providers-api
common:
- group: other
  href: https://artifacts.apis.io/kareo/capabilities/kareo-capability-edges.yml
  title: Kareo Business Capability Map
  type: CapabilityMap
  url: capabilities/kareo-capability-edges.yml
- group: other
  title: Tebra
  type: ParentCompany
  url: https://apis.io/providers/tebra/
- group: agent
  href: https://artifacts.apis.io/kareo/agentic-access/kareo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kareo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kareo/security/kareo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kareo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kareo/security/kareo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kareo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kareo.com
- group: docs
  title: ''
  type: Documentation
  url: https://helpme.tebra.com/01_Kareo_PM/12_API_and_Integration
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/kareo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kareo
- group: company
  title: ''
  type: Blog
  url: https://www.tebra.com/theintake
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tebra.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tebra.com
- group: other
  title: ''
  type: X
  url: https://x.com/kareo
- group: commercial
  href: https://artifacts.apis.io/kareo/plans/kareo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kareo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kareo/rate-limits/kareo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kareo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kareo/finops/kareo-finops.yml
  title: ''
  type: FinOps
  url: finops/kareo-finops.yml
- group: commercial
  href: https://artifacts.apis.io/kareo/terms/kareo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kareo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kareo/compliance/kareo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kareo-compliance.yml
- group: other
  href: https://artifacts.apis.io/kareo/eligibility/kareo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kareo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kareo/data-license/kareo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kareo-data-license.yml
created: '2026-06-13'
description: Kareo, now part of Tebra, provides cloud medical software for independent practices. The platform offers SOAP-based web service APIs for integrating with clinical data, patient management, appointment scheduling, billing, collections, and insurance eligibility verification. The Kareo Integration API enables developers to build programs that access practice management data and functionality through authenticated XML-based SOAP requests. The platform also exposes a Clinical Open API for EHR data access.
examples:
- key_count: 4
  name: Kareo Create Appointment Example
  slug: kareo-create-appointment-example
- key_count: 4
  name: Kareo Create Patient Example
  slug: kareo-create-patient-example
- key_count: 5
  name: Kareo Get Patients Example
  slug: kareo-get-patients-example
finops:
- has_sources: false
  method: generated
  name: Kareo Finops
  primary_unit: ''
  service_category: ''
  slug: kareo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kareo.png
json_schemas:
- name: KareoAppointment
  property_count: 9
  slug: kareo-appointment
- name: KareoEncounter
  property_count: 8
  slug: kareo-encounter
- name: KareoPatient
  property_count: 14
  slug: kareo-patient
jsonld:
- class_count: 21
  name: Kareo Context
  property_count: 43
  slug: kareo-context
layout: provider
modified: '2026-06-13'
name: Kareo
nav: Providers
network: true
overview: 'Kareo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Administrative API, Appointments API, Billing API, and 5 more. Tagged areas include Healthcare, Medical Software, Electronic Health Records, Practice Management, and Medical Billing.


  The Kareo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kareo''s developer surface includes documentation, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Kareo Plans Pricing
  plan_count: 5
  slug: kareo-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Kareo Rate Limits
  slug: kareo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kareo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: kareo-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 62.8
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kareo/kareo-2026-06-20T183920.png
security:
- kind: domain-security
  name: Kareo Domain Security
  slug: kareo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kareo Trust Center
  slug: kareo-trust-center
  summary_line: PCI DSS, HIPAA
slug: kareo
tags:
- Healthcare
- Medical Software
- Electronic Health Records
- Practice Management
- Medical Billing
- Patient Scheduling
- Clinical Data
- Insurance Eligibility
- HIPAA
website: https://www.kareo.com
---
