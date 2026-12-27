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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Praegant Net, referenced from the website but no public documentation or contract is available.
  name: Praegant API
  slug: praegant-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/praegant-net/security/praegant-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/praegant-net-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/praegant-net/llms/praegant-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praegant-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/praegant-net/well-known/praegant-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/praegant-net-security.txt
- group: auth
  href: https://artifacts.apis.io/praegant-net/well-known/praegant-net-praegant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/praegant-net-praegant-security.txt
- group: agent
  href: https://artifacts.apis.io/praegant-net/well-known/praegant-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/praegant-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/praegant-net/hosts/praegant-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/praegant-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/praegant-net/vendors/praegant-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/praegant-net-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praegant.net/datenschutz/
- group: company
  title: ''
  type: Blog
  url: https://www.praegant.net/blog/
- group: auth
  href: https://artifacts.apis.io/praegant-net/security/praegant-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/praegant-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/praegant-net/security/praegant-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praegant-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.praegant.net/
coverage:
  checked: '2026-11-21'
  detail: All attempts to fetch OpenAPI, AsyncAPI, GraphQL, and MCP specs returned 403 or were absent, with no public documentation host identified.
  evidence:
  - status: 403
    url: https://api.praegant.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Landhaus Apartments Prägant is a family‑run holiday accommodation business in Bad Kleinkirchheim, Austria. Offering seven apartments for 2‑5 guests, it provides ski, golf, hiking and wellness options, with direct booking via praegant.net. The company has operated since 1982 and emphasizes personal service, free golf, and the Kärnten Card for guests.
image: https://www.praegant.net/wp-content/uploads/2023/12/6_Appartement_16_Landhaus_Apartments_Praegant-©-Mathias-Praegant-scaled.jpg
layout: provider
modified: '2026-11-21'
name: Landhaus Apartments Prägant
nav: Providers
network: true
overview: 'Landhaus Apartments Prägant is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Vacation Rentals, Austria, Bad Kleinkirchheim, and Family Business.


  Landhaus Apartments Prägant''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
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
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Landhaus Apartments Prägant Domain Security
  slug: praegant-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Landhaus Apartments Prägant Vulnerability Disclosure
  slug: praegant-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: praegant-net
tags:
- Hospitality
- Vacation Rentals
- Austria
- Bad Kleinkirchheim
- Family Business
website: https://www.praegant.net/
---
