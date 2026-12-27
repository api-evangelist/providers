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
  href: https://artifacts.apis.io/moremarkets/security/moremarkets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moremarkets-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/moremarkets/llms/moremarkets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moremarkets-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.moremarkets.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moremarkets.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.moremarkets.xyz/developers/api-sdk
- group: start
  title: ''
  type: SignUp
  url: https://app.moremarkets.xyz/
- group: company
  title: ''
  type: Blog
  url: https://moremarkets.medium.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.moremarkets.xyz/resources/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.moremarkets.xyz/resources/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://docs.moremarkets.xyz/resources/faqs
- group: other
  title: ''
  type: X
  url: https://x.com/moremarketsxyz
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/moretown
created: '2026-07-17'
description: MoreMarkets is a self-custodial, cross-chain DeFi yield platform that lets holders of assets like XRP and DOGE earn institutional-grade yield without giving up custody of their funds. It uses Multi-Party Computation (MPC) key management and NEAR chain signatures to lock native assets in onchain vaults (a BoringVault-based architecture with tellers, managers, and principal/receipt/positional tokens) and deploy equivalent tokens across chains into DeFi lending and yield strategies, bridged via Wormhole and the Omni Bridge. In July 2025 it launched the XRP Earn Account and later partnered with Flare for additional XRP yield strategies. Backed by Electric Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moremarkets.png
layout: provider
modified: '2026-07-20'
name: MoreMarkets
nav: Providers
network: true
overview: 'MoreMarkets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Yield, Cross-Chain, and XRP.


  MoreMarkets'' developer surface includes documentation, signup flow, engineering blog, support, and 8 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moremarkets/moremarkets-2026-08-07T184259.png
security:
- kind: domain-security
  name: MoreMarkets Domain Security
  slug: moremarkets-domain-security
  summary_line: TLSv1.3 · DMARC
slug: moremarkets
tags:
- Company
- DeFi
- Yield
- Cross-Chain
- XRP
- Staking
- Vault
- Cryptocurrency
website: https://www.moremarkets.xyz/
---
