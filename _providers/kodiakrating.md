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
- description: Provides supplier relationship management capabilities via a REST API. Documentation is hosted at the Help Center.
  name: Kodiak Hub API
  slug: kodiak-hub-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kodiakrating/llms/kodiakrating-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodiakrating-llms.txt
- group: auth
  href: https://artifacts.apis.io/kodiakrating/well-known/kodiakrating-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kodiakrating-help-security.txt
- group: agent
  href: https://artifacts.apis.io/kodiakrating/well-known/kodiakrating-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kodiakrating-well-known.yml
- group: other
  href: https://artifacts.apis.io/kodiakrating/hosts/kodiakrating-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodiakrating-hosts.yml
- group: other
  href: https://artifacts.apis.io/kodiakrating/vendors/kodiakrating-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kodiakrating-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kodiakhub.com/
- group: operate
  title: ''
  type: Support
  url: https://help.kodiakhub.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.kodiakhub.com/about/security
- group: company
  title: ''
  type: Blog
  url: https://www.kodiakhub.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.kodiakhub.com/
- group: auth
  href: https://artifacts.apis.io/kodiakrating/security/kodiakrating-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodiakrating-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kodiakhub.com
coverage:
  checked: '2026-12-05'
  detail: Help Center provides documentation but no OpenAPI or other machine‑readable contract is publicly available.
  evidence:
  - status: 200
    url: https://api.kodiakhub.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kodiak Hub provides a comprehensive Supplier Relationship Management (SRM) platform that helps organizations manage supplier onboarding, risk, performance, and collaboration. The solution offers modules for procurement strategy, supplier assessment, risk monitoring, contract management, and AI‑driven insights. It serves industries such as manufacturing, food & beverage, energy, retail, and services, enabling users to streamline spend management, improve supplier scorecards, and drive sustainable procurement practices.
image: https://www.kodiakhub.com/hubfs/Featured%20Images/Featured%20Image%20-%20Home%201.png
layout: provider
modified: '2026-12-05'
name: Kodiak Hub
nav: Providers
network: true
overview: 'Kodiak Hub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Supplier Management, Procurement, Software-as-a-Service, Artificial Intelligence, and Risk Management.


  Kodiak Hub''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodiakrating/kodiakrating-2026-12-08T223215.png
security:
- kind: domain-security
  name: Kodiak Hub Domain Security
  slug: kodiakrating-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kodiakrating
tags:
- Supplier Management
- Procurement
- Software-as-a-Service
- Artificial Intelligence
- Risk Management
website: https://www.kodiakhub.com
---
