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
api_count: 1
apis:
- description: Developer platform offering payment, job, housing, local services, risk control, marketing, and social capabilities.
  name: 58 Open Platform
  slug: 58-open-platform
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/58com/hosts/58com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/58com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://passport.58.com/login/?path=https://employer.58.com/index?spm=sousuo_zhaoren
- group: auth
  href: https://artifacts.apis.io/58com/security/58com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/58com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.58.com/
- group: company
  title: ''
  type: Website
  url: https://www.58.com/
coverage:
  checked: '2026-12-19'
  detail: Open platform page provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC contracts were found.
  evidence:
  - status: 302
    url: https://api.58.com/openapi.json
  - status: 302
    url: https://api.58.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 58.com (58同城, "58 Tongcheng") is China's largest online classifieds and local-services marketplace, often called the "Chinese Craigslist." Founded in 2005 and headquartered in Beijing, it operates listings across recruitment and jobs, real estate and housing (Anjuke), used goods (Zhuanzhuan), automobiles, local services, and yellow-pages business directories. Formerly listed on the NYSE (WUBA), it was taken private in 2020 by a Warburg Pincus / General Atlantic consortium. Its 58 Open Platform (open.58.com) exposes payment, recruitment/jobs data, housing, local-service information, security risk-control, marketing, and social capabilities to approved third-party partners via reviewed developer accounts and API keys. Backed historically by DCM Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/58com.png
layout: provider
modified: '2026-07-17'
name: 58.com
nav: Providers
network: true
overview: 58.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Classifieds, Marketplace, and Real Estate.
random_paper: 28
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/58com/58com-2026-07-25T181216.png
security:
- kind: domain-security
  name: 58.com Domain Security
  slug: 58com-domain-security
  summary_line: TLSv1.3
slug: 58com
tags:
- Company
- Consumer
- Classifieds
- Marketplace
- Real Estate
- Recruiting
- Local Services
- China
website: https://www.58.com/
---
