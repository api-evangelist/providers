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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Create giveaways, read entries and winners, move coins and pull analytics from your own code. One API key per server, JSON over HTTPS.
  name: ScopliDrop REST API
  slug: scoplidrop-rest-api
- baseURL: https://t.scoplidrop.com
  baseurl_source: declared
  description: ScopliDrop API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: ScopliDrop API
  slug: scoplidrop-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Scoplidrop Com Webhooks
  slug: scoplidrop-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/scoplidrop-com/plans/scoplidrop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scoplidrop-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scoplidrop-com/rules/scoplidrop-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scoplidrop-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scoplidrop-com/json-ld/scoplidrop-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scoplidrop-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scoplidrop-com/vocabulary/scoplidrop-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scoplidrop-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scoplidrop-com/asyncapi/scoplidrop-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scoplidrop-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scoplidrop-com/data-model/scoplidrop-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scoplidrop-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/scoplidrop-com/conformance/scoplidrop-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scoplidrop-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scoplidrop-com/well-known/scoplidrop-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scoplidrop-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scoplidrop-com/hosts/scoplidrop-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scoplidrop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scoplidrop-com/vendors/scoplidrop-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scoplidrop-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scoplidrop.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scoplidrop.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.scoplidrop.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.scoplidrop.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.scoplidrop.com/changelog
- group: auth
  href: https://artifacts.apis.io/scoplidrop-com/security/scoplidrop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoplidrop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scoplidrop.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.scoplidrop.com/developers/api
- group: operate
  title: ''
  type: Support
  url: https://www.scoplidrop.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.scoplidrop.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scoplidrop.com/pricing
coverage:
  checked: '2026-12-21'
  detail: API host https://api.scoplidrop.com returns 401 for OpenAPI endpoints, and no machine‑readable spec is provided in the docs.
  evidence:
  - status: 401
    url: https://api.scoplidrop.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: ScopliDrop provides a Discord giveaway platform that helps creators grow their communities by running automated giveaways, referral systems, and engagement tasks. The service offers free and paid plans, supports multi‑server management, and includes features such as verified actions, analytics, and AI‑powered assistants (MCP). It enables Discord server owners to increase member participation, promote social media follows, and monetize through customizable giveaway mechanics.
image: https://www.scoplidrop.com/og-image.png
json_schemas:
- name: GetGiveawaysIdResponse
  property_count: 19
  slug: scoplidrop-com-get-giveaways-id-response
- name: GetScheduledGiveawaysIdResponse
  property_count: 11
  slug: scoplidrop-com-get-scheduled-giveaways-id-response
- name: GetTaskTypesTypeResponse
  property_count: 9
  slug: scoplidrop-com-get-task-types-type-response
- name: GetV1Giveaways00000000000040008000000000000001Response
  property_count: 19
  slug: scoplidrop-com-get-v1-giveaways00000000000040008000000000000001-response
- name: GetV1ScheduledGiveaways00000000000040008000000000000030Respo
  property_count: 11
  slug: scoplidrop-com-get-v1-scheduled-giveaways00000000000040008000000000000030-respo
- name: GetV1TaskTypesWebsiteVisitResponse
  property_count: 7
  slug: scoplidrop-com-get-v1-task-types-website-visit-response
jsonld:
- class_count: 23
  name: Scoplidrop Com Context
  property_count: 38
  slug: scoplidrop-com-context
layout: provider
modified: '2026-12-21'
name: ScopliDrop
nav: Providers
network: true
overview: 'ScopliDrop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Discord, Giveaways, Community, and Bot.


  The ScopliDrop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ScopliDrop''s developer surface includes changelog, documentation, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: ScopliDrop Plans Pricing
  plan_count: 3
  slug: scoplidrop-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ScopliDrop API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: scoplidrop-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 38.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScopliDrop Domain Security
  slug: scoplidrop-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scoplidrop-com
tags:
- Company
- Discord
- Giveaways
- Community
- Bot
website: https://www.scoplidrop.com
---
