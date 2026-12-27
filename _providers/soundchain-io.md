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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer portal for SoundChain offering decentralized audio streaming APIs.
  name: SoundChain API
  slug: soundchain-api
- description: 'SoundChain API as documented publicly: 38 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SoundChain API
  slug: soundchain-io-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/soundchain-io/rules/soundchain-io-rules.yml
  title: ''
  type: Spectral
  url: rules/soundchain-io-rules.yml
- group: design
  href: https://artifacts.apis.io/soundchain-io/json-ld/soundchain-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soundchain-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/soundchain-io/vocabulary/soundchain-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soundchain-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/soundchain-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soundchain-io/data-model/soundchain-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soundchain-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/soundchain-io/conformance/soundchain-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soundchain-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soundchain-io/llms/soundchain-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soundchain-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/soundchain-io/well-known/soundchain-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soundchain-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/soundchain-io/hosts/soundchain-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soundchain-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/soundchain-io/packages/soundchain-io-packages.yml
  title: ''
  type: SDKs
  url: packages/soundchain-io-packages.yml
- group: build
  href: https://artifacts.apis.io/soundchain-io/packages/soundchain-io-packages.yml
  title: ''
  type: Packages
  url: packages/soundchain-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundchain.io/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://soundchain.io/create-account/security
- group: operate
  title: ''
  type: Roadmap
  url: https://soundchain.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundchain.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://web.anvil.soundchain.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://soundchain.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://soundchain.io/share-setup
- group: auth
  href: https://artifacts.apis.io/soundchain-io/security/soundchain-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundchain-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soundchain.io/
coverage:
  checked: '2026-11-25'
  detail: Provider documentation lists API endpoints but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://web.anvil.soundchain.io/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SoundChain provides a decentralized network for real‑time audio, sensor data, and blockchain‑based asset management. Its web portal (https://soundchain.io) redirects to a flight‑deck interface showing nodes, IPFS pins, Nostr relays, WebRTC TURN servers, and Polygon blockchain integration. The platform offers free, subscription‑free access to audio streaming, NFT minting, and decentralized storage, targeting developers and creators interested in on‑chain media distribution.
image: https://web.anvil.soundchain.io/og/nodes-og.jpg
json_schemas:
- name: PostApiAgentRegisterRequest
  property_count: 7
  slug: soundchain-io-post-api-agent-register-request
- name: PostApiAgentRegisterResponse
  property_count: 4
  slug: soundchain-io-post-api-agent-register-response
- name: PostApiAgentSwarmComposeRequest
  property_count: 6
  slug: soundchain-io-post-api-agent-swarm-compose-request
- name: PostApiAgentSwarmComposeResponse
  property_count: 5
  slug: soundchain-io-post-api-agent-swarm-compose-response
- name: PostApiFeedCreateRequest
  property_count: 7
  slug: soundchain-io-post-api-feed-create-request
- name: PostApiFeedFollowRequest
  property_count: 3
  slug: soundchain-io-post-api-feed-follow-request
jsonld:
- class_count: 27
  name: Soundchain Io Context
  property_count: 60
  slug: soundchain-io-context
layout: provider
modified: '2026-11-25'
name: SoundChain
nav: Providers
network: true
overview: 'SoundChain is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Decentralized, Blockchain, Real-Time, and Developers.


  The SoundChain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SoundChain''s developer surface includes getting-started guide and 19 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SoundChain API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: soundchain-io-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.17
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SoundChain Domain Security
  slug: soundchain-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: discover
  slug: soundchain-io-discover
  url: https://artifacts.apis.io/soundchain-io/skills/soundchain-io-discover.md
slug: soundchain-io
tags:
- Audio
- Decentralized
- Blockchain
- Real-Time
- Developers
website: https://soundchain.io/
---
