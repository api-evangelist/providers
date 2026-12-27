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
  href: https://artifacts.apis.io/gemeente-rotterdam/well-known/gemeente-rotterdam-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gemeente-rotterdam-security.txt
- group: agent
  href: https://artifacts.apis.io/gemeente-rotterdam/well-known/gemeente-rotterdam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gemeente-rotterdam-well-known.yml
- group: other
  href: https://artifacts.apis.io/gemeente-rotterdam/hosts/gemeente-rotterdam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gemeente-rotterdam-hosts.yml
- group: company
  title: ''
  type: website
  url: https://www.rotterdam.nl
- group: operate
  title: ''
  type: contact
  url: https://www.rotterdam.nl/contact
- group: docs
  title: ''
  type: documentation
  url: https://www.rotterdam.nl/bestuur-en-organisatie
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.rotterdam.nl/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Gemeente Rotterdam is the municipal government of the city of Rotterdam, the Netherlands. It provides a wide range of digital services to residents, businesses and visitors, including information on permits, taxes, waste collection, parking, public transport, and local regulations. The website offers self‑service portals, contact options and detailed guides to help citizens interact with municipal administration online.
layout: provider
modified: '2026-11-30'
name: Gemeente Rotterdam
nav: Providers
network: true
overview: 'Gemeente Rotterdam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Municipality, Netherlands, Public Services, and Rotterdam.


  Gemeente Rotterdam''s developer surface includes documentation and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 13.3
      score: 11.1
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gemeente-rotterdam/gemeente-rotterdam-2026-12-08T211530.png
security:
- kind: domain-security
  name: Gemeente Rotterdam Domain Security
  slug: gemeente-rotterdam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gemeente Rotterdam Vulnerability Disclosure
  slug: gemeente-rotterdam-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gemeente-rotterdam
tags:
- Government
- Municipality
- Netherlands
- Public Services
- Rotterdam
---
