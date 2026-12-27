---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/arivihan/security/arivihan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arivihan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arivihan.com/about
- group: company
  title: ''
  type: Blog
  url: https://arivihan.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://arivihan.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arivihan.com/t-and-c
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arivihan.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/arivihan/terms/arivihan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arivihan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arivihan/privacy/arivihan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arivihan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arivihan/eligibility/arivihan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arivihan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arivihan/ai-preferences/arivihan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arivihan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arivihan/data-license/arivihan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arivihan-data-license.yml
created: '2026-07-17'
description: Arivihan is an Indian EdTech company operating an AI-based, fully automated online learning platform that gives each K-12 school student a personalized "tutor in their pocket." It targets low- and middle-income families and students in Tier 2+ cities, delivering interactive, personalized lectures and doubt resolution in vernacular languages at roughly 10% of typical coaching fees. Products include the DoubtBuzzter mobile app and the tutor-prod / InstantGuru doubt-resolution web platform. The company was surfaced as a portfolio company of accel and prosus-ventures. No public API or developer surface was found during enrichment; this remains a consumer-facing product profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arivihan.png
layout: provider
modified: '2026-07-18'
name: Arivihan
nav: Providers
network: true
overview: 'Arivihan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, EdTech, and E-Learning.


  Arivihan''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 11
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
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arivihan/arivihan-2026-07-25T201154.png
security:
- kind: domain-security
  name: Arivihan Domain Security
  slug: arivihan-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: arivihan
tags:
- Company
- Artificial Intelligence
- Education
- EdTech
- E-Learning
- Tutoring
- India
website: https://arivihan.com/about
---
