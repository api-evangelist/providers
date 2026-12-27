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
- group: company
  title: ''
  type: Website
  url: https://opengdp.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.opengdp.network
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opengdp.network
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opengdp.network/get-started/introduction/start-here.md
- group: company
  title: ''
  type: Blog
  url: https://opengdp.network/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opengdp.network/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opengdp.network/terms-of-service
- group: agent
  href: https://artifacts.apis.io/karak/llms/karak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karak-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://docs.opengdp.network/get-started/security/bug-bounty.md
- group: auth
  href: https://artifacts.apis.io/karak/security/karak-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/karak-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/karak/security/karak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karak-domain-security.yml
created: '2026-07-17'
description: 'Karak — now operating as OpenGDP — is a blockchain infrastructure project incubated by Andalusia Labs and backed by Pantera Capital. Originally a universal restaking protocol (K2 / v1 + v2 staking), it has rebranded to OpenGDP, positioned as a global base layer for programmable GDP: an EVM-compatible execution layer unifying stablecoin settlement, real-world asset tokenization, and autonomous economic workflow orchestration for enterprises, institutions, and governments. The stack spans the OpenGDP Network (base execution layer with adaptive multi-proposers, automatic fee swaps, dedicated blockspace, native orderbook, private transactions, and stablecoin gas), the OpenGDP Network Stack (ONS) for launching bespoke economic networks, and a platform layer for moving value, programming assets, and orchestrating GDP. It exposes on-chain/EVM infrastructure (precompiles, validators, the K2 bridge) rather than a hosted REST API; developer resources are published at docs.opengdp.network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/karak.png
layout: provider
modified: '2026-07-20'
name: Karak
nav: Providers
network: true
overview: 'Karak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Restaking, and Stablecoins.


  Karak''s developer surface includes documentation, getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karak/karak-2026-07-25T223500.png
security:
- kind: domain-security
  name: Karak Domain Security
  slug: karak-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Karak Vulnerability Disclosure
  slug: karak-vulnerability-disclosure
  summary_line: contact published
slug: karak
tags:
- Company
- Cryptocurrency
- Blockchain
- Restaking
- Stablecoins
- Tokenization
- EVM
- Infrastructure
- DeFi
- Web3
website: https://opengdp.network/
---
