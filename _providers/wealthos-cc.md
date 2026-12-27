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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/wealthos-cc/security/wealthos-cc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wealthos-cc-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wealthos-cc/llms/wealthos-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wealthos-cc-llms.txt
- group: auth
  href: https://artifacts.apis.io/wealthos-cc/well-known/wealthos-cc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wealthos-cc-security.txt
- group: agent
  href: https://artifacts.apis.io/wealthos-cc/well-known/wealthos-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wealthos-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/wealthos-cc/hosts/wealthos-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wealthos-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/wealthos-cc/vendors/wealthos-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wealthos-cc-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vamelnyk/wealthos-app/releases/latest/download/Wealthos-macOS.dmg
- group: auth
  href: https://artifacts.apis.io/wealthos-cc/security/wealthos-cc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wealthos-cc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wealthos-cc/security/wealthos-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthos-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wealthos.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://wealthos.cc/your-data
- group: docs
  title: ''
  type: APIReference
  url: https://wealthos.cc/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://wealthos.cc/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wealthos.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wealthos.cc/privacy
created: '2026-11-28'
description: Wealthos provides personal wealth planning and forecasting tools that let users track their finances, simulate future scenarios, and set financial goals. The platform offers AI‑assisted insights, multi‑currency support, and secure open‑banking integrations while keeping data encrypted and private. Users can manage accounts locally or in the cloud, with features for budgeting, investment tracking, and life‑event planning.
image: https://wealthos.cc/images/open-graph-image.jpg
layout: provider
modified: '2026-11-28'
name: Wealthos
nav: Providers
network: true
overview: 'Wealthos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Wealth Planning, Goal Tracking, Financial Forecasting, and Open Banking.


  Wealthos'' developer surface includes changelog, documentation, API reference, pricing, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 18.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wealthos Domain Security
  slug: wealthos-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wealthos Vulnerability Disclosure
  slug: wealthos-cc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wealthos-cc
tags:
- Personal Finance
- Wealth Planning
- Goal Tracking
- Financial Forecasting
- Open Banking
- Multi-Currency
website: https://wealthos.cc/
---
