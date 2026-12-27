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
- description: Provides logistics platform services as described on the company website. No machine‑readable contract was found; the documentation site renders only JavaScript.
  name: GOGOX API
  slug: gogox-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gogoxholdings/hosts/gogoxholdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gogoxholdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/gogoxholdings/vendors/gogoxholdings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gogoxholdings-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gogoxholdings/security/gogoxholdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gogoxholdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gogoxholdings.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gogoxholdings.com/en/index.php
- group: company
  title: ''
  type: About
  url: https://www.gogoxholdings.com/en/about_profile.php
- group: operate
  title: ''
  type: Contact
  url: https://www.gogoxholdings.com/en/ir_contact.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gogoxholdings.com/tc/index.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gogoxholdings.com/sc/index.php
coverage:
  checked: '2026-12-13'
  detail: Documentation pages render only JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.gogoxholdings.com/en/index.php
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: 'GOGOX is a leading online intra‑city logistics platform operating across Asia. The company provides technology‑powered, user‑centric logistics solutions, operating two well‑known brands: Kuaigou Dache in mainland China and GOGOX internationally. It aims to simplify intra‑city deliveries through a one‑stop platform, expanding services and products while committing to sustainable development and social good.'
layout: provider
modified: '2026-12-13'
name: GOGOX
nav: Providers
network: true
overview: 'GOGOX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  GOGOX''s developer surface includes documentation and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GOGOX Domain Security
  slug: gogoxholdings-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gogoxholdings
tags:
- Company
website: https://gogoxholdings.com
---
