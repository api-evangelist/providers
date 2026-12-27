---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ottodata-app/plans/ottodata-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ottodata-app-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ottodata-app/hosts/ottodata-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ottodata-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ottodata-app/vendors/ottodata-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ottodata-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://ottodata.app/plans
- group: auth
  href: https://artifacts.apis.io/ottodata-app/security/ottodata-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ottodata-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ottodata.app/
- group: docs
  title: ''
  type: Documentation
  url: https://ottodata.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ottodata.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://ottodata.app/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ottodata.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ottodata.app/terms
created: '2026-11-20'
description: Otto provides a market intelligence terminal for the on‑chain economy, delivering real‑time data from the Robinhood Chain L2. It aggregates tokenized stock prices, on‑chain basis differentials, news events, and social signals, offering REST/WebSocket APIs and a hosted MCP server for AI agents. The platform serves developers, traders, and AI agents with deterministic, computed data, not generated content.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/392c826e-e535-464e-92e4-32450f410d63/id-preview-be54e41f--b1b3aa46-5499-4d99-98de-71eef9fae216.lovable.app-1784193949264.png
layout: provider
modified: '2026-11-20'
name: Otto
nav: Providers
network: true
overview: 'Otto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, Data, Market Intelligence, and Onchain.


  Otto''s developer surface includes pricing, documentation, API reference, getting-started guide, and 7 more developer resources.'
plans:
- name: Otto Plans Pricing
  plan_count: 1
  slug: ottodata-app-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Otto Domain Security
  slug: ottodata-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ottodata-app
tags:
- Finance
- Cryptocurrency
- Data
- Market Intelligence
- Onchain
website: https://ottodata.app/
---
