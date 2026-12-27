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
- description: Public API documented at the Getting Started page.
  name: Ohanae API
  slug: ohanae-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ohanae/hosts/ohanae-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ohanae-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ohanae.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ohanae.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://ohanae.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://ohanae.com/leadership/management-team/
- group: company
  title: ''
  type: Blog
  url: https://ohanae.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://ohanae.com/tutorial/
- group: auth
  href: https://artifacts.apis.io/ohanae/security/ohanae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohanae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ohanae.com
coverage:
  checked: '2026-12-17'
  detail: The Getting Started page (https://ohanae.com/tutorial/) returns a JavaScript rendering error, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://ohanae.com/tutorial/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Ohanae provides a regulated blockchain securities infrastructure, offering two complementary markets for tokenized securities. It enables secure holding, trading, and capital formation on a blockchain-native platform, supporting tokenized public stocks and other regulated assets. The platform aims to combine custody, clearing, settlement, and compliance in a unified system for issuers and investors.
layout: provider
modified: '2026-12-17'
name: Ohanae
nav: Providers
network: true
overview: 'Ohanae is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Securities, Blockchain, Custody, Broker-Dealer, and Transfer Agent.


  Ohanae''s developer surface includes engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 20.6
      score: 8.3
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ohanae Domain Security
  slug: ohanae-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ohanae
tags:
- Securities
- Blockchain
- Custody
- Broker-Dealer
- Transfer Agent
website: https://ohanae.com
---
