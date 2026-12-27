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
  href: https://artifacts.apis.io/lampata-ltd/llms/lampata-ltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lampata-ltd-llms.txt
- group: other
  href: https://artifacts.apis.io/lampata-ltd/hosts/lampata-ltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lampata-ltd-hosts.yml
- group: other
  href: https://artifacts.apis.io/lampata-ltd/vendors/lampata-ltd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lampata-ltd-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lampata.co.uk/privacypolicy/
- group: auth
  href: https://artifacts.apis.io/lampata-ltd/security/lampata-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lampata-ltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lampata.eu/
- group: other
  href: https://artifacts.apis.io/lampata-ltd/privacy/lampata-ltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lampata-ltd-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.lampata.eu/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Lampata provides geospatial AI, earth observation, and open‑science engineering services. It builds geo‑spatial systems, data platforms, analyst‑ready applications, and reusable workflows for space agencies, research institutions, sustainability analysts, and enterprises that need decision‑ready intelligence.
image: https://lampata.co.uk/lampatageospatial_logo.jpeg
layout: provider
modified: '2026-10-23'
name: Lampata LTD
nav: Providers
network: true
overview: Lampata LTD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial AI, Earth Observation, Open Science, Data Platforms, and Sustainability Analytics.
random_paper: 25
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lampata-ltd/lampata-ltd-2026-11-03T134631.png
security:
- kind: domain-security
  name: Lampata LTD Domain Security
  slug: lampata-ltd-domain-security
  summary_line: TLSv1.3
slug: lampata-ltd
tags:
- Geospatial AI
- Earth Observation
- Open Science
- Data Platforms
- Sustainability Analytics
- Space Agencies
- Research Institutions
- Enterprise Intelligence
website: https://www.lampata.eu/
---
