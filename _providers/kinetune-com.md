---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic API for creating lyric videos, Spotify Canvas, music videos and managing looks.
  name: Kinetune API
  slug: api
- baseURL: https://kinetune.com
  baseurl_source: declared
  description: Lyric videos, Spotify Canvas loops and AI music videos from your songs. The same operations power the app, the MCP server, the CLI and the n8n node.
  name: Kinetune API V1 API
  slug: kinetune-api-v1-api
artifact_total: 13
asyncapis:
- description: ''
  name: Kinetune Com Webhooks
  slug: kinetune-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/kinetune-com/plans/kinetune-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kinetune-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/rules/kinetune-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kinetune-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/json-ld/kinetune-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kinetune-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kinetune-com/vocabulary/kinetune-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kinetune-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/asyncapi/kinetune-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kinetune-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/data-model/kinetune-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kinetune-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/kinetune-com/cli/kinetune-com-cli.yml
  title: ''
  type: CLI
  url: cli/kinetune-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/kinetune-com/changelog/kinetune-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kinetune-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/conventions/kinetune-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kinetune-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/conventions/kinetune-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kinetune-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kinetune-com/authentication/kinetune-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kinetune-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/kinetune-com/lifecycle/kinetune-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kinetune-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/lifecycle/kinetune-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kinetune-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/errors/kinetune-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kinetune-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kinetune-com/conformance/kinetune-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kinetune-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kinetune-com/llms/kinetune-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kinetune-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kinetune-com/well-known/kinetune-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kinetune-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kinetune-com/hosts/kinetune-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kinetune-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kinetune-com/vendors/kinetune-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kinetune-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kinetune.com/terms
- group: operate
  title: ''
  type: Support
  url: https://kinetune.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kinetune.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kinetune.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://kinetune.com/press
- group: start
  title: ''
  type: Login
  url: https://kinetune.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kinetune.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://kinetune.com/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://kinetune.com/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.kinetune.com/
- group: docs
  title: ''
  type: APIReference
  url: https://kinetune.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/kinetune-com/security/kinetune-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinetune-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kinetune.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kinetune.com/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Kinetune provides AI-powered music video creation services, offering lyric videos, Spotify Canvas, cover art, and full music videos. Users can upload a track and receive automatically generated visual content timed to the audio, with options for performance, story, and various styles. Pricing starts at $10 per month with credit packs and unused credits refunded within 14 days. The platform includes a developer API for programmatic access to video generation.
image: https://kinetune.com/og/home.jpg
json_schemas:
- name: MusicVideoPlan
  property_count: 22
  slug: kinetune-com-music-video-plan
- name: SongBrief
  property_count: 8
  slug: kinetune-com-song-brief
- name: Upload
  property_count: 7
  slug: kinetune-com-upload
- name: Video
  property_count: 24
  slug: kinetune-com-video
- name: VideoSharing
  property_count: 3
  slug: kinetune-com-video-sharing
jsonld:
- class_count: 5
  name: Kinetune Com Context
  property_count: 58
  slug: kinetune-com-context
layout: provider
modified: '2026-11-13'
name: Kinetune
nav: Providers
network: true
overview: 'Kinetune publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Music, Artificial Intelligence, Video, Software-as-a-Service, and Media.


  The Kinetune catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kinetune''s developer surface includes CLI, changelog, authentication, support, pricing, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: Kinetune Plans Pricing
  plan_count: 3
  slug: kinetune-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Kinetune API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: kinetune-com-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 69.1
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kinetune-com/kinetune-com-2026-12-08T222820.png
security:
- kind: authentication
  name: Kinetune Authentication
  slug: kinetune-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kinetune Domain Security
  slug: kinetune-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kinetune-com
tags:
- Music
- Artificial Intelligence
- Video
- Software-as-a-Service
- Media
website: https://kinetune.com/
---
