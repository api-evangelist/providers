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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 8
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://alternativeto.net/feeds/news/
- group: auth
  href: https://artifacts.apis.io/alternativeto/security/alternativeto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alternativeto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alternativeto.net/
- group: company
  title: ''
  type: About
  url: https://alternativeto.net/about/
- group: operate
  title: ''
  type: FAQ
  url: https://alternativeto.net/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alternativeto.net/about/privacy/
- group: company
  title: ''
  type: News
  url: https://alternativeto.net/news/all/
- group: company
  title: ''
  type: Blog
  url: https://blog.alternativeto.net/
- group: start
  title: ''
  type: SignUp
  url: https://alternativeto.net/signup/
- group: other
  title: ''
  type: X
  url: https://x.com/alternativeto
- group: company
  title: ''
  type: Mastodon
  url: https://mastodon.social/@alternativeto
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alternativeto.net/
- group: agent
  href: https://artifacts.apis.io/alternativeto/well-known/alternativeto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alternativeto-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alternativeto/llms/alternativeto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alternativeto-llms.txt
- group: design
  href: https://artifacts.apis.io/alternativeto/lifecycle/alternativeto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alternativeto-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/alternativeto/privacy/alternativeto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alternativeto-privacy-policy.yml
created: '2024-01-01'
description: AlternativeTo is a crowdsourced software discovery platform that helps users find alternatives to software products based on user recommendations across desktop, mobile, and web applications. The platform does not currently offer a public API, but provides partner integration opportunities for software vendors.
features:
- description: Crowdsourced database of software alternatives with user voting, ratings, and comparisons across web, desktop, and mobile platforms.
  name: Software Alternative Discovery
- description: Filter alternatives by platform (Windows, Mac, Linux, Android, iPhone, Online) and license type (open source, free, commercial).
  name: Platform Filtering
- description: Community-driven reviews and rating system for software products with likes and alternative recommendations.
  name: User Reviews and Ratings
- description: Vendor-managed software listings with features, screenshots, and links for software discovery and comparison.
  name: Software Vendor Listings
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alternativeto.png
layout: provider
modified: '2026-10-06'
name: AlternativeTo
nav: Providers
network: true
overview: 'AlternativeTo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Alternatives, Reviews, Software Discovery, and Software Directory.


  AlternativeTo''s developer surface includes FAQ, product news, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 19.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alternativeto/alternativeto-2026-07-25T195828.png
security:
- kind: domain-security
  name: AlternativeTo Domain Security
  slug: alternativeto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: alternativeto
tags:
- Alternatives
- Reviews
- Software Discovery
- Software Directory
use_cases:
- description: Find alternatives to discontinued, expensive, or unavailable software products based on crowdsourced community recommendations.
  name: Software Discovery
- description: Discover free and open source alternatives to commercial software products with platform filtering and license search.
  name: Open Source Alternatives
- description: Software vendors can list their products on AlternativeTo to reach users searching for alternatives to competing products.
  name: Vendor Software Listing
website: https://alternativeto.net/
---
