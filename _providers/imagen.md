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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://imagen.ai
- group: operate
  title: ''
  type: Support
  url: https://imagen.ai/help/
- group: company
  title: ''
  type: Blog
  url: https://imagen.ai/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagen.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagen.ai/terms-of-use/
- group: company
  title: ''
  type: Careers
  url: https://imagen.ai/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/imagen-technologies
- group: auth
  title: ''
  type: Compliance
  url: https://imagen.ai/security-policy/
- group: design
  href: https://artifacts.apis.io/imagen/conformance/imagen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imagen-conformance.yml
- group: auth
  href: https://artifacts.apis.io/imagen/security/imagen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/imagen-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/imagen/security/imagen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagen-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/imagen/terms/imagen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imagen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imagen/privacy/imagen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imagen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imagen/compliance/imagen-compliance.yml
  title: ''
  type: Attestations
  url: compliance/imagen-compliance.yml
- group: other
  href: https://artifacts.apis.io/imagen/eligibility/imagen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imagen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imagen/ai-preferences/imagen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imagen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/imagen/data-license/imagen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imagen-data-license.yml
created: '2026-07-17'
description: Imagen (Imagen Technologies) is an AI-enabled, sub-specialized diagnostic imaging partner for independent practices, hospitals, and health systems. It combines in-clinic imaging equipment, FDA-cleared AI algorithms, and a 24/7 teleradiology network of fellowship-trained, board-certified specialists to deliver rapid, accurate radiology interpretations, plus advanced analytics for care-gap identification. Imagen operates across 23 states, serving roughly 3.5 million patients, and is backed by GV and Threshold Ventures. The company publishes a security program covering SOC 2 Type II, the HITRUST CSF, and HIPAA. Imagen Technologies exposes no public developer API surface at this time. (Note the distinct namesake company Imagen AI, imagen-ai.com, an AI photo-editing product that does publish an API and SDK.)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imagen.png
layout: provider
modified: '2026-07-19'
name: Imagen
nav: Providers
network: true
overview: 'Imagen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Healthcare, Radiology, and Medical Imaging.


  Imagen''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitech
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/imagen/imagen-2026-07-25T222118.png
security:
- kind: domain-security
  name: Imagen Domain Security
  slug: imagen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Imagen Trust Center
  slug: imagen-trust-center
  summary_line: SOC 2 Type II, HITRUST CSF, HIPAA
slug: imagen
tags:
- Company
- Frontier Tech
- Healthcare
- Radiology
- Medical Imaging
- Teleradiology
- Artificial Intelligence
- Diagnostics
website: https://imagen.ai
---
