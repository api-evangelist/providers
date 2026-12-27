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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/autonomousintelligence-io/llms/autonomousintelligence-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autonomousintelligence-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/autonomousintelligence-io/well-known/autonomousintelligence-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autonomousintelligence-io-security.txt
- group: agent
  href: https://artifacts.apis.io/autonomousintelligence-io/well-known/autonomousintelligence-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autonomousintelligence-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/autonomousintelligence-io/hosts/autonomousintelligence-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autonomousintelligence-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/autonomousintelligence-io/vendors/autonomousintelligence-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autonomousintelligence-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/autonomousintelligence-io/packages/autonomousintelligence-io-packages.yml
  title: ''
  type: Packages
  url: packages/autonomousintelligence-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://autonomousintelligence.io/security
- group: build
  title: ''
  type: SDKs
  url: https://autonomousintelligence.io/sdk
- group: other
  title: ''
  type: Leadership
  url: https://autonomousintelligence.io/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://autonomousintelligence.io/changelog
- group: auth
  href: https://artifacts.apis.io/autonomousintelligence-io/security/autonomousintelligence-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autonomousintelligence-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autonomousintelligence.io/
- group: docs
  title: ''
  type: Documentation
  url: https://autonomousintelligence.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://autonomousintelligence.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://autonomousintelligence.io/docs#quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autonomousintelligence.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autonomousintelligence.io/privacy
- group: commercial
  href: https://artifacts.apis.io/autonomousintelligence-io/terms/autonomousintelligence-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autonomousintelligence-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autonomousintelligence-io/privacy/autonomousintelligence-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autonomousintelligence-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autonomousintelligence-io/eligibility/autonomousintelligence-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autonomousintelligence-io-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are JavaScript‑rendered and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://autonomousintelligence.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Autonomous Intelligence builds and ships production software across trading, AI, travel, and community sectors on Solana and other blockchains. Their platform, Jarvis, provides AI-driven tools for trading, community management, token launch, and more, delivering a unified intelligence layer across multiple applications.
image: https://autonomousintelligence.io/og-card.jpg
layout: provider
modified: '2026-11-02'
name: Autonomous Intelligence
nav: Providers
network: true
overview: 'Autonomous Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cryptocurrency, Blockchain, Trading, and Community.


  Autonomous Intelligence''s developer surface includes changelog, documentation, API reference, getting-started guide, and 16 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.6
      score: 13.4
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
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
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autonomousintelligence-io/autonomousintelligence-io-2026-12-08T193415.png
security:
- kind: domain-security
  name: Autonomous Intelligence Domain Security
  slug: autonomousintelligence-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: autonomousintelligence-io
tags:
- Artificial Intelligence
- Cryptocurrency
- Blockchain
- Trading
- Community
- Platform
website: https://autonomousintelligence.io/
---
