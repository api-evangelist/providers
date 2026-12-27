---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.itzcash.com'', ''status'': 302, ''note'': ''declared website redirects to https://ebixcash.com/ — a different registrable domain (itzcash.com -> ebixcash.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Ebix
  type: ParentCompany
  url: https://apis.io/providers/ebix/
- group: auth
  href: https://artifacts.apis.io/itzcash/security/itzcash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itzcash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.itzcash.com
created: '2026-07-17'
description: 'Itzcash (ItzCash Card Ltd, operated by Ebix Payment Services Private Limited, CIN U74999MH2006PTC160835, Mumbai) was one of India''s early prepaid payment and digital-payments companies, offering prepaid/gift cards, utility and bill payments, domestic money transfer, insurance and travel payments, and an agent-assisted retail payment network across India. The company was acquired by Ebix, Inc. in 2017 and folded into the EbixCash financial-exchange business. The ItzCash brand has since been retired: www.itzcash.com now redirects to ebixcash.com, and there is no first-party ItzCash developer portal, public API, or OpenAPI definition. This profile was surfaced as a Lightspeed Venture Partners portfolio company and is retained as a historical company record in the API Evangelist network. Any live API surface belongs to the parent EbixCash entity (an "Ebixcash API Hub" root responds at api.ebixcash.com), not to the ItzCash brand.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/itzcash.png
layout: provider
modified: '2026-07-19'
name: Itzcash
nav: Providers
network: true
overview: Itzcash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Prepaid Cards, Digital Payments, and Fintech.
random_paper: 38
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
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itzcash/itzcash-2026-07-25T223017.png
security:
- kind: domain-security
  name: Itzcash Domain Security
  slug: itzcash-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: itzcash
tags:
- Company
- Payments
- Prepaid Cards
- Digital Payments
- Fintech
- Bill Payments
- Money Transfer
- India
website: https://www.itzcash.com
---
