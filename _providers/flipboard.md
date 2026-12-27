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
- description: Flipboard supports RSS feeds as the primary integration mechanism for publishers and content creators. Publishers can submit RSS feeds to be featured as Flipboard Magazines, enabling content distribut
  name: Flipboard RSS Feeds
  slug: rss-feeds
- description: Flipboard has implemented the ActivityPub protocol, making its content available to the broader Fediverse. Starting in 2023, Flipboard began federating its magazines and curators via ActivityPub, allo
  name: Flipboard ActivityPub
  slug: activitypub
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/flipboard/plans/flipboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flipboard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flipboard/rate-limits/flipboard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flipboard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flipboard/finops/flipboard-finops.yml
  title: ''
  type: FinOps
  url: finops/flipboard-finops.yml
- group: auth
  href: https://artifacts.apis.io/flipboard/security/flipboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipboard-domain-security.yml
- group: company
  title: Flipboard Website
  type: Website
  url: https://flipboard.com/
- group: company
  title: About Flipboard
  type: About
  url: https://about.flipboard.com/
- group: start
  title: For Publishers
  type: Portal
  url: https://about.flipboard.com/forpublishers/
- group: docs
  title: RSS Guidelines
  type: Documentation
  url: https://about.flipboard.com/rss-guidelines/
- group: other
  title: Feed Validator
  type: Validator
  url: https://feedvalidator.flipboard.com/
- group: company
  title: Flipboard Engineering Blog
  type: Blog
  url: https://engineering.flipboard.com/
- group: build
  title: Flipboard on GitHub
  type: GitHubOrganization
  url: https://github.com/Flipboard
- group: build
  title: ActivityPub Implementation
  type: GitHubRepository
  url: https://github.com/Flipboard/activitypub
- group: operate
  title: Help Center
  type: Support
  url: https://flipboard.helpshift.com/hc/en/
- group: operate
  title: Contact Us
  type: Contact
  url: https://flipboard.helpshift.com/hc/en/1-flipboard/contact-us/
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://about.flipboard.com/terms-of-service/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://about.flipboard.com/privacy-policy/
- group: other
  title: Cookie Policy
  type: CookiePolicy
  url: https://about.flipboard.com/cookie-policy/
- group: docs
  title: Community Guidelines
  type: CommunityGuidelines
  url: https://about.flipboard.com/community-guidelines/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/flipboard
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/flipboard
- group: company
  title: Facebook
  type: Facebook
  url: https://www.facebook.com/flipboard
- group: commercial
  href: https://artifacts.apis.io/flipboard/terms/flipboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flipboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flipboard/privacy/flipboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flipboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flipboard/eligibility/flipboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flipboard-eligibility.yml
created: '2024-01-01'
description: Flipboard is a content curation and social magazine platform that aggregates articles, videos, and social media posts into personalized, magazine-style feeds. Founded in 2010, Flipboard allows users to curate content into magazines around topics of interest and follow curators and publishers. Flipboard has embraced open web standards, implementing ActivityPub to federate with the Fediverse and supporting RSS for publisher content distribution.
finops:
- has_sources: false
  method: generated
  name: Flipboard Finops
  primary_unit: request
  service_category: API
  slug: flipboard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flipboard.png
layout: provider
modified: '2026-04-28'
name: Flipboard
nav: Providers
network: true
overview: 'Flipboard is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ActivityPub, Content Curation, Digital Publishing, Fediverse, and News.


  Flipboard''s developer surface includes developer portal, documentation, engineering blog, support, and 20 more developer resources.'
plans:
- name: Flipboard Plans Pricing
  plan_count: 3
  slug: flipboard-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Flipboard Rate Limits
  slug: flipboard-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 51.8
    operational_transparency: 11.9
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flipboard/flipboard-2026-06-20T181315.png
security:
- kind: domain-security
  name: Flipboard Domain Security
  slug: flipboard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flipboard
tags:
- ActivityPub
- Content Curation
- Digital Publishing
- Fediverse
- News
- RSS
- Social Media
website: https://flipboard.com/
---
