---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BeatSeek Agentic Access
  operation_count: 4
  slug: beatseek-io-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server, stateless and unauthenticated, exposing the same search, resolve, analyze and playlist operations as MCP tools for AI agents.
  name: BeatSeek MCP Server
  slug: beatseek-mcp
- baseURL: https://beatseek.io
  baseurl_source: declared
  description: Server-side BPM and key detection
  name: BeatSeek Analysis API
  slug: beatseek-io-analysis-api
- baseURL: https://beatseek.io
  baseurl_source: declared
  description: Free-text search and exploration
  name: BeatSeek Discovery API
  slug: beatseek-io-discovery-api
- baseURL: https://beatseek.io
  baseurl_source: declared
  description: Fetch tracks within SoundCloud playlists
  name: BeatSeek Playlists API
  slug: beatseek-io-playlists-api
- baseURL: https://beatseek.io
  baseurl_source: declared
  description: Map known artist+title to SoundCloud URLs
  name: BeatSeek Resolution API
  slug: beatseek-io-resolution-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/beatseek-io/agentic-access/beatseek-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beatseek-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/beatseek-io/rate-limits/beatseek-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beatseek-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beatseek-io/plans/beatseek-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beatseek-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beatseek-io/rules/beatseek-io-rules.yml
  title: ''
  type: Spectral
  url: rules/beatseek-io-rules.yml
- group: design
  href: https://artifacts.apis.io/beatseek-io/json-ld/beatseek-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beatseek-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/beatseek-io/vocabulary/beatseek-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beatseek-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beatseek-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beatseek-io/data-model/beatseek-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beatseek-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/beatseek-io/conventions/beatseek-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beatseek-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/beatseek-io/sandbox/beatseek-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/beatseek-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/beatseek-io/security/beatseek-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/beatseek-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/beatseek-io/errors/beatseek-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beatseek-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beatseek-io/conformance/beatseek-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beatseek-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beatseek-io/llms/beatseek-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beatseek-io-llms.txt
- group: build
  href: https://artifacts.apis.io/beatseek-io/mcp/beatseek-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/beatseek-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/beatseek-io/hosts/beatseek-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/beatseek-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/beatseek-io/integrations/beatseek-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/beatseek-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/beatseek-io/vendors/beatseek-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/beatseek-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.beatseek.io/
- group: auth
  href: https://artifacts.apis.io/beatseek-io/security/beatseek-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beatseek-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beatseek-io/security/beatseek-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beatseek-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beatseek.io/
- group: docs
  title: ''
  type: APIReference
  url: https://beatseek.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://beatseek.io/llms.txt
created: '2026-12-24'
description: BeatSeek is a SoundCloud search and DJ track library that finds tracks, playlists and albums with BPM, musical key (including Camelot notation) and genre metadata, measuring tempo and key from the audio itself when uploader tags are missing. It publishes a small unauthenticated JSON API, an OpenAPI contract, an llms.txt guide and a remote MCP server built for DJs and AI agents.
image: https://beatseek.io/opengraph-image?cbe23db8bcf0ae4b
json_schemas:
- name: ResolvedTrack
  property_count: 14
  slug: beatseek-io-resolved-track
- name: Track
  property_count: 22
  slug: beatseek-io-track
jsonld:
- class_count: 3
  name: Beatseek Io Context
  property_count: 26
  slug: beatseek-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at beatseek.io over streamable HTTP; 4 tools listed.
  name: BeatSeek MCP Server
  slug: beatseek
modified: '2026-12-24'
name: BeatSeek
nav: Providers
network: true
overview: 'BeatSeek publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analysis API, Discovery API, Playlists API, and 2 more. Tagged areas include Company, Music, SoundCloud, DJ, and Audio Analysis.


  The BeatSeek catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BeatSeek''s developer surface includes sandbox, API reference, documentation, and 21 more developer resources.'
plans:
- name: BeatSeek Plans Pricing
  plan_count: 1
  slug: beatseek-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: BeatSeek Rate Limits
  slug: beatseek-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: BeatSeek API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: beatseek-io-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 41.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.14
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.2
    catalog_earned_first_party: 16.0
    catalog_gap: 42.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: BeatSeek Authentication
  slug: beatseek-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BeatSeek Domain Security
  slug: beatseek-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BeatSeek Vulnerability Disclosure
  slug: beatseek-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: beatseek-harmonic-dj-set
  slug: beatseek-io-harmonic-dj-set
  url: https://artifacts.apis.io/beatseek-io/skills/beatseek-io-harmonic-dj-set.md
- name: beatseek-tracklist-to-soundcloud
  slug: beatseek-io-tracklist-to-soundcloud
  url: https://artifacts.apis.io/beatseek-io/skills/beatseek-io-tracklist-to-soundcloud.md
slug: beatseek-io
tags:
- Company
- Music
- SoundCloud
- DJ
- Audio Analysis
- MCP
- Search
website: https://beatseek.io/
---
