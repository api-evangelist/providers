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
  href: https://artifacts.apis.io/montauk-climate/hosts/montauk-climate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/montauk-climate-hosts.yml
- group: other
  href: https://artifacts.apis.io/montauk-climate/vendors/montauk-climate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/montauk-climate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://montaukcap.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://montaukcap.com/privacy-notice
- group: auth
  href: https://artifacts.apis.io/montauk-climate/security/montauk-climate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montauk-climate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://montaukcap.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://montaukcap.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Montauk Climate, operating under Montauk Capital, delivers innovative climate‑focused financial solutions across the full stack of the Electron Economy. By integrating sustainable investment strategies with cutting‑edge technology, it aims to accelerate climate‑positive projects, support resilient infrastructure, and empower stakeholders to achieve long‑term environmental and economic impact.
image: https://cdn.prod.website-files.com/6902b60dd4e9e1230af3c419/6902c4fc5c1d3f42ed0dbbce_Montauk%20Climate%20opengraph.png
layout: provider
modified: '2026-12-16'
name: Montauk Climate
nav: Providers
network: true
overview: Montauk Climate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Venture Capital, Venture Studio, Investment Platform, Technology, and Energy.
random_paper: 27
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 13.2
      score: 9.8
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.71
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Montauk Climate Domain Security
  slug: montauk-climate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: montauk-climate
tags:
- Venture Capital
- Venture Studio
- Investment Platform
- Technology
- Energy
- Sustainability
website: https://montaukcap.com/
---
