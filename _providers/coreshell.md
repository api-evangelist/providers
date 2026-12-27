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
- group: company
  title: ''
  type: Website
  url: https://www.coreshell.com
- group: company
  title: ''
  type: About
  url: https://www.coreshell.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.coreshell.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.coreshell.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.coreshell.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coreshell-technologies-inc/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/coreshelltech
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/coreshell_stock/
- group: auth
  href: https://artifacts.apis.io/coreshell/security/coreshell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coreshell-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coreshell/llms/coreshell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coreshell-llms.txt
coverage:
  checked: '2026-08-11'
  detail: Coreshell manufactures silicon-anode lithium-ion battery cells and metallurgical-silicon anode material; its entire web presence is a seven-page Webflow marketing site (solutions, defense, about, blog, careers, contact) with no developer, docs, or API section, and api./docs./developer.coreshell.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://www.coreshell.com/openapi.json
  - status: 404
    url: https://www.coreshell.com/.well-known/agent-card.json
  - status: 404
    url: https://www.coreshell.com/developers
  - status: 200
    url: https://www.coreshell.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-11'
description: 'Coreshell (Coreshell Technologies, Inc.) is a San Leandro, California battery technology company founded in 2017 that develops silicon-anode lithium-ion battery cells built on low-cost, domestically sourced metallurgical-grade silicon instead of graphite or refined polysilicon. A proprietary nanolayer surface coating stabilizes the silicon anode, and the company has unveiled commercial-scale 60 Ah cells aimed at electric vehicles, defense platforms and stationary energy storage. Coreshell is a materials and cell manufacturer, not a software vendor: its public web presence is a Webflow marketing site with no developer portal, API reference, machine-readable specification, SDK, or public code repository.'
image: https://cdn.prod.website-files.com/6418c049a689a74a41dc6deb/641bc4b2523aa24c2a4aeb27_webclip.png
layout: provider
modified: '2026-08-11'
name: Coreshell
nav: Providers
network: true
overview: 'Coreshell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Energy Storage, Electric Vehicles, and Advanced Materials.


  Coreshell''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coreshell/coreshell-2026-09-02T145141.png
security:
- kind: domain-security
  name: Coreshell Domain Security
  slug: coreshell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coreshell
tags:
- Company
- Batteries
- Energy Storage
- Electric Vehicles
- Advanced Materials
- Manufacturing
- Clean Energy
- Defense
website: https://www.coreshell.com
---
