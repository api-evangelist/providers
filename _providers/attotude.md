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
  href: https://artifacts.apis.io/attotude/hosts/attotude-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attotude-hosts.yml
- group: other
  href: https://artifacts.apis.io/attotude/vendors/attotude-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attotude-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.attotude.com
- group: company
  title: ''
  type: Blog
  url: https://www.attotude.com/news
- group: auth
  href: https://artifacts.apis.io/attotude/security/attotude-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attotude-domain-security.yml
coverage:
  checked: '2026-12-08'
  detail: Website returns a marketing page with no API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://www.attotude.com
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: AttoTude is a semiconductor and data-center infrastructure company building the first wired terahertz (THz) interconnect for AI and hyperscale networking. Its platform pairs the AttoEngine, an ASIC-based THz radio built on standard CMOS manufacturing, with AttoWire, a low-loss dielectric waveguide that carries 200/400/800 Gbit/s per lane over reaches up to roughly 40 meters, delivering the bandwidth density of optics without the cost, power, and complexity of photonics. Founded to relieve the interconnect bottleneck in everything-to-everything AI clusters, the company has raised roughly $143M across seed, Series A, Series B, and Series C rounds. This is a hardware company with no public API, developer portal, or SDK; the profile below is enriched only with the identity and domain-security facts the pipeline could verify.
image: https://cdn.prod.website-files.com/67e0ba436e7ca5acbdf8446c/67e114edb3c238af42e5da0d_u2473256417_Create_a_waveform_shape_with_a_sinewaves_characte.avif
layout: provider
modified: '2026-07-18'
name: Attotude
nav: Providers
network: true
overview: 'Attotude is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Data Center, Interconnect, and Terahertz.


  Attotude''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/attotude/attotude-2026-07-25T201641.png
security:
- kind: domain-security
  name: Attotude Domain Security
  slug: attotude-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: attotude
tags:
- Company
- Semiconductors
- Data Center
- Interconnect
- Terahertz
- AI Infrastructure
- Networking
- Hardware
website: https://www.attotude.com
---
