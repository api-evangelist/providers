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
  href: https://artifacts.apis.io/gfz-potsdam/hosts/gfz-potsdam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gfz-potsdam-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gfz.de/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://www.gfz.de/sektion/erdsystem-modellierung/daten-produkte-dienste/aod1b-product/news
- group: auth
  href: https://artifacts.apis.io/gfz-potsdam/security/gfz-potsdam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gfz-potsdam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gfz.de
- group: commercial
  href: https://artifacts.apis.io/gfz-potsdam/terms/gfz-potsdam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gfz-potsdam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gfz-potsdam/eligibility/gfz-potsdam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gfz-potsdam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gfz-potsdam/ai-preferences/gfz-potsdam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gfz-potsdam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gfz-potsdam/data-license/gfz-potsdam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gfz-potsdam-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.gfz-potsdam.de
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: GFZ Helmholtz Centre for Geosciences (GFZ) in Potsdam, Germany, is a leading research institution providing scientific services and data on Earth system science. It offers geophysical data, models, and tools for researchers, policymakers, and industry, supporting studies in seismology, geodesy, climate, and natural hazards. The centre collaborates internationally and publishes extensive datasets and APIs for accessing geoscientific information.
layout: provider
modified: '2026-10-26'
name: GFZ Potsdam
nav: Providers
network: true
overview: GFZ Potsdam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geosciences, Research, Data, and Earth Science.
random_paper: 12
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gfz-potsdam/gfz-potsdam-2026-11-03T132813.png
security:
- kind: domain-security
  name: GFZ Potsdam Domain Security
  slug: gfz-potsdam-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gfz-potsdam
tags:
- Company
- Geosciences
- Research
- Data
- Earth Science
website: https://www.gfz.de
---
