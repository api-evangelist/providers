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
- group: company
  title: ''
  type: Website
  url: https://www.dream11.com
- group: company
  title: ''
  type: About
  url: https://www.dream11.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.dream11.com/games/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dream11.com/games/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dream11.com/games/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.dream11engineering.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dream11
- group: auth
  href: https://artifacts.apis.io/dream11/security/dream11-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dream11-domain-security.yml
created: '2026-07-17'
description: Dream11 is India's largest fantasy sports platform, operated by Sporta Technologies Private Limited and part of the Dream Sports group founded in 2008 by Harsh Jain and Bhavit Sheth and headquartered in Mumbai. Launched as a freemium fantasy game in 2012, it lets 140 million-plus users draft virtual teams and compete in free and paid contests across cricket, football, kabaddi, basketball and hockey, scoring on the real-world performance of the athletes they pick. Dream11 is a consumer, mobile-first product with no public consumer API program; its engineering organization does maintain public open-source infrastructure (Kong rate-limiter and circuit-breaker plugins, the Odin deployment tool) on GitHub and publishes an engineering blog.
image: https://d11.s3.us-east-1.amazonaws.com/d11-static-pages/social_platform_preview.png
layout: provider
modified: '2026-07-18'
name: Dream11
nav: Providers
network: true
overview: 'Dream11 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Fantasy Sports, Sports, and Mobile.


  Dream11''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/dream11/dream11-2026-07-25T212352.png
security:
- kind: domain-security
  name: Dream11 Domain Security
  slug: dream11-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dream11
tags:
- Company
- Gaming
- Fantasy Sports
- Sports
- Mobile
- Entertainment
- India
website: https://www.dream11.com
---
