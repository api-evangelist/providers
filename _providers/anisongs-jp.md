---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Anisongs Agentic Access
  operation_count: 5
  slug: anisongs-jp-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://anisongs.jp/site/api.php
  baseurl_source: declared
  description: The Check Purity API from Anisongs — 1 operation(s) for check purity.
  name: Anisongs Check Purity API
  slug: anisongs-jp-check-purity-api
- baseURL: https://anisongs.jp/site/api.php
  baseurl_source: declared
  description: The Create Playlist API from Anisongs — 1 operation(s) for create playlist.
  name: Anisongs Create Playlist API
  slug: anisongs-jp-create-playlist-api
- baseURL: https://anisongs.jp/site/api.php
  baseurl_source: declared
  description: The Get Artist API from Anisongs — 1 operation(s) for get artist.
  name: Anisongs Get Artist API
  slug: anisongs-jp-get-artist-api
- baseURL: https://anisongs.jp/site/api.php
  baseurl_source: declared
  description: The Get Program API from Anisongs — 1 operation(s) for get program.
  name: Anisongs Get Program API
  slug: anisongs-jp-get-program-api
- baseURL: https://anisongs.jp/site/api.php
  baseurl_source: declared
  description: The Search Tracks API from Anisongs — 1 operation(s) for search tracks.
  name: Anisongs Search Tracks API
  slug: anisongs-jp-search-tracks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/anisongs-jp/capabilities/anisongs-jp-capability-edges.yml
  title: Anisongs Business Capability Map
  type: CapabilityMap
  url: capabilities/anisongs-jp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anisongs-jp/agentic-access/anisongs-jp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anisongs-jp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/anisongs-jp/rules/anisongs-jp-rules.yml
  title: ''
  type: Spectral
  url: rules/anisongs-jp-rules.yml
- group: design
  href: https://artifacts.apis.io/anisongs-jp/json-ld/anisongs-jp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anisongs-jp-context.jsonld
- group: design
  href: https://artifacts.apis.io/anisongs-jp/vocabulary/anisongs-jp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anisongs-jp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anisongs-jp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anisongs-jp/data-model/anisongs-jp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anisongs-jp-data-model.yml
- group: design
  href: https://artifacts.apis.io/anisongs-jp/conformance/anisongs-jp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anisongs-jp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anisongs-jp/well-known/anisongs-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anisongs-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/anisongs-jp/hosts/anisongs-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anisongs-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/anisongs-jp/vendors/anisongs-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anisongs-jp-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://anisongs.jp/news/2026-10-29-kono-oto-tomare-finale-music-project-koto-cd-waon
- group: auth
  href: https://artifacts.apis.io/anisongs-jp/security/anisongs-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anisongs-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anisongs.jp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anisongs.jp/privacy.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anisongs.jp/terms.php
- group: company
  title: ''
  type: Blog
  url: https://anisongs.jp/news/
- group: commercial
  href: https://artifacts.apis.io/anisongs-jp/terms/anisongs-jp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anisongs-jp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anisongs-jp/privacy/anisongs-jp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anisongs-jp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anisongs-jp/eligibility/anisongs-jp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anisongs-jp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anisongs-jp/ai-preferences/anisongs-jp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anisongs-jp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anisongs-jp/data-license/anisongs-jp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anisongs-jp-data-license.yml
created: '2026-11-01'
description: Anisongs is a comprehensive anime song database that aggregates information on works, tracks, and artists. It contains over 5,548 works and 15,145 songs, offering playlists, news, and detailed metadata for anime music fans. The service is available via its website and mobile applications for iOS and Android, providing searchable access to the full catalog.
image: https://anisongs.jp/ogp-default.png
json_schemas:
- name: Track
  property_count: 10
  slug: anisongs-jp-track
jsonld:
- class_count: 1
  name: Anisongs Jp Context
  property_count: 10
  slug: anisongs-jp-context
layout: provider
modified: '2026-11-01'
name: Anisongs
nav: Providers
network: true
overview: 'Anisongs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Check Purity API, Create Playlist API, Get Artist API, and 2 more. Tagged areas include Anime, Music, Database, Japanese, and Entertainment.


  The Anisongs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anisongs'' developer surface includes engineering blog and 21 more developer resources.'
plans:
- name: Anisongs Plans Pricing
  plan_count: 0
  slug: anisongs-jp-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Anisongs Rate Limits
  slug: anisongs-jp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Anisongs API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: anisongs-jp-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.0
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 8.6
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anisongs-jp/anisongs-jp-2026-12-08T192258.png
security:
- kind: authentication
  name: Anisongs Authentication
  slug: anisongs-jp-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Anisongs Domain Security
  slug: anisongs-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: check-purity
  slug: anisongs-jp-check-purity
  url: https://artifacts.apis.io/anisongs-jp/skills/anisongs-jp-check-purity.md
- name: create-playlist
  slug: anisongs-jp-create-playlist
  url: https://artifacts.apis.io/anisongs-jp/skills/anisongs-jp-create-playlist.md
- name: get-artist
  slug: anisongs-jp-get-artist
  url: https://artifacts.apis.io/anisongs-jp/skills/anisongs-jp-get-artist.md
- name: get-program
  slug: anisongs-jp-get-program
  url: https://artifacts.apis.io/anisongs-jp/skills/anisongs-jp-get-program.md
- name: search-tracks
  slug: anisongs-jp-search-tracks
  url: https://artifacts.apis.io/anisongs-jp/skills/anisongs-jp-search-tracks.md
slug: anisongs-jp
tags:
- Anime
- Music
- Database
- Japanese
- Entertainment
website: https://anisongs.jp/
---
