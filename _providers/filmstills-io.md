---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: filmstills Agentic Access
  operation_count: 20
  slug: filmstills-io-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 2
apis:
- description: Remote MCP server over streamable HTTP exposing search_stills, search_by_image, search_dialogue, similar_stills, get_still, film_stills, get_clips, save_stills, list_saved, remove_saved, send_feedback
  name: filmstills MCP Server
  slug: filmstills-mcp
- baseURL: https://filmstills.io/api/v1
  baseurl_source: declared
  description: 'Video clips of shots, with sound in mp4 and webm: the whole shot from cut to cut (up to 15 seconds), or a whole line of dialogue (up to 8 seconds).'
  name: filmstills Clips API
  slug: filmstills-io-clips-api
- baseURL: https://filmstills.io/api/v1
  baseurl_source: declared
  description: Films and their numbers.
  name: filmstills Films API
  slug: filmstills-io-films-api
- baseURL: https://filmstills.io/api/v1
  baseurl_source: declared
  description: 'Your saved shots (the heart on the site) and their folders. A shot can be in several folders; removing it from saved takes it out of every folder, deleting a folder keeps its shots saved. Up to 2,000 '
  name: filmstills Saved API
  slug: filmstills-io-saved-api
- baseURL: https://filmstills.io/api/v1
  baseurl_source: declared
  description: Find shots.
  name: filmstills Search API
  slug: filmstills-io-search-api
- baseURL: https://filmstills.io/api/v1
  baseurl_source: declared
  description: One shot and its image.
  name: filmstills Shots API
  slug: filmstills-io-shots-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/filmstills-io/agentic-access/filmstills-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filmstills-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/filmstills-io/rate-limits/filmstills-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filmstills-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filmstills-io/plans/filmstills-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filmstills-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/rules/filmstills-io-rules.yml
  title: ''
  type: Spectral
  url: rules/filmstills-io-rules.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/json-ld/filmstills-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filmstills-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/filmstills-io/vocabulary/filmstills-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filmstills-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filmstills-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/data-model/filmstills-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filmstills-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/filmstills-io/changelog/filmstills-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/filmstills-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/conventions/filmstills-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filmstills-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filmstills-io/scopes/filmstills-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/filmstills-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/lifecycle/filmstills-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filmstills-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/errors/filmstills-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/filmstills-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/errors/filmstills-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filmstills-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filmstills-io/conformance/filmstills-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filmstills-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filmstills-io/llms/filmstills-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filmstills-io-llms.txt
- group: build
  href: https://artifacts.apis.io/filmstills-io/mcp/filmstills-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/filmstills-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filmstills-io/mcp/filmstills-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filmstills-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/filmstills-io/well-known/filmstills-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filmstills-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/filmstills-io/hosts/filmstills-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/filmstills-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/filmstills-io/integrations/filmstills-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/filmstills-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/filmstills-io/vendors/filmstills-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/filmstills-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/filmstills-io/packages/filmstills-io-packages.yml
  title: ''
  type: SDKs
  url: packages/filmstills-io-packages.yml
- group: build
  href: https://artifacts.apis.io/filmstills-io/packages/filmstills-io-packages.yml
  title: ''
  type: Packages
  url: packages/filmstills-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/filmstills-io/authentication/filmstills-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filmstills-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://filmstills.io/
- group: auth
  href: https://artifacts.apis.io/filmstills-io/security/filmstills-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filmstills-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://filmstills.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://filmstills.io/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://filmstills.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filmstills.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filmstills.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/filmstills
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/WrwrJwECfD
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://filmstills.io/privacy
created: '2026-12-25'
description: 'filmstills is a reference-shot search service for directors, cinematographers, designers and AI video makers: it searches stills from real films (live action, animation and TV series) by meaning, by image or by a line of dialogue, and filters by shot size, light, color, aspect ratio, decade and film. It is run by a private individual (no company behind the service) and exposes the same library to programs through a REST API at filmstills.io/api/v1 with bearer keys, an OAuth-protected remote MCP server for Claude, ChatGPT and other agents, and official open-source clients for Python, JavaScript, PHP, Rust, Ruby and Go.'
image: https://filmstills.io/apple-touch-icon.png
json_schemas:
- name: Film
  property_count: 15
  slug: filmstills-io-film
- name: ImageLink
  property_count: 6
  slug: filmstills-io-image-link
- name: SavedShot
  property_count: 16
  slug: filmstills-io-saved-shot
- name: SavedShots
  property_count: 4
  slug: filmstills-io-saved-shots
- name: SearchResults
  property_count: 3
  slug: filmstills-io-search-results
- name: ShotDetails
  property_count: 19
  slug: filmstills-io-shot-details
jsonld:
- class_count: 25
  name: Filmstills Io Context
  property_count: 64
  slug: filmstills-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at filmstills.io over streamable HTTP requiring OAuth; 12 tools listed.
  name: filmstills MCP Server
  slug: filmstills-io-mcp-yml
modified: '2026-12-25'
name: filmstills
nav: Providers
network: true
overview: 'filmstills publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Clips API, Films API, Saved API, and 3 more. Tagged areas include Film, Image, Search, Media, and Video.


  The filmstills catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  filmstills'' developer surface includes changelog, authentication, documentation, API reference, pricing, support, and 29 more developer resources.'
plans:
- name: filmstills Plans Pricing
  plan_count: 2
  slug: filmstills-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: filmstills Rate Limits
  slug: filmstills-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: filmstills API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 3
  slug: filmstills-io-rules
scopes:
- name: filmstills Scopes
  scope_count: 1
  slug: filmstills-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: filmstills Authentication
  slug: filmstills-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: filmstills Domain Security
  slug: filmstills-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: curate-a-moodboard
  slug: filmstills-io-curate-a-moodboard
  url: https://artifacts.apis.io/filmstills-io/skills/filmstills-io-curate-a-moodboard.md
- name: cut-a-clip-reel
  slug: filmstills-io-cut-a-clip-reel
  url: https://artifacts.apis.io/filmstills-io/skills/filmstills-io-cut-a-clip-reel.md
- name: find-reference-shots
  slug: filmstills-io-find-reference-shots
  url: https://artifacts.apis.io/filmstills-io/skills/filmstills-io-find-reference-shots.md
slug: filmstills-io
tags:
- Film
- Image
- Search
- Media
- Video
- MCP
- Creative Tools
- Reference Images
website: https://filmstills.io/
---
