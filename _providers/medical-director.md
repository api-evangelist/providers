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
api_count: 1
apis:
- description: FHIR-native integration gateway from Telstra Health that provides a single, standardized interface for approved technology partners to exchange data with MedicalDirector Helix cloud general-practice p
  name: Telstra Health Smart API+
  slug: telstra-health-smart-api-plus
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/medical-director/security/medical-director-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medical-director-domain-security.yml
- group: design
  href: https://artifacts.apis.io/medical-director/conformance/medical-director-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medical-director-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medical-director/llms/medical-director-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medical-director-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.medicaldirector.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.telstrahealth.com/products/smart-api/
- group: other
  title: ''
  type: Marketplace
  url: https://www.medicaldirector.com/marketplace
- group: operate
  title: ''
  type: StatusPage
  url: https://www.medicaldirector.com/status
- group: company
  title: ''
  type: Blog
  url: https://www.medicaldirector.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.medicaldirector.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.medicaldirector.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medicaldirector.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medicaldirector.com/documents/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.telstrahealth.com/contact/
- group: commercial
  href: https://artifacts.apis.io/medical-director/terms/medical-director-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medical-director-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medical-director/privacy/medical-director-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medical-director-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medical-director/eligibility/medical-director-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medical-director-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/medical-director/data-license/medical-director-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medical-director-data-license.yml
created: '2026-07-24'
description: 'MedicalDirector is an Australian clinical and practice-management software provider, owned by Telstra Health, that has served general practices, specialists, and day hospitals across Australia for more than 25 years. Its product family includes Helix (a cloud-based combined clinical and practice-management system), Clinical and Pracsoft (on-premise clinical and practice-management software), Bluechip (specialist practice management), and Day Surgery. Alongside Best Practice, MedicalDirector is one half of the dominant Australian GP-software duopoly. Its programmatic surface is delivered through Telstra Health Smart API+, a FHIR-native integration gateway that lets approved technology partners exchange data with MedicalDirector Helix (and, on a case-by-case basis, MedicalDirector Clinical) without bespoke, platform-specific integrations. Smart API+ is a gated, partner-onboarded API: it is publicly announced and described but has no self-serve public developer portal, and no
  FHIR CapabilityStatement or OpenAPI is published anonymously. Access is granted through a partner agreement, and the underlying FHIR version and SMART-on-FHIR auth specifics are not disclosed on public pages.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: MedicalDirector
nav: Providers
network: true
overview: 'MedicalDirector is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Australia, Electronic Health Records, FHIR, and Interoperability.


  MedicalDirector''s developer surface includes documentation, engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 12.1
      score: 21.9
      weight: 0.15
    base: 23.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 24.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medical-director/medical-director-2026-08-07T172351.png
security:
- kind: domain-security
  name: MedicalDirector Domain Security
  slug: medical-director-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medical-director
tags:
- Healthcare
- Australia
- Electronic Health Records
- FHIR
- Interoperability
- Practice Management
- Primary Care
- Clinical Software
- Digital Health
website: https://www.medicaldirector.com/
---
