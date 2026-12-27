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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/wizbi-store/security/wizbi-store-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wizbi-store-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wizbi-store/llms/wizbi-store-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wizbi-store-llms.txt
- group: auth
  href: https://artifacts.apis.io/wizbi-store/well-known/wizbi-store-wizstore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wizbi-store-wizstore-security.txt
- group: agent
  href: https://artifacts.apis.io/wizbi-store/well-known/wizbi-store-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wizbi-store-well-known.yml
- group: other
  href: https://artifacts.apis.io/wizbi-store/hosts/wizbi-store-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wizbi-store-hosts.yml
- group: other
  href: https://artifacts.apis.io/wizbi-store/vendors/wizbi-store-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wizbi-store-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wizbi-store/security/wizbi-store-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wizbi-store-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wizbi-store/security/wizbi-store-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wizbi-store-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wizbi.store/
coverage:
  checked: '2026-11-29'
  detail: Provider's website returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://wizbi.store/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WizStore is an Israeli price‑comparison platform that aggregates supermarket product prices, promotions and availability across dozens of chains. Users can search for items, view price histories, compare deals and access AI‑assisted shopping assistance. The service updates daily from over 2,000 stores, helping consumers find the cheapest options and plan their grocery lists efficiently.
layout: provider
modified: '2026-11-28'
name: WizStore
nav: Providers
network: true
overview: WizStore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Price Comparison, Grocery, Israel, Retail Tech, and Consumer App.
random_paper: 31
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 7.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.55
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WizStore Domain Security
  slug: wizbi-store-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WizStore Vulnerability Disclosure
  slug: wizbi-store-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wizbi-store
tags:
- Price Comparison
- Grocery
- Israel
- Retail Tech
- Consumer App
website: https://wizbi.store/
---
