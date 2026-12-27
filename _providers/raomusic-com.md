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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documentation is available at the guides page, but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  name: RaoMusic API
  slug: raomusic-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/raomusic-com/plans/raomusic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raomusic-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/raomusic-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/raomusic-com/llms/raomusic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raomusic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/raomusic-com/well-known/raomusic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raomusic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/raomusic-com/hosts/raomusic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raomusic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/raomusic-com/vendors/raomusic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raomusic-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.raomusic.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.raomusic.com/guides
- group: auth
  href: https://artifacts.apis.io/raomusic-com/security/raomusic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raomusic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raomusic.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.raomusic.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.raomusic.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raomusic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raomusic.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.raomusic.com/about
coverage:
  checked: '2026-11-23'
  detail: Public documentation exists at the guides page but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://www.raomusic.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RaoMusic provides a free AI music generator that creates original songs from text prompts in about a minute. Users can generate lo‑fi beats, vocal tracks, and full songs without subscription, with commercial use included. The platform offers multiple AI models, pricing plans, and tools for adding vocals, changing genres, and extending music, targeting creators, developers, and businesses seeking AI‑generated audio.
image: https://www.raomusic.com/images/og-home-v2.png
layout: provider
modified: '2026-11-22'
name: RaoMusic
nav: Providers
network: true
overview: 'RaoMusic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Music, Generator, Text-to-Music, and Free.


  RaoMusic''s developer surface includes documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: RaoMusic Plans Pricing
  plan_count: 4
  slug: raomusic-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.11
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: unknown
    skills: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RaoMusic Domain Security
  slug: raomusic-com-domain-security
  summary_line: TLSv1.3
slug: raomusic-com
tags:
- Artificial Intelligence
- Music
- Generator
- Text-to-Music
- Free
website: https://www.raomusic.com/
---
