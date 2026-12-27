---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: build
  title: Nugit Engineering
  type: GitHubOrganization
  url: https://github.com/nugit
- group: build
  href: https://artifacts.apis.io/nugit/packages/nugit-packages.yml
  title: Nugit first-party public packages (internal tooling only — no API SDK)
  type: Packages
  url: packages/nugit-packages.yml
coverage:
  checked: '2026-08-13'
  detail: Nugit is dead and its domain has been taken over — https://nugit.co/ now returns 200 serving an Indonesian online-gambling doorway page (ALEXISTOGEL), www.nugit.co redirects cross-site to an unrelated German business, and nugit.io is parked for sale, leaving the dormant github.com/nugit org (45 repos, no API contract, last substantive commit 2023) as the company's only surviving public surface.
  evidence:
  - status: 200
    url: https://nugit.co/
  - status: 200
    url: https://www.nugit.co/
  - status: 404
    url: https://nugit.co/openapi.json
  - status: 404
    url: https://nugit.co/.well-known/agent-card.json
  - status: 404
    url: https://nugit.co/llms.txt
  - status: 403
    url: https://nugit.io/
  - status: 200
    url: https://api.github.com/orgs/nugit
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Nugit was a Singapore-based data-storytelling and marketing-analytics company, founded in 2013 and backed by 500 Global. Its product pulled marketing, advertising and web-analytics data from multiple sources and used natural language generation to turn it into automated narrative reports and visual "data stories" for brand and agency teams. Nugit never published a public developer API, portal, reference or machine-readable specification, and the company is now defunct: the nugit.co domain has been lost to an unrelated registrant and serves an online gambling / SEO-spam site. The only surviving first-party surface is the dormant github.com/nugit engineering organization.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nugit.png
layout: provider
modified: '2026-08-13'
name: Nugit
nav: Providers
network: true
overview: Nugit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Data Storytelling, Marketing Analytics, and Reporting.
random_paper: 31
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nugit/nugit-2026-08-07T185721.png
slug: nugit
tags:
- Company
- Analytics
- Data Storytelling
- Marketing Analytics
- Reporting
- Singapore
---
