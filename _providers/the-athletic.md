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
  href: https://artifacts.apis.io/the-athletic/security/the-athletic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-athletic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theathletic.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheAthletic
created: '2026-07-17'
description: The Athletic is a subscription-based digital sports media company founded in 2016 by Alex Mather and Adam Hansmann, offering in-depth, ad-light coverage of national and local professional and college sports through a large staff of beat writers and columnists. Acquired by The New York Times Company in 2022, The Athletic delivers written articles, newsletters, podcasts, and live coverage across its website and mobile apps. As of this enrichment pass The Athletic does not publish a public developer API, developer portal, SDKs, or machine-readable API specifications; its GitHub organization contains only forks of open-source engineering tooling rather than any public API product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-athletic.png
layout: provider
modified: '2026-07-21'
name: The Athletic
nav: Providers
network: true
overview: The Athletic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Media, News, and Journalism.
random_paper: 12
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.67
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/the-athletic/the-athletic-2026-09-02T163320.png
security:
- kind: domain-security
  name: The Athletic Domain Security
  slug: the-athletic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-athletic
tags:
- Company
- Sports
- Media
- News
- Journalism
- Subscription
- Content
- Publishing
website: https://theathletic.com
---
