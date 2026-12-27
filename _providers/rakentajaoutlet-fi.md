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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rakentajaoutlet-fi/llms/rakentajaoutlet-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rakentajaoutlet-fi-llms.txt
- group: agent
  href: https://artifacts.apis.io/rakentajaoutlet-fi/well-known/rakentajaoutlet-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rakentajaoutlet-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/rakentajaoutlet-fi/hosts/rakentajaoutlet-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rakentajaoutlet-fi-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rakentajaoutlet.fi/sivu/kayttoehdot
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rakentajaoutlet.fi/sivu/tietosuoja
- group: auth
  href: https://artifacts.apis.io/rakentajaoutlet-fi/security/rakentajaoutlet-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rakentajaoutlet-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rakentajaoutlet.fi/
coverage:
  checked: '2026-11-22'
  detail: No public developer documentation or API contracts were found for Rakentaja Outlet.
  evidence:
  - status: 404
    url: https://rakentajaoutlet.fi/api
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: Rakentaja Outlet is a Finnish online retailer specializing in electrical, HVAC, and renovation supplies. The store offers a wide range of products including lighting, cables, plumbing components, solar panels, and charging stations, targeting both professional installers and DIY customers across Finland. With fast delivery, multiple payment options, and a focus on well-known manufacturers, the company aims to provide competitive pricing and reliable service. Contact is available via phone 040 911 3308 and email info@rakentajaoutlet.fi. The business operates under Sanere Oy, Y‑tunnus 2905193‑6, and ships nationwide from its Muurame warehouse.
layout: provider
modified: '2026-11-22'
name: Rakentaja Outlet
nav: Providers
network: true
overview: Rakentaja Outlet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Electrical, HVAC, and Finland.
random_paper: 26
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.1
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rakentaja Outlet Domain Security
  slug: rakentajaoutlet-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rakentajaoutlet-fi
tags:
- Company
- Retail
- Electrical
- HVAC
- Finland
website: https://rakentajaoutlet.fi/
---
