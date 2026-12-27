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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.edukita.com
- group: company
  title: ''
  type: About
  url: https://www.edukita.com/our-story
- group: company
  title: ''
  type: Blog
  url: https://www.edukita.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edukita.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edukita.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/edukita/security/edukita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edukita-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/edukita/terms/edukita-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edukita-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edukita/privacy/edukita-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edukita-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edukita/eligibility/edukita-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edukita-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/edukita/data-license/edukita-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edukita-data-license.yml
created: '2026-07-17'
description: Edukita (PT Edukita Budaya Cinta Belajar) is an Indonesian education company founded during the COVID-19 pandemic by Peter Gumulia and Sean Widjaja on the belief that high-quality education should be accessible to all. It teaches skills that matter through playful but powerful learning, delivering programs online, through six physical learning centers across Greater Jakarta (Bintaro, Bogor, BSD, Depok, Gading Serpong), and blended (Rumah Belajar Edukita). Programs span English with native speakers, early childhood development, Japanese mathematics, and professional upskilling for young students, families, adult learners, and corporate training. Edukita is a portfolio company of 500 Global. It exposes no public developer API surface at this time; this profile captures its identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/edukita.png
layout: provider
modified: '2026-07-19'
name: Edukita
nav: Providers
network: true
overview: 'Edukita is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and English Language Learning.


  Edukita''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edukita/edukita-2026-07-25T212916.png
security:
- kind: domain-security
  name: Edukita Domain Security
  slug: edukita-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: edukita
tags:
- Company
- Education
- EdTech
- E-Learning
- English Language Learning
- Early Childhood Development
- Professional Development
- Tutoring
- Indonesia
website: https://www.edukita.com
---
