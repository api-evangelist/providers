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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/arc-boats/hosts/arc-boats-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arc-boats-hosts.yml
- group: other
  href: https://artifacts.apis.io/arc-boats/vendors/arc-boats-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arc-boats-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arc-boats/security/arc-boats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arc-boats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcboats.com
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or developer program is available on the company's website.
  evidence:
  - status: 200
    url: https://arcboats.com
  reason: no-developer-program
  state: none
created: '2026-09-25'
description: Arc Boats is a Los Angeles‑based company founded in 2021 that designs, manufactures, and sells all‑electric recreational and commercial boats. Their product line includes the high‑performance Arc One sport boat, the versatile Arc Coast cruiser, and the powerful Arc Sport wake‑boat. Arc builds its own battery packs, powertrains, and software in‑house, blending aerospace engineering with marine craftsmanship to deliver zero‑emission boating. The company has raised multiple funding rounds, including a $4.25M seed round led by a16z and a $30M Series A led by Eclipse, and employs over 100 staff at its Los Angeles headquarters.
image: https://arcboats.com/images/Arc_Sport_Floating.jpg
layout: provider
modified: '2026-09-25'
name: Arc Boats
nav: Providers
network: true
overview: Arc Boats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric, Boats, Manufacturing, and Los Angeles.
random_paper: 12
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 1.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arc-boats/arc-boats-2026-10-11T100135.png
security:
- kind: domain-security
  name: Arc Boats Domain Security
  slug: arc-boats-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arc-boats
tags:
- Company
- Electric
- Boats
- Manufacturing
- Los Angeles
website: https://arcboats.com
---
