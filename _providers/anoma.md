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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://anoma.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.anoma.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anoma.net
- group: docs
  title: ''
  type: APIReference
  url: https://docs.anoma.net/api-clients
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anoma.net/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anoma
- group: company
  title: ''
  type: Blog
  url: https://anoma.net/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://anoma.net/roadmap
- group: operate
  title: Discord Community
  type: Support
  url: https://discord.com/invite/anoma
- group: other
  title: ''
  type: Whitepaper
  url: https://github.com/anoma/whitepaper/blob/main/whitepaper.pdf
- group: build
  href: https://artifacts.apis.io/anoma/packages/anoma-packages.yml
  title: ''
  type: SDKs
  url: packages/anoma-packages.yml
- group: build
  href: https://artifacts.apis.io/anoma/packages/anoma-packages.yml
  title: ''
  type: Packages
  url: packages/anoma-packages.yml
- group: auth
  href: https://artifacts.apis.io/anoma/authentication/anoma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anoma-authentication.yml
- group: design
  href: https://artifacts.apis.io/anoma/conventions/anoma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anoma-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anoma/security/anoma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anoma-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/anoma/llms/anoma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anoma-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anoma/llm
created: '2026-07-17'
description: Anoma is a distributed operating system that abstracts blockchain complexity into a single intent-centric interface, letting developers build applications once and run them across any chain. It introduces generalized intents for improved UX, programmable and compliance-ready privacy, and the Anoma Resource Machine (ARM) for native intents, interoperability, and scaling. Anoma ships the TypeScript Anoma App SDK (@anomaorg/anoma-app-sdk) with typed HTTP API clients for transfers, on-chain resource indexing, and public-nullifier queries that power Anoma Pay and related privacy applications. Originally added to the API Evangelist network as a portfolio-lead stub, this profile has been enriched from Anoma's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anoma.png
layout: provider
modified: '2026-07-17'
name: Anoma
nav: Providers
network: true
overview: 'Anoma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Blockchain, Intents, and Privacy.


  Anoma''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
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
    developer_ergonomics: 69.1
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anoma/anoma-2026-07-25T200259.png
security:
- kind: authentication
  name: Anoma Authentication
  slug: anoma-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Anoma Domain Security
  slug: anoma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: anoma
tags:
- Company
- Infrastructure
- Blockchain
- Intents
- Privacy
- SDK
- Web3
- Decentralized
website: https://anoma.net/
---
