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
  url: https://www.atmosphere.tv/
- group: operate
  title: ''
  type: Support
  url: https://help.atmosphere.tv/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.atmosphere.tv/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.atmosphere.tv/blogs
- group: start
  title: ''
  type: SignUp
  url: https://www.atmosphere.tv/signup
- group: start
  title: ''
  type: Login
  url: https://admin.atmosphere.tv/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atmosphere.tv/legal/terms/business
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atmosphere.tv/legal/privacy
- group: company
  title: ''
  type: Press
  url: https://www.atmosphere.tv/press
- group: company
  title: ''
  type: Careers
  url: https://www.atmosphere.tv/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.atmosphere.tv/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.atmosphere.tv/faq
- group: operate
  href: https://artifacts.apis.io/atmosphere/changelog/atmosphere-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atmosphere-changelog.yml
- group: agent
  href: https://artifacts.apis.io/atmosphere/well-known/atmosphere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atmosphere-well-known.yml
- group: design
  href: https://artifacts.apis.io/atmosphere/conformance/atmosphere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atmosphere-conformance.yml
- group: auth
  href: https://artifacts.apis.io/atmosphere/security/atmosphere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atmosphere-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atmosphere/llms/atmosphere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atmosphere-llms.txt
created: '2026-08-02'
description: Atmosphere (Atmosphere TV) is an Austin, Texas streaming television platform built for businesses rather than households. Spun out of Chive Media Group (theCHIVE) in 2019, it delivers free, ad-supported, audio-optional short-form channels - CHIVE TV, Atmosphere Sports, Happy TV, Nostalgia TV and partner channels - to bars, restaurants, gyms and health clubs, hotels, airports, medical waiting rooms, salons, casinos and other out-of-home venues over a streaming player and Android TV app. Alongside the channel lineup it sells a digital-signage product for venue-owned promotions, Atmosphere Trivia for in-venue engagement, a Business Manager mobile app for controlling screens, and an advertising network that monetizes those venue screens as connected-TV and digital-out-of-home inventory. Atmosphere raised a $65M Series D in February 2023 at a $1B valuation led by Sageview Capital with Valor Equity Partners and S3 Ventures. Atmosphere publishes no public developer API, SDK, or machine-readable
  API contract; api.atmosphere.tv is an undocumented first-party backend serving its own apps and venue console, and its shares trade on the private secondary market.
image: https://images.prismic.io/atmosphere-marketing/Z-rWmHdAxsiBwI2C_Landing-Primary.png?auto=format,compress
layout: provider
modified: '2026-08-02'
name: Atmosphere
nav: Providers
network: true
overview: 'Atmosphere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Streaming, Television, and Advertising.


  Atmosphere''s developer surface includes support, getting-started guide, engineering blog, signup flow, FAQ, changelog, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 18.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atmosphere/atmosphere-2026-08-07T161852.png
security:
- kind: domain-security
  name: Atmosphere Domain Security
  slug: atmosphere-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atmosphere
tags:
- Company
- Media
- Streaming
- Television
- Advertising
- Digital Signage
- Out-of-Home
- Entertainment
- Hospitality
- Connected TV
website: https://www.atmosphere.tv/
---
