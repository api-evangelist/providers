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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ShareSEER provides real‑time SEC insider trading, 13F holdings, and company filing data via a web platform and API.
  name: ShareSEER API
  slug: shareseer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/shareseer-com/llms/shareseer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shareseer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shareseer-com/well-known/shareseer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shareseer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shareseer-com/hosts/shareseer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shareseer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shareseer-com/vendors/shareseer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shareseer-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://shareseer.com/login
- group: auth
  href: https://artifacts.apis.io/shareseer-com/security/shareseer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shareseer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shareseer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shareseer.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://shareseer.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shareseer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shareseer.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://shareseer.com/blog/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.shareseer.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShareSEER provides real‑time SEC insider trading, 13F holdings, and company filing data via a web platform and API. Users can track insider trades, view institutional holdings, and search filings instantly, with free access and no credit‑card requirement. The service integrates with AI assistants like Claude, offering a seamless data source for financial analysis and automation.
layout: provider
modified: '2026-11-24'
name: ShareSEER
nav: Providers
network: true
overview: 'ShareSEER is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, SEC, and Insider Trading.


  ShareSEER''s developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 20.6
      score: 13.3
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShareSEER Domain Security
  slug: shareseer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shareseer-com
tags:
- Finance
- Data
- SEC
- Insider Trading
website: https://shareseer.com/
---
