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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hundo-finance/llms/hundo-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hundo-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/hundo-finance/well-known/hundo-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hundo-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/hundo-finance/hosts/hundo-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hundo-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/hundo-finance/vendors/hundo-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hundo-finance-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://hundo.finance/blog
- group: auth
  href: https://artifacts.apis.io/hundo-finance/security/hundo-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hundo-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hundo.finance/
coverage:
  checked: '2026-11-11'
  detail: The main site returns HTML shells for OpenAPI URLs, preventing machine‑readable spec discovery.
  evidence:
  - status: 200 (HTML shell)
    url: https://hundo.finance/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Hundo is a net‑worth and expense‑tracking platform that lets users capture spending with a tap, pin insightful data, and ask an AI assistant questions across all accounts and currencies. The service offers a free tier, AI‑driven financial insights, and a modern web interface designed to help individuals monitor and grow their net worth.
image: https://hundo.finance/og.png
layout: provider
modified: '2026-11-11'
name: Hundo
nav: Providers
network: true
overview: 'Hundo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Expense Tracker, Net Worth Tracker, and AI Assistant.


  Hundo''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.51
      facet: regulatory
      mean: 17.9
      score: 7.8
      weight: 0.15
    base: 5.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hundo-finance/hundo-finance-2026-12-08T215442.png
security:
- kind: domain-security
  name: Hundo Domain Security
  slug: hundo-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hundo-finance
tags:
- Personal Finance
- Expense Tracker
- Net Worth Tracker
- AI Assistant
website: https://hundo.finance/
---
