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
  href: https://artifacts.apis.io/medialist-com/plans/medialist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medialist-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/medialist-com/llms/medialist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medialist-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/medialist-com/well-known/medialist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medialist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/medialist-com/hosts/medialist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medialist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/medialist-com/vendors/medialist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medialist-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://medialist.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://medialist.com/media
- group: start
  title: ''
  type: Login
  url: https://medialist.com/login
- group: other
  title: ''
  type: Leadership
  url: https://medialist.com/podcasts/management/top-100
- group: auth
  href: https://artifacts.apis.io/medialist-com/security/medialist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medialist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medialist.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medialist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medialist.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://medialist.com/mcp
  - status: 200
    url: https://medialist.com/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Media List provides a comprehensive media contact database featuring over 1.5 million journalists, editors, producers, podcast hosts, YouTubers, and newsletter writers. Users can search for free, build curated media lists, and export them, with paid plans starting at $99 per month. The platform aims to streamline PR outreach and media relations for businesses and agencies.
image: https://medialist.com/assets/img/og-medialist.png
layout: provider
modified: '2026-11-18'
name: Media List
nav: Providers
network: true
overview: 'Media List is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Database, PR, Journalism, and Software-as-a-Service.


  Media List''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: Media List Plans Pricing
  plan_count: 4
  slug: medialist-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/medialist-com/medialist-com-2026-12-08T230612.png
security:
- kind: domain-security
  name: Media List Domain Security
  slug: medialist-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medialist-com
tags:
- Media
- Database
- PR
- Journalism
- Software-as-a-Service
website: https://medialist.com/
---
