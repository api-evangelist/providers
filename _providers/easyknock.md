---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/easyknock/security/easyknock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyknock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.easyknock.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/easyknock_stock/
coverage:
  checked: '2026-08-12'
  detail: EasyKnock ceased operations on 2024-12-06; easyknock.com now serves only a static "EasyKnock has closed its doors" notice out of a Google Cloud Storage bucket, and the legacy api.easyknock.com host answers Cloudflare error 1016 because its origin DNS record has been deleted.
  evidence:
  - status: 200
    url: https://www.easyknock.com/
  - status: 530
    url: https://api.easyknock.com/openapi.json
  - status: 404
    url: https://www.easyknock.com/.well-known/api-catalog
  - status: 404
    url: https://api.github.com/orgs/easyknock
  reason: defunct
  state: none
created: '2026-08-12'
description: 'EasyKnock was a New York based residential real estate fintech, founded in 2016 by Jared Kessler, that pioneered consumer sale-leaseback in the United States: homeowners sold their house to EasyKnock for cash and stayed on as renting tenants with an option to repurchase. The company raised roughly $430 million in equity and debt and rolled up several proptech businesses — Ribbon Home, Onder, Balance Home, HomePace and FarmlandFinder — before consumer lawsuits and state attorney general and regulator actions in Massachusetts, Michigan, Connecticut, Texas, Maryland, South Carolina, Pennsylvania and Ohio over its sale-leaseback disclosures. EasyKnock announced it had closed its doors on December 6, 2024. Its website is now a single static shutdown notice, its api.easyknock.com host answers Cloudflare error 1016 (origin DNS deleted), and it never published a public developer program, API reference, SDK or machine-readable specification. This profile is retained as a historical
  record; there is no API surface to enrich.'
layout: provider
modified: '2026-08-12'
name: EasyKnock
nav: Providers
network: true
overview: EasyKnock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Real Estate, PropTech, and Fintech.
random_paper: 8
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
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easyknock/easyknock-2026-09-02T145326.png
security:
- kind: domain-security
  name: EasyKnock Domain Security
  slug: easyknock-domain-security
  summary_line: TLSv1.3 · DMARC
slug: easyknock
tags:
- Company
- Defunct
- Real Estate
- PropTech
- Fintech
- Sale-Leaseback
- Home Equity
- Mortgage
- Consumer Finance
website: https://www.easyknock.com/
---
