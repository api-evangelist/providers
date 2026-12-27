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
  href: https://artifacts.apis.io/new-age-eats/security/new-age-eats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-age-eats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newageeats.com
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/new-age-eats_stock/
coverage:
  checked: '2026-08-26'
  detail: New Age Eats was a cultivated-pork food startup that shut down in March 2023; its surviving domain newageeats.com serves a static archived copy of the old Shopify storefront and returns a real 404 on every /.well-known/, OpenAPI and llms.txt path, while the pre-rebrand domain newagemeats.com 301s to ojkgas.com, which does not resolve in DNS.
  evidence:
  - status: 200
    url: https://newageeats.com/
  - status: 404
    url: https://newageeats.com/openapi.json
  - status: 404
    url: https://newageeats.com/.well-known/api-catalog
  - status: 301
    url: https://newagemeats.com/
  - status: 403
    url: https://forgeglobal.com/new-age-eats_stock/
  reason: defunct
  state: none
created: '2026-08-26'
description: 'New Age Eats (founded 2018 in Berkeley, California as New Age Meats, rebranded to New Age Eats in 2022) was a cultivated-meat startup building cell-cultured pork sausage, combining plant protein with its own cultivated pork and a "sensomics" flavor program. It raised roughly $32 million, including a $25 million Series A in 2021 led by Hanwha Solutions, and was completing a pilot manufacturing plant in Alameda, California. Founder and CEO Brian Spears announced the company was winding down in March 2023, citing an inability to raise further capital in a turbulent market before it had any product to sell. It was a food-science company, never a software or API company: it published no developer portal, no documentation, no SDKs and no machine-readable contract of any kind. Its remaining domain, newageeats.com, now serves a static archived copy of the former direct-to-consumer marketing site; the pre-rebrand domain newagemeats.com redirects to a host that no longer resolves.'
layout: provider
modified: '2026-09-15'
name: New Age Eats
nav: Providers
network: true
overview: New Age Eats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Cultivated Meat, Alternative Protein, and Biotechnology.
random_paper: 30
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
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
screenshot: https://apis.io/screenshots/new-age-eats/new-age-eats-2026-09-02T150745.png
security:
- kind: domain-security
  name: New Age Eats Domain Security
  slug: new-age-eats-domain-security
  summary_line: TLSv1.3
slug: new-age-eats
tags:
- Company
- Food and Beverage
- Cultivated Meat
- Alternative Protein
- Biotechnology
- Consumer Packaged Goods
- Defunct
website: https://newageeats.com
---
