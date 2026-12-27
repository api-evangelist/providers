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
    auth_clarity: false
    cli: three_quarters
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hypura is a storage-tier-aware LLM inference scheduler for Apple Silicon that places model tensors across GPU, RAM, and NVMe tiers so models larger than physical memory can run. Running `hypura serve '
  name: Hypura Ollama-Compatible Inference API
  slug: hypura
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/t8/hypura/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/t8/hypura/releases
- group: auth
  href: https://artifacts.apis.io/community-labs/security/community-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/community-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.communitylabs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/labscommunity
- group: other
  title: ''
  type: X
  url: https://x.com/CommunityLabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/communitylabs1
- group: build
  href: https://artifacts.apis.io/community-labs/packages/community-labs-packages.yml
  title: ''
  type: Packages
  url: packages/community-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/community-labs/packages/community-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/community-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/community-labs/cli/community-labs-cli.yml
  title: ''
  type: CLI
  url: cli/community-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/community-labs/changelog/community-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/community-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/community-labs/conformance/community-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/community-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/community-labs/llms/community-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/community-labs-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/labscommunity/yeschef
created: '2026-07-17'
description: 'Community Labs is an independent research organization founded in 2022 by Tate Berenbaum, oriented toward a single belief: access to the future of intelligence should not be gate kept by the hardware people can afford. The company raised a $30M seed round led by Lightspeed Venture Partners, originally operating as a native software development company and venture studio accelerating developer tools and adoption of the Arweave permaweb, and has since refocused on local and consumer-hardware AI inference research. Its open source surface spans Hypura, a storage-tier-aware LLM inference scheduler for Apple Silicon that exposes an Ollama-compatible HTTP API, Autolab, an autonomous research orchestration framework, and the labscommunity GitHub organization of Arweave developer libraries including ArweaveKit, Arweave Wallet Kit, and the Arweave Storage SDK.'
image: https://www.communitylabs.com/assets/Favicon.png
layout: provider
modified: '2026-07-20'
name: Community Labs
nav: Providers
network: true
overview: 'Community Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Inference, and Developer Tools.


  Community Labs'' developer surface includes CLI, changelog, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 20.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/community-labs/community-labs-2026-07-25T210140.png
security:
- kind: domain-security
  name: Community Labs Domain Security
  slug: community-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: community-labs
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Inference
- Developer Tools
- Open Source
- Blockchain
- Arweave
- Research
- Apple Silicon
website: https://www.communitylabs.com/
---
