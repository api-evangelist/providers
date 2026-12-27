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
  href: https://artifacts.apis.io/icon-foundation/hosts/icon-foundation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icon-foundation-hosts.yml
- group: other
  href: https://artifacts.apis.io/icon-foundation/vendors/icon-foundation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icon-foundation-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.icon.foundation/blog/2022/register-icx-address-icon-discord
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icon.foundation/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.icon.foundation/blog
- group: auth
  href: https://artifacts.apis.io/icon-foundation/security/icon-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icon-foundation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icon.foundation/?lang=en
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any discovered host.
  evidence:
  - status: 0
    url: https://api.icon.foundation/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: ICON Foundation is a non‑profit organization based in Zug, Switzerland, focused on advancing blockchain interoperability and decentralized finance. Established in 2017, the foundation oversees the ICON Network, guiding its strategic, financial, and operational matters, and supports the migration of ICX to the SODA token as the network phases out. It provides governance, project information, and resources through its website, including privacy policy, blog updates, and contact channels.
image: https://icon.foundation/link-previews/homepage.jpg
layout: provider
modified: '2026-12-17'
name: ICON Foundation
nav: Providers
network: true
overview: 'ICON Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Network Migration, ICX, and SODA.


  ICON Foundation''s developer surface includes signup flow, engineering blog, and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ICON Foundation Domain Security
  slug: icon-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: icon-foundation
tags:
- Blockchain
- Network Migration
- ICX
- SODA
website: https://icon.foundation/?lang=en
---
