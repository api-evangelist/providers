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
  href: https://artifacts.apis.io/kohls/security/kohls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kohls-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KohlsTechnology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kohls-department-stores
- group: company
  title: ''
  type: Website
  url: https://www.kohls.com
description: Kohl's is an American department store retail chain selling apparel, footwear, beauty, accessories, home goods, and other merchandise through stores and e-commerce.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kohls.png
layout: provider
modified: '2026-04-28'
name: Kohls
nav: Providers
network: true
overview: Kohls is profiled on the [APIs.io](https://apis.io/) network.
press:
- date: ''
  title: Kohl's Corp. uses AI to improve app, personalize offers for ...
  url: https://www.jsonline.com/story/money/business/2025/12/02/kohls-corp-uses-ai-to-improve-app-personalize-offers-for-growth/87514373007/
- date: ''
  title: Kohl's Is Working Smarter With Artificial Intelligence
  url: https://corporate.kohls.com/news/the-four-technologies-to-know-kohls-is-working-smarter-with-artificial-intelligence
- date: ''
  title: Black Enterprise Magazine's Post
  url: https://www.linkedin.com/posts/black-enterprise_kohls-corporation-named-michael-j-bender-activity-7400202007925551104-HbM1
- date: ''
  title: New Uses For Your Mobile Device
  url: https://corporate.kohls.com/news/the-four-technologies-to-know-new-uses-for-your-mobile-device
- date: ''
  title: Kohl's, Inc.
  url: https://chainstoreage.com/company/kohls-inc
random_paper: 25
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 1.2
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
screenshot: https://apis.io/screenshots/kohls/kohls-2026-08-07T171314.png
security:
- kind: domain-security
  name: Kohls Domain Security
  slug: kohls-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kohls
website: https://www.kohls.com
---
