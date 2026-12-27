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
- group: auth
  href: https://artifacts.apis.io/art19/security/art19-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/art19-domain-security.yml
- group: design
  href: https://artifacts.apis.io/art19/lifecycle/art19-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/art19-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.art19.com/
- group: agent
  href: https://artifacts.apis.io/art19/llms/art19-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/art19-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/art19
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://art19.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://art19.com/contact
- group: company
  title: ''
  type: Website
  url: https://art19.com/
- group: other
  href: https://artifacts.apis.io/art19/privacy/art19-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/art19-privacy-policy.yml
created: '2026-07-17'
description: Art19 (ART19, Inc.) is a podcast hosting, distribution, and monetization platform, and an Amazon company. It provides publishers, networks, and enterprises with a content management system for audio, automated RSS feed generation, dynamic ad insertion and targeting through its WarpFeed feed technology, and an embeddable Web Player. The platform serves podcast delivery, analytics, and advertising workflows at scale. Art19 does not currently publish a public developer API, SDK, or documentation portal; its public presence consists of a marketing site, a contact page, a privacy policy, and a system status page tracking CMS, RSS, WarpFeed, and Web Player availability.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/art19.png
layout: provider
modified: '2026-07-18'
name: Art19
nav: Providers
network: true
overview: 'Art19 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Podcasts, Podcast Hosting, and Audio.


  Art19''s developer surface includes support and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/art19/art19-2026-07-25T201315.png
security:
- kind: domain-security
  name: Art19 Domain Security
  slug: art19-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: art19
tags:
- Company
- Enterprise
- Podcasts
- Podcast Hosting
- Audio
- Advertising
- Monetization
- Media
- Content Distribution
website: https://art19.com/
---
