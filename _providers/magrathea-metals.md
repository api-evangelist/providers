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
- description: Magrathea Metals does not appear to provide a public developer API.
  name: Magrathea Metals API
  slug: magrathea-metals-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/magrathea-metals/hosts/magrathea-metals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magrathea-metals-hosts.yml
- group: other
  href: https://artifacts.apis.io/magrathea-metals/vendors/magrathea-metals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magrathea-metals-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.magratheametals.com/news
- group: auth
  href: https://artifacts.apis.io/magrathea-metals/security/magrathea-metals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magrathea-metals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.magratheametals.com/
coverage:
  checked: '2026-12-15'
  detail: The company operates a website but provides no public developer API.
  evidence:
  - status: 404
    url: https://www.magratheametals.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-15'
description: Magrathea Metals is a technology company that produces clean magnesium metal from seawater and brines using a new electrolytic process. It supplies magnesium for defense platforms such as the UH‑60 Blackhawk and F‑35, as well as for aerospace, automotive, and other industrial applications. The company targets U.S. and European manufacturers seeking domestic, secure sources of this defense‑critical material.
image: https://cdn.prod.website-files.com/6a87a9fbc6afc69fd0c4a29e/6abeb27cffc8548dc4342263_Open%20Graph.png
layout: provider
modified: '2026-12-15'
name: Magrathea Metals
nav: Providers
network: true
overview: Magrathea Metals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Magnesium, Industrial Metals, Critical Minerals, and Supply Chain.
random_paper: 29
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
  coverage:
    artifact_dirs: 6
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
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Magrathea Metals Domain Security
  slug: magrathea-metals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: magrathea-metals
tags:
- Magnesium
- Industrial Metals
- Critical Minerals
- Supply Chain
website: https://www.magratheametals.com/
---
