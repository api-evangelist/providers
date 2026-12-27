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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/brokerflat-com/llms/brokerflat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brokerflat-com-llms.txt
- group: other
  href: https://artifacts.apis.io/brokerflat-com/hosts/brokerflat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brokerflat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/brokerflat-com/vendors/brokerflat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brokerflat-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brokerflat-com/security/brokerflat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brokerflat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brokerflat.com/
- group: company
  title: ''
  type: Blog
  url: https://brokerflat.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brokerflat.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brokerflat.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/brokerflat-com/terms/brokerflat-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brokerflat-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brokerflat-com/privacy/brokerflat-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brokerflat-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brokerflat-com/eligibility/brokerflat-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brokerflat-com-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://brokerflat.com/
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: BrokerFlat is a fintech platform that automatically returns part of your trading costs (spread or commission) as cashback. It compares top brokers, connects to them, and pays you a rebate on every trade, free of hidden fees.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/attachments/og-images/0e97a512-4089-4e29-a5b9-83d2e5a02c38
layout: provider
modified: '2026-11-03'
name: BrokerFlat
nav: Providers
network: true
overview: 'BrokerFlat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Cashback, Foreign Exchange, Brokerage, and Rebate.


  BrokerFlat''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BrokerFlat Domain Security
  slug: brokerflat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brokerflat-com
tags:
- Fintech
- Cashback
- Foreign Exchange
- Brokerage
- Rebate
website: https://brokerflat.com/
---
