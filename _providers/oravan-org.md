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
- group: agent
  href: https://artifacts.apis.io/oravan-org/llms/oravan-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oravan-org-llms.txt
- group: other
  href: https://artifacts.apis.io/oravan-org/hosts/oravan-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oravan-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/oravan-org/vendors/oravan-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oravan-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oravan.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oravan.org/privacy
- group: auth
  href: https://artifacts.apis.io/oravan-org/security/oravan-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oravan-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oravan.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://oravan.org/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: Oravan is a free, nonpartisan platform that provides a direct line for citizens to contact their congressional representatives. It operates without accounts, ads, trackers, or profiling, offering transparent daily counts and short‑lived counters to limit abuse. The service emphasizes privacy, open data, and civic engagement, aiming to empower individuals to voice concerns directly to lawmakers without compromising personal information.
image: https://oravan.org/en/opengraph-image?f1e1bf52047f5319
layout: provider
modified: '2026-11-20'
name: Oravan
nav: Providers
network: true
overview: Oravan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Civic Tech, Non-Profit, Privacy-Focused, and Open Data.
random_paper: 20
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oravan Domain Security
  slug: oravan-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oravan-org
tags:
- Company
- Civic Tech
- Non-Profit
- Privacy-Focused
- Open Data
website: https://oravan.org/
---
