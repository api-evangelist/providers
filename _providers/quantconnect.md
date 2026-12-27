---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: QuantConnect provides a REST API for algorithmic trading, data access, and brokerage integration.
  name: QuantConnect API
  slug: quantconnect-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/quantconnect/authentication/quantconnect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quantconnect-authentication.yml
- group: design
  href: https://artifacts.apis.io/quantconnect/conformance/quantconnect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantconnect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quantconnect/llms/quantconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantconnect-llms.txt
- group: auth
  href: https://artifacts.apis.io/quantconnect/well-known/quantconnect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quantconnect-security.txt
- group: agent
  href: https://artifacts.apis.io/quantconnect/well-known/quantconnect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantconnect-well-known.yml
- group: other
  href: https://artifacts.apis.io/quantconnect/hosts/quantconnect-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quantconnect-hosts.yml
- group: build
  href: https://artifacts.apis.io/quantconnect/packages/quantconnect-packages.yml
  title: ''
  type: SDKs
  url: packages/quantconnect-packages.yml
- group: build
  href: https://artifacts.apis.io/quantconnect/packages/quantconnect-packages.yml
  title: ''
  type: Packages
  url: packages/quantconnect-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quantconnect.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.quantconnect.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.quantconnect.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quantconnect.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quantconnect.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.quantconnect.com/press
- group: start
  title: ''
  type: Login
  url: https://www.quantconnect.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.quantconnect.com/team
- group: docs
  title: ''
  type: Documentation
  url: https://www.quantconnect.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.quantconnect.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.quantconnect.com/docs/v2/lean-cli/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.quantconnect.com/docs/v2/cloud-platform/getting-started
- group: auth
  href: https://artifacts.apis.io/quantconnect/security/quantconnect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quantconnect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quantconnect/security/quantconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quantconnect.com
created: '2026-12-20'
description: QuantConnect provides a cloud-based algorithmic trading platform that enables users to research, backtest, and deploy quantitative strategies across multiple asset classes. The platform offers extensive data libraries, integrated development environments, and live trading capabilities, supporting both individual traders and institutional investors.
image: https://cdn.quantconnect.com/i/tu/homepage-meta2.png
layout: provider
modified: '2026-12-20'
name: QuantConnect
nav: Providers
network: true
overview: 'QuantConnect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Algorithmic Trading, Data Platform, Backtesting, and Live Trading.


  QuantConnect''s developer surface includes authentication, pricing, documentation, engineering blog, API reference, getting-started guide, and 17 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 20.6
      score: 31.4
      weight: 0.15
    base: 26.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: QuantConnect Authentication
  slug: quantconnect-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: QuantConnect Domain Security
  slug: quantconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: QuantConnect Vulnerability Disclosure
  slug: quantconnect-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: quantconnect
tags:
- Algorithmic Trading
- Data Platform
- Backtesting
- Live Trading
website: https://www.quantconnect.com
---
