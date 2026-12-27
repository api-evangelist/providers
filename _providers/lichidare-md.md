---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API endpoint discovered at api.lichidare.md but no machine-readable contract found.
  name: Lichidare API
  slug: lichidare-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lichidare-md/plans/lichidare-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lichidare-md-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lichidare-md/hosts/lichidare-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lichidare-md-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lichidare.md/terms.php
- group: start
  title: ''
  type: SignUp
  url: https://lichidare.md/register.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lichidare.md/privacy.php
- group: commercial
  title: ''
  type: Pricing
  url: https://lichidare.md/pricing.php
- group: auth
  href: https://artifacts.apis.io/lichidare-md/security/lichidare-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lichidare-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lichidare.md/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at the API host despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.lichidare.md/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lichidare.md is a Moldovan platform that aggregates public auction, insolvency, and asset liquidation data from official sources. It provides searchable listings of real estate, transport, industrial equipment, and other goods, along with monitoring services for debtor status and tariff information. Users can receive alerts via email or Telegram and access detailed auction conditions and creditor information.
image: https://lichidare.md/assets/img/lichidare-og.png?v=8bb50d03
layout: provider
modified: '2026-11-15'
name: Lichidare
nav: Providers
network: true
overview: 'Lichidare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Auctions, Insolvency, Moldova, and Real Estate.


  Lichidare''s developer surface includes signup flow, pricing, and 6 more developer resources.'
plans:
- name: Lichidare Plans Pricing
  plan_count: 3
  slug: lichidare-md-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - moldova
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance: null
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
screenshot: https://apis.io/screenshots/lichidare-md/lichidare-md-2026-12-08T224602.png
security:
- kind: domain-security
  name: Lichidare Domain Security
  slug: lichidare-md-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lichidare-md
tags:
- Company
- Auctions
- Insolvency
- Moldova
- Real Estate
- Transport
website: https://lichidare.md/
---
