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
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/zkonduit/ezkl/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/zkonduit/ezkl/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/zkonduit/ezkl/blob/main/.github/SECURITY.md
- group: company
  title: ''
  type: Website
  url: https://ezkl.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ezkl.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ezkl.xyz/
- group: company
  title: ''
  type: Blog
  url: https://blog.ezkl.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zkonduit
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/zkonduit/ezkl
- group: operate
  title: ''
  type: Support
  url: https://github.com/zkonduit/ezkl/discussions
- group: build
  href: https://artifacts.apis.io/ezkl/packages/ezkl-packages.yml
  title: ''
  type: Packages
  url: packages/ezkl-packages.yml
- group: build
  href: https://artifacts.apis.io/ezkl/packages/ezkl-packages.yml
  title: ''
  type: SDKs
  url: packages/ezkl-packages.yml
- group: build
  href: https://artifacts.apis.io/ezkl/cli/ezkl-cli.yml
  title: ''
  type: CLI
  url: cli/ezkl-cli.yml
- group: agent
  href: https://artifacts.apis.io/ezkl/llms/ezkl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezkl-llms.txt
- group: auth
  href: https://artifacts.apis.io/ezkl/security/ezkl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezkl-domain-security.yml
created: '2026-07-17'
description: EZKL (by Zkonduit Inc.) is a developer-friendly engine for verifiable AI and analytics that generates zero-knowledge proofs (ZK-SNARKs, Halo2) for machine learning model inference. Given a model in ONNX format and sample input, EZKL automatically compiles a proving circuit and produces a cryptographic proof that a computation ran correctly without revealing the underlying private data or model weights. Proofs are verifiable on-chain (EVM-compatible), in the browser, or on edge devices. EZKL ships as a command-line tool, Python and JavaScript (WebAssembly) bindings, and a Rust library, and supports tree-based models, transformers, CNNs, and RNNs. Lilith is its high-performance compute cluster for cloud-scale proof generation. The codebase was audited by Trail of Bits and is developed in the open at github.com/zkonduit/ezkl.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ezkl.png
layout: provider
modified: '2026-07-19'
name: EZKL
nav: Providers
network: true
overview: 'EZKL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Zero-Knowledge Proofs, Machine Learning, Verifiable AI, and ZKML.


  EZKL''s developer surface includes documentation, getting-started guide, engineering blog, support, CLI, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.91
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
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ezkl/ezkl-2026-07-25T214048.png
security:
- kind: domain-security
  name: EZKL Domain Security
  slug: ezkl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ezkl
tags:
- Company
- Zero-Knowledge Proofs
- Machine Learning
- Verifiable AI
- ZKML
- Cryptography
- ONNX
- Blockchain
- Open Source
- SDK
- CLI
website: https://ezkl.xyz/
---
