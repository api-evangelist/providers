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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/tribes/security/tribes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tribes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tribes.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tribes-protocol
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tribes-protocol/chief
created: '2026-07-17'
description: Tribes (Tribes Protocol, Inc.) is a web3-native social wallet and messaging application that lets people co-own and manage digital assets together while communicating directly from within the wallet itself. Its "co-wallets" combine group messaging and shared custody so crypto communities, creators, and DAOs can coordinate and make decisions without relying on external tools like Discord or Twitter. Founded by former Coinbase engineer Hish Bouabdallah, Tribes raised a $3.3M pre-seed round in January 2023 led by Kindred Ventures, with South Park Commons and Script Capital. It is a consumer crypto product; its public code surface is the tribes-protocol GitHub organization (smart-contract libraries and tooling) rather than a hosted REST/GraphQL developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tribes.png
layout: provider
modified: '2026-07-21'
name: Tribes
nav: Providers
network: true
overview: Tribes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Cryptocurrency, Wallets, and Messaging.
random_paper: 9
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.93
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tribes/tribes-2026-09-02T164220.png
security:
- kind: domain-security
  name: Tribes Domain Security
  slug: tribes-domain-security
  summary_line: TLSv1.3
slug: tribes
tags:
- Company
- Web3
- Cryptocurrency
- Wallets
- Messaging
- Social
- DAO
- Blockchain
website: https://tribes.xyz/
---
