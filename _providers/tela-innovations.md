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
- group: auth
  href: https://artifacts.apis.io/tela-innovations/security/tela-innovations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tela-innovations-domain-security.yml
coverage:
  checked: '2026-08-29'
  detail: Tela Innovations' corporate host www.tela-inc.com still resolves to 129.121.136.207 but accepts no TCP connections on port 80 or 443, and the Internet Archive's last capture with content predates 2022, so the company has no reachable web presence, no docs host and no developer, api or app subdomain in DNS to run contract discovery against.
  evidence:
  - status: 0
    url: https://www.tela-inc.com/
  - status: 0
    url: https://www.tela-inc.com/openapi.json
  - status: 0
    url: https://www.tela-inc.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/tela-innovations
  - status: 404
    url: https://registry.npmjs.org/tela-inc
  - status: 403
    url: https://forgeglobal.com/tela-innovations_stock/
  reason: defunct
  state: none
created: '2026-08-29'
description: Tela Innovations, Inc. is a semiconductor design-technology and intellectual-property company founded in 2005 and headquartered in Los Gatos, California. It developed gridded, straight-line, one-dimensional layout structures and the pre-defined physical topologies built on them, sold as standard-cell libraries and embedded-SRAM peripheral circuits intended to let logic, memory, analog and I/O blocks scale to advanced process nodes with improvements in variability, performance, leakage and area — without forcing customers to change their existing design methodology, equipment set or process technology. Alongside the libraries it sold physical IC design services and layout- and power-optimization software; in 2009 it acquired Blaze DFM, adding patented design-for-manufacturing and power-optimization capability for digital logic in SoCs and ASICs. It was backed by Intel Capital, Cadence Design Systems, Qualcomm, KT Venture Group, Malloy & Company and Black Diamond Ventures, and
  a substantial share of its later activity was patent licensing, including a portfolio licence taken by Samsung in 2016. Tela never operated a developer program, public API, SDK, webhook surface or machine-readable specification — its products were delivered as licensed cell libraries, EDA software and design services under commercial agreement, not as a callable service. Its corporate host, www.tela-inc.com, still resolves in DNS but no longer runs a web service (ports 80 and 443 both refuse connections) and has no Internet Archive capture with content after January 2022, so it is deliberately not wired as a Website pointer. This profile is retained as a historical record; there is no API surface to enrich.
layout: provider
modified: '2026-08-29'
name: Tela Innovations
nav: Providers
network: true
overview: Tela Innovations is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Electronic Design Automation, Chip Design, and Intellectual Property.
random_paper: 35
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 2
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
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tela Innovations Domain Security
  slug: tela-innovations-domain-security
  summary_line: HSTS
slug: tela-innovations
tags:
- Company
- Semiconductors
- Electronic Design Automation
- Chip Design
- Intellectual Property
- Standard Cell Libraries
- Design For Manufacturing
- Patent Licensing
- Defunct
---
