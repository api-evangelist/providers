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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/turo/security/turo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/turo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/turo/security/turo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turo.com
- group: build
  title: ''
  type: HostTools
  url: https://turo.com/us/en/host-tools
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.turo.com
- group: company
  title: ''
  type: Blog
  url: https://turo.com/blog
- group: company
  title: ''
  type: Partnerships
  url: https://turo.com/blog/tag/partnerships/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turo.com/us/en/policies/privacy
- group: company
  title: ''
  type: Careers
  url: https://turo.com/us/en/careers
- group: company
  title: ''
  type: AboutUs
  url: https://turo.com/us/en/about
- group: company
  title: ''
  type: Press
  url: https://press.turo.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/turo
- group: build
  title: ''
  type: GitHubOpenSource
  url: https://github.com/open-turo
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/turo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turo
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/turo-better-than-car-rental/id458315326
- group: other
  title: ''
  type: PlayStore
  url: https://play.google.com/store/apps/details?id=com.relayrides.android.relayrides
- group: other
  href: https://artifacts.apis.io/turo/privacy/turo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/turo-privacy-policy.yml
created: '2026-05-25'
description: Turo is a San Francisco-headquartered peer-to-peer car sharing marketplace operating in the United States, Canada, the United Kingdom, France, and Australia. The platform lets vehicle owners (hosts) list their cars for rent and lets travelers (guests) book those vehicles directly through the Turo app or website, with Turo handling identity verification, insurance, protection plans, payments, and trust and safety on top of the host's inventory. The marketplace covers economy cars, SUVs, trucks, vans, exotic and classic vehicles, and EVs across more than 14,000 cities, and offers contactless Turo Go vehicles where supported. Turo's revenue model is a marketplace take-rate against each trip plus protection plan and ancillary fees, supported by an integrated host operations stack (calendar, pricing, messaging, and earnings) and a guest mobile and web booking experience. Turo does not currently expose a public developer API, SDK, or partner developer portal. The only third-party-facing
  surface was a now-deprecated ChatGPT plugin (chatgpt.turo.com) launched in 2023 and sunset alongside OpenAI's plugins program in 2024. Integrations with connected-car platforms such as Smartcar are negotiated directly rather than through self-serve developer onboarding, and Turo's public GitHub presence (github.com/turo, github.com/open-turo) is limited to internal engineering tooling, GitHub Actions, ESLint configs, and language-specific libraries rather than a public marketplace API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turo.png
layout: provider
modified: '2026-05-25'
name: Turo
nav: Providers
network: true
overview: 'Turo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Car Sharing, Peer-to-Peer, Marketplace, Mobility, and Travel.


  Turo''s developer surface includes engineering blog, GitHub presence, and 16 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.91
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
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/turo/turo-2026-10-11T131256.png
security:
- kind: domain-security
  name: Turo Domain Security
  slug: turo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Turo Vulnerability Disclosure
  slug: turo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: turo
tags:
- Car Sharing
- Peer-to-Peer
- Marketplace
- Mobility
- Travel
- Transportation
- Car Rental
- Connected Vehicles
- Automotive
- Hosts
- Trips
website: https://turo.com
---
