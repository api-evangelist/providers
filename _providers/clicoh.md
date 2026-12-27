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
  href: https://artifacts.apis.io/clicoh/llms/clicoh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clicoh-llms.txt
- group: other
  href: https://artifacts.apis.io/clicoh/hosts/clicoh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clicoh-hosts.yml
- group: other
  href: https://artifacts.apis.io/clicoh/vendors/clicoh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clicoh-vendors.yml
- group: build
  href: https://artifacts.apis.io/clicoh/packages/clicoh-packages.yml
  title: ''
  type: SDKs
  url: packages/clicoh-packages.yml
- group: build
  href: https://artifacts.apis.io/clicoh/packages/clicoh-packages.yml
  title: ''
  type: Packages
  url: packages/clicoh-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.clicoh.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clicoh.com/
- group: company
  title: ''
  type: Blog
  url: https://www.clicoh.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.clicoh.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clicOH
- group: auth
  href: https://artifacts.apis.io/clicoh/security/clicoh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clicoh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clicoh.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.clicoh.com
  - status: 403
    url: https://equityzen.com/company/clicoh
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Clicoh provides intelligent logistics solutions for e‑commerce businesses, offering AI‑powered warehousing, fulfillment, and last‑mile delivery across multiple countries. Their platform enables merchants to reduce costs, accelerate sales, and ensure high on‑time delivery rates through integrated storage, custom packaging, and real‑time tracking.
image: https://clicoh.com/images/logo-clicoh.png
layout: provider
modified: '2026-10-08'
name: Clicoh
nav: Providers
network: true
overview: 'Clicoh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, E-Commerce, Artificial Intelligence, Fulfillment, and Shipping.


  Clicoh''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 9.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/clicoh/clicoh-2026-11-03T124424.png
security:
- kind: domain-security
  name: Clicoh Domain Security
  slug: clicoh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clicoh
tags:
- Logistics
- E-Commerce
- Artificial Intelligence
- Fulfillment
- Shipping
- Warehouse
website: https://www.clicoh.com
---
