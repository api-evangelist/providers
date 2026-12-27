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
  href: https://artifacts.apis.io/panelytic/hosts/panelytic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/panelytic-hosts.yml
- group: other
  href: https://artifacts.apis.io/panelytic/vendors/panelytic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/panelytic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/panelytic/security/panelytic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panelytic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://panelytic.com/
coverage:
  checked: '2026-12-23'
  detail: panelytic.com is a one-page JavaScript-rendered placeholder that says only "Payments, identity, and financial controls for autonomous machines" plus a founders@ email, with no docs, API host (api.panelytic.com does not resolve), GitHub org or published packages.
  evidence:
  - status: 200
    url: https://panelytic.com/
  - status: 404
    url: https://panelytic.com/llms.txt
  - status: 404
    url: https://panelytic.com/sitemap.xml
  - status: 404
    url: https://github.com/panelytic
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Panelytic is a New York City startup building machine economy infrastructure: payments, identity, and financial controls for autonomous machines, described on its Y Combinator listing as payment infrastructure for machines. A Y Combinator Winter 2024 company founded in 2023, it currently publishes a single-page website with a founders contact address and no public developer documentation, API reference, SDKs or machine-readable contract.'
image: https://panelytic.com/.netlify/og-image/05bde03158b998b239f64c29824b5623.jpg
layout: provider
modified: '2026-12-23'
name: Panelytic
nav: Providers
network: true
overview: Panelytic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Identity, Machine Economy, and Autonomous Agents.
random_paper: 9
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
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
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Panelytic Domain Security
  slug: panelytic-domain-security
  summary_line: TLSv1.3 · HSTS
slug: panelytic
tags:
- Company
- Payments
- Identity
- Machine Economy
- Autonomous Agents
- Financial Controls
website: https://panelytic.com/
---
