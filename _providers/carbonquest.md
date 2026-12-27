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
  href: https://artifacts.apis.io/carbonquest/hosts/carbonquest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbonquest-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://carbonquest.com/team
- group: auth
  href: https://artifacts.apis.io/carbonquest/security/carbonquest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonquest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carbonquest.com/
- group: company
  title: ''
  type: Blog
  url: https://carbonquest.com/news
- group: operate
  title: ''
  type: Support
  url: https://carbonquest.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carbonquest.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://carbonquest.com/distributed-carbon-capture
- group: other
  href: https://artifacts.apis.io/carbonquest/privacy/carbonquest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbonquest-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://carbonquest.com/
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: CarbonQuest provides distributed carbon capture solutions that turn industrial CO₂ emissions into revenue-generating resources. Their modular DCCS™ system captures CO₂ at source across biogas, low‑carbon power, and food & beverage sectors, offering financing with no upfront capital and enabling carbon credit generation, tax credits, and sustainable CO₂ supply.
layout: provider
modified: '2026-10-07'
name: CarbonQuest
nav: Providers
network: true
overview: 'CarbonQuest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Capture, Sustainability, Cleantech, and Energy.


  CarbonQuest''s developer surface includes engineering blog, support, getting-started guide, and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbonquest/carbonquest-2026-11-03T123302.png
security:
- kind: domain-security
  name: CarbonQuest Domain Security
  slug: carbonquest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carbonquest
tags:
- Company
- Carbon Capture
- Sustainability
- Cleantech
- Energy
website: https://carbonquest.com/
---
