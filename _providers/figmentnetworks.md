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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Figment Agentic Access
  operation_count: 84
  slug: figmentnetworks-agentic-access
  summary_line: 84 operations · 52 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Staking and blockchain data APIs provided by Figment.
  name: Figment API
  slug: figment-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Addresses API from Figment, for addresses.
  name: Figment Addresses API
  slug: figmentnetworks-addresses-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Avalanche API from Figment, for avalanche.
  name: Figment Avalanche API
  slug: figmentnetworks-avalanche-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Blockfrost Projects API from Figment, for blockfrost projects.
  name: Figment Blockfrost Projects API
  slug: figmentnetworks-blockfrost-projects-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Cardano API from Figment, for cardano.
  name: Figment Cardano API
  slug: figmentnetworks-cardano-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Cosmos API from Figment, for cosmos.
  name: Figment Cosmos API
  slug: figmentnetworks-cosmos-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Ethereum API from Figment, for ethereum.
  name: Figment Ethereum API
  slug: figmentnetworks-ethereum-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The NEAR API from Figment, for near.
  name: Figment NEAR API
  slug: figmentnetworks-near-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Polkadot API from Figment, for polkadot.
  name: Figment Polkadot API
  slug: figmentnetworks-polkadot-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Polygon API from Figment, for polygon.
  name: Figment Polygon API
  slug: figmentnetworks-polygon-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Rewards API from Figment, for rewards.
  name: Figment Rewards API
  slug: figmentnetworks-rewards-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Solana API from Figment, for solana.
  name: Figment Solana API
  slug: figmentnetworks-solana-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Stablecoins API from Figment, for stablecoins.
  name: Figment Stablecoins API
  slug: figmentnetworks-stablecoins-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Statements API from Figment, for statements.
  name: Figment Statements API
  slug: figmentnetworks-statements-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Sui API from Figment, for sui.
  name: Figment Sui API
  slug: figmentnetworks-sui-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Validators API from Figment, for validators.
  name: Figment Validators API
  slug: figmentnetworks-validators-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/figmentnetworks/capabilities/figmentnetworks-capability-edges.yml
  title: Figment Business Capability Map
  type: CapabilityMap
  url: capabilities/figmentnetworks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/figmentnetworks/agentic-access/figmentnetworks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/figmentnetworks-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/figmentnetworks/rules/figmentnetworks-rules.yml
  title: ''
  type: Spectral
  url: rules/figmentnetworks-rules.yml
- group: design
  href: https://artifacts.apis.io/figmentnetworks/json-ld/figmentnetworks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/figmentnetworks-context.jsonld
- group: design
  href: https://artifacts.apis.io/figmentnetworks/vocabulary/figmentnetworks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/figmentnetworks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/figmentnetworks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/figmentnetworks/data-model/figmentnetworks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/figmentnetworks-data-model.yml
- group: design
  href: https://artifacts.apis.io/figmentnetworks/conventions/figmentnetworks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/figmentnetworks-conventions.yml
- group: auth
  href: https://artifacts.apis.io/figmentnetworks/authentication/figmentnetworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/figmentnetworks-authentication.yml
- group: design
  href: https://artifacts.apis.io/figmentnetworks/errors/figmentnetworks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/figmentnetworks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/figmentnetworks/conformance/figmentnetworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/figmentnetworks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/figmentnetworks/llms/figmentnetworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figmentnetworks-llms.txt
- group: other
  href: https://artifacts.apis.io/figmentnetworks/hosts/figmentnetworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/figmentnetworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/figmentnetworks/vendors/figmentnetworks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/figmentnetworks-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.figment.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://figment.io/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.figment.io/reference/getting-started-1
- group: auth
  href: https://artifacts.apis.io/figmentnetworks/security/figmentnetworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figmentnetworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.figment.io
created: '2026-12-01'
description: 'Figmentnetworks is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.readme.io/og-image/create?type=reference&title=Getting%20Started&projectTitle=Figment&description=Figment%20provides%20developers%20with%20the%20best%20tools%20to%20integrate%20staking%20in%20their%20applications.%20An%20API%20for%20staking%20and%20reporting%20across%20multiple%20protocols%3A%20Endpoints%20for%20staking%20flows%2C%20rewards%20and%20statements%20Supports%20Ethereum%2C%20Solana%2C%20Polkadot%2C%20Polygon%2C%20Cosmos%2C%20Cardano%2C%20Avalanche%20and%20NEAR%20%F0%9F%91%89%20Get%20started%E2%80%A6&logoUrl=https%3A%2F%2Ffiles.readme.io%2F3531b332604be4f1658f4516ff7a5e2b778c00774b7a0e23c7fe0b53d6b7b2bf-small-Frame_2_14.png&color=%23004039&variant=light
jsonld:
- class_count: 21
  name: Figmentnetworks Context
  property_count: 58
  slug: figmentnetworks-context
layout: provider
modified: '2026-12-01'
name: Figment
nav: Providers
network: true
overview: 'Figment publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Addresses API, Avalanche API, Blockfrost Projects API, and 13 more. Tagged areas include Staking, Developers, Ethereum, Solana, and Polkadot.


  The Figment catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Figment''s developer surface includes authentication, getting-started guide, and 17 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Figment API Rules
  rule_count: 44
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 8
  slug: figmentnetworks-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 19.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Figment Authentication
  slug: figmentnetworks-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Figment Domain Security
  slug: figmentnetworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: figmentnetworks-ethereum-validator-exit
  slug: figmentnetworks-ethereum-validator-exit
  url: https://artifacts.apis.io/figmentnetworks/skills/figmentnetworks-ethereum-validator-exit.md
slug: figmentnetworks
tags:
- Staking
- Developers
- Ethereum
- Solana
- Polkadot
website: https://docs.figment.io
---
