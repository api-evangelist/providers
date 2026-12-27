---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/freeverse-io/hosts/freeverse-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeverse-io-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://freeverse.com/support/
- group: company
  title: ''
  type: Blog
  url: http://blog.freeverse.com/monkeyblog/archives/2008/12/itunes-2008-top.php
- group: auth
  href: https://artifacts.apis.io/freeverse-io/security/freeverse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeverse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freeverse.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://freeverse.com/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Freeverse is a game development studio known for creating award‑winning titles on iPhone, iPad, Mac, and consoles. Headquartered in Brooklyn, NY, the company has sold over 10 million paid apps on the iTunes App Store and earned multiple Apple Design Awards. As part of the ngmoco family, Freeverse focuses on compelling entertainment for mobile devices, delivering high‑quality games such as Flick Fishing and other popular titles.
layout: provider
modified: '2026-10-29'
name: Freeverse
nav: Providers
network: true
overview: 'Freeverse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile, iOS, and macOS.


  Freeverse''s developer surface includes support, engineering blog, and 3 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 0
  name: Freeverse Rate Limits
  slug: freeverse-io-rate-limits
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.8
  provenance:
    conformance: first-party
    mcp: derived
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
screenshot: https://apis.io/screenshots/freeverse-io/freeverse-io-2026-12-08T210813.png
security:
- kind: authentication
  name: Freeverse Authentication
  slug: freeverse-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Freeverse Domain Security
  slug: freeverse-io-domain-security
  summary_line: TLSv1.3
slug: freeverse-io
tags:
- Company
- Gaming
- Mobile
- iOS
- macOS
- Console
website: https://freeverse.com/
---
