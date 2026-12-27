---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/stryker/security/stryker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stryker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stryker/security/stryker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stryker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stryker.com
- group: company
  title: ''
  type: About
  url: https://www.stryker.com/us/en/about/company.html
- group: other
  title: ''
  type: Smart Equipment Management
  url: https://www.stryker.com/us/en/connected-care/smart-equipment-management.html
- group: other
  title: ''
  type: Connected OR
  url: https://www.stryker.com/us/en/connected-care/connected-or.html
- group: other
  title: ''
  type: SurgiCount Safety
  url: https://strykersurgicount.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stryker.com/us/en/about/privacy.html
- group: company
  title: ''
  type: Investor Relations
  url: https://www.stryker.com/us/en/about/investor-relations.html
- group: company
  title: ''
  type: Careers
  url: https://jobs.stryker.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stryker-S1
- group: design
  href: https://artifacts.apis.io/stryker/vocabulary/stryker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stryker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stryker/json-ld/stryker-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/stryker-context.jsonld
- group: docs
  href: https://artifacts.apis.io/stryker/json-schema/stryker-medical-device-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stryker-medical-device-schema.json
created: '2026-03-21'
description: Stryker Corporation is a Fortune 500 medical technologies company offering products in orthopedics, medical and surgical equipment, and neurotechnology and spine. Stryker provides Connected OR integration platforms and Smart Equipment Management (SEM) systems for healthcare facilities. The company does not currently offer a publicly documented developer API. Stryker's digital health products include the Mako robotic arm for orthopedic surgery, iSuite integrated OR technology, and asset tracking systems. Integration with hospital EHR and OR management systems is done through vendor partnerships rather than public APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stryker.png
json_schemas:
- name: Stryker Medical Device
  property_count: 11
  slug: stryker-medical-device
jsonld:
- class_count: 22
  name: Stryker Context
  property_count: 4
  slug: stryker-context
layout: provider
modified: '2026-05-02'
name: Stryker
nav: Providers
network: true
overview: 'Stryker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Health Tech, Fortune 500, Medical Equipment, and Orthopedics.


  The Stryker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: Stryker to buy smart hospital technology firm Care.ai
  url: https://www.healthcaredive.com/news/stryker-buy-care-ai-smart-hospital/724057/
- date: ''
  title: Latest care.ai® News
  url: https://www.care.ai/news.html
- date: ''
  title: Stryker announces definitive agreement to acquire care.ai, ...
  url: https://www.stryker.com/us/en/about/news/2024/stryker-announces-definitive-agreement-to-acquire-care-ai--a-lea.html
- date: ''
  title: Stryker completes acquisition of care.ai
  url: https://www.stryker.com/us/en/about/news/2024/stryker-completes-acquisition-of-care-ai.html
- date: ''
  title: Advanced Digital Healthcare
  url: https://www.stryker.com/us/en/portfolios/medical-surgical-equipment/advanced-digital-healthcare.html
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stryker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stryker-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.6
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stryker/stryker-2026-06-20T194623.png
security:
- kind: domain-security
  name: Stryker Domain Security
  slug: stryker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stryker Trust Center
  slug: stryker-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: stryker
tags:
- Medical Devices
- Health Tech
- Fortune 500
- Medical Equipment
- Orthopedics
- Surgical Equipment
website: https://www.stryker.com
---
