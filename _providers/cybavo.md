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
- group: auth
  href: https://artifacts.apis.io/cybavo/security/cybavo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybavo-domain-security.yml
- group: build
  href: https://artifacts.apis.io/cybavo/packages/cybavo-packages.yml
  title: ''
  type: Packages
  url: packages/cybavo-packages.yml
- group: build
  href: https://artifacts.apis.io/cybavo/packages/cybavo-packages.yml
  title: CYBAVO Wallet & Auth SDKs (npm)
  type: SDKs
  url: packages/cybavo-packages.yml
- group: agent
  href: https://artifacts.apis.io/cybavo/llms/cybavo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybavo-llms.txt
- group: company
  title: ''
  type: Website
  url: https://cybavo.com
created: '2026-07-17'
description: CYBAVO was a digital asset security company (founded 2018, Taipei/Singapore) providing institutional-grade cryptocurrency custody and wallet infrastructure. Its flagship CYBAVO Vault delivered MPC-based (Multi-Party Computation) custody with a policy/workflow engine, REST API, and client SDKs, alongside the CYBAVO Wallet App SDK for embedding secure private-key storage into mobile apps. Circle Internet Financial acquired CYBAVO in June 2022; the team and technology became the foundation of Circle Web3 Services and Circle Programmable Wallets. The cybavo.com developer surface has since been wound down (redirects to circle.com), but the first-party @cybavo Wallet/Auth SDKs remain published on npm and are maintained under Circle's circlefin GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cybavo.png
layout: provider
modified: '2026-07-18'
name: CYBAVO
nav: Providers
network: true
overview: CYBAVO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Digital Asset Security, Wallets, and Custody.
random_paper: 4
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 19.5
      score: 2.5
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.39
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cybavo/cybavo-2026-07-25T211020.png
security:
- kind: domain-security
  name: CYBAVO Domain Security
  slug: cybavo-domain-security
  summary_line: DNSSEC · DMARC
slug: cybavo
tags:
- Company
- Cryptocurrency
- Digital Asset Security
- Wallets
- Custody
- MPC
- Blockchain
- SDK
website: https://cybavo.com
---
