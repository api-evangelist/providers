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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 6.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for programmatically managing GPU deployments across the Spheron marketplace. Covers provider and GPU-offer discovery, deployment lifecycle (create, list, get, rename, terminate, can-terminat
  name: Spheron GPU Cloud API
  slug: spheron-gpu-cloud-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/spheron/security/spheron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spheron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spheron.network
- group: other
  title: ''
  type: Marketplace
  url: https://www.spheron.network
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spheron.network/pricing
- group: other
  title: ''
  type: GPUs
  url: https://www.spheron.network/gpus
- group: start
  title: ''
  type: Console
  url: https://app.spheron.ai
- group: start
  title: ''
  type: Signup
  url: https://app.spheron.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spheron.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spheron.ai/api-reference
- group: other
  title: ''
  type: Protocol
  url: https://docs.spheron.network
- group: docs
  title: ''
  type: ProtocolDocumentation
  url: https://docs.spheron.network/overview
- group: company
  title: ''
  type: Blog
  url: https://blog.spheron.network
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spheron-core
- group: build
  title: ''
  type: LegacyGitHub
  url: https://github.com/spheronFdn
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spheron-core/protocol-sdk
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/spheron-core/spheron-mcp-plugin
- group: other
  title: ''
  type: SkyPilot
  url: https://github.com/spheron-core/skypilot
- group: other
  title: ''
  type: HelmCharts
  url: https://github.com/spheron-core/spheron-stack
- group: other
  title: ''
  type: ProviderInstallation
  url: https://github.com/spheron-core/provider-installation
- group: other
  title: ''
  type: Templates
  url: https://github.com/spheron-core/awesome-spheron
- group: other
  title: ''
  type: ICLGenie
  url: https://github.com/spheron-core/icl-genie-api
- group: other
  title: ''
  type: Foundation
  url: https://github.com/spheron-core/.github
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SpheronFDN
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spheron
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SpheronFdn
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/spheron
- group: other
  title: ''
  type: Telegram
  url: https://t.me/SpheronFdn
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.spheron.network/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spheron.network/.well-known/agent-skills/index.json
created: '2026-05-25'
description: Spheron Network is a decentralized GPU and cloud compute marketplace that aggregates enterprise-grade NVIDIA GPU capacity from certified Tier 3/4 data centers worldwide and exposes it through a single on-demand, per-minute billed interface. The marketplace covers H100, H200, B200, B300, A100, GH200, L40S, RTX PRO 6000, RTX 5090, RTX 4090, and pre-order GB200/GB300/ R100 inventory, priced 40-60% below hyperscaler rates with spot, reserved, and custom-cluster (8-512+ GPU) options. Teams access the platform through a web dashboard, a documented REST API at app.spheron.ai/api, a TypeScript Protocol SDK, an MCP plugin for Claude, SkyPilot integration, and Helm charts for self-hosted provider nodes. The Spheron Foundation also maintains an open compute protocol with Fizz nodes, provider nodes, ICL YAML configuration, and an on-chain payment system supporting both traditional payment rails and USDC/USDT stablecoin settlement. The company is transitioning from a pure decentralized protocol
  model toward an enterprise GPU procurement and aggregation marketplace while keeping the underlying provider network open and community-operated.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spheron.png
layout: provider
modified: '2026-05-25'
name: Spheron
nav: Providers
network: true
overview: 'Spheron is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Compute, GPU, GPU Cloud, Decentralized Compute, and AI Infrastructure.


  Spheron''s developer surface includes pricing, developer console, signup flow, documentation, API reference, engineering blog, GitHub presence, and 22 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 22.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.07
  coverage:
    artifact_dirs: 4
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spheron/spheron-2026-06-20T194308.png
security:
- kind: domain-security
  name: Spheron Domain Security
  slug: spheron-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spheron
tags:
- Compute
- GPU
- GPU Cloud
- Decentralized Compute
- AI Infrastructure
- NVIDIA
- H100
- B200
- Kubernetes
- Bare Metal
- Marketplace
- DePIN
- Web3
- Stablecoin Payments
- MCP
website: https://www.spheron.network
---
