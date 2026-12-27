---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/kreditech_stock/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kreditech
coverage:
  checked: '2026-08-23'
  detail: Monedo (formerly Kreditech) filed for insolvency in Hamburg in September 2020 and ceased operations that December; it no longer holds either of its own domains, and monedo.com - re-registered through GoDaddy in September 2022 - now answers HTTP 200 with the same 114-byte parking redirect shell on every path including /openapi.json and every /.well-known/ path, serves an llms.txt whose only subject is the sale of the domain name, and wildcards api./developer./docs. to the same parking IPs.
  evidence:
  - status: 200
    url: https://monedo.com/
  - status: 200
    url: https://monedo.com/openapi.json
  - status: 200
    url: https://monedo.com/.well-known/agent-card.json
  - status: 200
    url: https://monedo.com/llms.txt
  - status: 202
    url: https://kreditech.com/
  - status: 404
    url: https://api.github.com/orgs/monedo
  - status: 200
    url: https://github.com/Kreditech
  - status: 403
    url: https://forgeglobal.com/kreditech_stock/
  reason: defunct
  state: none
created: '2026-08-23'
description: 'Monedo, founded in Hamburg in 2012 as Kreditech and renamed Monedo in March 2020, was a German online consumer lender that underwrote short-term and installment credit in Poland, Spain, Russia, Romania, India and Mexico using a self-learning machine-learning scoring engine over thousands of alternative data points instead of traditional bureau scores. Backed by Peter Thiel, J.C. Flowers and Naspers, it was valued above EUR 230m in 2017. It marketed a business-facing Lending-as-a-Service / Credit-as-a-Service partner API that let retailers, telcos, banks and payment providers embed its credit products and point-of-sale financing, but that surface was sales-gated for its whole life: the company never operated a public developer portal, never published a reference, and never published a machine-readable contract. Monedo filed for insolvency in a Hamburg court in September 2020 and ceased operations in December 2020. Both monedo.com and kreditech.com lapsed and were re-registered
  by unrelated parties in 2022 - monedo.com is now a GoDaddy aftermarket listing offered for sale - so no company-controlled web or API surface remains.'
image: https://avatars.githubusercontent.com/u/8436933?v=4
layout: provider
modified: '2026-09-15'
name: Monedo
nav: Providers
network: true
overview: Monedo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Financial Services, Fintech, and Lending.
random_paper: 27
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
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
screenshot: https://apis.io/screenshots/kreditech/kreditech-2026-10-11T190909.png
slug: kreditech
tags:
- Company
- Defunct
- Financial Services
- Fintech
- Lending
- Consumer Credit
- Credit Scoring
- Machine Learning
- Point of Sale Financing
- Germany
---
