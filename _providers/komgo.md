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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/komgo/well-known/komgo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/komgo-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://support.komgo.io/
- group: company
  title: ''
  type: Newsroom
  url: https://komgo.io/newsroom
- group: other
  href: https://artifacts.apis.io/komgo/hosts/komgo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/komgo-hosts.yml
- group: other
  href: https://artifacts.apis.io/komgo/vendors/komgo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/komgo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/komgo/security/komgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/komgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://komgo.io
coverage:
  checked: '2026-12-19'
  detail: Homepage and attempted spec URLs return HTML pages, indicating docs are rendered via JavaScript and no machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.komgo.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Komgo provides a trade finance platform and solutions for financial institutions and corporates, enabling them to simplify and digitize trade finance processes. The platform offers tools such as Konsole, Digital Instrument Certificate, Market, Check, and Trakk to streamline transactions, improve compliance, and enhance visibility across the trade lifecycle. It serves hundreds of firms worldwide, delivering secure, efficient, and scalable services for trade finance operations.
image: https://cdn.prod.website-files.com/60867c6f28908faa7520b774/60ba311e20e0ad0ecf7330fe_Komgo_PTN_Logo_Blue.svg
layout: provider
modified: '2026-12-05'
name: Komgo
nav: Providers
network: true
overview: 'Komgo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trade Finance, Platform, Solutions, and Financial Institutions.


  Komgo''s developer surface includes support and 6 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.85
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/komgo/komgo-2026-12-08T223300.png
security:
- kind: domain-security
  name: Komgo Domain Security
  slug: komgo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: komgo
tags:
- Company
- Trade Finance
- Platform
- Solutions
- Financial Institutions
website: https://komgo.io
---
