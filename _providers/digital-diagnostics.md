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
- group: company
  title: ''
  type: Website
  url: https://digitaldiagnostics.com
- group: operate
  title: ''
  type: Support
  url: https://www.digitaldiagnostics.com/contact/get-support/
- group: company
  title: ''
  type: Blog
  url: https://www.digitaldiagnostics.com/resources/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitaldiagnostics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitaldiagnostics.com/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/digital-diagnostics/llms/digital-diagnostics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digital-diagnostics-llms.txt
- group: agent
  href: https://artifacts.apis.io/digital-diagnostics/well-known/digital-diagnostics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digital-diagnostics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/digital-diagnostics/security/digital-diagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digital-diagnostics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/digital-diagnostics/terms/digital-diagnostics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digital-diagnostics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digital-diagnostics/privacy/digital-diagnostics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digital-diagnostics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digital-diagnostics/eligibility/digital-diagnostics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digital-diagnostics-eligibility.yml
created: '2026-07-17'
description: Digital Diagnostics is a healthcare AI company based in Coralville, Iowa, founded by Dr. Michael Abramoff. It builds autonomous artificial-intelligence diagnostic systems that make a medical diagnosis at the point of care without requiring a physician to interpret the result. Its flagship product, LumineticsCore (formerly IDx-DR), was the first FDA-cleared autonomous AI diagnostic system and detects diabetic retinopathy from fundus images in about 30 seconds, reimbursed under CPT code 92229 and integrated with EHR systems such as Epic. A companion product, SphereDx, provides securely hosted diagnostic result management. The company is a portfolio company of 8vc and is researching additional indications including glaucoma, age-related macular degeneration, cardiovascular, and neurodegenerative disease detection via retinal imaging. Digital Diagnostics emphasizes ethical, equitable AI ("AI the right way") and holds ISO 13485:2016 quality-management certification. As of this profile
  the company publishes no public developer API, SDK, or developer portal.
image: https://www.digitaldiagnostics.com/wp-content/uploads/2022/03/Digital-Diagnostics-Logo.png
layout: provider
modified: '2026-07-18'
name: Digital Diagnostics
nav: Providers
network: true
overview: 'Digital Diagnostics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Medical Diagnostics, and Diabetic Retinopathy.


  Digital Diagnostics'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digital-diagnostics/digital-diagnostics-2026-07-25T212014.png
security:
- kind: domain-security
  name: Digital Diagnostics Domain Security
  slug: digital-diagnostics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: digital-diagnostics
tags:
- Company
- Healthcare
- Artificial Intelligence
- Medical Diagnostics
- Diabetic Retinopathy
- Autonomous AI
- Ophthalmology
- Medical Devices
website: https://digitaldiagnostics.com
---
