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
- group: other
  href: https://artifacts.apis.io/betterhalf/hosts/betterhalf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/betterhalf-hosts.yml
- group: other
  href: https://artifacts.apis.io/betterhalf/vendors/betterhalf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/betterhalf-vendors.yml
- group: build
  href: https://artifacts.apis.io/betterhalf/packages/betterhalf-packages.yml
  title: ''
  type: SDKs
  url: packages/betterhalf-packages.yml
- group: build
  href: https://artifacts.apis.io/betterhalf/packages/betterhalf-packages.yml
  title: ''
  type: Packages
  url: packages/betterhalf-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: auth
  href: https://artifacts.apis.io/betterhalf/security/betterhalf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterhalf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.betterhalf.ai
coverage:
  checked: '2026-09-28'
  detail: OpenAPI spec endpoints on api.betterhalf.ai returned 404, indicating no machine‑readable contract is published.
  evidence:
  - status: 404
    url: https://api.betterhalf.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Betterhalf is an Indian matchmaking and matrimony mobile application that helps users find genuine and verified profiles for marriage. The app offers in‑app purchases, extensive profile verification, and a focus on Indian cultural preferences. It is available on Android via the Google Play Store and emphasizes privacy and secure matchmaking for its users.
layout: provider
modified: '2026-09-28'
name: Betterhalf
nav: Providers
network: true
overview: Betterhalf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Matchmaking, Matrimony, Mobile App, and Indian.
random_paper: 17
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betterhalf/betterhalf-2026-10-11T102020.png
security:
- kind: domain-security
  name: Betterhalf Domain Security
  slug: betterhalf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: betterhalf
tags:
- Company
- Matchmaking
- Matrimony
- Mobile App
- Indian
website: https://www.betterhalf.ai
---
