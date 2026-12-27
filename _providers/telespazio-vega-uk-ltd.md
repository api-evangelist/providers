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
- description: API reference for Telespazio VEGA UK services as documented on the company website.
  name: Telespazio VEGA UK API
  slug: telespazio-vega-uk-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/telespazio-vega-uk-ltd/hosts/telespazio-vega-uk-ltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telespazio-vega-uk-ltd-hosts.yml
- group: auth
  title: ''
  type: Security
  url: http://telespazio.co.uk/en/ground-systems/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://telespazio.co.uk/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://telespazio.co.uk/en/news-and-events/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/EOEPCA/deployment-guide/releases/tag/eoepca-2.0
- group: auth
  href: https://artifacts.apis.io/telespazio-vega-uk-ltd/security/telespazio-vega-uk-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telespazio-vega-uk-ltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.telespazio-vega.com/
- group: other
  href: https://artifacts.apis.io/telespazio-vega-uk-ltd/privacy/telespazio-vega-uk-ltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telespazio-vega-uk-ltd-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s documented API pages.
  evidence:
  - status: 200
    url: https://telespazio.co.uk/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Telespazio VEGA UK Ltd provides satellite communications, data services, and aerospace solutions in the United Kingdom, supporting both commercial and governmental customers with advanced space-based technologies and integrated ground infrastructure. The company leverages the broader Telespazio group expertise to deliver end‑to‑end services ranging from satellite operations to data analytics, ensuring reliable connectivity and innovative solutions for a variety of sectors.
image: https://www.telespazio.co.uk/wp-content/uploads/2022/05/telespazio-logo.png
layout: provider
modified: '2026-10-26'
name: Telespazio VEGA UK Ltd
nav: Providers
network: true
overview: 'Telespazio VEGA UK Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite, Communications, Aerospace, and United Kingdom.


  Telespazio VEGA UK Ltd''s developer surface includes changelog and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telespazio-vega-uk-ltd/telespazio-vega-uk-ltd-2026-11-03T144421.png
security:
- kind: domain-security
  name: Telespazio VEGA UK Ltd Domain Security
  slug: telespazio-vega-uk-ltd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: telespazio-vega-uk-ltd
tags:
- Company
- Satellite
- Communications
- Aerospace
- United Kingdom
website: http://www.telespazio-vega.com/
---
