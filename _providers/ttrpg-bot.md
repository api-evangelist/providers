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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ttrpg-bot/plans/ttrpg-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ttrpg-bot-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ttrpg-bot/llms/ttrpg-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ttrpg-bot-llms.txt
- group: agent
  href: https://artifacts.apis.io/ttrpg-bot/well-known/ttrpg-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ttrpg-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/ttrpg-bot/hosts/ttrpg-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ttrpg-bot-hosts.yml
- group: other
  href: https://artifacts.apis.io/ttrpg-bot/vendors/ttrpg-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ttrpg-bot-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.ttrpg.bot/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ttrpg.bot/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ttrpg.bot/docs/quickstart/
- group: auth
  href: https://artifacts.apis.io/ttrpg-bot/security/ttrpg-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ttrpg-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ttrpg.bot/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ttrpg.bot/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ttrpg.bot/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ttrpg.bot/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ttrpg.bot/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ttrpg.bot/terms/
- group: company
  title: ''
  type: Blog
  url: https://www.ttrpg.bot/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ttrpg.bot/roadmap/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable extraction of API contracts.
  evidence:
  - status: 200
    url: https://www.ttrpg.bot/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Grimoire is a campaign management tool built by a GM for GMs. It models your tabletop RPG campaign as typed, queryable state that any AI can read live. Grimoire exists to give gamemasters the organization tools their campaigns deserve, focusing on creativity and storytelling rather than scattered notes. The platform offers features like campaign building, knowledge graphs, player portals, wikis, and AI integration to enhance the tabletop experience.
image: https://www.ttrpg.bot/og/home.png
layout: provider
modified: '2026-11-27'
name: Grimoire for Gamemasters
nav: Providers
network: true
overview: 'Grimoire for Gamemasters is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Campaign Manager, Database, Wiki, and player portal.


  Grimoire for Gamemasters'' developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Grimoire for Gamemasters Plans Pricing
  plan_count: 2
  slug: ttrpg-bot-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 24.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 46.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Grimoire for Gamemasters Domain Security
  slug: ttrpg-bot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ttrpg-bot
tags:
- Campaign Manager
- Database
- Wiki
- player portal
website: https://ttrpg.bot/
---
