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
- description: Open API for snow reports and season totals.
  name: Powder to the People API
  slug: powder-to-the-people-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/powdertothepeople-org/llms/powdertothepeople-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powdertothepeople-org-llms.txt
- group: other
  href: https://artifacts.apis.io/powdertothepeople-org/hosts/powdertothepeople-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/powdertothepeople-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/powdertothepeople-org/vendors/powdertothepeople-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/powdertothepeople-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/powdertothepeople-org/security/powdertothepeople-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powdertothepeople-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powdertothepeople.org/
- group: docs
  title: ''
  type: Documentation
  url: https://powdertothepeople.org/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powdertothepeople.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powdertothepeople.org/privacy
- group: operate
  title: ''
  type: Support
  url: https://powdertothepeople.org/contact
coverage:
  checked: '2026-11-21'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 404
    url: https://powdertothepeople.org/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Powder to the People provides free, real-time snow reports and season totals for nearly 400 ski resorts across the US and Canada. Data is sourced from public NOAA, NWS, RCC‑ACIS, NRCS SNOTEL, and Open‑Meteo, with modeled estimates where stations are unavailable. The service is ad‑free, requires no login, and offers an open API for developers.
image: https://powdertothepeople.org/opengraph-image?e2bcc20410d80057
layout: provider
modified: '2026-11-21'
name: Powder to the People
nav: Providers
network: true
overview: 'Powder to the People is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Snow, Weather, Outdoors, and Free.


  Powder to the People''s developer surface includes documentation, support, and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Powder to the People Domain Security
  slug: powdertothepeople-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: powdertothepeople-org
tags:
- Company
- Snow
- Weather
- Outdoors
- Free
website: https://powdertothepeople.org/
---
