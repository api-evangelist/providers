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
- description: MeteoAlarm provides early‑warning weather alerts for Europe via a public interactive map and list view.
  name: MeteoAlarm API
  slug: meteoalarm-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/meteoalarm/hosts/meteoalarm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meteoalarm-hosts.yml
- group: build
  href: https://artifacts.apis.io/meteoalarm/packages/meteoalarm-packages.yml
  title: ''
  type: SDKs
  url: packages/meteoalarm-packages.yml
- group: build
  href: https://artifacts.apis.io/meteoalarm/packages/meteoalarm-packages.yml
  title: ''
  type: Packages
  url: packages/meteoalarm-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.meteoalarm.org
- group: start
  title: ''
  type: SignUp
  url: https://api.meteoalarm.org/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.meteoalarm.org/privacy
- group: auth
  href: https://artifacts.apis.io/meteoalarm/security/meteoalarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meteoalarm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meteoalarm.org/
coverage:
  checked: '2026-11-17'
  detail: The public site loads a JavaScript‑rendered page for the live alerts, preventing machine‑readable discovery of an API spec.
  evidence:
  - status: 200
    url: https://meteoalarm.org/en/live/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: MeteoAlarm, operated by the European Meteorological Network (EUMETNET), provides a pan‑European early‑warning service that aggregates weather hazard information from national meteorological services. The platform offers real‑time alerts on floods, storms, heatwaves and other hazards, presenting data through an interactive map and list view for the public and authorities across Europe.
image: https://assets.meteoalarm.org/snapshots/europe.png
layout: provider
modified: '2026-11-16'
name: MeteoAlarm (EUMETNET)
nav: Providers
network: true
overview: 'MeteoAlarm (EUMETNET) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Early Warning, Europe, Public Service, and Meteorology.


  MeteoAlarm (EUMETNET)''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meteoalarm/meteoalarm-2026-12-08T230933.png
security:
- kind: domain-security
  name: MeteoAlarm (EUMETNET) Domain Security
  slug: meteoalarm-domain-security
  summary_line: TLSv1.3
slug: meteoalarm
tags:
- Weather
- Early Warning
- Europe
- Public Service
- Meteorology
website: https://meteoalarm.org/
---
