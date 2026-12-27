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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.streamloots.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.streamloots.com/
- group: operate
  title: ''
  type: Support
  url: https://support.streamloots.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.streamloots.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.streamloots.com/#register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.streamloots.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.streamloots.com/privacy
- group: auth
  href: https://artifacts.apis.io/streamloots/security/streamloots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamloots-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/streamloots/security/streamloots-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/streamloots-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.streamloots.com/vulnerability-disclosure
- group: commercial
  href: https://artifacts.apis.io/streamloots/terms/streamloots-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/streamloots-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/streamloots/privacy/streamloots-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/streamloots-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/streamloots/eligibility/streamloots-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/streamloots-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/streamloots/data-license/streamloots-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/streamloots-data-license.yml
created: '2026-07-17'
description: Streamloots is a monetization platform for live-streaming creators and their communities, originally surfaced as a portfolio company of Bessemer Venture Partners. It lets streamers turn viewers into paying supporters through interactive collectible Cards that trigger on-stream moments, plus Subscriptions, Auctions, a Marathon goal timer, and Tips. The platform works across Twitch, YouTube, Kick, Facebook, and Trovo, offers creator-favorable revenue splits and bi-monthly payouts, and provides fraud protection, a points store, and browser/OBS alert overlays. Streamloots runs a backend API at api.streamloots.com that powers its apps and Twitch Extension, but does not publish a public developer API, OpenAPI specification, or developer portal.
image: https://static.streamloots.com/1ee0e8bc-5be9-4cd0-ae7f-f2ceb707ab44/favicons/apple-icon-57x57.png
layout: provider
modified: '2026-10-06'
name: Streamloots
nav: Providers
network: true
overview: 'Streamloots is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Creator Economy, Live Streaming, and Monetization.


  Streamloots'' developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.44
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/streamloots/streamloots-2026-09-02T161004.png
security:
- kind: domain-security
  name: Streamloots Domain Security
  slug: streamloots-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Streamloots Vulnerability Disclosure
  slug: streamloots-vulnerability-disclosure
  summary_line: no policy recorded
slug: streamloots
tags:
- Company
- Vertical Software
- Creator Economy
- Live Streaming
- Monetization
- Payments
- Twitch
- Gaming
website: https://www.streamloots.com/
---
