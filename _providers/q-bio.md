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
  url: https://q.bio
- group: company
  title: ''
  type: About
  url: https://q.bio/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://q.bio/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://q.bio/terms
- group: operate
  title: ''
  type: Support
  url: mailto:hello@q.bio
- group: start
  title: ''
  type: SignUp
  url: https://q.bio/book
- group: auth
  href: https://artifacts.apis.io/q-bio/security/q-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/q-bio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/q-bio/terms/q-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/q-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/q-bio/privacy/q-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/q-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/q-bio/eligibility/q-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/q-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/q-bio/ai-preferences/q-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/q-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/q-bio/data-license/q-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/q-bio-data-license.yml
created: '2026-07-17'
description: Q Bio is a Redwood City, California health-technology company offering the Q Exam and the Q Bio Health Dashboard, sold directly at its clinic and through enterprise partners. The Q Exam is a comprehensive preventive-health assessment that combines whole-body non-contrast MRI, 120+ blood biomarkers, analysis of 163 risk-relevant genes, wearable data, medical history, and board-certified physician review into a single longitudinal health baseline. Imaging is quantified by Constellation, the company's FDA-cleared AI image-analysis software that segments organs and measures anatomy, and results are stored in the Q Bio Health Dashboard for year-over-year comparison. Q Bio is a portfolio company of a16z. As of this enrichment pass the company publishes no public developer portal, API, documentation, or well-known discovery surface.
image: https://q.bio/favicon.ico
layout: provider
modified: '2026-07-20'
name: Q Bio
nav: Providers
network: true
overview: 'Q Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Preventive Health.


  Q Bio''s developer surface includes support, signup flow, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/q-bio/q-bio-2026-09-02T152404.png
security:
- kind: domain-security
  name: Q Bio Domain Security
  slug: q-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: q-bio
tags:
- Company
- Health
- Healthcare
- Digital Health
- Preventive Health
- Medical Imaging
- MRI
- Genomics
- Longevity
- Health Data
website: https://q.bio
---
