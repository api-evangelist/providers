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
  href: https://artifacts.apis.io/auction/hosts/auction-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auction-hosts.yml
- group: other
  href: https://artifacts.apis.io/auction/vendors/auction-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auction-vendors.yml
- group: auth
  href: https://artifacts.apis.io/auction/security/auction-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auction-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auction.com
coverage:
  checked: 2026-09-26
  detail: API host https://api.auction.com returns 403 and no machine‑readable spec, and the website renders only a JavaScript shell.
  evidence:
  - status: 403
    url: https://api.auction.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Auction is a technology platform that provides online auction services, enabling users to list, bid on, and purchase items in real-time. The company focuses on creating a secure, transparent, and user-friendly marketplace for both consumers and businesses, offering features such as automated bidding, auction scheduling, and detailed analytics for sellers. While currently a stub in the API Evangelist network, Auction aims to expose its functionality through APIs for integration with third‑party applications and services.
layout: provider
modified: '2026-09-26'
name: Auction
nav: Providers
network: true
overview: Auction is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Auctions, Marketplace, Bidding, and E-Commerce.
random_paper: 35
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 8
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
  previous_composite: 2.7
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
screenshot: https://apis.io/screenshots/auction/auction-2026-10-11T100807.png
security:
- kind: domain-security
  name: Auction Domain Security
  slug: auction-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auction
tags:
- Company
- Auctions
- Marketplace
- Bidding
- E-Commerce
website: https://www.auction.com
---
