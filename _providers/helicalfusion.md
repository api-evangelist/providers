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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/helicalfusion/llms/helicalfusion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helicalfusion-llms.txt
- group: agent
  href: https://artifacts.apis.io/helicalfusion/well-known/helicalfusion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/helicalfusion-well-known.yml
- group: other
  href: https://artifacts.apis.io/helicalfusion/hosts/helicalfusion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helicalfusion-hosts.yml
- group: other
  href: https://artifacts.apis.io/helicalfusion/vendors/helicalfusion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helicalfusion-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helicalfusion.com/privacypolicy
- group: other
  title: ''
  type: Leadership
  url: https://www.helicalfusion.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.helicalfusion.com/blog
- group: auth
  href: https://artifacts.apis.io/helicalfusion/security/helicalfusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helicalfusion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helicalfusion.com
coverage:
  checked: '2026-12-03'
  detail: Helicalfusion provides fusion reactor technology and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.helicalfusion.com
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Helical Fusion Co., Ltd. is a Japanese deep‑tech startup founded in October 2021, spun out of the National Institute of Fusion Science. It develops commercial helical‑type fusion reactors and related high‑temperature superconducting magnet technology to provide sustainable, long‑term energy. The company operates globally, with a headquarters in Tokyo and a U.S. subsidiary, and engages in partnerships, research grants, and public outreach to advance practical fusion power.
image: https://static.wixstatic.com/media/99f268_a24bf2d79fac41db8b8ab8f7e2d7ae59%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/99f268_a24bf2d79fac41db8b8ab8f7e2d7ae59%7Emv2.jpg
layout: provider
modified: '2026-12-03'
name: Helicalfusion
nav: Providers
network: true
overview: 'Helicalfusion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clean Energy, Energy Technology, Deep Tech, and Startups.


  Helicalfusion''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helicalfusion/helicalfusion-2026-12-08T214214.png
security:
- kind: domain-security
  name: Helicalfusion Domain Security
  slug: helicalfusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helicalfusion
tags:
- Clean Energy
- Energy Technology
- Deep Tech
- Startups
website: https://www.helicalfusion.com
---
