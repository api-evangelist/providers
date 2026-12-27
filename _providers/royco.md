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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/roycoprotocol/royco-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/roycoprotocol/royco-sdk/releases
- group: company
  title: ''
  type: Website
  url: https://www.royco.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.royco.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.royco.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/roycoprotocol
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/roycoprotocol/royco-sdk
- group: operate
  title: ''
  type: Support
  url: mailto:support@royco.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.google.com/document/d/14TcJRR-MnJOVBsT_lGOaM0mfElhE_p9tYOwvSXU9kyQ/edit?usp=sharing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.google.com/document/d/1WhR0K9MNIoEP90WhV7XOcvM9h6nbj-7yDviwJYKuaCU/edit?usp=sharing
- group: build
  href: https://artifacts.apis.io/royco/packages/royco-packages.yml
  title: ''
  type: Packages
  url: packages/royco-packages.yml
- group: build
  href: https://artifacts.apis.io/royco/packages/royco-packages.yml
  title: ''
  type: SDKs
  url: packages/royco-packages.yml
- group: agent
  href: https://artifacts.apis.io/royco/llms/royco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/royco-llms.txt
- group: agent
  href: https://artifacts.apis.io/royco/well-known/royco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/royco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/royco/security/royco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/royco-domain-security.yml
created: '2026-07-17'
description: Royco is a decentralized finance (DeFi) protocol offering transparent, structured yield markets for capital allocators. Through Royco Dawn, users allocate capital into tranched yield markets - senior tranches prioritize base yield with first-loss protection, junior tranches accept first loss for amplified yield - or delegate allocation to independent curators via vaults, with Loop leverage and a coming secondary market and fixed-rate structures. All deposits flow through the RoycoEntryPoint gateway, deployed on Ethereum and Avalanche, with critical upgrades gated by 3-of-5 council approval and timelocks. The protocol has undergone 5 independent audits and formal verifications (Hexens, Cantina, Certora, Nethermind, Immunefi) and ships an official TypeScript SDK plus subgraphs for building frontends on top of it.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/royco.png
layout: provider
modified: '2026-07-21'
name: Royco
nav: Providers
network: true
overview: 'Royco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Yield, Vault, and Ethereum.


  Royco''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 19.0
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/royco/royco-2026-09-02T154148.png
security:
- kind: domain-security
  name: Royco Domain Security
  slug: royco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: royco
tags:
- Company
- DeFi
- Yield
- Vault
- Ethereum
- Avalanche
- Blockchain
- SDK
website: https://www.royco.org/
---
