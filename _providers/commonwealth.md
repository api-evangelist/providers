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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Commonwealth Webhooks
  slug: commonwealth-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/commonwealth/security/commonwealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonwealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://common.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.common.xyz/commonwealth/community-overview-3/developers.md
- group: docs
  title: ''
  type: Documentation
  url: https://docs.common.xyz/commonwealth/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.common.xyz/commonwealth/readme/how-can-i-use-common.md
- group: company
  title: ''
  type: Blog
  url: https://blog.common.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hicommonwealth
- group: start
  title: ''
  type: SignUp
  url: https://common.xyz/
- group: operate
  title: ''
  type: Support
  url: https://docs.common.xyz/commonwealth/community-overview-3/developers.md
- group: agent
  href: https://artifacts.apis.io/commonwealth/llms/commonwealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commonwealth-llms.txt
- group: design
  href: https://artifacts.apis.io/commonwealth/asyncapi/commonwealth-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/commonwealth-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/commonwealth/security/commonwealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commonwealth-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.common.xyz/commonwealth/community-overview-3/developers.md
created: '2026-07-17'
description: Commonwealth — now operating as Common (common.xyz) — is an onchain community platform for decentralized governance, discussion, and coordination. It gives crypto communities, DAOs, and token projects a single home for forums and threaded discussion, on-chain and off-chain proposals and polls, Snapshot governance, treasury and token tooling, a Launchpad for community coins, and reputation/trust levels. Members authenticate with web3 wallets or social login (Magic), and communities can run custom domains, contests, referrals, and integrations. Common positions itself as enabling "AI coordination for communities, contributors, and agents," and exposes a documented webhook surface (Discord, Telegram, Slack, Zapier) plus a permissioned developer API for building new front-ends against community content and the permissionless Common Protocol smart contracts. Commonwealth is a portfolio company of Canaan Partners.
image: https://common.xyz/brand_assets/common-white.png
layout: provider
modified: '2026-07-18'
name: Commonwealth
nav: Providers
network: true
overview: 'Commonwealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Governance, DAO, and Blockchain.


  The Commonwealth catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Commonwealth''s developer surface includes documentation, getting-started guide, engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 25.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 25.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commonwealth/commonwealth-2026-07-25T210134.png
security:
- kind: domain-security
  name: Commonwealth Domain Security
  slug: commonwealth-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Commonwealth Vulnerability Disclosure
  slug: commonwealth-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: commonwealth
tags:
- Company
- Web3
- Governance
- DAO
- Blockchain
- Onchain Communities
- Forums
- Launchpad
- Coordination
- Cryptocurrency
website: https://common.xyz/
---
