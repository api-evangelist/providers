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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kaufliste-ch/llms/kaufliste-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaufliste-ch-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaufliste-ch/well-known/kaufliste-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaufliste-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaufliste-ch/hosts/kaufliste-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaufliste-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaufliste-ch/vendors/kaufliste-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaufliste-ch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kaufliste-ch/security/kaufliste-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaufliste-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaufliste.ch/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://kaufliste.ch/mcp
  - status: 200
    url: https://kaufliste.ch/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: Kaufliste.ch is a free Swiss shopping list app designed for families and couples. It lets users capture their pantry inventory once, highlights missing items, and enables collaborative shopping without requiring an account or displaying ads. The service focuses on simplicity and privacy, offering a convenient way to manage grocery needs across households.
image: https://kaufliste.ch/app/assets/og.png
layout: provider
modified: '2026-11-13'
name: Kaufliste.ch
nav: Providers
network: true
overview: Kaufliste.ch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Shopping, Grocery, List, Swiss, and Family.
random_paper: 16
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaufliste-ch/kaufliste-ch-2026-12-08T222515.png
security:
- kind: domain-security
  name: Kaufliste.ch Domain Security
  slug: kaufliste-ch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kaufliste-ch
tags:
- Shopping
- Grocery
- List
- Swiss
- Family
website: https://kaufliste.ch/
---
