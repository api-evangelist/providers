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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: acornonaut-app Agentic Access
  operation_count: 7
  slug: acornonaut-app-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://acornonaut.app/api/v1
  baseurl_source: declared
  description: The Cards API from acornonaut-app — 1 operation(s) for cards.
  name: acornonaut-app Cards API
  phrasing_intents:
  - id: getPlaylistCards
    intent: List cards in a playlist
    question: What flashcards are in a YouTube playlist?
  phrasing_ops: 1
  slug: acornonaut-app-cards-api
- baseURL: https://acornonaut.app/api/v1
  baseurl_source: declared
  description: The Export API from acornonaut-app — 1 operation(s) for export.
  name: acornonaut-app Export API
  phrasing_intents:
  - id: exportPlaylist
    intent: Export a playlist as flashcards
    question: How do I turn a YouTube playlist into Anki flashcards?
  phrasing_ops: 1
  slug: acornonaut-app-export-api
- baseURL: https://acornonaut.app/api/v1
  baseurl_source: declared
  description: The Playlists API from acornonaut-app — 3 operation(s) for playlists.
  name: acornonaut-app Playlists API
  phrasing_intents:
  - id: listPlaylists
    intent: List my playlists
    question: Which playlists have I saved?
  - id: createPlaylist
    intent: Create a playlist from a YouTube URL
    question: How do I turn a YouTube playlist into flashcards?
  - id: getPlaylist
    intent: Get a playlist
    question: What's the status of one of my playlists?
  - id: deletePlaylist
    intent: Delete a playlist
    question: How do I remove a playlist I no longer need?
  - id: processPlaylist
    intent: Process a playlist for flashcards
    question: How do I start turning a playlist's videos into flashcards?
  phrasing_ops: 5
  slug: acornonaut-app-playlists-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/acornonaut-app/capabilities/acornonaut-app-capability-edges.yml
  title: acornonaut-app Business Capability Map
  type: CapabilityMap
  url: capabilities/acornonaut-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acornonaut-app/mcp/acornonaut-app-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/acornonaut-app-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/acornonaut-app/data-model/acornonaut-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acornonaut-app-data-model.yml
- group: agent
  href: https://artifacts.apis.io/acornonaut-app/agentic-access/acornonaut-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acornonaut-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/acornonaut-app/plans/acornonaut-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acornonaut-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/acornonaut-app/rules/acornonaut-app-rules.yml
  title: ''
  type: Spectral
  url: rules/acornonaut-app-rules.yml
- group: design
  href: https://artifacts.apis.io/acornonaut-app/vocabulary/acornonaut-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acornonaut-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acornonaut-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/acornonaut-app/authentication/acornonaut-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acornonaut-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/acornonaut-app/errors/acornonaut-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acornonaut-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acornonaut-app/conformance/acornonaut-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acornonaut-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/acornonaut-app/a2a/acornonaut-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/acornonaut-app-a2a.yml
- group: other
  href: https://artifacts.apis.io/acornonaut-app/hosts/acornonaut-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acornonaut-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/acornonaut-app/vendors/acornonaut-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acornonaut-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://acornonaut.app/status
- group: auth
  href: https://artifacts.apis.io/acornonaut-app/security/acornonaut-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acornonaut-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acornonaut.app/
- group: docs
  title: ''
  type: Documentation
  url: https://acornonaut.app/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://acornonaut.app/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://acornonaut.app/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://acornonaut.app/sign-up
- group: start
  title: ''
  type: Login
  url: https://acornonaut.app/sign-in
- group: operate
  title: ''
  type: Support
  url: https://acornonaut.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acornonaut.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acornonaut.app/terms
- group: commercial
  href: https://artifacts.apis.io/acornonaut-app/terms/acornonaut-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acornonaut-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acornonaut-app/privacy/acornonaut-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acornonaut-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acornonaut-app/eligibility/acornonaut-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acornonaut-app-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/acornonaut-app/data-license/acornonaut-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acornonaut-app-data-license.yml
created: '2026-10-29'
description: Acornonaut is an AI-powered platform that transforms YouTube videos into spaced-repetition flashcards. Users can paste video URLs or playlists, and the service extracts transcripts, identifies key concepts, and generates concise flashcards that are exported to Anki or studied directly. The tool offers three free playlists, no credit card required, and aims to help learners retain knowledge efficiently.
finops:
- has_sources: true
  method: derived
  name: acornonaut-app Finops
  primary_unit: ''
  service_category: ''
  slug: acornonaut-app-finops
  template: true
image: https://acornonaut.app/brand/og-acornonaut.png
json_schemas:
- name: CreatePlaylistRequest
  property_count: 0
  slug: acornonaut-app-create-playlist-request
- name: PlaylistListResponse
  property_count: 0
  slug: acornonaut-app-playlist-list-response
layout: provider
modified: '2026-10-29'
name: acornonaut-app
nav: Providers
network: true
overview: 'acornonaut-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Cards API, Export API, and Playlists API. Tagged areas include Company, Artificial Intelligence, Education, Flashcards, and YouTube.


  The acornonaut-app catalog on APIs.io includes 1 Spectral governance ruleset.


  acornonaut-app''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: acornonaut-app Plans Pricing
  plan_count: 3
  slug: acornonaut-app-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: acornonaut-app Rate Limits
  slug: acornonaut-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: acornonaut-app API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: acornonaut-app-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 18.4
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.0
  coverage:
    artifact_dirs: 41
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 43.5
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acornonaut-app/acornonaut-app-2026-11-03T120222.png
security:
- kind: authentication
  name: acornonaut-app Authentication
  slug: acornonaut-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: acornonaut-app Domain Security
  slug: acornonaut-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: playlist-management
  slug: acornonaut-app-playlist-management
  url: https://artifacts.apis.io/acornonaut-app/skills/acornonaut-app-playlist-management.md
slug: acornonaut-app
tags:
- Company
- Artificial Intelligence
- Education
- Flashcards
- YouTube
website: https://acornonaut.app/
---
