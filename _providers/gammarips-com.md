---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for GammaRips platform, documented at the developer portal. No machine-readable contract found.
  name: GammaRips API
  slug: gammarips-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gammarips-com/plans/gammarips-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gammarips-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gammarips-com/llms/gammarips-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gammarips-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gammarips-com/well-known/gammarips-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gammarips-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gammarips-com/hosts/gammarips-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gammarips-com-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://gammarips.com/signals/TEAM
- group: auth
  href: https://artifacts.apis.io/gammarips-com/security/gammarips-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gammarips-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gammarips.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gammarips.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://gammarips.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://gammarips.com/developers
- group: company
  title: ''
  type: Blog
  url: https://gammarips.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://gammarips.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gammarips.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gammarips.com/privacy
coverage:
  checked: '2026-11-09'
  detail: Developer portal pages are JavaScript-rendered, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://gammarips.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: GammaRips provides AI agents with high-quality option contracts nightly, ranking thousands of US equities by liquidity and offering a curated pool of 40‑50 deep‑book contracts. The service is free, subscription‑based for agents, and includes an MCP endpoint for trade‑plan generation. Founded by Evan Parra, the platform aims to empower autonomous trading agents with reliable data and tools.
image: https://gammarips.com/og-image.png?v=3
layout: provider
modified: '2026-11-09'
name: GammaRips
nav: Providers
network: true
overview: 'GammaRips is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Options, AI Trading, and Financial Data.


  GammaRips'' developer surface includes documentation, getting-started guide, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: GammaRips Plans Pricing
  plan_count: 3
  slug: gammarips-com-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 22.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gammarips-com/gammarips-com-2026-12-08T211350.png
security:
- kind: domain-security
  name: GammaRips Domain Security
  slug: gammarips-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gammarips-com
tags:
- Options
- AI Trading
- Financial Data
website: https://gammarips.com/
---
