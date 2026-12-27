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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/zama/security/zama-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zama-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zama.org/security
- group: auth
  href: https://artifacts.apis.io/zama/security/zama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zama.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zama.org/developer-hub
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zama.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zama.org/protocol
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zama.org/protocol/sdk
- group: company
  title: ''
  type: Blog
  url: https://www.zama.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zama-ai
- group: build
  href: https://artifacts.apis.io/zama/packages/zama-packages.yml
  title: ''
  type: Packages
  url: packages/zama-packages.yml
- group: build
  href: https://artifacts.apis.io/zama/packages/zama-packages.yml
  title: ''
  type: SDKs
  url: packages/zama-packages.yml
- group: agent
  href: https://artifacts.apis.io/zama/llms/zama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zama-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zama-ai/skills
created: '2026-07-17'
description: 'Zama is an open-source cryptography company building state-of-the-art Fully Homomorphic Encryption (FHE) solutions for blockchain and AI. Its developer surface is a suite of libraries and protocols rather than a hosted REST API: TFHE-rs (a Rust implementation of TFHE), Concrete (a Python-to-FHE compiler), Concrete ML (privacy-preserving machine learning), fhEVM and the Zama Protocol for building confidential smart contracts and dApps on EVM-compatible chains, plus TypeScript SDKs (the fhEVM Relayer SDK and React SDK). Zama publishes the ERC-7984 confidential token standard, a developer hub, GitBook documentation, and an active open-source GitHub organization. This profile was surfaced as a portfolio company of Multicoin Capital and enriched from Zama''s public developer surface.'
image: https://avatars.githubusercontent.com/u/57671822?v=4
layout: provider
modified: '2026-07-21'
name: Zama
nav: Providers
network: true
overview: 'Zama is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Cryptography, Fully Homomorphic Encryption, and FHE.


  Zama''s developer surface includes documentation, getting-started guide, API reference, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.55
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 52.8
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zama/zama-2026-09-02T171444.png
security:
- kind: domain-security
  name: Zama Domain Security
  slug: zama-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zama Vulnerability Disclosure
  slug: zama-vulnerability-disclosure
  summary_line: no policy recorded
slug: zama
tags:
- Company
- Web3
- Cryptography
- Fully Homomorphic Encryption
- FHE
- Privacy
- Blockchain
- Smart Contracts
- Machine Learning
- Open Source
- SDK
website: https://www.zama.org
---
