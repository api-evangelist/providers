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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/trykob-com/plans/trykob-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trykob-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trykob-com/llms/trykob-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trykob-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trykob-com/hosts/trykob-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trykob-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trykob-com/vendors/trykob-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trykob-com-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://trykob.com/roadmap
- group: start
  title: ''
  type: Login
  url: https://trykob.com/login
- group: auth
  href: https://artifacts.apis.io/trykob-com/security/trykob-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trykob-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trykob.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://trykob.com/#how
- group: commercial
  title: ''
  type: Pricing
  url: https://trykob.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://trykob.com/#resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trykob.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trykob.com/terms
- group: other
  title: ''
  type: x-coverage
  url: https://api.trykob.com/openapi.json
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.trykob.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: KOB is a restaurant management platform that helps owners control their online presence, reviews, and Google listings. It offers a 7‑day trial with no credit‑card required, allowing restaurants to draft, approve, and publish updates in a single tap. The service streamlines review monitoring, improves guest engagement, and provides tools for managing listings across multiple platforms, aiming to increase foot traffic and simplify digital marketing for independent eateries.
layout: provider
modified: '2026-11-27'
name: KOB
nav: Providers
network: true
overview: 'KOB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Review Replies and Independent Restaurants.


  KOB''s developer surface includes getting-started guide, pricing, support, and 11 more developer resources.'
plans:
- name: KOB Plans Pricing
  plan_count: 1
  slug: trykob-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 8.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 42.9
    operational_transparency: 4.8
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KOB Domain Security
  slug: trykob-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trykob-com
tags:
- Review Replies
- Independent Restaurants
website: https://trykob.com/
---
