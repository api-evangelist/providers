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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.audible.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/audible/security/audible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audible-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.audible.com
- group: company
  title: ''
  type: Blog
  url: https://www.audible.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.audible.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.audible.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.audible.com/legal/conditions-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.audible.com/legal/privacy-notice
- group: build
  href: https://artifacts.apis.io/audible/packages/audible-packages.yml
  title: ''
  type: Packages
  url: packages/audible-packages.yml
- group: commercial
  href: https://artifacts.apis.io/audible/terms/audible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audible/eligibility/audible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audible-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/audible/data-license/audible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audible-data-license.yml
created: '2026-07-17'
description: Audible is an Amazon-owned online audiobook, podcast, and spoken-word entertainment service. It sells and streams audiobooks, Audible Originals, and podcasts through membership plans and a la carte purchases, delivered via web, iOS, Android, Alexa, and Kindle apps. Audible does not operate a public developer program or documented API — its catalog, library, and playback endpoints are a private internal API consumed by its own first-party apps. Community projects (the mkb79/Audible Python library, audible-cli, and omarroth/audible.cr) reverse-engineer that internal API; none are first-party or officially supported. This profile catalogs Audible's public web, help, and legal surface plus the unofficial client ecosystem.
image: https://www.audible.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Audible
nav: Providers
network: true
overview: 'Audible is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Audiobooks, Podcasts, and Entertainment.


  Audible''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audible/audible-2026-07-25T201650.png
security:
- kind: domain-security
  name: Audible Domain Security
  slug: audible-domain-security
  summary_line: TLSv1.3 · DMARC
slug: audible
tags:
- Company
- Consumer
- Audiobooks
- Podcasts
- Entertainment
- Media
- Streaming
- Amazon
website: https://www.audible.com
---
