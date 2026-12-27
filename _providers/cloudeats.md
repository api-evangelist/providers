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
- group: agent
  href: https://artifacts.apis.io/cloudeats/llms/cloudeats-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudeats-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudeats/hosts/cloudeats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudeats-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudeats/vendors/cloudeats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudeats-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.cloudeats.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.cloudeats.com/blog
- group: auth
  href: https://artifacts.apis.io/cloudeats/security/cloudeats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudeats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudeats.com
coverage:
  checked: '2026-10-09'
  detail: The provider's website is a Wix‑generated JavaScript‑rendered site with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.cloudeats.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-09'
description: CloudEats is a pioneer cloud restaurant company creating next‑generation digital brands and proprietary cloud kitchen technology. Based in Manila, it operates cloud kitchens across Southeast Asia, building persona‑driven online‑optimized brands and offering API integration with leading food delivery platforms for real‑time menu control and high conversion rates.
image: https://static.wixstatic.com/media/c23c75_25326d8211a34793a75486cf7cc52a9a%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/c23c75_25326d8211a34793a75486cf7cc52a9a%7Emv2.jpg
layout: provider
modified: '2026-10-09'
name: Cloudeats
nav: Providers
network: true
overview: 'Cloudeats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Kitchen, Southeast Asia, API Integration, and Food Delivery.


  Cloudeats'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 8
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudeats/cloudeats-2026-11-03T124512.png
security:
- kind: domain-security
  name: Cloudeats Domain Security
  slug: cloudeats-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cloudeats
tags:
- Company
- Cloud Kitchen
- Southeast Asia
- API Integration
- Food Delivery
- Startups
website: https://www.cloudeats.com
---
