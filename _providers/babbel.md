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
  href: https://artifacts.apis.io/babbel/security/babbel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babbel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.babbel.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.babbel.com/about-us
- group: other
  title: ''
  type: BabbelForBusiness
  url: https://business.babbel.com
- group: other
  title: ''
  type: BabbelLive
  url: https://www.babbel.com/learn-languages-online-with-live-classes
- group: other
  title: ''
  type: Magazine
  url: https://www.babbel.com/en/magazine
- group: other
  title: ''
  type: Podcasts
  url: https://www.babbel.com/podcasts
- group: company
  title: ''
  type: Press
  url: https://press.babbel.com
- group: company
  title: ''
  type: Careers
  url: https://careers.babbel.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/babbel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/babbel-com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/babbel
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@babbel
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/babbel.languages
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/babbel
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.babbel.com
- group: commercial
  title: ''
  type: Privacy
  url: https://www.babbel.com/privacy
- group: commercial
  title: ''
  type: Terms
  url: https://www.babbel.com/terms
- group: company
  title: ''
  type: Blog
  url: https://cms.babbel.news/feed/?post_type=english_edition
- group: other
  href: https://artifacts.apis.io/babbel/privacy/babbel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/babbel-privacy-policy.yml
created: '2026-05-25'
description: Babbel is a Berlin, Germany-based language learning company founded in 2007 by Thomas Holl, Markus Witte, Lorenz Heine, and Toine Diepstraten. It operates one of the world's first online language-learning platforms, offering structured, conversation-focused courses in 14 languages including Spanish, French, German, Italian, Portuguese, Russian, Polish, Swedish, Norwegian, Danish, Dutch, Turkish, Indonesian, and English. The Babbel product suite includes the core subscription Babbel App with interactive bite-sized lessons, speech recognition, and AI conversation partners; Babbel Live for online classes with certified teachers; Babbel for Business for enterprise language training; Babbel Podcasts and Babbel Magazine for supplemental content; and Babbel Videos on YouTube. The company has sold over 25 million subscriptions and reports that 92% of users improved their proficiency in two months, with effectiveness studies conducted by Michigan State University, Yale University, and
  CUNY. Babbel maintains an additional office in New York City and is privately held. Babbel's revenue model is direct-to-consumer subscriptions (monthly, annual, lifetime tiers) plus enterprise B2B licensing through Babbel for Business; there is no public developer API, SDK, or open-source learner content. The Babbel GitHub organization publishes internal infrastructure tooling (Terraform AWS modules, Puma plugins, OkHttp AWS signing, GitHub Actions) but no consumer-facing API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/babbel.png
layout: provider
modified: '2026-05-25'
name: Babbel
nav: Providers
network: true
overview: 'Babbel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Language Learning, Education, EdTech, E-Learning, and Mobile Learning.


  Babbel''s developer surface includes GitHub presence, YouTube channel, privacy policy, terms of service, engineering blog, and 15 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/babbel/babbel-2026-06-20T172914.png
security:
- kind: domain-security
  name: Babbel Domain Security
  slug: babbel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: babbel
tags:
- Language Learning
- Education
- EdTech
- E-Learning
- Mobile Learning
- Subscription
- Consumer
- Enterprise Training
- Speech Recognition
- Conversational AI
website: https://www.babbel.com
---
