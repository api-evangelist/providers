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
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/supertake/integrations/supertake-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/supertake-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/supertake/plans/supertake-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supertake-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/supertake/llms/supertake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supertake-llms.txt
- group: other
  href: https://artifacts.apis.io/supertake/hosts/supertake-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/supertake-hosts.yml
- group: other
  href: https://artifacts.apis.io/supertake/vendors/supertake-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/supertake-vendors.yml
- group: auth
  href: https://artifacts.apis.io/supertake/security/supertake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supertake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supertake.com/
- group: company
  title: ''
  type: Blog
  url: https://supertake.com/journal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supertake.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supertake.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://supertake.com/faq
- group: company
  title: ''
  type: Twitter
  url: https://x.com/supertake
coverage:
  checked: '2026-12-24'
  detail: Supertake's site (home, about, FAQ, journal, llms.txt, sitemap) describes only a consumer investing app with no developer docs or public API; /docs and /developers 404 and the one /api/mcp route answers 401 to a signed-out Clerk session and is not documented or advertised anywhere.
  evidence:
  - status: 200
    url: https://supertake.com/llms.txt
  - status: 404
    url: https://supertake.com/docs
  - status: 404
    url: https://supertake.com/developers
  - status: 401
    url: https://supertake.com/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Supertake, Inc. is an early-beta consumer investing app that uses AI agents to turn plain-English investing ideas ("takes") into custom long-only stock and ETF baskets, bought and managed in the user's own connected brokerage account such as Robinhood or Coinbase, with a Practice Mode for simulated funds and the ability to copy other users' takes. It is backed by Union Square Ventures, Adjacent and Coinbase Ventures, and publishes no public developer API.
image: https://supertake.com/opengraph-image?2b0bd3123fb71e00
layout: provider
modified: '2026-12-24'
name: Supertake
nav: Providers
network: true
overview: 'Supertake is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Investment, Brokerage, and Portfolio.


  Supertake''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Supertake Plans Pricing
  plan_count: 1
  slug: supertake-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supertake Domain Security
  slug: supertake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supertake
tags:
- Artificial Intelligence
- Investment
- Brokerage
- Portfolio
website: https://supertake.com/
---
