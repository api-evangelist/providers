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
  type: Blog
  url: https://www.auto1-group.com/news/
- group: auth
  href: https://artifacts.apis.io/auto1/security/auto1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auto1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auto1-group.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auto1-oss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auto1-group.com/privacy/
created: '2026-07-17'
description: AUTO1 Group is Europe's leading digital automotive platform for buying, selling, and financing used cars, headquartered in Berlin, Germany. It operates the B2B wholesale marketplace AUTO1.com (used by 60,000+ professional car dealers across 30+ European countries), the consumer retail brand Autohero, and the consumer purchasing service wirkaufendeinauto.de (with localized variants across Europe). The group combines inspection, logistics, documentation, and digital financing into an end-to-end remarketing and retail platform. AUTO1 Group publishes open-source engineering work through its auto1-oss GitHub organization, but does not expose a public developer API, developer portal, or published API documentation; this profile therefore captures verified company identity and domain-security posture only. Surfaced as a SoftBank Vision Fund portfolio company and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/auto1.png
layout: provider
modified: '2026-10-06'
name: Auto1
nav: Providers
network: true
overview: 'Auto1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Automotive, Used Cars, and Marketplace.


  Auto1''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auto1/auto1-2026-07-25T201815.png
security:
- kind: domain-security
  name: Auto1 Domain Security
  slug: auto1-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: auto1
tags:
- Company
- Consumer
- Automotive
- Used Cars
- Marketplace
- Remarketing
- Financing
- E-Commerce
- Europe
website: https://www.auto1-group.com/
---
