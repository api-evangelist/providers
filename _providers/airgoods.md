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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketplace API for independent grocers to discover and order products.
  name: Airgoods API
  slug: airgoods-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/airgoods/llms/airgoods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airgoods-llms.txt
- group: auth
  href: https://artifacts.apis.io/airgoods/well-known/airgoods-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airgoods-support-security.txt
- group: auth
  href: https://artifacts.apis.io/airgoods/well-known/airgoods-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airgoods-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/airgoods/well-known/airgoods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airgoods-well-known.yml
- group: other
  href: https://artifacts.apis.io/airgoods/hosts/airgoods-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airgoods-hosts.yml
- group: other
  href: https://artifacts.apis.io/airgoods/vendors/airgoods-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airgoods-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.airgoods.com/en/
- group: company
  title: ''
  type: Blog
  url: https://airgoods.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.airgoods.com/
- group: auth
  href: https://artifacts.apis.io/airgoods/security/airgoods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airgoods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airgoods.com/
coverage:
  checked: '2026-12-07'
  detail: Docs site returns a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.airgoods.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-07'
description: Airgoods is the modern wholesale distributor for independent grocers. It offers a marketplace where food and beverage brands can be discovered and ordered wholesale, helping independent grocery stores turn new arrivals into best sellers. The platform connects suppliers with retailers, providing a curated catalog, streamlined ordering, and logistics support.
image: https://airgoods.com/opengraph/home.png
layout: provider
modified: '2026-12-07'
name: Airgoods
nav: Providers
network: true
overview: 'Airgoods is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Supply Chain, and Marketplace.


  Airgoods'' developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airgoods/airgoods-2026-12-08T092352.png
security:
- kind: domain-security
  name: Airgoods Domain Security
  slug: airgoods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airgoods
tags:
- Company
- Logistics
- Supply Chain
- Marketplace
website: https://airgoods.com/
---
