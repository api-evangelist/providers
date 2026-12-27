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
  url: https://aifleet.com
- group: company
  title: ''
  type: About
  url: https://aifleet.com/about
- group: company
  title: ''
  type: Blog
  url: https://aifleet.com/insights
- group: operate
  title: ''
  type: Support
  url: https://aifleet.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aifleet.com/privacy
- group: auth
  href: https://artifacts.apis.io/ai-fleet/security/ai-fleet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-fleet-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theaifleet
- group: other
  href: https://artifacts.apis.io/ai-fleet/privacy/ai-fleet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-fleet-privacy-policy.yml
created: '2026-07-17'
description: Aifleet (aifleet.com) is a technology-driven, full-stack trucking carrier founded in 2020 and headquartered in Austin, Texas. The company describes itself as the first full-stack, AI-driven carrier, pairing company drivers with proprietary AI algorithms and its own Transportation Management System (TMS) to optimize truck utilization, routing, load matching, fuel usage, and scheduling across the roughly $400B U.S. freight sector. Aifleet emphasizes a driver-centric model — better pay, predictable schedules, and reduced wait times — alongside shipper-facing services with proactive tracking updates and predictive ETAs. It has raised roughly $50M since founding (Series A 2021, venture round 2023, Series B 2024) from investors including Obvious Ventures, Ibex Investors, Volvo Group Venture Capital, Compound, and Heron Rock. Aifleet is a logistics service provider rather than a developer-facing API platform; as of this profile it publishes no public API, developer portal, SDKs, or
  OpenAPI definition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ai-fleet.png
layout: provider
modified: '2026-07-17'
name: AI Fleet
nav: Providers
network: true
overview: 'AI Fleet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trucking, Logistics, Freight, and Transportation.


  AI Fleet''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-fleet/ai-fleet-2026-07-25T195335.png
security:
- kind: domain-security
  name: AI Fleet Domain Security
  slug: ai-fleet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ai-fleet
tags:
- Company
- Trucking
- Logistics
- Freight
- Transportation
- Supply Chain
- Freight Tech
- Artificial Intelligence
website: https://aifleet.com
---
