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
api_count: 2
apis:
- description: RSS feed providing the latest articles and news from The New Stack covering cloud native, DevOps, AI, and open source technologies. Feed follows RSS 2.0 with Dublin Core and WordPress content extensio
  name: The New Stack RSS Feed
  slug: rss
- description: RSS feed for The New Stack podcast, featuring discussions with developers, engineers, and operations professionals building at-scale architectures. Hosted on Simplecast.
  name: The New Stack Podcast Feed
  slug: podcast-rss
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/the-new-stack/plans/the-new-stack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-new-stack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-new-stack/rate-limits/the-new-stack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-new-stack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-new-stack/finops/the-new-stack-finops.yml
  title: ''
  type: FinOps
  url: finops/the-new-stack-finops.yml
- group: auth
  href: https://artifacts.apis.io/the-new-stack/security/the-new-stack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-new-stack-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thenewstack
- group: company
  title: The New Stack Website
  type: Website
  url: https://thenewstack.io/
- group: company
  title: About
  type: About
  url: https://thenewstack.io/about-and-contact-info/
- group: other
  title: RSS Feeds
  type: RSS
  url: https://thenewstack.io/rss-feeds/
- group: other
  title: Main RSS Feed
  type: RSS
  url: https://thenewstack.io/feed/
- group: company
  title: Newsletter
  type: Newsletter
  url: https://thenewstack.io/newsletter/
- group: other
  title: Podcasts
  type: Podcast
  url: https://thenewstack.io/podcasts/
- group: other
  title: Podcast on Simplecast
  type: Podcast
  url: https://thenewstack.simplecast.com/
- group: other
  title: Podcast on Spotify
  type: Podcast
  url: https://open.spotify.com/show/2nj1mpDb9jxHxi9vjZvDdk
- group: other
  title: Contribute
  type: Contribute
  url: https://thenewstack.io/contributions/
- group: other
  title: Sponsorship
  type: Sponsorship
  url: https://thenewstack.io/sponsorship/
- group: other
  title: Events
  type: Events
  url: https://thenewstack.io/events/
- group: learn
  title: Webinars
  type: Webinars
  url: https://thenewstack.io/webinars/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://thenewstack.io/privacy-policy/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/thenewstack
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/the-new-stack
- group: company
  title: Facebook
  type: Facebook
  url: https://www.facebook.com/thenewstack/
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/thenewstack
- group: other
  href: https://artifacts.apis.io/the-new-stack/privacy/the-new-stack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-new-stack-privacy-policy.yml
created: '2024-01-01'
description: The New Stack is a tech media platform covering cloud native, DevOps, AI, and open source technologies, providing news, analysis, podcasts, webinars, and ebooks for developers, software engineers, and operations professionals. Public data access is available via RSS feeds for articles and podcasts.
examples:
- key_count: 3
  name: The New Stack Rss Feed Example
  slug: the-new-stack-rss-feed-example
finops:
- has_sources: false
  method: generated
  name: The New Stack Finops
  primary_unit: request
  service_category: API
  slug: the-new-stack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-new-stack.png
json_schemas:
- name: The New Stack RSS Article Item
  property_count: 8
  slug: the-new-stack-article
json_structures:
- name: The New Stack Rss Feed Structure
  property_count: 0
  slug: the-new-stack-rss-feed-structure
jsonld:
- class_count: 1
  name: The New Stack Context
  property_count: 17
  slug: the-new-stack-context
layout: provider
modified: '2026-05-03'
name: The New Stack
nav: Providers
network: true
overview: 'The New Stack is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, DevOps, Media, and Technology News.


  The The New Stack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The New Stack''s developer surface includes YouTube channel and 22 more developer resources.'
plans:
- name: The New Stack Plans Pricing
  plan_count: 3
  slug: the-new-stack-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: The New Stack Rate Limits
  slug: the-new-stack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The New Stack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: the-new-stack-jsonschema-spectral-rules
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-new-stack/the-new-stack-2026-06-20T195228.png
security:
- kind: domain-security
  name: The New Stack Domain Security
  slug: the-new-stack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: the-new-stack
tags:
- Cloud-Native
- DevOps
- Media
- Technology News
website: https://thenewstack.io/
---
