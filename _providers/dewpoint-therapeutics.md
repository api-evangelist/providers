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
  href: https://artifacts.apis.io/dewpoint-therapeutics/security/dewpoint-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dewpoint-therapeutics-domain-security.yml
- group: company
  title: Dewpoint Therapeutics Website
  type: Website
  url: https://dewpointx.com/
- group: company
  title: About Dewpoint Therapeutics
  type: About
  url: https://dewpointx.com/about-us/
- group: company
  title: News
  type: Blog
  url: https://dewpointx.com/news/
- group: operate
  title: Contact
  type: Support
  url: https://dewpointx.com/contact/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://dewpointx.com/terms/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://dewpointx.com/privacy/
- group: company
  title: Careers
  type: Careers
  url: https://dewpointx.com/careers/
- group: commercial
  href: https://artifacts.apis.io/dewpoint-therapeutics/terms/dewpoint-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dewpoint-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dewpoint-therapeutics/privacy/dewpoint-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dewpoint-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dewpoint-therapeutics/eligibility/dewpoint-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dewpoint-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dewpoint-therapeutics/ai-preferences/dewpoint-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dewpoint-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dewpoint-therapeutics/data-license/dewpoint-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dewpoint-therapeutics-data-license.yml
created: '2026-07-17'
description: Dewpoint Therapeutics is a biotechnology company applying the emerging science of biomolecular condensates to drug discovery. Founded in 2018 and headquartered in Boston, Massachusetts, with an additional research site in Dresden, Germany, Dewpoint has built an AI-powered, end-to-end platform (ERSA, powered by ERSAi) spanning target discovery, condensate-modulating (c-mod) drug discovery, optimization, and development. Its pipeline targets previously undruggable diseases across oncology, neurodegeneration, cardiopulmonary, and virology, with collaborations including Bayer, Novo Nordisk, Evotec, and Chemify. Dewpoint is a General Catalyst portfolio company; it operates internal research platforms and the open CD-CODE condensate knowledge platform (condensates.com), but does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dewpoint-therapeutics.png
layout: provider
modified: '2026-07-18'
name: Dewpoint Therapeutics
nav: Providers
network: true
overview: 'Dewpoint Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Pharmaceuticals, and Life Sciences.


  Dewpoint Therapeutics'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/dewpoint-therapeutics/dewpoint-therapeutics-2026-07-25T211831.png
security:
- kind: domain-security
  name: Dewpoint Therapeutics Domain Security
  slug: dewpoint-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dewpoint-therapeutics
tags:
- Company
- Biotechnology
- Drug Discovery
- Pharmaceuticals
- Life Sciences
- Biomolecular Condensates
- Artificial Intelligence
- Oncology
- Neurodegeneration
website: https://dewpointx.com/
---
