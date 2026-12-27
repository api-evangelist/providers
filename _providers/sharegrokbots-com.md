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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for submitting and retrieving bot listings, as documented in the developer portal.
  name: ShareGrokBots API
  slug: sharegrokbots-api
- description: 'LegacyForge AI LLC API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: LegacyForge AI LLC API
  slug: sharegrokbots-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/sharegrokbots-com/rules/sharegrokbots-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sharegrokbots-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sharegrokbots-com/json-ld/sharegrokbots-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sharegrokbots-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sharegrokbots-com/vocabulary/sharegrokbots-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sharegrokbots-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sharegrokbots-com/data-model/sharegrokbots-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharegrokbots-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sharegrokbots-com/conformance/sharegrokbots-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharegrokbots-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharegrokbots-com/llms/sharegrokbots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharegrokbots-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sharegrokbots-com/hosts/sharegrokbots-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharegrokbots-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sharegrokbots-com/vendors/sharegrokbots-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sharegrokbots-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharegrokbots.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharegrokbots.com/privacy
- group: start
  title: ''
  type: Login
  url: https://sharegrokbots.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://sharegrokbots.com/docs/submit
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sharegrokbots.com/t/developer
- group: company
  title: ''
  type: Blog
  url: https://sharegrokbots.com/blog
- group: auth
  href: https://artifacts.apis.io/sharegrokbots-com/security/sharegrokbots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharegrokbots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharegrokbots.com/
created: '2026-11-24'
description: LegacyForge AI LLC operates ShareGrokBots, a platform that hosts and ranks AI‑driven Grok Bot templates across numerous categories such as sales‑marketing, developer‑data, finance, and personal assistance. Users can browse, submit, and vote on bots, with public JSON feeds exposing listings, status, and contest data. The service emphasizes community‑curated rankings, transparent data, and does not store prompt text or user credentials.
image: https://sharegrokbots.com/opengraph-image?v=20260829b
json_schemas:
- name: PostApiBotsSubmitRequest
  property_count: 4
  slug: sharegrokbots-com-post-api-bots-submit-request
- name: PostApiBotsSubmitResponse
  property_count: 6
  slug: sharegrokbots-com-post-api-bots-submit-response
jsonld:
- class_count: 2
  name: Sharegrokbots Com Context
  property_count: 4
  slug: sharegrokbots-com-context
layout: provider
modified: '2026-11-24'
name: LegacyForge AI LLC
nav: Providers
network: true
overview: 'LegacyForge AI LLC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Community, bot platform, Marketplace, and Data Feed.


  The LegacyForge AI LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LegacyForge AI LLC''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: LegacyForge AI LLC API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: sharegrokbots-com-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 24.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LegacyForge AI LLC Domain Security
  slug: sharegrokbots-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sharegrokbots-com
tags:
- Artificial Intelligence
- Community
- bot platform
- Marketplace
- Data Feed
website: https://sharegrokbots.com/
---
