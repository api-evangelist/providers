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
- description: Provides public holiday dates for England, Wales, Scotland, Northern Ireland and selected European countries.
  name: nextbank-holiday API
  slug: nextbank-holiday-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nextbank-holiday/llms/nextbank-holiday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextbank-holiday-llms.txt
- group: other
  href: https://artifacts.apis.io/nextbank-holiday/hosts/nextbank-holiday-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextbank-holiday-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextbank-holiday/vendors/nextbank-holiday-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextbank-holiday-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nextbank-holiday/security/nextbank-holiday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextbank-holiday-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextbank.holiday/
created: '2026-11-19'
description: Nextbank.holiday provides up‑to‑date information on upcoming bank holidays across England, Wales, Scotland, Northern Ireland and several European countries. The site lists dates, regional variations and offers multilingual support, updating weekly to reflect official calendars. It serves developers, planners and the public with a simple API‑friendly format and clear metadata, ensuring reliable integration into scheduling tools and applications.
image: https://nextbank.holiday/og.png
layout: provider
modified: '2026-11-19'
name: nextbank.holiday
nav: Providers
network: true
overview: nextbank.holiday is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bank Holiday, United Kingdom, Europe, and Calendar.
random_paper: 10
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.06
      facet: regulatory
      mean: 20.4
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.48
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: nextbank.holiday Domain Security
  slug: nextbank-holiday-domain-security
  summary_line: TLSv1.3
slug: nextbank-holiday
tags:
- Bank Holiday
- United Kingdom
- Europe
- Calendar
website: https://nextbank.holiday/
---
