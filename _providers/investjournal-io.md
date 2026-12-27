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
api_count: 1
apis:
- description: InvestJournal provides a research journal platform with tools for investors; no public machine‑readable API contract was found.
  name: InvestJournal API
  slug: investjournal-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/investjournal-io/security/investjournal-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/investjournal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/investjournal-io/well-known/investjournal-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/investjournal-io-security.txt
- group: agent
  href: https://artifacts.apis.io/investjournal-io/well-known/investjournal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/investjournal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/investjournal-io/hosts/investjournal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/investjournal-io-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://investjournal.io/stocks/help/helus-pharma-cybin-inc
- group: company
  title: ''
  type: Newsroom
  url: https://investjournal.io/news
- group: start
  title: ''
  type: Login
  url: https://investjournal.io/Account/Login
- group: docs
  title: ''
  type: Documentation
  url: https://investjournal.io/stocks/docs/doximity-inc
- group: auth
  href: https://artifacts.apis.io/investjournal-io/security/investjournal-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/investjournal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/investjournal-io/security/investjournal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investjournal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://investjournal.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://investjournal.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://investjournal.io/privacy-policy
created: '2026-11-12'
description: InvestJournal is a research journal platform for long‑term investors, offering free tools to grade businesses, write investment theses, track news, and manage personal portfolios. Users can create watchlists, set price alerts, and leverage AI‑powered analysis powered by Google Gemini. The service provides both free and paid Pro features, including detailed valuation metrics, portfolio books, and AI‑driven insights, all without brokerage integration.
image: https://investjournal.io/images/investjournal_logo.png
layout: provider
modified: '2026-11-12'
name: InvestJournal
nav: Providers
network: true
overview: 'InvestJournal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Research, Portfolio, and Artificial Intelligence.


  InvestJournal''s developer surface includes support, documentation, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 16.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/investjournal-io/investjournal-io-2026-12-08T221050.png
security:
- kind: domain-security
  name: InvestJournal Domain Security
  slug: investjournal-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: InvestJournal Vulnerability Disclosure
  slug: investjournal-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: investjournal-io
tags:
- Finance
- Investment
- Research
- Portfolio
- Artificial Intelligence
website: https://investjournal.io/
---
