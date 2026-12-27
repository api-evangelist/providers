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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sesamesoftware/llms/sesamesoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sesamesoftware-llms.txt
- group: other
  href: https://artifacts.apis.io/sesamesoftware/hosts/sesamesoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sesamesoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/sesamesoftware/vendors/sesamesoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sesamesoftware-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sesamesoftware.com/blog
- group: auth
  href: https://artifacts.apis.io/sesamesoftware/security/sesamesoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sesamesoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sesamesoftware.com/
coverage:
  checked: '2026-10-21'
  detail: The website is built on Wix and renders content via JavaScript, preventing machine‑readable API specifications from being discovered.
  evidence:
  - status: 301
    url: https://www.sesamesoftware.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Sesame Software provides data management tools that back up, replicate, migrate, and integrate data from Salesforce, NetSuite, Oracle, Microsoft Dynamics and over 20 other endpoints into a customer‑owned database. It serves enterprises that need to automate data movement, ensure compliance, and maintain control over where their data resides.
image: https://static.wixstatic.com/media/ed693f_15162d894b17444980615f07d667be82~mv2.png/v1/fill/w_1200,h_630,al_c/ed693f_15162d894b17444980615f07d667be82~mv2.png
layout: provider
modified: '2026-10-21'
name: Sesame Software
nav: Providers
network: true
overview: 'Sesame Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Backup, Data Replication, Data Migration, Data Integration, and Enterprise Data Management.


  Sesame Software''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sesamesoftware/sesamesoftware-2026-11-03T143057.png
security:
- kind: domain-security
  name: Sesame Software Domain Security
  slug: sesamesoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sesamesoftware
tags:
- Data Backup
- Data Replication
- Data Migration
- Data Integration
- Enterprise Data Management
- Salesforce
- NetSuite
website: https://sesamesoftware.com/
---
