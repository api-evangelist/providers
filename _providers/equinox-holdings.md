---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 5 published API entries'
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
api_count: 8
apis:
- description: 'The flagship luxury fitness club brand. Operates more than 300 clubs across major U.S. cities, plus London, Toronto, and Vancouver. Offers signature group fitness, personal training (EFTI-certified), '
  name: Equinox Fitness Clubs
  slug: equinox-fitness-clubs
- description: Boutique indoor rhythm cycling brand acquired by Equinox in 2011. Forty-five-minute candlelit cycling classes set to music, with locations in New York, the Hamptons, Chicago, Los Angeles, and other U.
  name: SoulCycle
  provenance: unpublished
  slug: soulcycle
- description: 'Luxury hospitality brand positioned as "The Pioneer of Performance Luxury." Operates properties in New York City (33 Hudson Yards), with additional destinations announced in Amaala (Saudi Arabia) and '
  name: Equinox Hotels
  slug: equinox-hotels
- description: Equinox-owned boutique yoga studio brand operating premium yoga studios in New York, Hong Kong, Shanghai, Taipei, and Singapore. Offers a wide range of yoga styles, teacher training, and workshops. Co
  name: Pure Yoga
  provenance: unpublished
  slug: pure-yoga
- description: Equinox Holdings' value-tier gym brand operating low-cost monthly memberships at locations across the U.S. Northeast and select markets. In 2024 Blink Fitness filed for Chapter 11 bankruptcy and locat
  name: Blink Fitness
  slug: blink-fitness
- description: Consumer streaming fitness app delivering live and on-demand classes across SoulCycle, Pure Yoga, Precision Run, [solidcore], TB12, Equinox, and HeadStrong programming. Available on iOS and Android wi
  name: Equinox+
  slug: equinox
- description: Ultra-luxury, invitation-only tier of Equinox membership offering hyper-personalized coaching, recovery, nutrition, and concierge services at select flagship clubs. Membership is private and not openl
  name: E by Equinox
  slug: e-by-equinox
- description: Equinox-owned indoor running concept and class format offered both inside Equinox clubs and as on-demand programming on Equinox+. No public API surface.
  name: Precision Run
  provenance: unpublished
  slug: precision-run
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/equinox-holdings/security/equinox-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equinox-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.equinox.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.equinox.com/the-company
- group: company
  title: ''
  type: Careers
  url: https://careers.equinox.com
- group: company
  title: ''
  type: Press
  url: https://press.equinox.com
- group: commercial
  title: ''
  type: Privacy
  url: https://www.equinox.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.equinox.com/terms-of-use
- group: operate
  title: ''
  type: ContactUs
  url: https://www.equinox.com/contact-us
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Equinox
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/equinox
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Equinox
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/equinoxfitness
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/equinox
created: 2026-05-22
description: Equinox Holdings is a privately held luxury lifestyle and fitness company majority-owned by Related Companies. Its portfolio spans high-end fitness clubs (Equinox), boutique indoor cycling (SoulCycle), yoga (Pure Yoga), value-tier gyms (Blink Fitness), luxury hospitality (Equinox Hotels), and a consumer streaming fitness app (Equinox+). The group operates more than 300 club facilities across the United States, Canada, and the United Kingdom and is positioned around the tagline "It's not fitness. It's life." Equinox Holdings does not publish a public developer program, OpenAPI specification, SDKs, or a GitHub organization; all consumer experiences are delivered through its native iOS/Android apps and websites, with no documented partner or open API surface.
image: https://avatars.githubusercontent.com/u/equinox-holdings
layout: provider
modified: '2026-07-25'
name: Equinox Holdings
nav: Providers
network: true
overview: 'Equinox Holdings is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Luxury, Health, Wellness, and Hospitality.


  Equinox Holdings'' developer surface includes privacy policy, YouTube channel, and 11 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.88
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/equinox-holdings/equinox-holdings-2026-06-20T180804.png
security:
- kind: domain-security
  name: Equinox Holdings Domain Security
  slug: equinox-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: equinox-holdings
tags:
- Fitness
- Luxury
- Health
- Wellness
- Hospitality
- Hotels
- Yoga
- Cycling
- Personal Training
- Mobile App
- Streaming
- Consumer
- Membership
- Lifestyle
website: https://www.equinox.com
---
