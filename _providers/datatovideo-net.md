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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Connect Claude, ChatGPT, Cursor or VS Code to the datatovideo.net MCP server to plan chart races from a table, record voiceovers and draw icons with credits.
  name: datatovideo MCP
  slug: datatovideo-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/datatovideo-net/plans/datatovideo-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datatovideo-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/datatovideo-net/llms/datatovideo-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datatovideo-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/datatovideo-net/well-known/datatovideo-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datatovideo-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/datatovideo-net/hosts/datatovideo-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datatovideo-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/datatovideo-net/vendors/datatovideo-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datatovideo-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datatovideo.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://datatovideo.net/support
- group: start
  title: ''
  type: SignUp
  url: https://datatovideo.net/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datatovideo.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://datatovideo.net/pricing
- group: auth
  href: https://artifacts.apis.io/datatovideo-net/security/datatovideo-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datatovideo-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datatovideo.net
- group: docs
  title: ''
  type: Documentation
  url: https://datatovideo.net/mcp-server
coverage:
  checked: '2026-12-13'
  detail: MCP endpoint requires OAuth 2.1 authentication and API keys, returning 401 on initialize.
  evidence:
  - status: 401
    url: https://datatovideo.net/mcp
  reason: auth-required
  state: gated
created: '2026-12-13'
description: datatovideo.net provides a free, browser‑based tool that converts CSV or spreadsheet data into animated bar, column, line, pie, or map chart race videos (MP4). Users can upload data, select a chart type, and receive a watermarked video without creating an account.
image: https://datatovideo.net/og.jpg
layout: provider
modified: '2026-12-13'
name: datatovideo.net
nav: Providers
network: true
overview: 'datatovideo.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Visualization, Video Generation, and CSV.


  datatovideo.net''s developer surface includes support, signup flow, pricing, documentation, and 9 more developer resources.'
plans:
- name: datatovideo.net Plans Pricing
  plan_count: 9
  slug: datatovideo-net-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 17.9
      score: 15.7
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: datatovideo.net Domain Security
  slug: datatovideo-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datatovideo-net
tags:
- Company
- Data Visualization
- Video Generation
- CSV
website: https://datatovideo.net
---
