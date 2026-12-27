---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/munispot-com/plans/munispot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/munispot-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/munispot-com/hosts/munispot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/munispot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/munispot-com/vendors/munispot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/munispot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.munispot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.munispot.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.munispot.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.munispot.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.munispot.com/blog
- group: auth
  href: https://artifacts.apis.io/munispot-com/security/munispot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/munispot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://munispot.com/
coverage:
  checked: '2026-11-19'
  detail: API documentation page https://www.munispot.com/api-docs returns HTML rendered by JavaScript with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.munispot.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MuniSpot provides standardized financial statements for more than 20,000 U.S. governments, covering balance sheets, income statements, and long‑term obligations across up to ten fiscal years. The data is available as bulk CSV, Excel, or JSON files and through a REST API, enabling analysts, asset managers, government officials, researchers, and platforms to access audited statements, ratios, peer benchmarks, and AI‑generated summaries for their models and applications.
image: https://www.munispot.com/opengraph-image.png?opengraph-image.576db2b1.png
layout: provider
modified: '2026-11-18'
name: MuniSpot
nav: Providers
network: true
overview: 'MuniSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Municipal Finance, Financial Data, Public Sector, Research, and Asset Management.


  MuniSpot''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: MuniSpot Plans Pricing
  plan_count: 2
  slug: munispot-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MuniSpot Domain Security
  slug: munispot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: munispot-com
tags:
- Municipal Finance
- Financial Data
- Public Sector
- Research
- Asset Management
- Platform
website: https://munispot.com/
---
