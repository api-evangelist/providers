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
  url: https://geode.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.geode.fi
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geode.fi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Geodefi
- group: build
  href: https://artifacts.apis.io/geode/packages/geode-packages.yml
  title: ''
  type: Packages
  url: packages/geode-packages.yml
- group: build
  href: https://artifacts.apis.io/geode/packages/geode-packages.yml
  title: ''
  type: SDKs
  url: packages/geode-packages.yml
- group: design
  href: https://artifacts.apis.io/geode/components/geode-components.yml
  title: ''
  type: Components
  url: components/geode-components.yml
- group: agent
  href: https://artifacts.apis.io/geode/llms/geode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geode-llms.txt
- group: auth
  href: https://artifacts.apis.io/geode/security/geode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geode-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/geode/security/geode-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geode-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.geode.fi/developers/bug-bounties
created: '2026-07-17'
description: Geode Finance is a decentralized, trustless staking infrastructure protocol on Ethereum (with an earlier Avalanche v1 deployment) that lets anyone create and operate permissionless, configurable liquid-staking pools without intermediaries. Through its Portal router, isolated storage, dual governance, staking derivatives (gETH / gAVAX), an operator marketplace, withdrawal contracts, bound liquidity pools, and the Telescope oracle system, entities can launch their own liquid staking derivatives, isolate risk profiles, run KYC/AML-segregated pools, and earn sustainable maintenance-fee revenue. Developers integrate via the geodefi Python SDK and geo-vue UI components.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geode.png
layout: provider
modified: '2026-07-19'
name: Geode
nav: Providers
network: true
overview: 'Geode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, DeFi, Liquid Staking, and Ethereum.


  Geode''s developer surface includes documentation and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geode/geode-2026-07-25T215649.png
security:
- kind: domain-security
  name: Geode Domain Security
  slug: geode-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Geode Vulnerability Disclosure
  slug: geode-vulnerability-disclosure
  summary_line: disclosure policy published
slug: geode
tags:
- Company
- Web3
- DeFi
- Liquid Staking
- Ethereum
- Avalanche
- Staking
- Blockchain
- Node Operators
- Cryptocurrency
website: https://geode.fi
---
