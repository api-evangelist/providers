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
  href: https://artifacts.apis.io/nextbike/well-known/nextbike-servicehub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nextbike-servicehub-security.txt
- group: agent
  href: https://artifacts.apis.io/nextbike/well-known/nextbike-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextbike-well-known.yml
- group: other
  href: https://artifacts.apis.io/nextbike/hosts/nextbike-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextbike-hosts.yml
- group: build
  href: https://artifacts.apis.io/nextbike/packages/nextbike-packages.yml
  title: ''
  type: SDKs
  url: packages/nextbike-packages.yml
- group: build
  href: https://artifacts.apis.io/nextbike/packages/nextbike-packages.yml
  title: ''
  type: Packages
  url: packages/nextbike-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextbike.net/it/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nextbike
- group: auth
  href: https://artifacts.apis.io/nextbike/security/nextbike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextbike-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextbike.net
- group: other
  href: https://artifacts.apis.io/nextbike/privacy/nextbike-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextbike-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nextbike.net
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Nextbike GmbH is a leading European bike‑sharing provider offering tailored mobility solutions for cities, campuses and businesses since 2004. Operating in over 400 locations across more than 20 countries, it delivers innovative bike‑sharing platforms, advertising options, and sustainability initiatives, supporting public transport integration and corporate mobility programs.
layout: provider
modified: '2026-10-13'
name: nextbike
nav: Providers
network: true
overview: nextbike is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bike Sharing, Mobility, Transportation, Europe, and Software-as-a-Service.
random_paper: 18
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nextbike/nextbike-2026-11-03T140159.png
security:
- kind: domain-security
  name: nextbike Domain Security
  slug: nextbike-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nextbike
tags:
- Bike Sharing
- Mobility
- Transportation
- Europe
- Software-as-a-Service
- Company
website: https://www.nextbike.net
---
