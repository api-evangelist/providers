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
    consent_identity: false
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ried-taxi/llms/ried-taxi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ried-taxi-llms.txt
- group: agent
  href: https://artifacts.apis.io/ried-taxi/well-known/ried-taxi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ried-taxi-well-known.yml
- group: other
  href: https://artifacts.apis.io/ried-taxi/hosts/ried-taxi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ried-taxi-hosts.yml
- group: other
  href: https://artifacts.apis.io/ried-taxi/vendors/ried-taxi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ried-taxi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ried-taxi/security/ried-taxi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ried-taxi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ried.taxi/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ried.taxi/datenschutz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ried.taxi/en/terms/
coverage:
  checked: '2026-11-23'
  detail: Provider only offers an MCP JSON-RPC endpoint without a public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://ried.taxi/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RIED.TAXI provides on‑demand airport transfer services in Upper Austria and Salzburg, offering fixed‑price rides for private cars up to five passengers. Customers can book transfers to and from Munich Airport, Salzburg, Linz and surrounding regions directly via the website, with prices displayed instantly in the browser without account creation. The service emphasizes transparent pricing, no hidden fees, and optional WhatsApp contact for quick inquiries. It targets travelers and locals seeking reliable, pre‑booked transport solutions across the region.
image: https://ried.taxi/img/taxi-hero.jpg
layout: provider
modified: '2026-11-23'
name: RIED.TAXI
nav: Providers
network: true
overview: RIED.TAXI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Airport Transfer, Austria, Salzburg, and Fixed Price.
random_paper: 23
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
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
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RIED.TAXI Domain Security
  slug: ried-taxi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ried-taxi
tags:
- Transportation
- Airport Transfer
- Austria
- Salzburg
- Fixed Price
website: https://ried.taxi/
---
