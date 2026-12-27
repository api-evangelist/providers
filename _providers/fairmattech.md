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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fairmat.tech/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fairmat.tech/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fairmat.tech/newsroom
- group: other
  href: https://artifacts.apis.io/fairmattech/hosts/fairmattech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fairmattech-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairmattech/vendors/fairmattech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fairmattech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fairmattech/security/fairmattech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairmattech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fairmat.tech
coverage:
  checked: '2026-12-18'
  detail: OpenAPI endpoint https://www.fairmat.tech/openapi.json returned 404, no machine-readable spec found
  evidence:
  - status: 404
    url: https://www.fairmat.tech/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fairmattech is a technology company focused on providing advanced financial modeling tools and data analytics solutions for the investment sector. The firm offers a suite of APIs that enable clients to integrate sophisticated quantitative models, risk assessment, and portfolio optimization capabilities into their own applications. Fairmattech aims to democratize access to high‑quality financial analytics, supporting both institutional investors and fintech developers with reliable, scalable services.
image: https://cdn.prod.website-files.com/68c64a478d8f4053efa0e558/69114b795af39f5d3b2369ba_Frame%201073714108.png
layout: provider
modified: '2026-12-01'
name: Fairmat
nav: Providers
network: true
overview: Fairmat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Analytics, Fintech, Modeling, and Carbon Fiber Materials.
random_paper: 0
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fairmat Domain Security
  slug: fairmattech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fairmattech
tags:
- Finance
- Analytics
- Fintech
- Modeling
- Carbon Fiber Materials
- Recycled Composites
- Aerospace
- Wind Energy
- Sporting Goods
- Construction
- Automotive
- Defense
website: https://www.fairmat.tech
---
