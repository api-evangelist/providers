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
  href: https://artifacts.apis.io/brilliant-org/security/brilliant-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brilliant-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brilliant.org
- group: learn
  title: ''
  type: Courses
  url: https://brilliant.org/courses/
- group: commercial
  title: ''
  type: Pricing
  url: https://brilliant.org/subscribe/
- group: other
  title: ''
  type: Gift
  url: https://brilliant.org/gift-premium/
- group: other
  title: ''
  type: Educators
  url: https://brilliant.org/educators/
- group: company
  title: ''
  type: About
  url: https://brilliant.org/about/
- group: company
  title: ''
  type: Careers
  url: https://brilliant.org/careers/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.brilliant.org/en/
- group: operate
  title: ''
  type: Help
  url: https://brilliant.org/help/
- group: other
  title: ''
  type: Wiki
  url: https://brilliant.org/wiki/
- group: company
  title: ''
  type: Blog
  url: https://blog.brilliant.org/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/brilliant-learn-by-doing/id913335252
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=org.brilliant.android
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brilliant.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brilliant.org/privacy/
- group: other
  title: ''
  type: CCPAPolicy
  url: https://brilliant.org/ccpa-policy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/brilliantorg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brilliant-org
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/brilliantorg
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/brilliantorg/
- group: other
  title: ''
  type: EducatorApply
  url: https://educator.brilliant.org/apply
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@brilliantorg
- group: operate
  title: ''
  type: Support
  url: mailto:help@brilliant.org
- group: commercial
  href: https://artifacts.apis.io/brilliant-org/terms/brilliant-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brilliant-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brilliant-org/privacy/brilliant-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brilliant-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brilliant-org/eligibility/brilliant-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brilliant-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brilliant-org/ai-preferences/brilliant-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brilliant-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brilliant-org/data-license/brilliant-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brilliant-org-data-license.yml
created: '2026-05-25'
description: Brilliant is an online learning platform for interactive STEM education, covering mathematics, computer science, data, and science. Headquartered in San Francisco and used by over ten million learners worldwide, Brilliant pairs guided, problem-first lessons with adaptive practice that blends classic intelligent tutoring systems, machine-learning recommender systems, and natural-language conversations. The platform is delivered through brilliant.org and native iOS and Android apps, with a freemium model and a Brilliant Premium subscription that unlocks the full course catalog, including expanding AI-powered features such as personalized tutoring conversations and on-the-fly generation of interactive content. Brilliant operates as a direct-to-consumer subscription business with an educator program for classroom access; it does not publish a public developer API, SDK, or partner integration program, and the `github.com/brilliant` org on GitHub is an unrelated namespace of personal
  projects rather than an official Brilliant presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brilliant-org.png
layout: provider
modified: '2026-08-08'
name: Brilliant
nav: Providers
network: true
overview: 'Brilliant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Learning, E-Learning, Education, STEM, and Mathematics.


  Brilliant''s developer surface includes pricing, engineering blog, YouTube channel, support, and 25 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 18.4
      score: 11.0
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brilliant-org/brilliant-org-2026-06-20T173709.png
security:
- kind: domain-security
  name: Brilliant Domain Security
  slug: brilliant-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brilliant-org
tags:
- Learning
- E-Learning
- Education
- STEM
- Mathematics
- Computer Science
- Data Science
- Science
- Interactive Learning
- Adaptive Learning
- Intelligent Tutoring
- Artificial Intelligence
- EdTech
- Consumer Subscription
- Mobile Learning
website: https://brilliant.org
---
