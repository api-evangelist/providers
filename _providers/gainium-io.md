---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Gainium provides crypto trading automation via bots and webhooks. Documentation is at the webhooks page.
  name: Gainium API
  slug: gainium-api
- baseURL: https://api.gainium.io
  baseurl_source: declared
  description: 'Gainium API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Gainium API
  slug: gainium-io-api
artifact_total: 13
asyncapis:
- description: ''
  name: Gainium Io Webhooks
  slug: gainium-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/gainium-io/plans/gainium-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gainium-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gainium-io/rules/gainium-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gainium-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gainium-io/json-ld/gainium-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gainium-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gainium-io/vocabulary/gainium-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gainium-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gainium-io/asyncapi/gainium-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gainium-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gainium-io/data-model/gainium-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gainium-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gainium-io/changelog/gainium-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gainium-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/gainium-io/conformance/gainium-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gainium-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gainium-io/llms/gainium-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gainium-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/gainium-io/well-known/gainium-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gainium-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gainium-io/hosts/gainium-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gainium-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/gainium-io/vendors/gainium-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gainium-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://gainium.io/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gainium.io/legal/terms-and-conditions
- group: docs
  title: ''
  type: Documentation
  url: https://gainium.io/blog/category/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://gainium.io/help/manual-backtesting-trade-setup
- group: auth
  href: https://artifacts.apis.io/gainium-io/security/gainium-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gainium-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gainium.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://gainium.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://gainium.io/blog
- group: company
  title: ''
  type: About
  url: https://gainium.io/about
- group: operate
  title: ''
  type: HelpCenter
  url: https://gainium.io/help/mcp
coverage:
  checked: '2026-11-09'
  detail: Main site and docs are protected by Cloudflare bot challenges, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://gainium.io/webhooks
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Gainium is a crypto trading platform founded in 2021 in the United States. It offers a no‑code bot builder, free backtesting, paper trading, and AI‑assisted trading across eight major exchanges. Users can run grid, DCA, combo bots, and access a trade journal, smart trading terminal, and webhooks. The platform is open‑source, community‑driven, and provides free‑forever plans with optional paid tiers for higher bot credits.
image: https://gainium.io/images/og-image.png
json_schemas:
- name: PostApiV2BotsComboRequest
  property_count: 3
  slug: gainium-io-post-api-v2-bots-combo-request
- name: PostApiV2BotsComboResponse
  property_count: 1
  slug: gainium-io-post-api-v2-bots-combo-response
- name: PutApiV2BotsComboBotidPairsRequest
  property_count: 1
  slug: gainium-io-put-api-v2-bots-combo-botid-pairs-request
- name: PutApiV2BotsComboBotidPairsResponse
  property_count: 1
  slug: gainium-io-put-api-v2-bots-combo-botid-pairs-response
- name: PutApiV2BotsComboBotidRequest
  property_count: 1
  slug: gainium-io-put-api-v2-bots-combo-botid-request
- name: PutApiV2BotsComboBotidResponse
  property_count: 1
  slug: gainium-io-put-api-v2-bots-combo-botid-response
jsonld:
- class_count: 6
  name: Gainium Io Context
  property_count: 5
  slug: gainium-io-context
layout: provider
modified: '2026-11-09'
name: Gainium
nav: Providers
network: true
overview: 'Gainium is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Trading, Bots, Open Source, and Artificial Intelligence.


  The Gainium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gainium''s developer surface includes changelog, documentation, getting-started guide, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Gainium Plans Pricing
  plan_count: 4
  slug: gainium-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Gainium API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: gainium-io-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.6
      score: 18.1
      weight: 0.15
    base: 33.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 31.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gainium-io/gainium-io-2026-12-08T211248.png
security:
- kind: domain-security
  name: Gainium Domain Security
  slug: gainium-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gainium-io
tags:
- Cryptocurrency
- Trading
- Bots
- Open Source
- Artificial Intelligence
website: https://gainium.io/
---
