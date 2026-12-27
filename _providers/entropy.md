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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/entropy/security/entropy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entropy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entropy/security/entropy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/entropy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entropy/security/entropy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entropy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entropy.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.entropy.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.entropy.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entropyxyz
- group: company
  title: ''
  type: Blog
  url: https://mirror.xyz/entropy.eth/S6SPBBZubtuyH8GGgoS8qGS837MdoBnDv6FfHK-Y9_k
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/9JUQwHBhVz
- group: build
  href: https://artifacts.apis.io/entropy/packages/entropy-packages.yml
  title: ''
  type: Packages
  url: packages/entropy-packages.yml
- group: build
  href: https://artifacts.apis.io/entropy/packages/entropy-packages.yml
  title: ''
  type: SDKs
  url: packages/entropy-packages.yml
- group: build
  href: https://artifacts.apis.io/entropy/cli/entropy-cli.yml
  title: ''
  type: CLI
  url: cli/entropy-cli.yml
- group: operate
  href: https://artifacts.apis.io/entropy/changelog/entropy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/entropy-changelog.yml
- group: agent
  href: https://artifacts.apis.io/entropy/llms/entropy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entropy-llms.txt
- group: agent
  href: https://artifacts.apis.io/entropy/well-known/entropy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entropy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/entropy/well-known/entropy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entropy-security.txt
created: '2026-07-17'
description: Entropy is a threshold-signature network for trustless, programmable key management and distributed key generation (DKG). Positioned as "the Autonomous Agent Network," Entropy lets users and agents produce cryptographic signatures without any single party ever holding the private key, using on-chain WASM "programs" that define the exact conditions under which a signature may be generated. Built as a Substrate-based blockchain with a network of Threshold Signature Scheme (TSS) servers running inside Trusted Execution Environments (TEEs), Entropy delivers secure crypto custody, programmable signing, and distributed key management for Web3 and autonomous-agent use cases. Backed by a16z and surfaced into the API Evangelist network via the venture-portfolio pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/entropy.png
layout: provider
modified: '2026-07-19'
name: Entropy
nav: Providers
network: true
overview: 'Entropy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptography, Threshold Signatures, Distributed Key Generation, and Key Management.


  Entropy''s developer surface includes documentation, engineering blog, support, CLI, changelog, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 16.9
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
screenshot: https://apis.io/screenshots/entropy/entropy-2026-07-25T213433.png
security:
- kind: domain-security
  name: Entropy Domain Security
  slug: entropy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Entropy Vulnerability Disclosure
  slug: entropy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: entropy
tags:
- Company
- Cryptography
- Threshold Signatures
- Distributed Key Generation
- Key Management
- Blockchain
- Web3
- Custody
- Signing
- Autonomous Agents
- TEE
website: https://entropy.xyz
---
