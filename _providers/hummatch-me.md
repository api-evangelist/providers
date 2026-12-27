---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-facing API over HumMatch's vocal-range and song-matching logic.
  name: HumMatch Partner API
  slug: hummatch-partner-api
- baseURL: https://hummatch.me/api
  baseurl_source: declared
  description: 'A partner-facing API over HumMatch''s real vocal-range and song-matching logic: normalize a singer''s vocal profile, score how well a specific catalog song fits that profile, and find shared-range song '
  name: HumMatch Partner API API
  slug: hummatch-partner-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/hummatch-me/rules/hummatch-me-rules.yml
  title: ''
  type: Spectral
  url: rules/hummatch-me-rules.yml
- group: design
  href: https://artifacts.apis.io/hummatch-me/json-ld/hummatch-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hummatch-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/hummatch-me/vocabulary/hummatch-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hummatch-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hummatch-me/conformance/hummatch-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hummatch-me-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/hummatch-me/plans/hummatch-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hummatch-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hummatch-me/data-model/hummatch-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hummatch-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/hummatch-me/errors/hummatch-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hummatch-me-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/hummatch-me/llms/hummatch-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hummatch-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/hummatch-me/mcp/hummatch-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hummatch-me-mcp.yml
- group: other
  href: https://artifacts.apis.io/hummatch-me/hosts/hummatch-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hummatch-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/hummatch-me/vendors/hummatch-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hummatch-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hummatch.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hummatch.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hummatch.me/pricing
- group: start
  title: ''
  type: Login
  url: https://hummatch.me/sign-in
- group: company
  title: ''
  type: Blog
  url: https://hummatch.me/blog
- group: auth
  href: https://artifacts.apis.io/hummatch-me/security/hummatch-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hummatch-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hummatch.me/
created: '2026-11-11'
description: HumMatch is a vocal‑matching web app for karaoke and everyday singers. It lets users hum three notes to measure their vocal range, generates a Vocal ID, and then searches over 66,000 songs to find matches ranked by vocal fit, difficulty, and voice type. The service offers a free tier and premium plans for deeper analysis and personalized recommendations.
image: https://hummatch.me/images/hummatch-homepage-solo-singer.png
json_schemas:
- name: GroupFit
  property_count: 2
  slug: hummatch-me-group-fit
- name: HumProfileInput
  property_count: 6
  slug: hummatch-me-hum-profile-input
- name: ScoredSong
  property_count: 21
  slug: hummatch-me-scored-song
- name: SongFit
  property_count: 12
  slug: hummatch-me-song-fit
- name: VocalProfile
  property_count: 6
  slug: hummatch-me-vocal-profile
jsonld:
- class_count: 5
  name: Hummatch Me Context
  property_count: 37
  slug: hummatch-me-context
layout: provider
mcp_servers:
- description: Remote MCP server at hummatch.me.
  name: HumMatch MCP Server
  slug: hummatch-me-mcp-yml
modified: '2026-11-11'
name: HumMatch
nav: Providers
network: true
overview: 'HumMatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Partner API API, and 1 more. Tagged areas include Company, Vocal, Music, Karaoke, and Voice.


  The HumMatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HumMatch''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
plans:
- name: HumMatch Plans Pricing
  plan_count: 3
  slug: hummatch-me-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: HumMatch API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 1
  slug: hummatch-me-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.13
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 39.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hummatch-me/hummatch-me-2026-12-08T215435.png
security:
- kind: domain-security
  name: HumMatch Domain Security
  slug: hummatch-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hummatch-me
tags:
- Company
- Vocal
- Music
- Karaoke
- Voice
website: https://hummatch.me/
---
