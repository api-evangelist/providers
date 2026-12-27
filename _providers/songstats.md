---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Songstats Agentic Access
  operation_count: 41
  slug: songstats-agentic-access
  summary_line: 41 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.songstats.com/enterprise/v1
  baseurl_source: declared
  description: The Artists API from Songstats — 12 operation(s) for artists.
  name: Songstats Artists API
  slug: songstats-artists-api
- baseURL: https://api.songstats.com/enterprise/v1
  baseurl_source: declared
  description: The Collaborators API from Songstats — 5 operation(s) for collaborators.
  name: Songstats Collaborators API
  slug: songstats-collaborators-api
- baseURL: https://api.songstats.com/enterprise/v1
  baseurl_source: declared
  description: The Info API from Songstats — 3 operation(s) for info.
  name: Songstats Info API
  slug: songstats-info-api
- baseURL: https://api.songstats.com/enterprise/v1
  baseurl_source: declared
  description: The Labels API from Songstats — 9 operation(s) for labels.
  name: Songstats Labels API
  slug: songstats-labels-api
- baseURL: https://api.songstats.com/enterprise/v1
  baseurl_source: declared
  description: The Tracks API from Songstats — 7 operation(s) for tracks.
  name: Songstats Tracks API
  slug: songstats-tracks-api
- baseURL: https://api.songstats.com/enterprise/v1
  baseurl_source: declared
  description: The Stations API from Songstats, for stations.
  name: Songstats Stations API
  slug: songstats-stations-api
artifact_total: 29
collections:
- collection_type: open
  name: Songstats Enterprise Artists API
  slug: open-songstats-artists-api
- collection_type: open
  name: Songstats Enterprise Artists Collaborators API
  slug: open-songstats-collaborators-api
- collection_type: open
  name: Songstats Enterprise Artists Info API
  slug: open-songstats-info-api
- collection_type: open
  name: Songstats Enterprise Artists Labels API
  slug: open-songstats-labels-api
- collection_type: open
  name: Songstats Enterprise Artists Tracks API
  slug: open-songstats-tracks-api
- collection_type: open
  name: Songstats Enterprise API
  slug: open-songstats
common:
- group: design
  href: https://artifacts.apis.io/songstats/rules/songstats-rules.yml
  title: ''
  type: Spectral
  url: rules/songstats-rules.yml
- group: design
  href: https://artifacts.apis.io/songstats/rules/songstats-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/songstats-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/songstats/json-ld/songstats-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/songstats-context.jsonld
- group: design
  href: https://artifacts.apis.io/songstats/vocabulary/songstats-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/songstats-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/songstats/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/songstats/data-model/songstats-data-model.yml
  title: ''
  type: DataModel
  url: data-model/songstats-data-model.yml
- group: design
  href: https://artifacts.apis.io/songstats/errors/songstats-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/songstats-problem-types.yml
- group: design
  href: https://artifacts.apis.io/songstats/conformance/songstats-conformance.yml
  title: ''
  type: Conformance
  url: conformance/songstats-conformance.yml
- group: agent
  href: https://artifacts.apis.io/songstats/llms/songstats-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/songstats-llms.txt
- group: agent
  href: https://artifacts.apis.io/songstats/mcp/songstats-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/songstats-mcp.yml
- group: agent
  href: https://artifacts.apis.io/songstats/well-known/songstats-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/songstats-well-known.yml
- group: other
  href: https://artifacts.apis.io/songstats/hosts/songstats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/songstats-hosts.yml
- group: build
  href: https://artifacts.apis.io/songstats/integrations/songstats-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/songstats-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/songstats/vendors/songstats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/songstats-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.stats.company/mcp?product=songstats
- group: docs
  title: ''
  type: APIReference
  url: https://developers.stats.company/llms.txt
- group: commercial
  href: https://artifacts.apis.io/songstats/plans/songstats-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/songstats-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/songstats/rate-limits/songstats-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/songstats-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/songstats/finops/songstats-finops.yml
  title: ''
  type: FinOps
  url: finops/songstats-finops.yml
- group: agent
  href: https://artifacts.apis.io/songstats/agentic-access/songstats-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/songstats-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/songstats/security/songstats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/songstats-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/songstats/authentication/songstats-authentication.yml
  title: ''
  type: Authentication
  url: authentication/songstats-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/songstats
- group: start
  title: ''
  type: Portal
  url: https://songstats.com/for/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.songstats.com/
- group: company
  title: ''
  type: Website
  url: https://songstats.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Songstats
- group: company
  title: ''
  type: Blog
  url: https://lab.songstats.com/
- group: start
  title: ''
  type: Signup
  url: https://songstats.com/for/developers
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/songstats/socialstats-ai-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/songstats/songstats-ai-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/songstats/claude-plugins
created: '2025-02-12'
description: Songstats provides music data analytics through its Enterprise API, enabling music industry professionals to access streaming statistics, audience data, chart positions, playlist placements, and catalog information for artists, tracks, record labels, and collaborators across all major streaming platforms including Spotify, Apple Music, Amazon Music, Deezer, TikTok, and more. Integrated with Radiostats for radio airplay data across 40,000+ stations.
examples:
- key_count: 3
  name: Songstats Get Artist Stats Example
  slug: songstats-get-artist-stats-example
- key_count: 3
  name: Songstats Get Track Historic Stats Example
  slug: songstats-get-track-historic-stats-example
finops:
- has_sources: false
  method: generated
  name: Songstats Finops
  primary_unit: request
  service_category: API
  slug: songstats-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/songstats.png
json_schemas:
- name: Songstats Artist
  property_count: 6
  slug: songstats-artist
- name: Songstats Track
  property_count: 8
  slug: songstats-track
json_structures:
- name: Songstats Artist Structure
  property_count: 0
  slug: songstats-artist-structure
jsonld:
- class_count: 5
  name: Songstats Context
  property_count: 13
  slug: songstats-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.songstats.com over HTTP.
  name: Songstats MCP Server
  slug: songstats
modified: '2026-05-19'
name: Songstats
nav: Providers
network: true
overview: 'Songstats publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Artists API, Collaborators API, Info API, and 3 more. Tagged areas include Analytics, Music, Streaming, Artists, and Tracks.


  The Songstats catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Songstats'' developer surface includes getting-started guide, API reference, authentication, developer portal, documentation, GitHub presence, engineering blog, and 25 more developer resources.'
plans:
- name: Songstats Plans Pricing
  plan_count: 3
  slug: songstats-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Songstats Rate Limits
  slug: songstats-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Songstats — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: songstats-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Songstats API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: songstats-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.26
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 11.9
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/songstats/songstats-2026-06-20T194203.png
security:
- kind: authentication
  name: Songstats Authentication
  slug: songstats-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Songstats Domain Security
  slug: songstats-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: songstats-add-collaborator-link
  slug: songstats-add-collaborator-link
  url: https://artifacts.apis.io/songstats/skills/songstats-add-collaborator-link.md
- name: songstats-get-track-details
  slug: songstats-get-track-details
  url: https://artifacts.apis.io/songstats/skills/songstats-get-track-details.md
slug: songstats
tags:
- Analytics
- Music
- Streaming
- Artists
- Tracks
- Labels
website: https://songstats.com/
---
