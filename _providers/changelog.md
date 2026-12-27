---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Changelog podcast RSS feed provides access to all episodes of The Changelog, a weekly podcast covering software development, open source, and the people and projects behind the code. The feed retu
  name: The Changelog Podcast RSS Feed
  slug: podcast-rss
- description: The Changelog Master Feed aggregates all Changelog podcast shows into a single RSS feed. This is the one-stop subscription for all developer-focused audio content produced by Changelog Media, includin
  name: Changelog Master Feed RSS
  slug: master-feed-rss
- description: The Changelog News RSS feed surfaces the latest developer news curated by the Changelog team. Changelog News is a weekly newsletter and short podcast covering what is happening in software development
  name: Changelog News RSS Feed
  slug: news-rss
- description: The Changelog platform is an open source Elixir and Phoenix application that powers changelog.com. The source code is publicly available on GitHub and includes the full CMS, podcast management, episod
  name: Changelog Open Source Platform (GitHub)
  slug: github-platform
artifact_total: 36
common:
- group: commercial
  href: https://artifacts.apis.io/changelog/plans/changelog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/changelog-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/changelog/rate-limits/changelog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/changelog-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/changelog/finops/changelog-finops.yml
  title: ''
  type: FinOps
  url: finops/changelog-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://changelog.com/feed
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/thechangelog/changelog.com/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/thechangelog/changelog.com/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/changelog/security/changelog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/changelog-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/changelog
- group: company
  title: Changelog Website
  type: Website
  url: https://changelog.com/
- group: other
  title: The Changelog Podcast
  type: Podcast
  url: https://changelog.com/podcast
- group: other
  title: Changelog Master Feed
  type: Podcast
  url: https://changelog.com/master
- group: company
  title: Changelog News
  type: Newsletter
  url: https://changelog.com/news
- group: other
  title: The Changelog RSS Feed
  type: RSSFeed
  url: https://changelog.com/podcast/feed
- group: other
  title: Changelog Master RSS Feed
  type: RSSFeed
  url: https://changelog.com/master/feed
- group: other
  title: Changelog News RSS Feed
  type: RSSFeed
  url: https://changelog.com/news/feed
- group: other
  title: Sponsor Changelog
  type: Sponsorship
  url: https://changelog.com/sponsor
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://changelog.com/privacy
- group: build
  title: Changelog on GitHub
  type: GitHub
  url: https://github.com/thechangelog
- group: other
  title: Changelog Open Source Platform
  type: Repository
  url: https://github.com/thechangelog/changelog.com
- group: other
  title: The Changelog on Apple Podcasts
  type: Podcast
  url: https://podcasts.apple.com/us/podcast/the-changelog-software-development-open-source/id341623264
- group: other
  title: The Changelog on Spotify
  type: Podcast
  url: https://open.spotify.com/show/5bBki72YeKSLUqyD94qsuJ
- group: other
  title: Changelog on X
  type: X
  url: https://x.com/changelog
- group: other
  title: Shows
  type: Shows
  url: ''
- group: other
  href: https://artifacts.apis.io/changelog/privacy/changelog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/changelog-privacy-policy.yml
created: '2026-03-24'
description: Changelog is a media company and podcast network for developers covering open source and software development. Founded by Adam Stacoviak and Jerod Santo, Changelog produces world-class developer podcasts including The Changelog, which features deep technical interviews and conversations with the people and teams driving open source software forward. Changelog also publishes a weekly developer news newsletter and operates an open source platform (changelog.com) built with Elixir and Phoenix.
features:
- name: Developer Podcasts
- name: Open Source Focus
- name: Weekly Newsletter
- name: Podcast Network
- name: RSS Feeds
- name: Master Feed
- name: Developer Community
- name: Episode Notes
- name: Guest Interviews
- name: Live Events
- name: Open Source Platform
- name: Elixir and Phoenix
- name: Sponsorships
finops:
- has_sources: false
  method: generated
  name: Changelog Finops
  primary_unit: request
  service_category: API
  slug: changelog-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/changelog.png
integrations:
- name: Apple Podcasts
- name: Spotify
- name: Overcast
- name: Pocket Casts
- name: RSS
- name: GitHub
- name: YouTube
- name: Fireside
layout: provider
modified: '2026-10-06'
name: Changelog
nav: Providers
network: true
overview: 'Changelog is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Community, Media, Open Source, and Podcasts.


  Changelog''s developer surface includes GitHub presence and 22 more developer resources.'
plans:
- name: Changelog Plans Pricing
  plan_count: 3
  slug: changelog-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Changelog Rate Limits
  slug: changelog-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 11.9
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/changelog/changelog-2026-06-20T174212.png
security:
- kind: domain-security
  name: Changelog Domain Security
  slug: changelog-domain-security
  summary_line: TLSv1.3 · DMARC
slug: changelog
tags:
- Developer Community
- Media
- Open Source
- Podcasts
use_cases:
- name: Developer Education
- name: Open Source Promotion
- name: Podcast Distribution
- name: Newsletter Aggregation
- name: Developer News Consumption
- name: Conference and Event Coverage
- name: Sponsor Content Distribution
website: https://changelog.com/
---
