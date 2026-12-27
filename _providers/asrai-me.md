---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Asrai Agentic Access
  operation_count: 43
  slug: asrai-me-agentic-access
  summary_line: 43 operations · 1 acting
api_count: 1
apis:
- baseURL: https://x402.asrai.me/v1
  baseurl_source: declared
  description: The AI API from Asrai — 1 operation(s) for ai.
  name: Asrai AI API
  slug: asrai-me-ai-api
- baseURL: https://x402.asrai.me/v1
  baseurl_source: declared
  description: The Cashflow API from Asrai — 3 operation(s) for cashflow.
  name: Asrai Cashflow API
  slug: asrai-me-cashflow-api
- baseURL: https://x402.asrai.me/v1
  baseurl_source: declared
  description: The Market Data API from Asrai — 12 operation(s) for market data.
  name: Asrai Market Data API
  slug: asrai-me-market-data-api
- baseURL: https://x402.asrai.me/v1
  baseurl_source: declared
  description: The Screeners API from Asrai — 16 operation(s) for screeners.
  name: Asrai Screeners API
  slug: asrai-me-screeners-api
- baseURL: https://x402.asrai.me/v1
  baseurl_source: declared
  description: The Technical API from Asrai — 11 operation(s) for technical.
  name: Asrai Technical API
  slug: asrai-me-technical-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/asrai-me/capabilities/asrai-me-capability-edges.yml
  title: Asrai Business Capability Map
  type: CapabilityMap
  url: capabilities/asrai-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/asrai-me/agentic-access/asrai-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/asrai-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/asrai-me/plans/asrai-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asrai-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/asrai-me/rules/asrai-me-rules.yml
  title: ''
  type: Spectral
  url: rules/asrai-me-rules.yml
- group: design
  href: https://artifacts.apis.io/asrai-me/vocabulary/asrai-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asrai-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/asrai-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/asrai-me/authentication/asrai-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asrai-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/asrai-me/lifecycle/asrai-me-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asrai-me-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asrai-me/conformance/asrai-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asrai-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asrai-me/llms/asrai-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asrai-me-llms.txt
- group: other
  href: https://artifacts.apis.io/asrai-me/hosts/asrai-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asrai-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/asrai-me/vendors/asrai-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asrai-me-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://asrai.me/screener/trust
- group: company
  title: ''
  type: Newsroom
  url: https://asrai.me/news
- group: start
  title: ''
  type: Login
  url: https://asrai.me/login
- group: docs
  title: ''
  type: APIReference
  url: https://asrai.me/agents
- group: auth
  href: https://artifacts.apis.io/asrai-me/security/asrai-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asrai-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asrai.me/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asrai.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asrai.me/privacy
- group: commercial
  href: https://artifacts.apis.io/asrai-me/terms/asrai-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asrai-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asrai-me/privacy/asrai-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asrai-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asrai-me/eligibility/asrai-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asrai-me-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/asrai-me/data-license/asrai-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asrai-me-data-license.yml
created: '2026-11-01'
description: Asrai is a crypto AI agent platform that scans thousands of coins daily with ALSAT, AlphaTrend and TD, provides AI‑powered trading signals, market analysis, 90‑day outlooks, and a public track record. It offers free starter access and integrates with Telegram.
finops:
- has_sources: true
  method: derived
  name: Asrai Finops
  primary_unit: ''
  service_category: ''
  slug: asrai-me-finops
  template: true
image: https://asrai.me/icons/og-image.png
layout: provider
modified: '2026-11-01'
name: Asrai
nav: Providers
network: true
overview: 'Asrai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AI API, Cashflow API, Market Data API, and 2 more. Tagged areas include Cryptocurrency, Artificial Intelligence, Trading, Signals, and Telegram.


  The Asrai catalog on APIs.io includes 1 Spectral governance ruleset.


  Asrai''s developer surface includes authentication, API reference, and 22 more developer resources.'
plans:
- name: Asrai Plans Pricing
  plan_count: 3
  slug: asrai-me-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Asrai Rate Limits
  slug: asrai-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Asrai API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: asrai-me-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 40
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 52.1
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/asrai-me/asrai-me-2026-12-08T193025.png
security:
- kind: authentication
  name: Asrai Authentication
  slug: asrai-me-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Asrai Domain Security
  slug: asrai-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ask-ai
  slug: asrai-me-ask-ai
  url: https://artifacts.apis.io/asrai-me/skills/asrai-me-ask-ai.md
- name: get-alsat
  slug: asrai-me-get-alsat
  url: https://artifacts.apis.io/asrai-me/skills/asrai-me-get-alsat.md
- name: get-signal
  slug: asrai-me-get-signal
  url: https://artifacts.apis.io/asrai-me/skills/asrai-me-get-signal.md
slug: asrai-me
tags:
- Cryptocurrency
- Artificial Intelligence
- Trading
- Signals
- Telegram
- Analytics
website: https://asrai.me/
---
