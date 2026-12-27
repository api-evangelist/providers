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
api_count: 1
apis:
- description: API reference documentation for Iqinetics (Vertiq).
  name: Iqinetics API
  slug: iqinetics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/iqinetics/hosts/iqinetics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iqinetics-hosts.yml
- group: other
  href: https://artifacts.apis.io/iqinetics/vendors/iqinetics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iqinetics-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.vertiq.co/support
- group: company
  title: ''
  type: Blog
  url: https://www.vertiq.co/blog
- group: auth
  href: https://artifacts.apis.io/iqinetics/security/iqinetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iqinetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vertiq.co/search?q=Iqinetics
coverage:
  checked: '2026-12-04'
  detail: Documentation is publicly available but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://iqmotion.readthedocs.io/en/latest/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Iqinetics, a brand of Vertiq, designs and manufactures high‑performance propulsion systems for mission‑critical unmanned aerial systems. Offering tightly integrated motors, electronic speed controllers, and advanced control software, the company serves demanding commercial and defense applications worldwide. Its products emphasize precision, reliability, and compliance with standards such as Blue UAS and NDAA.
image: http://images.squarespace-cdn.com/content/v1/62981f8ddf7dc07b7eed3f3f/04170c32-0c7e-434c-8f13-effa881fe58e/vertiq_logo_white.png?format=1500w
layout: provider
modified: '2026-12-04'
name: Iqinetics
nav: Providers
network: true
overview: 'Iqinetics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Propulsion, UAV, Motors, ESC, and Control Software.


  Iqinetics'' developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 7.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
  provenance: null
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
screenshot: https://apis.io/screenshots/iqinetics/iqinetics-2026-12-08T221243.png
security:
- kind: domain-security
  name: Iqinetics Domain Security
  slug: iqinetics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: iqinetics
tags:
- Propulsion
- UAV
- Motors
- ESC
- Control Software
website: https://www.vertiq.co/search?q=Iqinetics
---
