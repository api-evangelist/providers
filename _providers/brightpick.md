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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/brightpick/hosts/brightpick-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brightpick-hosts.yml
- group: other
  href: https://artifacts.apis.io/brightpick/vendors/brightpick-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brightpick-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brightpick/security/brightpick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightpick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-10-06'
  detail: No developer program or API documentation was found on the Brightpick website.
  evidence:
  - status: 200
    url: https://brightpick.ai/
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Brightpick is a data aggregation platform that provides a marketplace for private market securities, enabling investors to discover, evaluate, and transact in secondary market offerings. The company focuses on delivering comprehensive data, analytics, and tools to facilitate liquidity and transparency in private equity, venture capital, and other alternative asset classes. As part of the API Evangelist network, Brightpick aims to expose its services via APIs for integration with financial platforms and services.
layout: provider
modified: '2026-10-06'
name: Brightpick
nav: Providers
network: true
overview: Brightpick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Marketplace, and Private Equity.
random_paper: 23
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/brightpick/brightpick-2026-11-03T122627.png
security:
- kind: domain-security
  name: Brightpick Domain Security
  slug: brightpick-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightpick
tags:
- Finance
- Data
- Marketplace
- Private Equity
website: https://www.nasdaqprivatemarket.com/
---
