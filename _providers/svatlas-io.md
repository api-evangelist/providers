---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Silicon Valley Atlas platform
  name: Silicon Valley Atlas API
  slug: silicon-valley-atlas-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/svatlas-io/plans/svatlas-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/svatlas-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/svatlas-io/llms/svatlas-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/svatlas-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/svatlas-io/well-known/svatlas-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svatlas-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/svatlas-io/hosts/svatlas-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svatlas-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/svatlas-io/vendors/svatlas-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svatlas-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svatlas.io/terms
- group: operate
  title: ''
  type: Support
  url: https://svatlas.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svatlas.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://svatlas.io/pricing
- group: auth
  href: https://artifacts.apis.io/svatlas-io/security/svatlas-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svatlas-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svatlas.io/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI or other machine‑readable contract is published; the site provides human‑readable documentation only.
  evidence:
  - status: 200
    url: https://svatlas.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Silicon Valley Atlas (svatlas.io) is a platform that helps founders discover accelerator‑backed startups that are likely to buy their product. By entering a website URL, the service maps the market, ranks relevant startups, and provides detailed profiles, enabling targeted outreach and sales planning. The site offers free and paid plans, integrates with AI agents, and includes tools for managing lists, contacts, and outreach workflows.
image: https://svatlas.io/mcp-icon.png
layout: provider
modified: '2026-11-25'
name: Silicon Valley Atlas
nav: Providers
network: true
overview: 'Silicon Valley Atlas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform, Startups, Markets, and Sales.


  Silicon Valley Atlas'' developer surface includes support, pricing, and 9 more developer resources.'
plans:
- name: Silicon Valley Atlas Plans Pricing
  plan_count: 3
  slug: svatlas-io-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Silicon Valley Atlas Domain Security
  slug: svatlas-io-domain-security
  summary_line: TLSv1.3
slug: svatlas-io
tags:
- Company
- Platform
- Startups
- Markets
- Sales
- Artificial Intelligence
website: https://svatlas.io/
---
