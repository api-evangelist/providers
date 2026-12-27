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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/medmonk/security/medmonk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medmonk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medmonk.com/
- group: company
  title: ''
  type: Blog
  url: https://medmonk.com/news/
- group: operate
  title: ''
  type: Support
  url: https://medmonk.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medmonk.com/PrivacyPolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medmonk.com/TermsAndConditions
- group: auth
  title: ''
  type: Compliance
  url: https://medmonk.com/technology-solutions/
- group: design
  href: https://artifacts.apis.io/medmonk/conformance/medmonk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medmonk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medmonk/llms/medmonk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medmonk-llms.txt
- group: other
  href: https://artifacts.apis.io/medmonk/compliance/medmonk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/medmonk-compliance.yml
created: '2026-07-17'
description: Medmonk is a pharma market access platform that connects brand teams, healthcare providers, pharmacies, and patients on a single real-time infrastructure. It automates point-of-sale copay enrollment, benefit investigations, prior authorizations, financial assistance, hub workflows, and adherence tracking across specialty and rare-disease medications, reaching roughly 98% of U.S. pharmacy and buy/bill network connectivity. Medmonk states it exposes FHIR-compliant APIs to integrate with existing EHR, CRM, and pharmacy systems, and claims SOC 2, HIPAA, and GDPR compliance, though it publishes no public developer portal or API documentation. Founded in the Y Combinator W12 batch.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medmonk.png
layout: provider
modified: '2026-07-20'
name: Medmonk
nav: Providers
network: true
overview: 'Medmonk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharma Market Access, FHIR, and Medication Adherence.


  Medmonk''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medmonk/medmonk-2026-08-07T172358.png
security:
- kind: domain-security
  name: Medmonk Domain Security
  slug: medmonk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medmonk
tags:
- Company
- Healthcare
- Pharma Market Access
- FHIR
- Medication Adherence
- Copay Assistance
- Prior Authorization
- Interoperability
- HIPAA
website: https://medmonk.com/
---
