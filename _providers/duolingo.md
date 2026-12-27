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
- group: auth
  title: ''
  type: Security
  url: https://www.duolingo.com/privacy
- group: other
  href: https://artifacts.apis.io/duolingo/hosts/duolingo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duolingo-hosts.yml
- group: other
  href: https://artifacts.apis.io/duolingo/vendors/duolingo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duolingo-vendors.yml
- group: build
  href: https://artifacts.apis.io/duolingo/packages/duolingo-packages.yml
  title: ''
  type: SDKs
  url: packages/duolingo-packages.yml
- group: build
  href: https://artifacts.apis.io/duolingo/packages/duolingo-packages.yml
  title: ''
  type: Packages
  url: packages/duolingo-packages.yml
- group: auth
  href: https://artifacts.apis.io/duolingo/security/duolingo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duolingo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duolingo/security/duolingo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duolingo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.duolingo.com
- group: other
  title: ''
  type: SuperDuolingo
  url: https://www.duolingo.com/super
- group: other
  title: ''
  type: DuolingoMax
  url: https://www.duolingo.com/max
- group: other
  title: ''
  type: DuolingoEnglishTest
  url: https://englishtest.duolingo.com
- group: other
  title: ''
  type: DuolingoEnglishTestForInstitutions
  url: https://englishtest.duolingo.com/institutions
- group: other
  title: ''
  type: DuolingoForSchools
  url: https://schools.duolingo.com
- group: other
  title: ''
  type: DuolingoABC
  url: https://www.duolingo.com/abc
- group: other
  title: ''
  type: DuolingoMath
  url: https://www.duolingo.com/math
- group: other
  title: ''
  type: DuolingoMusic
  url: https://www.duolingo.com/music
- group: other
  title: ''
  type: Company
  url: https://www.duolingo.com/info
- group: company
  title: ''
  type: Newsroom
  url: https://blog.duolingo.com
- group: other
  title: ''
  type: Research
  url: https://research.duolingo.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/duolingo
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.duolingo.com
- group: other
  title: ''
  type: SECFilings
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001562088
- group: company
  title: ''
  type: Careers
  url: https://careers.duolingo.com
- group: operate
  title: ''
  type: Support
  url: https://support.duolingo.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/duolingo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duolingo
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@duolingo
- group: company
  title: ''
  type: Blog
  url: https://blog.duolingo.com/rss/
coverage:
  checked: '2026-12-08'
  detail: Developer pages are served as a JavaScript single‑page app with no static spec endpoints.
  evidence:
  - status: 200
    url: https://www.duolingo.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: 'Duolingo (NASDAQ: DUOL) is a Pittsburgh, Pennsylvania based learning technology company best known for the Duolingo language-learning app, the world''s most-downloaded education app, offering courses in more than 40 languages including Spanish, English, French, German, Italian, Portuguese, Japanese, and Chinese. Founded in 2011 by Luis von Ahn and Severin Hacker, Duolingo has expanded its consumer learning footprint beyond languages with Duolingo Math, Duolingo Music, a newly rolled-out Chess course, and Duolingo ABC for early literacy, all delivered through the same gamified, streak- driven mobile experience. The Company also operates the Duolingo English Test, a digital English-proficiency exam accepted by thousands of higher- education institutions, certification programs, and government agencies worldwide as an alternative to TOEFL and IELTS. Duolingo monetizes through Super Duolingo and Duolingo Max subscriptions, in-app advertising, in-app purchases, and Duolingo English
  Test fees. The company surpassed 50 million daily active users in Q3 2025 and reported 41% revenue growth in Q2 2025. Duolingo does not publish an official public developer API, SDK, or developer portal; integrations with the Duolingo English Test (score-send to institutional CRMs such as Slate) are handled through a private API-key program negotiated directly with accepting institutions. Community- maintained reverse-engineered clients exist against the unofficial https://www.duolingo.com/api/1 surface but are not endorsed by Duolingo.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duolingo.png
layout: provider
modified: '2026-05-25'
name: Duolingo
nav: Providers
network: true
overview: 'Duolingo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Language Learning, Education, EdTech, Mobile Learning, and Gamification.


  Duolingo''s developer surface includes GitHub presence, support, YouTube channel, engineering blog, and 24 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duolingo/duolingo-2026-07-25T212508.png
security:
- kind: domain-security
  name: Duolingo Domain Security
  slug: duolingo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Duolingo Vulnerability Disclosure
  slug: duolingo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: duolingo
tags:
- Language Learning
- Education
- EdTech
- Mobile Learning
- Gamification
- Language Assessment
- English Proficiency
- Math Learning
- Music Learning
- Early Literacy
- Consumer App
- Subscription
website: https://www.duolingo.com
---
