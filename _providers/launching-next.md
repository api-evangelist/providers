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
api_count: 1
apis:
- description: Launching Next provides an RSS feed for the latest startup listings published on the platform. The feed allows developers, aggregators, and readers to programmatically consume new startup entries as t
  name: Launching Next RSS Feed
  slug: rss-feed
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/launching-next/plans/launching-next-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launching-next-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/launching-next/rate-limits/launching-next-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launching-next-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launching-next/finops/launching-next-finops.yml
  title: ''
  type: FinOps
  url: finops/launching-next-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.launchingnext.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.launchingnext.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/launching-next/security/launching-next-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launching-next-domain-security.yml
- group: company
  title: Launching Next Website
  type: Website
  url: https://www.launchingnext.com/
- group: start
  title: Submit a Startup
  type: Portal
  url: https://www.launchingnext.com/submit/
- group: other
  title: Launching Next RSS Feed
  type: RSSFeed
  url: https://www.launchingnext.com/feed/
- group: other
  title: Launching Next on X
  type: X
  url: https://x.com/LaunchingNext
created: '2026-03-24'
description: Launching Next is a startup discovery and submission platform that publishes daily listings of new and trending tech startups and side projects worldwide. Founded as a long-running startup directory, the platform has featured over 45,000 startups and side projects, making it a go-to resource for founders, investors, and early adopters looking to discover what is being built next. Entrepreneurs can submit their startups for free, with an optional paid fast-track review.
finops:
- has_sources: false
  method: generated
  name: Launching Next Finops
  primary_unit: request
  service_category: API
  slug: launching-next-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/launching-next.png
layout: provider
modified: '2026-10-06'
name: Launching Next
nav: Providers
network: true
overview: 'Launching Next is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Discovery, Product Launch, and Startups.


  Launching Next''s developer surface includes engineering blog, developer portal, and 8 more developer resources.'
plans:
- name: Launching Next Plans Pricing
  plan_count: 3
  slug: launching-next-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Launching Next Rate Limits
  slug: launching-next-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 9.3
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
screenshot: https://apis.io/screenshots/launching-next/launching-next-2026-06-20T184328.png
security:
- kind: domain-security
  name: Launching Next Domain Security
  slug: launching-next-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: launching-next
tags:
- Discovery
- Product Launch
- Startups
website: https://www.launchingnext.com/
---
