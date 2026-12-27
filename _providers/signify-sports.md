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
  href: https://artifacts.apis.io/signify-sports/security/signify-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signify-sports-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.signify.ai
- group: company
  title: ''
  type: About
  url: https://www.signify.ai/about
- group: other
  title: ''
  type: ThreatMatrix
  url: https://www.signify.ai/threatmatrix
- group: other
  title: ''
  type: Services
  url: https://www.signify.ai/services
- group: other
  title: ''
  type: OnlineForensics
  url: https://www.signify.ai/online-forensics
- group: company
  title: ''
  type: Partners
  url: https://www.signify.ai/partners
- group: company
  title: ''
  type: Blog
  url: https://www.signify.ai/blog-feed
- group: company
  title: ''
  type: News
  url: https://www.signify.ai/news
- group: company
  title: ''
  type: Careers
  url: https://www.signify.ai/work-with-us
- group: operate
  title: ''
  type: Contact
  url: https://www.signify.ai/contact-us
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/signifygroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signifygroup
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/signifygroup
- group: other
  title: ''
  type: CompaniesHouse
  url: https://find-and-update.company-information.service.gov.uk/company/10814854
created: '2026-05-25'
description: Signify Group is a London, United Kingdom-based ethical data science firm founded in 2017 by co-founder and CEO Jonathan Hirshler, applying machine learning, natural language understanding, and open-source intelligence (OSINT) to social and digital media data. Its flagship service, Threat Matrix, is widely regarded as the leading platform for detecting, analysing, evidencing, and actioning online abuse and fixated threats directed at athletes, clubs, leagues, player unions, federations, brands, and other public figures. Threat Matrix scans incoming public messages across X (Twitter), Instagram, Facebook, and TikTok in 39+ languages, uses "augmented intelligence" (AI speed combined with trained human analyst nuance) to triage racist, sexist, homophobic, anti-semitic, islamophobic, gambling-driven, and personally targeted abuse, and produces evidence-grade reports with network mapping that can be used by platforms, police, sponsors, and protection teams. Customers and partners
  include the Professional Footballers' Association (PFA), Kick It Out, the International Tennis Federation (ITF) and WTA Tour covering c.8,300 players, the International Ski and Snowboard Federation (FIS) protecting 1,000+ athletes and officials, the Badminton World Federation (BWF), the NCAA, and Japan's 2026 World Baseball Classic squad. Signify also operates ShareScore (media coverage and social buzz analytics), Sports Insights (fan engagement and athlete insight analytics), and Online Forensics (brand reputation, OSINT investigations, and risk assurance). Signify is a private services firm with no public developer API, no public SDKs, and no public GitHub organization; engagement is via direct sales and managed service contracts with rights-holders, leagues, federations, and enterprise clients.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/signify-sports.png
layout: provider
modified: '2026-05-25'
name: Signify Group
nav: Providers
network: true
overview: 'Signify Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Online Abuse, Threat Intelligence, Content Moderation, and Athlete Protection.


  Signify Group''s developer surface includes engineering blog, product news, and 13 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.53
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/signify-sports/signify-sports-2026-06-20T193912.png
security:
- kind: domain-security
  name: Signify Group Domain Security
  slug: signify-sports-domain-security
  summary_line: TLSv1.3 · HSTS
slug: signify-sports
tags:
- Sports
- Online Abuse
- Threat Intelligence
- Content Moderation
- Athlete Protection
- Trust and Safety
- OSINT
- Open Source Intelligence
- Social Media Monitoring
- Hate Speech Detection
- Augmented Intelligence
- Natural Language Understanding
- Brand Protection
- Risk Management
- Data Science
website: https://www.signify.ai
---
