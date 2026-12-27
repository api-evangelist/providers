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
  href: https://artifacts.apis.io/nextmeats/hosts/nextmeats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextmeats-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextmeats/vendors/nextmeats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextmeats-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nextmeats/security/nextmeats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextmeats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextmeats.co.jp
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host (api.co.jp) after probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.co.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Nextmeats is a food technology company developing cultivated meat products using cellular agriculture. Based in Japan, they aim to provide sustainable, animal‑free protein alternatives that match the taste and texture of traditional meat. Their platform focuses on scalable bioprocessing, regulatory compliance, and consumer education to accelerate the adoption of clean meat worldwide.
image: https://vwgicd5wgadc0b2l.public.blob.vercel-storage.com/assets/7cc76897c4c8429aaf2236409259e282/0fa3d7a4c1214531baef4b2c6a62fe2e/ogp-jp-fb.png?q=100
layout: provider
modified: '2026-12-17'
name: Nextmeats
nav: Providers
network: true
overview: Nextmeats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Cultivated Meat, Biotechnology, and Sustainability.
random_paper: 25
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nextmeats Domain Security
  slug: nextmeats-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nextmeats
tags:
- Company
- Food Tech
- Cultivated Meat
- Biotechnology
- Sustainability
website: https://www.nextmeats.co.jp
---
