---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.sunscreen.tech/rss/
- group: company
  title: ''
  type: Website
  url: https://sunscreen.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spf-docs.sunscreen.tech
- group: docs
  title: ''
  type: Documentation
  url: https://spf-docs.sunscreen.tech
- group: start
  title: ''
  type: GettingStarted
  url: https://spf-docs.sunscreen.tech/docs/start
- group: company
  title: ''
  type: Blog
  url: https://blog.sunscreen.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sunscreen-tech
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/WHCs6jNNDS
- group: build
  href: https://artifacts.apis.io/sunscreen/packages/sunscreen-packages.yml
  title: ''
  type: Packages
  url: packages/sunscreen-packages.yml
- group: build
  href: https://artifacts.apis.io/sunscreen/packages/sunscreen-packages.yml
  title: ''
  type: SDKs
  url: packages/sunscreen-packages.yml
- group: build
  href: https://artifacts.apis.io/sunscreen/cli/sunscreen-cli.yml
  title: ''
  type: CLI
  url: cli/sunscreen-cli.yml
- group: auth
  href: https://artifacts.apis.io/sunscreen/authentication/sunscreen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sunscreen-authentication.yml
- group: operate
  href: https://artifacts.apis.io/sunscreen/changelog/sunscreen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sunscreen-changelog.yml
- group: agent
  href: https://artifacts.apis.io/sunscreen/llms/sunscreen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunscreen-llms.txt
- group: auth
  href: https://artifacts.apis.io/sunscreen/security/sunscreen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunscreen-domain-security.yml
created: '2026-07-17'
description: Sunscreen is a cryptography company building the Secure Processing Framework (SPF) — an end-to-end platform for Fully Homomorphic Encryption (FHE) on blockchain. SPF lets web2 and web3 developers write programs, compile them to the Parasol FHE processor, and run them over encrypted data on-chain without ever exposing plaintext. The stack includes the open-source Sunscreen FHE/ZKP compiler (a family of Rust crates on crates.io), the Parasol processor runtime, a TypeScript SDK (@sunscreen/spf-client) and a Rust CLI for encrypting values, uploading FHE programs and ciphertexts, requesting threshold decryption, and managing on-chain access control (ACL). Founded by cryptographers and engineers from Nucypher, Microsoft, Meta, Tableau, Two Sigma and Caldera, and backed by Northzone.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunscreen.png
layout: provider
modified: '2026-10-06'
name: Sunscreen
nav: Providers
network: true
overview: 'Sunscreen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infra Devtools, Fully Homomorphic Encryption, Cryptography, and Blockchain.


  Sunscreen''s developer surface includes documentation, getting-started guide, engineering blog, support, CLI, authentication, changelog, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunscreen/sunscreen-2026-09-02T161148.png
security:
- kind: authentication
  name: Sunscreen Authentication
  slug: sunscreen-authentication
  summary_line: web3-signature · 1 scheme
- kind: domain-security
  name: Sunscreen Domain Security
  slug: sunscreen-domain-security
  summary_line: DMARC
slug: sunscreen
tags:
- Company
- Infra Devtools
- Fully Homomorphic Encryption
- Cryptography
- Blockchain
- Web3
- Privacy
- Developer Tools
- FHE
website: https://sunscreen.tech
---
