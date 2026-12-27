---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Bifrost's Manifold platform
  name: Bifrost API
  slug: bifrost-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bifrost-ai/authentication/bifrost-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bifrost-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/bifrost-ai/llms/bifrost-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bifrost-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/bifrost-ai/hosts/bifrost-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bifrost-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bifrost-ai/vendors/bifrost-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bifrost-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/bifrost-ai/packages/bifrost-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/bifrost-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/bifrost-ai/packages/bifrost-ai-packages.yml
  title: ''
  type: Packages
  url: packages/bifrost-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.app.bifrost.ai/getting-started/welcome.html
- group: auth
  href: https://artifacts.apis.io/bifrost-ai/security/bifrost-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bifrost-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bifrost.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.app.bifrost.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.bifrost.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bifrost.ai/privacy
coverage:
  checked: '2026-12-10'
  detail: Documentation site renders HTML via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.app.bifrost.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Bifrost builds simulation and evaluation infrastructure for physical AI. Its Manifold platform runs thousands of GPU‑parallel robot policy evaluations with custom rubrics and agentic failure analysis, delivering insights in minutes. Stardust generates photorealistic, multi‑sensor synthetic data for perception teams, supporting robotics, maritime, aerial, and space domains.
image: https://www.bifrost.ai/manifold/og-manifold.png
layout: provider
modified: '2026-12-10'
name: Bifrost
nav: Providers
network: true
overview: 'Bifrost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Simulation, and Data.


  Bifrost''s developer surface includes authentication, getting-started guide, documentation, engineering blog, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 16.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bifrost Authentication
  slug: bifrost-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bifrost Domain Security
  slug: bifrost-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bifrost-ai
tags:
- Company
- Artificial Intelligence
- Robotics
- Simulation
- Data
website: https://bifrost.ai/
---
