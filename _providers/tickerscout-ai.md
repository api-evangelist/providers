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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/tickerscout-ai/security/tickerscout-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tickerscout-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tickerscout-ai/llms/tickerscout-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickerscout-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/tickerscout-ai/well-known/tickerscout-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickerscout-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/tickerscout-ai/well-known/tickerscout-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickerscout-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickerscout-ai/hosts/tickerscout-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickerscout-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickerscout-ai/vendors/tickerscout-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickerscout-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickerscout.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickerscout.ai/privacy
- group: auth
  href: https://artifacts.apis.io/tickerscout-ai/security/tickerscout-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickerscout-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickerscout-ai/security/tickerscout-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickerscout-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickerscout.ai/
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or developer portal is available on tickerscout.ai.
  evidence:
  - status: 200
    url: https://tickerscout.ai/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Ticker Scout provides an agent‑native data layer for SEC filings, offering AI‑synthesized financial data and clean financials for public companies. It aggregates SEC filing information, enabling research of stocks with synthesized insights and comprehensive financial metrics. The platform presents a searchable interface for thousands of ticker symbols, delivering up‑to‑date financial statements and analysis.
image: https://tickerscout.ai/og-image.png
layout: provider
modified: '2026-11-26'
name: Ticker Scout
nav: Providers
network: true
overview: Ticker Scout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Data, SEC Filings, Stock Research, AI‑Synthesized Data, and Agent‑Native Data.
random_paper: 7
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 20.6
      score: 21.8
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ticker Scout Domain Security
  slug: tickerscout-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ticker Scout Vulnerability Disclosure
  slug: tickerscout-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tickerscout-ai
tags:
- Financial Data
- SEC Filings
- Stock Research
- AI‑Synthesized Data
- Agent‑Native Data
website: https://tickerscout.ai/
---
