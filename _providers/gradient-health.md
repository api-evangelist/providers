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
  href: https://artifacts.apis.io/gradient-health/security/gradient-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradient-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gradienthealth.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gradienthealth.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gradienthealth.io/gradient-atlas/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gradienthealth.io/gradient-atlas/getting-started/orienting-to-atlas-search.md
- group: company
  title: ''
  type: Blog
  url: https://gradienthealth.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://atlas.gradienthealth.io/sign-in
- group: operate
  title: ''
  type: Support
  url: https://docs.gradienthealth.io/gradient-atlas/community/feedback-and-support.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gradienthealth.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gradienthealth.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gradienthealth
- group: agent
  href: https://artifacts.apis.io/gradient-health/llms/gradient-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gradient-health-llms.txt
- group: build
  href: https://artifacts.apis.io/gradient-health/packages/gradient-health-packages.yml
  title: ''
  type: Packages
  url: packages/gradient-health-packages.yml
- group: build
  href: https://artifacts.apis.io/gradient-health/packages/gradient-health-packages.yml
  title: ''
  type: SDKs
  url: packages/gradient-health-packages.yml
- group: design
  href: https://artifacts.apis.io/gradient-health/conformance/gradient-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gradient-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/gradient-health/conformance/gradient-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/gradient-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gradient-health/well-known/gradient-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gradient-health-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/gradient-health/terms/gradient-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gradient-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gradient-health/privacy/gradient-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gradient-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gradient-health/eligibility/gradient-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gradient-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gradient-health/ai-preferences/gradient-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gradient-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gradient-health/data-license/gradient-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gradient-health-data-license.yml
created: '2026-07-17'
description: Gradient Health is a multimodal medical data company that accelerates medical AI development by giving AI developers secure, self-service access to diverse, de-identified medical imaging data. Its Atlas platform lets teams search a catalog of 20M+ de-identified imaging studies across hundreds of DICOM tags with longitudinal, patient-level search, construct representative cohorts, and export full DICOM datasets. Gradient Health sources, de-identifies, curates, and delivers data from a network of healthcare data partners, and is HIPAA compliant and AICPA SOC 2 certified. First-party open-source tooling supports cloud-optimized DICOM storage, parsing, and TensorFlow decode operations.
image: https://cdn.prod.website-files.com/6a0efc3b406bc66f7ce38ceb/6a23f11afb10f94703c4471c_favicon.png
layout: provider
modified: '2026-07-19'
name: Gradient Health
nav: Providers
network: true
overview: 'Gradient Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Imaging, Healthcare Data, Health AI, and DICOM.


  Gradient Health''s developer surface includes documentation, getting-started guide, engineering blog, signup flow, support, and 17 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 26.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gradient-health/gradient-health-2026-07-25T220201.png
security:
- kind: domain-security
  name: Gradient Health Domain Security
  slug: gradient-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gradient-health
tags:
- Company
- Medical Imaging
- Healthcare Data
- Health AI
- DICOM
- Machine Learning
- Data Platform
- Radiology
website: https://gradienthealth.io/
---
