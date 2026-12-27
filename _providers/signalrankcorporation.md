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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/signalrankcorporation/security/signalrankcorporation-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/signalrankcorporation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signalrankcorporation/well-known/signalrankcorporation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signalrankcorporation-security.txt
- group: auth
  href: https://artifacts.apis.io/signalrankcorporation/well-known/signalrankcorporation-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signalrankcorporation-data-security.txt
- group: agent
  href: https://artifacts.apis.io/signalrankcorporation/well-known/signalrankcorporation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signalrankcorporation-well-known.yml
- group: other
  href: https://artifacts.apis.io/signalrankcorporation/hosts/signalrankcorporation-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signalrankcorporation-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://signalrank.com
- group: auth
  href: https://artifacts.apis.io/signalrankcorporation/security/signalrankcorporation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signalrankcorporation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signalrankcorporation/security/signalrankcorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signalrankcorporation-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://signalrank.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signalrank.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signalrank.com/terms
created: '2026-12-21'
description: SignalRank Corporation is an evergreen venture capital company that holds a portfolio of preferred shares acquired in Series B financings, generally through single-asset SPVs. It ranks Series B rounds with a proprietary systematic scoring model, invests only in the top decile of its dataset, and acquires positions by supporting the pro rata rights of early-stage investor partners. Its separate SignalRank Intelligence product is offered by its advisor, SignalRank AI Corp. No public developer API or documentation was found on signalrank.com.
image: https://signalrank.com/brand/logo-mark-master.svg
layout: provider
modified: '2026-12-24'
name: SignalRank Corporation
nav: Providers
network: true
overview: SignalRank Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Investment, Series B, and Private Equity.
random_paper: 26
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 10.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SignalRank Corporation Domain Security
  slug: signalrankcorporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SignalRank Corporation Vulnerability Disclosure
  slug: signalrankcorporation-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: signalrankcorporation
tags:
- Company
- Venture Capital
- Investment
- Series B
- Private Equity
- Fintech
website: https://signalrank.com
---
