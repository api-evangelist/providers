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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/meteolux/security/meteolux-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/meteolux-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/meteolux/hosts/meteolux-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meteolux-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.meteolux.lu/fr/rss/news
- group: auth
  href: https://artifacts.apis.io/meteolux/security/meteolux-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meteolux-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meteolux/security/meteolux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meteolux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meteolux.lu/
- group: docs
  title: ''
  type: Documentation
  url: https://www.meteolux.lu/fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.meteolux.lu/fr/aide/contact/
- group: operate
  title: ''
  type: Support
  url: https://www.meteolux.lu/fr/aide/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.meteolux.lu/fr/actualites/
coverage:
  checked: '2026-10-28'
  detail: Documentation pages exist but provide no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.meteolux.lu/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: MeteoLux provides comprehensive weather forecasting, climate monitoring, and meteorological data services for Luxembourg and the broader European region. Operating from Luxembourg, the company offers real-time observations, forecasts, aviation weather, and climate analyses through its online platform, serving both public and private sector needs.
layout: provider
modified: '2026-10-28'
name: MeteoLux
nav: Providers
network: true
overview: 'MeteoLux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Forecast, Climate, and Luxembourg.


  MeteoLux''s developer surface includes documentation, support, engineering blog, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 8.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meteolux/meteolux-2026-11-03T135534.png
security:
- kind: domain-security
  name: MeteoLux Domain Security
  slug: meteolux-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MeteoLux Vulnerability Disclosure
  slug: meteolux-vulnerability-disclosure
  summary_line: no policy recorded
slug: meteolux
tags:
- Company
- Weather
- Forecast
- Climate
- Luxembourg
- Europe
website: https://meteolux.lu/
---
