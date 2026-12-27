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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amap.com/home/terms/
- group: operate
  href: https://artifacts.apis.io/autonavi/changelog/autonavi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autonavi-changelog.yml
- group: agent
  href: https://artifacts.apis.io/autonavi/llms/autonavi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autonavi-llms.txt
- group: other
  href: https://artifacts.apis.io/autonavi/hosts/autonavi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autonavi-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://lbs.amap.com/faq/account/registered
- group: company
  title: ''
  type: Newsroom
  url: https://lbs.amap.com/news
- group: auth
  href: https://artifacts.apis.io/autonavi/security/autonavi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autonavi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lbs.amap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://amap.com/ssr/doc
- group: docs
  title: ''
  type: APIReference
  url: https://lbs.amap.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://amap.com/ssr/doc
- group: operate
  title: ''
  type: Support
  url: https://amap.com/ssr/doc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terms.alicdn.com/legal-agreement/terms/privacy_policy_full/20250314145608599/20250314145608599.html
coverage:
  checked: '2026-11-15'
  detail: API spec endpoint https://api.amap.com/openapi.json returns a WAF block page, preventing access to the OpenAPI document.
  evidence:
  - status: 200
    url: https://api.amap.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-15'
description: AutoNavi (Amap) operates the Gaode (高德) mapping platform, providing online map search, route planning, traffic, public transit, and location-based services across China. The company offers a comprehensive Open Platform with APIs for geocoding, POI search, navigation, weather, logistics, and more, serving developers, enterprises, and automotive partners. Its services are accessible via the https://lbs.amap.com/ developer portal and related documentation.
image: https://www.amap.com/assets/img/logo.png
layout: provider
modified: '2026-11-15'
name: AutoNavi (Amap)
nav: Providers
network: true
overview: 'AutoNavi (Amap) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mapping, Location Services, and China.


  AutoNavi (Amap)''s developer surface includes changelog, signup flow, documentation, API reference, getting-started guide, support, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autonavi/autonavi-2026-12-08T193422.png
security:
- kind: domain-security
  name: AutoNavi (Amap) Domain Security
  slug: autonavi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: autonavi
tags:
- Company
- Mapping
- Location Services
- China
website: https://amap.com/
---
