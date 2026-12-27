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
  href: https://artifacts.apis.io/atom-learning/security/atom-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atom-learning-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atomlearning.com/
- group: company
  title: ''
  type: About
  url: https://www.atomlearning.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.atomlearning.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atomlearning.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.atomlearning.com/register-course
- group: start
  title: ''
  type: Login
  url: https://app.atomlearning.com/public/
- group: operate
  title: ''
  type: Support
  url: https://www.atomlearning.com/help-centre
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.atomlearning.com/help-centre
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atomlearning.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atomlearning.com/privacy
- group: commercial
  href: https://artifacts.apis.io/atom-learning/terms/atom-learning-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atom-learning-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atom-learning/privacy/atom-learning-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atom-learning-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atom-learning/eligibility/atom-learning-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atom-learning-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/atom-learning/data-license/atom-learning-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atom-learning-data-license.yml
created: '2026-07-17'
description: Atom Learning is a UK edtech company providing an online, adaptive exam-preparation and learning platform for children aged 7 to 16. Its consumer product, Atom Home, delivers personalised practice, unlimited mock tests with instant marking, and progress tracking for 11+ grammar and independent-school entrance exams (GL, CEM, CSSE, ISEB), CAT4, Key Stage 2 SATs, and GCSE revision. Its schools product, Atom School, gives teachers curriculum-mapped resources and assessment tools and is used by over 1,000 schools. Founded by educators and assessment specialists, Atom has supported hundreds of thousands of families as a lower-cost alternative to private tutoring. The company was surfaced as a SoftBank Vision Fund portfolio company and added to the API Evangelist network. It publishes a consumer web/app product surface but no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atom-learning.png
layout: provider
modified: '2026-07-18'
name: Atom Learning
nav: Providers
network: true
overview: 'Atom Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Education, Exam Preparation, and 11 Plus.


  Atom Learning''s developer surface includes engineering blog, pricing, signup flow, support, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atom-learning/atom-learning-2026-07-25T201558.png
security:
- kind: domain-security
  name: Atom Learning Domain Security
  slug: atom-learning-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atom-learning
tags:
- Company
- EdTech
- Education
- Exam Preparation
- 11 Plus
- Adaptive Learning
- Assessment
- K-12
- United Kingdom
website: https://www.atomlearning.com/
---
