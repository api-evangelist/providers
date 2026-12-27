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
api_count: 3
apis:
- description: Software Engineering Daily provides RSS podcast feeds for its main episode stream as well as topic-specific feeds. These standard podcast RSS feeds are compatible with all major podcast clients includ
  name: Software Engineering Daily Podcast RSS Feed
  slug: podcast-rss-feed
- description: The Software Engineering Daily Backend API is an open-source REST API that powers the platform's web, iOS, and Android front ends. Built with Node.js, MongoDB, and Redis, it provides endpoints for acc
  name: Software Engineering Daily Backend API
  slug: backend-api
- description: The Software Engineering Daily mobile application is an open-source React Native app available on iOS and Android. It provides access to the full episode catalog, topic-specific feeds, bookmarking, an
  name: Software Engineering Daily Mobile App
  slug: mobile-app
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/software-engineering-daily/plans/software-engineering-daily-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/software-engineering-daily-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/software-engineering-daily/rate-limits/software-engineering-daily-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/software-engineering-daily-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/software-engineering-daily/finops/software-engineering-daily-finops.yml
  title: ''
  type: FinOps
  url: finops/software-engineering-daily-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SoftwareEngineeringDaily/software-engineering-daily-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/SoftwareEngineeringDaily/software-engineering-daily-api/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/SoftwareEngineeringDaily/software-engineering-daily-api/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/SoftwareEngineeringDaily/software-engineering-daily-api/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/software-engineering-daily/security/software-engineering-daily-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/software-engineering-daily-domain-security.yml
- group: company
  title: Software Engineering Daily Website
  type: Website
  url: https://softwareengineeringdaily.com/
- group: company
  title: About Software Engineering Daily
  type: About
  url: https://softwareengineeringdaily.com/about/
- group: commercial
  title: Premium Membership
  type: Pricing
  url: https://softwareengineeringdaily.com/premium/
- group: other
  title: Main Podcast RSS Feed
  type: RSSFeed
  url: https://softwareengineeringdaily.com/feed/podcast/
- group: other
  title: Topic RSS Feeds
  type: RSSFeeds
  url: https://softwareengineeringdaily.com/2017/07/05/new-topic-feeds/
- group: build
  title: Backend API Repository
  type: GitHubRepository
  url: https://github.com/SoftwareEngineeringDaily/software-engineering-daily-api
- group: docs
  title: API Getting Started Guide
  type: Documentation
  url: https://softwareengineeringdaily.github.io/Backend/gettingstarted/
- group: other
  title: Software Engineering Daily on Apple Podcasts
  type: Podcast
  url: https://podcasts.apple.com/podcast/software-engineering-daily/id1019576853
- group: other
  title: Software Engineering Daily on Spotify
  type: Podcast
  url: https://open.spotify.com/show/6UCtBYL29hwhw4YbTdX83N
- group: other
  title: Software Engineering Daily on X
  type: X
  url: https://twitter.com/software_daily
- group: company
  title: Software Engineering Daily on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/software-engineering-daily
- group: build
  title: Software Engineering Daily on GitHub
  type: GitHubOrganization
  url: https://github.com/softwareengineeringdaily
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://softwareengineeringdaily.com/tos/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://softwareengineeringdaily.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/software-engineering-daily/privacy/software-engineering-daily-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/software-engineering-daily-privacy-policy.yml
created: '2026-03-24'
description: Software Engineering Daily is a podcast and media platform dedicated to covering software engineering topics through daily technical interviews and discussions. Founded by Jeff Meyerson in 2015, the platform publishes episodes five days a week featuring conversations with software engineers, startup founders, and technology leaders on topics ranging from distributed systems, cloud computing, databases, and programming languages to AI, machine learning, and the business of software. The platform also offers a membership program for premium content and provides open-source backend and mobile apps for community development.
examples:
- key_count: 13
  name: Software Engineering Daily Episode Example
  slug: software-engineering-daily-episode-example
finops:
- has_sources: false
  method: generated
  name: Software Engineering Daily Finops
  primary_unit: request
  service_category: API
  slug: software-engineering-daily-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/software-engineering-daily.png
json_schemas:
- name: Episode
  property_count: 13
  slug: software-engineering-daily-episode
json_structures:
- name: Software Engineering Daily Episode Structure
  property_count: 0
  slug: software-engineering-daily-episode-structure
jsonld:
- class_count: 19
  name: Software Engineering Daily Context
  property_count: 7
  slug: software-engineering-daily-context
layout: provider
modified: '2026-05-02'
name: Software Engineering Daily
nav: Providers
network: true
overview: 'Software Engineering Daily is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Podcasts, Software Engineering, Technical Content, and Open Source.


  The Software Engineering Daily catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Software Engineering Daily''s developer surface includes pricing, documentation, and 21 more developer resources.'
plans:
- name: Software Engineering Daily Plans Pricing
  plan_count: 3
  slug: software-engineering-daily-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Software Engineering Daily Rate Limits
  slug: software-engineering-daily-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Software Engineering Daily — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: software-engineering-daily-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: base
      contribution: 2.62
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 23.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.14
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 26.1
  provenance: null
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
screenshot: https://apis.io/screenshots/software-engineering-daily/software-engineering-daily-2026-06-20T194137.png
security:
- kind: domain-security
  name: Software Engineering Daily Domain Security
  slug: software-engineering-daily-domain-security
  summary_line: TLSv1.3 · DMARC
slug: software-engineering-daily
tags:
- Media
- Podcasts
- Software Engineering
- Technical Content
- Open Source
website: https://softwareengineeringdaily.com/
---
