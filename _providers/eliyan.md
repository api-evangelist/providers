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
  href: https://artifacts.apis.io/eliyan/security/eliyan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eliyan-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eliyan/llms/eliyan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eliyan-llms.txt
- group: company
  title: ''
  type: Website
  url: https://eliyan.com/
- group: company
  title: ''
  type: About
  url: https://eliyan.com/about/
- group: other
  title: ''
  type: Team
  url: https://eliyan.com/team/
- group: company
  title: ''
  type: Careers
  url: https://eliyan.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://eliyan.com/contact/
- group: other
  title: ''
  type: Products
  url: https://eliyan.com/products/
- group: other
  title: ''
  type: Technology
  url: https://eliyan.com/technology/
- group: other
  title: ''
  type: Markets
  url: https://eliyan.com/markets/
- group: other
  title: ''
  type: WhitePapers
  url: https://eliyan.com/white-papers/
- group: operate
  title: ''
  type: PressReleases
  url: https://eliyan.com/press-releases/
- group: company
  title: ''
  type: InTheNews
  url: https://eliyan.com/in-the-news/
- group: other
  title: ''
  type: Media
  url: https://eliyan.com/in-the-media/
- group: other
  title: ''
  type: Events
  url: https://eliyan.com/events/
- group: other
  title: ''
  type: RSS
  url: https://eliyan.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eliyan-corporation/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/eliyan_stock/
created: '2026-08-01'
description: Eliyan Corporation is a fabless semiconductor company in Santa Clara, California that develops chiplet and chip-to-chip interconnect physical-layer (PHY) IP for multi-die and AI infrastructure systems. Its NuLink die-to-die and die-to-memory PHY, NuLink-X chip-to-chip PHY, NuLink-XD 224G PAM4 SerDes for electro-optical modules, and NuGear chiplets let designers build multi-die architectures on standard organic substrates as well as advanced packaging, using simultaneous bidirectional signaling and support for UCIe, Bunch of Wires (BoW) and its own UMI interface. Eliyan licenses silicon IP and sells chiplets to semiconductor and hyperscale customers rather than operating a public web API; the company publishes no developer portal, API documentation, or machine-readable API contract.
image: https://eliyan.com/wp-content/uploads/2026/04/eliyan-logo.svg
layout: provider
modified: '2026-08-01'
name: Eliyan
nav: Providers
network: true
overview: Eliyan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Chiplets, Silicon IP, and Interconnect.
random_paper: 2
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eliyan/eliyan-2026-08-07T164827.png
security:
- kind: domain-security
  name: Eliyan Domain Security
  slug: eliyan-domain-security
  summary_line: TLSv1.3 · HSTS
slug: eliyan
tags:
- Company
- Semiconductors
- Chiplets
- Silicon IP
- Interconnect
- Ser Des
- Artificial Intelligence
- High Performance Computing
- Data Center
- Hardware
website: https://eliyan.com/
---
