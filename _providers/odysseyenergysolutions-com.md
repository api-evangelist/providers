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
  href: https://artifacts.apis.io/odysseyenergysolutions-com/hosts/odysseyenergysolutions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odysseyenergysolutions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/odysseyenergysolutions-com/vendors/odysseyenergysolutions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odysseyenergysolutions-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.odysseyenergysolutions.com/portal/en/kb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odysseyenergysolutions.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://odysseyenergysolutions.com/categories/press
- group: docs
  title: ''
  type: Documentation
  url: https://help.odysseyenergysolutions.com/
- group: auth
  href: https://artifacts.apis.io/odysseyenergysolutions-com/security/odysseyenergysolutions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odysseyenergysolutions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odysseyenergysolutions.com
- group: company
  title: ''
  type: Blog
  url: https://odysseyenergysolutions.com/news-insights/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.odysseyenergysolutions.com/mcp
  - status: 200
    url: https://odysseyenergysolutions.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Odyssey Energy Solutions provides financing, procurement, and operational tools for distributed renewable energy projects, serving over 6,000 renewable energy companies across 50+ countries with $3B+ financing available.
image: https://cdn.prod.website-files.com/64215dde2dcacceaa70d7bd9/645132634b49737dfbe750ce_odyssey-open-graph.jpg
layout: provider
modified: '2026-10-24'
name: Odyssey
nav: Providers
network: true
overview: 'Odyssey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Finance, Renewables, and Solutions.


  Odyssey''s developer surface includes support, documentation, engineering blog, and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 13.2
      score: 6.9
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/odysseyenergysolutions-com/odysseyenergysolutions-com-2026-11-03T140443.png
security:
- kind: domain-security
  name: Odyssey Domain Security
  slug: odysseyenergysolutions-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: odysseyenergysolutions-com
tags:
- Company
- Energy
- Finance
- Renewables
- Solutions
website: https://odysseyenergysolutions.com
---
