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
  href: https://artifacts.apis.io/ryhla/hosts/ryhla-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ryhla-hosts.yml
- group: other
  href: https://artifacts.apis.io/ryhla/vendors/ryhla-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ryhla-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ryhla/security/ryhla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ryhla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ryhla.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ryhla
coverage:
  checked: '2026-12-23'
  detail: ryhla.ai is a single marketing page for its grid-interconnection modeling service whose only call to action is a "Test us on a project" contact form; /docs, /pricing, /llms.txt and /sitemap.xml all 404, no docs host exists, the product is a customer web app at app.ryhla.ai behind a login, and an undocumented app.ryhla.ai/api/mcp path answers 401 to anonymous requests without being advertised anywhere.
  evidence:
  - status: 200
    url: https://ryhla.ai
  - status: 404
    url: https://ryhla.ai/docs
  - status: 404
    url: https://ryhla.ai/llms.txt
  - status: 404
    url: https://ryhla.ai/pricing
  - status: 401
    url: https://app.ryhla.ai/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ryhla, Inc. (Y Combinator-backed) builds feeder-level models of electric distribution and subtransmission grids for interconnection. Trained on proprietary data, aligned with interconnection standards and backtested against utility study results, the models let solar, battery storage, EV charging and small data center developers choose sites, pick the feeder and point of interconnection, and size 1-50 MW projects before filing. Ryhla publishes no public API or developer documentation; its product is a customer web application at app.ryhla.ai.
image: https://ryhla.ai/og.jpg
layout: provider
modified: '2026-12-23'
name: Ryhla
nav: Providers
network: true
overview: Ryhla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Grid, Interconnection, and Renewable Energy.
random_paper: 24
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ryhla Domain Security
  slug: ryhla-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ryhla
tags:
- Company
- Energy
- Electric Grid
- Interconnection
- Renewable Energy
- Grid Modeling
website: https://ryhla.ai
---
