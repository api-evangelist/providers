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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Soundza Agentic Access
  operation_count: 16
  slug: soundza-com-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.soundza.com/v1
  baseurl_source: declared
  description: The Generations API from Soundza — 2 operation(s) for generations.
  name: Soundza Generations API
  slug: soundza-com-generations-api
- baseURL: https://api.soundza.com/v1
  baseurl_source: declared
  description: The Music API from Soundza — 2 operation(s) for music.
  name: Soundza Music API
  slug: soundza-com-music-api
- baseURL: https://api.soundza.com/v1
  baseurl_source: declared
  description: The Packs API from Soundza — 2 operation(s) for packs.
  name: Soundza Packs API
  slug: soundza-com-packs-api
- baseURL: https://api.soundza.com/v1
  baseurl_source: declared
  description: The Removals API from Soundza — 1 operation(s) for removals.
  name: Soundza Removals API
  slug: soundza-com-removals-api
- baseURL: https://api.soundza.com/v1
  baseurl_source: declared
  description: The Sounds API from Soundza — 4 operation(s) for sounds.
  name: Soundza Sounds API
  slug: soundza-com-sounds-api
- baseURL: https://api.soundza.com/v1
  baseurl_source: declared
  description: The Uploads API from Soundza — 1 operation(s) for uploads.
  name: Soundza Uploads API
  slug: soundza-com-uploads-api
- baseURL: https://api.soundza.com/v1
  baseurl_source: declared
  description: The Variations API from Soundza — 1 operation(s) for variations.
  name: Soundza Variations API
  slug: soundza-com-variations-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/soundza-com/capabilities/soundza-com-capability-edges.yml
  title: Soundza Business Capability Map
  type: CapabilityMap
  url: capabilities/soundza-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soundza-com/agentic-access/soundza-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soundza-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/soundza-com/rules/soundza-com-rules.yml
  title: ''
  type: Spectral
  url: rules/soundza-com-rules.yml
- group: design
  href: https://artifacts.apis.io/soundza-com/json-ld/soundza-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soundza-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/soundza-com/vocabulary/soundza-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soundza-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/soundza-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soundza-com/data-model/soundza-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soundza-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/soundza-com/errors/soundza-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soundza-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soundza-com/conformance/soundza-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soundza-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soundza-com/llms/soundza-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soundza-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/soundza-com/mcp/soundza-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soundza-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soundza-com/well-known/soundza-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soundza-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/soundza-com/hosts/soundza-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soundza-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/soundza-com/vendors/soundza-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soundza-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soundza-com/authentication/soundza-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soundza-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soundza-com/security/soundza-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundza-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soundza.com/
- group: docs
  title: ''
  type: Documentation
  url: https://soundza.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://soundza.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://soundza.com/signup
- group: start
  title: ''
  type: SignUp
  url: https://soundza.com/signup
- group: start
  title: ''
  type: Login
  url: https://soundza.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundza.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundza.com/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://soundza.com/blog
created: '2026-11-25'
description: Soundza provides a large library of royalty‑free sound effects, music loops, and sample packs for creators. The platform offers a REST API and MCP server allowing developers and AI agents to search, preview, and download sounds programmatically. All content is free for personal and commercial use, with no attribution required, and the service includes tools for generating variations and integrating audio into games, videos, and apps.
image: https://soundza.com/og-default.png
json_schemas:
- name: CreateSoundRequest
  property_count: 16
  slug: soundza-com-create-sound-request
- name: Generation
  property_count: 18
  slug: soundza-com-generation
- name: MusicGeneration
  property_count: 17
  slug: soundza-com-music-generation
- name: SearchResponse
  property_count: 11
  slug: soundza-com-search-response
- name: Sound
  property_count: 41
  slug: soundza-com-sound
- name: VariationRequest
  property_count: 7
  slug: soundza-com-variation-request
jsonld:
- class_count: 19
  name: Soundza Com Context
  property_count: 104
  slug: soundza-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at soundza.com.
  name: Soundza MCP Server
  slug: soundza-com-mcp-yml
modified: '2026-11-25'
name: Soundza
nav: Providers
network: true
overview: 'Soundza publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Generations API, Music API, Packs API, and 4 more. Tagged areas include Audio, Free, Royalty-Free, Sound Effects, and Music Loops.


  The Soundza catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Soundza''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, engineering blog, and 19 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Soundza API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: soundza-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.44
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Soundza Authentication
  slug: soundza-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Soundza Domain Security
  slug: soundza-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: soundza-com-create-sound
  slug: soundza-com-create-sound
  url: https://artifacts.apis.io/soundza-com/skills/soundza-com-create-sound.md
slug: soundza-com
tags:
- Audio
- Free
- Royalty-Free
- Sound Effects
- Music Loops
- Sample Packs
website: https://soundza.com/
---
