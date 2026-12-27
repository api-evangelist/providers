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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tradeonyx-io/plans/tradeonyx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradeonyx-io-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://tradeonyx.io/transparenz
- group: agent
  href: https://artifacts.apis.io/tradeonyx-io/llms/tradeonyx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradeonyx-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/tradeonyx-io/well-known/tradeonyx-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tradeonyx-io-security.txt
- group: agent
  href: https://artifacts.apis.io/tradeonyx-io/well-known/tradeonyx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradeonyx-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradeonyx-io/hosts/tradeonyx-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradeonyx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradeonyx-io/vendors/tradeonyx-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradeonyx-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://tradeonyx.io/trust
- group: company
  title: ''
  type: Newsroom
  url: https://tradeonyx.io/academy/news
- group: start
  title: ''
  type: Login
  url: https://tradeonyx.io/login
- group: auth
  href: https://artifacts.apis.io/tradeonyx-io/security/tradeonyx-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tradeonyx-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tradeonyx-io/security/tradeonyx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeonyx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradeonyx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tradeonyx.io/features
- group: commercial
  title: ''
  type: Pricing
  url: https://tradeonyx.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradeonyx.io/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradeonyx.io/datenschutz
coverage:
  checked: '2026-11-27'
  detail: TradeOnyx provides a trading journal platform but offers no public developer API or documentation.
  evidence:
  - status: 200
    url: https://tradeonyx.io/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: TradeOnyx provides a trading journal and analytics platform that captures every trade, applies behavioural pattern detection, and offers AI‑driven insights. Users can log trades, view detailed charts, and receive automated coaching based on 28 proprietary detectors. The service is EU‑hosted, GDPR‑compliant, and offers a free tier with optional paid AI features. It aims to give traders an edge by turning raw trade data into actionable patterns and disciplined scoring.
image: https://assets.tradeonyx.io/brand/og-v4-final.png
layout: provider
modified: '2026-11-26'
name: TradeOnyx
nav: Providers
network: true
overview: 'TradeOnyx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trading, Analytics, Artificial Intelligence, Journals, and Finance.


  TradeOnyx''s developer surface includes documentation, pricing, and 15 more developer resources.'
plans:
- name: TradeOnyx Plans Pricing
  plan_count: 3
  slug: tradeonyx-io-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 20.6
      score: 27.0
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TradeOnyx Domain Security
  slug: tradeonyx-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TradeOnyx Vulnerability Disclosure
  slug: tradeonyx-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tradeonyx-io
tags:
- Trading
- Analytics
- Artificial Intelligence
- Journals
- Finance
website: https://tradeonyx.io/
---
