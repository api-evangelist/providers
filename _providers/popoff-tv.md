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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public JSON API providing real-time follower counts and trends for reality TV cast members.
  name: PopOff API
  slug: popoff-api
- description: 'PopOff.tv API as documented publicly: 38 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PopOff.tv API
  slug: popoff-tv-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/popoff-tv/rules/popoff-tv-rules.yml
  title: ''
  type: Spectral
  url: rules/popoff-tv-rules.yml
- group: design
  href: https://artifacts.apis.io/popoff-tv/json-ld/popoff-tv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/popoff-tv-context.jsonld
- group: design
  href: https://artifacts.apis.io/popoff-tv/vocabulary/popoff-tv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/popoff-tv-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/popoff-tv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/popoff-tv/data-model/popoff-tv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/popoff-tv-data-model.yml
- group: design
  href: https://artifacts.apis.io/popoff-tv/conformance/popoff-tv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popoff-tv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/popoff-tv/llms/popoff-tv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popoff-tv-llms.txt
- group: agent
  href: https://artifacts.apis.io/popoff-tv/well-known/popoff-tv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/popoff-tv-well-known.yml
- group: other
  href: https://artifacts.apis.io/popoff-tv/hosts/popoff-tv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/popoff-tv-hosts.yml
- group: other
  href: https://artifacts.apis.io/popoff-tv/vendors/popoff-tv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/popoff-tv-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popoff.tv/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popoff.tv/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://popoff.tv/pricing
- group: company
  title: ''
  type: Blog
  url: https://popoff.tv/blog
- group: auth
  href: https://artifacts.apis.io/popoff-tv/security/popoff-tv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popoff-tv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://popoff.tv/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://popoff.tv/mcp
  - status: 401
    url: https://api.popoff.tv/mcp
  - status: 401
    url: https://popoff.tv/v1/graphql
  - status: 401
    url: https://api.popoff.tv/v1/graphql
  - status: 200
    url: https://popoff.tv/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: PopOff.tv provides real-time analytics of social media follower growth for reality TV cast members across platforms like Instagram and TikTok. It tracks season‑by‑season follower counts, growth trends, and rankings for shows such as Love Island, The Circle, The Traitors, and many others, updating data every few hours during airing seasons. Public read API access is offered for live‑tracked seasons, with premium options for historical data.
image: https://popoff.tv/og/img/default.png?v=5
json_schemas:
- name: GetApiFranchisesSlugResponse
  property_count: 10
  slug: popoff-tv-get-api-franchises-slug-response
- name: GetApiShowsIdResponse
  property_count: 15
  slug: popoff-tv-get-api-shows-id-response
- name: GetApiStatsOverviewResponse
  property_count: 6
  slug: popoff-tv-get-api-stats-overview-response
- name: GetV1ContestantsContestantFollowerHistoryResponse
  property_count: 3
  slug: popoff-tv-get-v1-contestants-contestant-follower-history-response
- name: GetV1ShowsShowCastResponse
  property_count: 4
  slug: popoff-tv-get-v1-shows-show-cast-response
- name: GetV1UsageResponse
  property_count: 7
  slug: popoff-tv-get-v1-usage-response
jsonld:
- class_count: 37
  name: Popoff Tv Context
  property_count: 61
  slug: popoff-tv-context
layout: provider
modified: '2026-11-21'
name: PopOff.tv
nav: Providers
network: true
overview: 'PopOff.tv is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include TV, Analytics, Social Media, Reality TV, and Data.


  The PopOff.tv catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PopOff.tv''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PopOff.tv API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: popoff-tv-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 21.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 8.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PopOff.tv Domain Security
  slug: popoff-tv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: popoff-tv
tags:
- TV
- Analytics
- Social Media
- Reality TV
- Data
website: https://popoff.tv/
---
