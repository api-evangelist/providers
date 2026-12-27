---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://wunderpower.com/
- group: company
  title: ''
  type: Blog
  url: https://wunderpower.com/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wunderpower.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.wunderpower.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wunder/
- group: agent
  href: https://artifacts.apis.io/wunder/llms/wunder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wunder-llms.txt
- group: auth
  href: https://artifacts.apis.io/wunder/security/wunder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wunder-domain-security.yml
- group: other
  href: https://artifacts.apis.io/wunder/privacy/wunder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wunder-privacy-policy.yml
created: '2026-07-17'
description: Wunder (formerly Wunder Capital, wewunder.com, now wunderpower.com) is a commercial clean-energy company that deploys solar, battery storage, and EV charging infrastructure across real estate portfolios with no-CapEx energy solutions, managing projects from design through operations in 40+ US states. Backed by Techstars and a $650M partnership with Blackstone, Wunder runs its project development on Astra, a proprietary internal platform for energy data analysis, forecasting, and automation. Wunder publishes no public API or developer program.
image: https://wunderpower.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Wunder
nav: Providers
network: true
overview: 'Wunder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Energy, Clean Energy, Renewable Energy, and Real Estate.


  Wunder''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance: null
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
screenshot: https://apis.io/screenshots/wunder/wunder-2026-09-02T171025.png
security:
- kind: domain-security
  name: Wunder Domain Security
  slug: wunder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wunder
tags:
- Company
- Solar Energy
- Clean Energy
- Renewable Energy
- Real Estate
- Battery Storage
- EV Charging
- Energy
website: https://wunderpower.com/
---
